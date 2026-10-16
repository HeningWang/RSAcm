# 12_marker_contrast_loto.R
#
# Leave-one-topic-out robustness of the marker contrasts from the categorical
# beta model (08_categorical_beta_models.R / 09_categorical_beta_contrasts.R),
# focusing on the adoption dissociation bekanntlich vs ja.
#
# Two specifications, each refitted on the full data and with every topic
# dropped in turn:
#   main : y ~ marker_cat * pc_prag_c + pc_prop_c + (1 | submission_id) + (1 | topic)
#          (identical to 08)
#   item : main + (1 | topic:pc_prag)
#          Each topic x pc_prag combination is one stimulus text, and markers
#          are partly confounded with these items, so item-level variance is
#          added as a sensitivity check.
#
# Contrasts are population-level posterior expected values (re_formula = NA,
# pc_prop_c = 0) on the 0-100 scale, as in 09.
#
# Outputs:
#   data/marker_contrast_loto.csv
#   plots/fig12_marker_contrast_loto.pdf/png

library(dplyr)
library(tidyr)
library(ggplot2)
library(brms)
library(aida)

UTILS_PATH <- if (file.exists("00_utils.R")) "00_utils.R" else file.path("analysis", "comprehension_exp", "00_utils.R")
source(UTILS_PATH)

SCRIPT_DIR <- get_script_dir()
DATA_DIR <- file.path(SCRIPT_DIR, "data")

CSP_colors <- c(
  "#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
  "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
  "#414C76", "#993333"
)

# ── Data (same preparation as 08; beta squeeze uses the full-data n) ────
crit <- load_comprehension_analysis_data(SCRIPT_DIR, write_csv = FALSE) |>
  mutate(
    marker_cat = factor(as.character(marker), levels = MARKERS_ORDERED, ordered = FALSE),
    inferred_goal_strength_beta = make_beta_response(inferred_goal_strength, n()),
    adoption_likelihood_beta = make_beta_response(adoption_likelihood, n()),
    item = interaction(topic, pc_prag, drop = TRUE)
  )

priors_beta <- c(
  prior(normal(0, 1.5), class = "Intercept"),
  prior(normal(0, 1), class = "b"),
  prior(student_t(3, 0, 2.5), class = "Intercept", dpar = "phi"),
  prior(exponential(1), class = "sd")
)

OUTCOMES <- c(goal = "inferred_goal_strength_beta", adoption = "adoption_likelihood_beta")

make_formula <- function(response, spec) {
  re <- "(1 | submission_id) + (1 | topic)"
  if (spec == "item") re <- paste(re, "+ (1 | item)")
  bf(as.formula(paste(response, "~ marker_cat * pc_prag_c + pc_prop_c +", re)), phi ~ 1)
}

fit_model <- function(formula, data, seed) {
  brm(
    formula = formula,
    data = data,
    family = Beta(link = "logit"),
    prior = priors_beta,
    backend = "cmdstanr",
    chains = 4,
    cores = min(4, parallel::detectCores()),
    iter = 2500,
    warmup = 1000,
    seed = seed,
    refresh = 0,
    silent = 2,
    control = list(adapt_delta = 0.95, max_treedepth = 12)
  )
}

# ── Contrasts (same grid and definitions as 09) ─────────────────────────
pred_grid <- expand_grid(
  marker_cat = factor(MARKERS_ORDERED, levels = MARKERS_ORDERED, ordered = FALSE),
  pc_prag = factor(c("low", "high"), levels = c("low", "high"))
) |>
  mutate(pc_prag_c = ifelse(pc_prag == "high", 0.5, -0.5), pc_prop_c = 0)

contrast_draws <- function(fit) {
  ep <- posterior_epred(fit, newdata = pred_grid, re_formula = NA) * 100
  colnames(ep) <- paste(pred_grid$marker_cat, pred_grid$pc_prag, sep = "__")
  cell <- function(m, p) ep[, paste(m, p, sep = "__")]
  list(
    bek_vs_ja_low      = cell("bekanntlich", "low") - cell("ja", "low"),
    bek_vs_ja_high     = cell("bekanntlich", "high") - cell("ja", "high"),
    bek_vs_ja_overall  = (cell("bekanntlich", "low") + cell("bekanntlich", "high") -
                            cell("ja", "low") - cell("ja", "high")) / 2,
    ja_vs_soviel_low   = cell("ja", "low") - cell("soviel ich weiß", "low"),
    ja_vs_soviel_high  = cell("ja", "high") - cell("soviel ich weiß", "high"),
    bek_vs_soviel_low  = cell("bekanntlich", "low") - cell("soviel ich weiß", "low"),
    bek_vs_soviel_high = cell("bekanntlich", "high") - cell("soviel ich weiß", "high")
  )
}

