# 11_rsa_loto_comparison.R
#
# Leave-one-topic-out (LOTO) comparison of listener-side models.
#
# Question: does the Bayesian inversion E[g | marker, pc] (computed from the
# production-fitted RSA speaker) improve predictions for an unseen topic,
# beyond what plain marker / controversy regressors already give?
#
# All comprehension-side parameters are fitted on the 7 training topics only;
# the production RSA parameters stay fixed (fitted on production data).
#
# Goal-strength models (cell means, weighted by n):
#   production_only : 100 * E[g|u,pc]                         (0 comp. params)
#   intercept_only  : training mean                           (1)
#   calibrated      : a + b * RSA                             (2)
#   marker_only     : a + ja + bekanntlich                    (3)  enhanced minus RSA
#   enhanced        : k_pc_prop, a + b * RSA_k + ja + bek.    (5, k shared with adoption)
#   linear_additive : marker + pc_prag + pc_prop              (5)
#   linear_full     : marker * pc_prag + pc_prop              (7)
#
# Adoption models:
#   intercept_only, base_link (preregistered eta link on raw RSA, 4),
#   enhanced (6 + shared k), linear_additive (5), linear_full (7)
#
# Outputs:
#   data/rsa_loto_cell_predictions.csv
#   data/rsa_loto_fold_metrics.csv
#   data/rsa_loto_summary.csv
#   plots/fig11_rsa_loto_comparison.pdf/png

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

UTILS_PATH <- if (file.exists("00_utils.R")) "00_utils.R" else file.path("analysis", "comprehension_exp", "00_utils.R")
source(UTILS_PATH)

SCRIPT_DIR <- get_script_dir()
DATA_DIR <- file.path(SCRIPT_DIR, "data")
dir.create(DATA_DIR, showWarnings = FALSE, recursive = TRUE)

CSP_colors <- c(
  "#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
  "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
  "#414C76", "#993333"
)

# ── Model functions (as in 07_rsa_listener_fit.R) ───────────────────────
PC <- function(pc_prop, pc_prag) pc_prop * pc_prag

U <- function(pc, g, w_pc, w_g, w_int) {
  -w_pc * pc + w_g * g - w_int * pc * g
}

PROBIT_C <- sqrt(pi / 8)

interval_lik <- function(util, mu_lo, sig_lo, mu_hi, sig_hi, lambda) {
  lo_z <- lambda * (util - mu_lo) * PROBIT_C /
    sqrt(1 + (lambda * sig_lo * PROBIT_C)^2)
  lo <- pnorm(lo_z)
  if (is.finite(mu_hi)) {
    hi_z <- -lambda * (util - mu_hi) * PROBIT_C /
      sqrt(1 + (lambda * sig_hi * PROBIT_C)^2)
    hi <- pnorm(hi_z)
  } else {
    hi <- 1
  }
  lo * hi
}

choice_prob_matrix <- function(util, thr, uthr, sig, usig, lambda, costs) {
  weights <- vapply(seq_along(thr), function(i) {
    interval_lik(util, thr[i], sig[i], uthr[i], usig[i], lambda) * exp(-costs[i])
  }, numeric(length(util)))
  row_sums <- rowSums(weights)
  bad <- !is.finite(row_sums) | row_sums <= 0
  row_sums[bad] <- 1
  probs <- sweep(weights, 1, row_sums, "/")
  if (any(bad)) probs[bad, ] <- 1 / ncol(probs)
  probs
}

logistic <- function(x) 1 / (1 + exp(-x))

prod_fit_path <- file.path(SCRIPT_DIR, "../production_exp/data/fit_rsa_soft_thresholds.rds")
stopifnot(file.exists(prod_fit_path))
prod_fit <- readRDS(prod_fit_path)
prod_par <- prod_fit$transformed
lambda_fixed <- prod_fit$lambda

grid_g <- seq(0, 1, length.out = 401)

goal_posterior_mean <- function(marker_index, pc) {
  util <- U(pc, grid_g, prod_par$w_pc, prod_par$w_g, prod_par$w_int)
  probs <- choice_prob_matrix(
    util = util,
    thr = prod_par$thr,
    uthr = c(prod_par$thr[-1], Inf),
    sig = rep(prod_par$sigma, 3),
    usig = c(prod_par$sigma, prod_par$sigma, 0),
    lambda = lambda_fixed,
    costs = prod_par$costs
  )
  like <- probs[, marker_index]
  sum(grid_g * like / sum(like))
}

rsa_goal_vec <- function(marker_index, pc) {
  mapply(goal_posterior_mean, marker_index, pc)
}