summarise_contrasts <- function(fit) {
  draws <- contrast_draws(fit)
  bind_rows(lapply(names(draws), function(name) {
    x <- draws[[name]]
    tibble(contrast = name, mean = mean(x),
           lower = unname(quantile(x, 0.025)), upper = unname(quantile(x, 0.975)),
           p_gt_0 = mean(x > 0), p_lt_0 = mean(x < 0))
  }))
}

# ── Run: full data + one fold per dropped topic ─────────────────────────
topics <- levels(droplevels(crit$topic))
folds <- c("none", topics)

run_spec <- function(outcome, spec, seed) {
  base_fit <- fit_model(make_formula(OUTCOMES[[outcome]], spec), crit, seed)
  bind_rows(lapply(folds, function(dropped) {
    message(sprintf("[%s | %s] dropped topic: %s", outcome, spec, dropped))
    fit <- if (dropped == "none") {
      base_fit
    } else {
      update(base_fit, newdata = droplevels(filter(crit, topic != dropped)),
             recompile = FALSE, seed = seed, refresh = 0, silent = 2)
    }
    summarise_contrasts(fit) |>
      mutate(outcome = outcome, spec = spec, dropped_topic = dropped,
             n_divergent = sum(nuts_params(fit)$Value[nuts_params(fit)$Parameter == "divergent__"]),
             max_rhat = max(rhat(fit), na.rm = TRUE))
  }))
}

runs <- expand_grid(outcome = names(OUTCOMES), spec = c("main", "item"))
results <- bind_rows(lapply(seq_len(nrow(runs)), function(i) {
  run_spec(runs$outcome[i], runs$spec[i], seed = 754 + i)
})) |>
  relocate(outcome, spec, dropped_topic, contrast)

write.csv(results, file.path(DATA_DIR, "marker_contrast_loto.csv"), row.names = FALSE)

# ── Figure: bek - ja per dropped topic ──────────────────────────────────
plot_dat <- read.csv(file.path(DATA_DIR, "marker_contrast_loto.csv")) |>
  filter(contrast %in% c("bek_vs_ja_low", "bek_vs_ja_high")) |>
  mutate(
    outcome = factor(outcome, levels = c("goal", "adoption"),
                     labels = c("Goal strength", "Adoption")),
    contrast = factor(contrast, levels = c("bek_vs_ja_low", "bek_vs_ja_high"),
                      labels = c("Prag. controversy: low", "Prag. controversy: high")),
    spec = factor(spec, levels = c("main", "item"), labels = c("Main", "+ item RE")),
    dropped_topic = factor(ifelse(dropped_topic == "none", "(full data)", dropped_topic),
                           levels = rev(c("(full data)", topics)))
  )

p <- ggplot(plot_dat, aes(x = mean, y = dropped_topic, colour = spec)) +
  geom_vline(xintercept = 0, linetype = "dashed", colour = "grey50") +
  geom_pointrange(aes(xmin = lower, xmax = upper),
                  position = position_dodge(width = 0.55), size = 0.3) +
  facet_grid(outcome ~ contrast) +
  scale_colour_manual(values = c("Main" = CSP_colors[1], "+ item RE" = CSP_colors[3])) +
  labs(x = "bekanntlich - ja (0-100 scale)", y = "Dropped topic", colour = NULL) +
  theme_aida() +
  theme(legend.position = "top",
        axis.text = element_text(size = 11),
        axis.title = element_text(size = 13),
        strip.text = element_text(size = 12, face = "bold"))

save_plot(p, "fig12_marker_contrast_loto", SCRIPT_DIR, width = 10, height = 7.5)

print(results |>
        filter(contrast %in% c("bek_vs_ja_low", "bek_vs_ja_high", "bek_vs_ja_overall")) |>
        mutate(across(where(is.numeric), ~ round(.x, 2))),
      n = Inf, width = Inf)