# ── Cell-level data ─────────────────────────────────────────────────────
crit <- load_comprehension_analysis_data(SCRIPT_DIR, write_csv = FALSE)

cells <- crit |>
  group_by(topic, item_id, condition_index, pc_prag, marker, mean_pc_prop_rating) |>
  summarise(
    n = n(),
    mean_goal = mean(inferred_goal_strength),
    mean_adoption = mean(adoption_likelihood),
    .groups = "drop"
  ) |>
  mutate(
    topic = as.character(topic),
    marker = factor(as.character(marker), levels = MARKERS_ORDERED),
    pc_prag = factor(as.character(pc_prag), levels = c("low", "high")),
    marker_index = match(as.character(marker), MARKERS_ORDERED),
    pc_prop = 1 - mean_pc_prop_rating / 100,
    pc_prag_val = ifelse(pc_prag == "high", 1, prod_par$pc_prag_low),
    pc = PC(pc_prop, pc_prag_val),
    rsa_goal_mean = rsa_goal_vec(marker_index, pc),
    ja_marker = as.integer(marker == "ja"),
    bekannt_marker = as.integer(marker == "bekanntlich")
  )

stopifnot(nrow(cells) == 32, all(cells$n > 0))

# ── Model fitters: each returns a predict(newdata) closure ──────────────
weighted_lm_predictor <- function(formula, train) {
  fit <- lm(formula, data = train, weights = n)
  function(newdata) unname(predict(fit, newdata = newdata))
}

fit_base_link <- function(train) {
  objective <- function(par, d) {
    pred <- logistic(par[1] + par[2] * d$rsa_goal_mean - par[3] * d$pc -
                       par[4] * d$rsa_goal_mean * d$pc)
    sum(d$n * (d$mean_adoption / 100 - pred)^2)
  }
  par <- optim(c(0, 1, 1, 0), objective, d = train, method = "BFGS",
               control = list(maxit = 5000, reltol = 1e-10))$par
  function(newdata) {
    100 * logistic(par[1] + par[2] * newdata$rsa_goal_mean - par[3] * newdata$pc -
                     par[4] * newdata$rsa_goal_mean * newdata$pc)
  }
}

add_enhanced_features <- function(dat, k_pc_prop) {
  dat |>
    mutate(
      pc_enhanced = PC(pmin(pmax(k_pc_prop * pc_prop, 0), 1), pc_prag_val),
      rsa_goal_mean_enhanced = rsa_goal_vec(marker_index, pc_enhanced),
      rsa_goal_rating_enhanced = 100 * rsa_goal_mean_enhanced
    )
}

enhanced_adoption_eta <- function(par, d) {
  par[1] + par[2] * d$rsa_goal_mean_enhanced - par[3] * d$pc_enhanced -
    par[4] * d$rsa_goal_mean_enhanced * d$pc_enhanced +
    par[5] * d$ja_marker + par[6] * d$bekannt_marker
}

fit_enhanced_given_k <- function(train, k_pc_prop) {
  dat <- add_enhanced_features(train, k_pc_prop)
  goal_fit <- lm(mean_goal ~ rsa_goal_rating_enhanced + ja_marker + bekannt_marker,
                 data = dat, weights = n)
  objective <- function(par, d) {
    sum(d$n * (d$mean_adoption / 100 - logistic(enhanced_adoption_eta(par, d)))^2)
  }
  # The eta link is ill-conditioned (eta_pc and eta_int trade off), so restart
  # BFGS from its own solution to avoid premature convergence.
  adoption_par <- c(0, 1, 1, 0, 0, 0)
  for (i in 1:3) {
    adoption_par <- optim(adoption_par, objective, d = dat, method = "BFGS",
                          control = list(maxit = 5000, reltol = 1e-12))$par
  }
  sse <- sum(dat$n * (dat$mean_goal - predict(goal_fit))^2) +
    sum(dat$n * (dat$mean_adoption - 100 * logistic(enhanced_adoption_eta(adoption_par, dat)))^2)
  list(k_pc_prop = k_pc_prop, goal_fit = goal_fit, adoption_par = adoption_par, sse = sse)
}

# Same joint goal + adoption objective as 07_rsa_listener_fit.R, but searched
# over a log-k grid with a Brent refinement: the profile in k is flat and bumpy,
# so 1-D BFGS from log k = 0 lands on slightly different values.
LOG_K_GRID <- log(seq(0.1, 2, by = 0.05))

fit_enhanced <- function(train) {
  sse_at <- function(log_k) fit_enhanced_given_k(train, exp(log_k))$sse
  grid_sse <- vapply(LOG_K_GRID, sse_at, numeric(1))
  best <- which.min(grid_sse)
  lower <- LOG_K_GRID[max(best - 1, 1)]
  upper <- LOG_K_GRID[min(best + 1, length(LOG_K_GRID))]
  refined <- optimize(sse_at, lower = lower, upper = upper)
  log_k <- if (refined$objective < grid_sse[best]) refined$minimum else LOG_K_GRID[best]
  fit <- fit_enhanced_given_k(train, exp(log_k))
  list(
    k_pc_prop = fit$k_pc_prop,
    goal_coef = coef(fit$goal_fit),
    adoption_par = fit$adoption_par,
    predict_goal = function(newdata) {
      unname(predict(fit$goal_fit, newdata = add_enhanced_features(newdata, fit$k_pc_prop)))
    },
    predict_adoption = function(newdata) {
      100 * logistic(enhanced_adoption_eta(fit$adoption_par,
                                           add_enhanced_features(newdata, fit$k_pc_prop)))
    }
  )
}

fit_all_models <- function(train) {
  enhanced <- fit_enhanced(train)
  list(
    goal = list(
      production_only = function(newdata) 100 * newdata$rsa_goal_mean,
      intercept_only  = weighted_lm_predictor(mean_goal ~ 1, train),
      calibrated      = weighted_lm_predictor(mean_goal ~ I(100 * rsa_goal_mean), train),
      marker_only     = weighted_lm_predictor(mean_goal ~ ja_marker + bekannt_marker, train),
      enhanced        = enhanced$predict_goal,
      linear_additive = weighted_lm_predictor(mean_goal ~ marker + pc_prag + pc_prop, train),
      linear_full     = weighted_lm_predictor(mean_goal ~ marker * pc_prag + pc_prop, train)
    ),
    adoption = list(
      intercept_only  = weighted_lm_predictor(mean_adoption ~ 1, train),
      base_link       = fit_base_link(train),
      enhanced        = enhanced$predict_adoption,
      linear_additive = weighted_lm_predictor(mean_adoption ~ marker + pc_prag + pc_prop, train),
      linear_full     = weighted_lm_predictor(mean_adoption ~ marker * pc_prag + pc_prop, train)
    ),
    enhanced = enhanced
  )
}

predict_all <- function(models, newdata) {
  bind_rows(lapply(c("goal", "adoption"), function(outcome_name) {
    obs <- if (outcome_name == "goal") newdata$mean_goal else newdata$mean_adoption
    bind_rows(lapply(names(models[[outcome_name]]), function(model_name) {
      newdata |>
        select(topic, item_id, condition_index, pc_prag, marker, n) |>
        mutate(outcome = outcome_name, model = model_name, observed = obs,
               predicted = models[[outcome_name]][[model_name]](newdata))
    }))
  }))
}

rmse_weighted <- function(obs, pred, w) sqrt(weighted.mean((obs - pred)^2, w))

# ── Sanity check: full-data enhanced fit reproduces 07_rsa_listener_fit.R ──
full_models <- fit_all_models(cells)
ref_path <- file.path(DATA_DIR, "comprehension_rsa_enhanced_summary.csv")
if (file.exists(ref_path)) {
  ref <- read.csv(ref_path)
  ref_k <- ref$estimate[ref$parameter == "k_pc_prop"]
  ref_goal_rmse <- ref$estimate[ref$parameter == "goal_rmse_enhanced"]
  full_goal_rmse <- rmse_weighted(cells$mean_goal, full_models$goal$enhanced(cells), cells$n)
  # k is weakly identified, so only the fitted goal RMSE is checked tightly
  if (abs(full_models$enhanced$k_pc_prop - ref_k) > 0.15 ||
      abs(full_goal_rmse - ref_goal_rmse) > 0.05) {
    stop(sprintf("Enhanced refit does not match 07 output: k = %.4f (ref %.4f), goal RMSE = %.3f (ref %.3f)",
                 full_models$enhanced$k_pc_prop, ref_k, full_goal_rmse, ref_goal_rmse))
  }
  cat(sprintf("Sanity check passed: k = %.4f (07: %.4f), in-sample goal RMSE = %.3f (07: %.3f)\n",
              full_models$enhanced$k_pc_prop, ref_k, full_goal_rmse, ref_goal_rmse))
}

in_sample <- predict_all(full_models, cells) |>
  group_by(outcome, model) |>
  summarise(rmse_in_sample = rmse_weighted(observed, predicted, n), .groups = "drop")

# ── LOTO folds ──────────────────────────────────────────────────────────
topics <- sort(unique(cells$topic))

folds <- lapply(topics, function(held_out) {
  train <- filter(cells, topic != held_out)
  test <- filter(cells, topic == held_out)
  models <- fit_all_models(train)
  list(
    predictions = predict_all(models, test) |> mutate(held_out_topic = held_out),
    enhanced_params = tibble(
      held_out_topic = held_out,
      k_pc_prop = models$enhanced$k_pc_prop,
      goal_rsa_slope = unname(models$enhanced$goal_coef[["rsa_goal_rating_enhanced"]]),
      goal_ja_offset = unname(models$enhanced$goal_coef[["ja_marker"]]),
      goal_bekanntlich_offset = unname(models$enhanced$goal_coef[["bekannt_marker"]])
    )
  )
})

cell_predictions <- bind_rows(lapply(folds, `[[`, "predictions"))
enhanced_fold_params <- bind_rows(lapply(folds, `[[`, "enhanced_params"))

fold_metrics <- cell_predictions |>
  group_by(outcome, model, held_out_topic) |>
  summarise(rmse = rmse_weighted(observed, predicted, n),
            sse = sum(n * (observed - predicted)^2),
            n_trials = sum(n),
            .groups = "drop")

# Paired comparison against the nested no-RSA baseline of each outcome
reference_model <- c(goal = "marker_only", adoption = "linear_additive")

reference_sse <- fold_metrics |>
  filter(model == reference_model[outcome]) |>
  select(outcome, held_out_topic, ref_sse = sse)

paired <- left_join(fold_metrics, reference_sse, by = c("outcome", "held_out_topic"))

summary_tbl <- paired |>
  group_by(outcome, model) |>
  summarise(
    rmse_loto = sqrt(sum(sse) / sum(n_trials)),
    mean_fold_rmse = mean(rmse),
    reference = reference_model[[first(outcome)]],
    delta_sse_vs_reference = sum(sse - ref_sse),
    topics_better_than_reference = sum(sse < ref_sse - 1e-9),
    .groups = "drop"
  ) |>
  left_join(in_sample, by = c("outcome", "model")) |>
  group_by(outcome) |>
  mutate(r2_loto_vs_intercept = 1 - rmse_loto^2 / rmse_loto[model == "intercept_only"]^2) |>
  ungroup() |>
  arrange(outcome, rmse_loto)

write.csv(cell_predictions, file.path(DATA_DIR, "rsa_loto_cell_predictions.csv"), row.names = FALSE)
write.csv(fold_metrics, file.path(DATA_DIR, "rsa_loto_fold_metrics.csv"), row.names = FALSE)
write.csv(summary_tbl, file.path(DATA_DIR, "rsa_loto_summary.csv"), row.names = FALSE)
write.csv(enhanced_fold_params, file.path(DATA_DIR, "rsa_loto_enhanced_fold_parameters.csv"), row.names = FALSE)

# ── Figure: per-topic held-out RMSE ─────────────────────────────────────
model_levels <- c("production_only", "intercept_only", "calibrated", "base_link",
                  "marker_only", "enhanced", "linear_additive", "linear_full")
model_labels <- c("Production only", "Intercept only", "Calibrated", "Base link",
                  "Marker only", "Enhanced", "Linear additive", "Linear full")

plot_dat <- read.csv(file.path(DATA_DIR, "rsa_loto_fold_metrics.csv")) |>
  mutate(
    outcome = factor(outcome, levels = c("goal", "adoption"), labels = c("Goal strength", "Adoption")),
    model = factor(model, levels = model_levels, labels = model_labels)
  )

p <- ggplot(plot_dat, aes(x = model, y = rmse)) +
  geom_line(aes(group = held_out_topic), colour = CSP_colors[12], linewidth = 0.4) +
  geom_point(colour = CSP_colors[7], size = 1.6) +
  stat_summary(fun = mean, geom = "point", colour = CSP_colors[3], size = 3.2, shape = 18) +
  facet_wrap(~ outcome, scales = "free") +
  labs(x = NULL, y = "Held-out RMSE") +
  theme_aida() +
  theme(axis.text.x = element_text(size = 11, angle = 30, hjust = 1),
        axis.text.y = element_text(size = 12),
        axis.title.y = element_text(size = 13),
        strip.text = element_text(size = 12, face = "bold"),
        panel.grid.major.x = element_blank())

save_plot(p, "fig11_rsa_loto_comparison", SCRIPT_DIR, width = 10, height = 5)

print(summary_tbl, width = Inf)
print(enhanced_fold_params)
