# 09_rsa_threshold_order_check.R
#
# Is the order of the marker thresholds inferred from the production data?
# Refits the utility-threshold model of 06 with unconstrained thresholds, WITHOUT the
# soft ordering penalty and with the same prior N(-0.6, 1.5) on every threshold, from
# starts in each of the six possible marker orders. Reports the best fit per start,
# the Laplace intervals of the threshold gaps, and the utility weights of the best fit.
#
# Output: data/rsa_threshold_order_check.csv   (run from analysis/production_exp)

suppressMessages(library(dplyr))
DATA_DIR <- "data"
MARKERS_ORDERED <- c("soviel ich weiß", "ja", "bekanntlich")
as_logical_flag <- function(x) {
  tolower(trimws(as.character(x))) %in% c("true", "t", "1")
}

# ── Model functions (shared with 04) ────────────────────────────────────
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

# ── Data ────────────────────────────────────────────────────────────────
lambda_fixed <- 6

dat <- read.csv(file.path(DATA_DIR, "dummy_data.csv"), stringsAsFactors = FALSE) |>
  mutate(is_filler = as_logical_flag(is_filler), is_training = as_logical_flag(is_training))

norming <- read.csv(file.path(DATA_DIR, "norming_means.csv"), stringsAsFactors = FALSE) |>
  mutate(consensus_prop = mean_pc_prop_rating / 100, pc_prop = 1 - consensus_prop)

crit <- dat |>
  filter(!is_filler, !is_training) |>
  left_join(norming |> select(topic, consensus_prop, pc_prop), by = "topic") |>
  mutate(
    y = match(selected_marker, MARKERS_ORDERED),
    pc_prag_high = ifelse(pc_prag == "high", 1, 0),
    g_high = ifelse(g == "high", 1, 0)
  )

stopifnot(!any(is.na(crit$y)), !any(is.na(crit$pc_prop)))

# ── Relaxed parametrization ─────────────────────────────────────────────
# par[1:3]  = log(w_pc, w_g, w_int)
# par[4]    = logit(pc_prag_low)
# par[5:7]  = thr1, thr2, thr3  (UNCONSTRAINED — no cumulative-exp)
# par[8]    = log(sigma)
# par[9:10] = log(cost_ja, cost_bek)

decode_par_relaxed <- function(par) {
  list(
    w_pc = exp(par[1]),
    w_g = exp(par[2]),
    w_int = exp(par[3]),
    pc_prag_low = plogis(par[4]),
    thr = c(par[5], par[6], par[7]),  # unconstrained
    sigma = exp(par[8]),
    costs = c(0, exp(par[9]), exp(par[10]))
  )
}

neg_log_lik_relaxed <- function(par, data, lambda = lambda_fixed) {
  pars <- decode_par_relaxed(par)
  pc_prag_val <- ifelse(data$pc_prag_high == 1, 1, pars$pc_prag_low)
  pc <- PC(data$pc_prop, pc_prag_val)
  util <- U(pc, data$g_high, pars$w_pc, pars$w_g, pars$w_int)

  # Sort thresholds for the interval likelihood computation
  # (the interval_lik needs ordered boundaries to define intervals)
  thr_sorted <- sort(pars$thr)

  probs <- choice_prob_matrix(
    util = util,
    thr = thr_sorted,
    uthr = c(thr_sorted[-1], Inf),
    sig = rep(pars$sigma, 3),
    usig = c(pars$sigma, pars$sigma, 0),
    lambda = lambda,
    costs = pars$costs
  )

  # Map sorted thresholds back to marker identity:
  # The marker assigned to each interval depends on which threshold is which.
  # If thresholds stay ordered (soviel < ja < bek), mapping is standard.
  # If ja and bek swap, the middle interval becomes bek and top becomes ja.
  rank_order <- order(pars$thr)  # which original marker gets which sorted position

  # Remap columns: probs columns are in sorted-threshold order,
  # but data$y refers to original marker ordering
  probs_remapped <- probs[, order(rank_order)]

  p_obs <- probs_remapped[cbind(seq_len(nrow(data)), data$y)]
  -sum(log(pmax(p_obs, 1e-12)))
}
# Clean check: no ordering penalty; identical prior N(-0.6, 1.5) on every threshold.
neg_log_post_clean <- function(par, data) {
  nll <- neg_log_lik_relaxed(par, data = data)
  lp <- dnorm(par[1], log(1.2), 0.8, log = TRUE) + dnorm(par[2], log(1.0), 0.8, log = TRUE) +
    dnorm(par[3], log(0.8), 0.8, log = TRUE) + dnorm(par[4], qlogis(0.5), 1.0, log = TRUE) +
    dnorm(par[8], log(0.18), 0.45, log = TRUE) + dnorm(par[9], log(0.4), 0.7, log = TRUE) +
    dnorm(par[10], log(0.6), 0.7, log = TRUE) + sum(dnorm(par[5:7], -0.6, 1.5, log = TRUE))
  nll - lp
}
fit1 <- function(p0) tryCatch(optim(p0, neg_log_post_clean, data = crit, method = "L-BFGS-B", hessian = TRUE,
  lower = c(log(0.1), log(0.1), log(0.01), qlogis(0.05), -3, -3, -3, log(0.03), log(0.01), log(0.01)),
  upper = c(log(8), log(8), log(8), qlogis(0.95), 1, 1, 1, log(0.7), log(3), log(3)),
  control = list(maxit = 5000, factr = 1e7)), error = function(e) NULL)
set.seed(1)
perms <- list(c(1,2,3), c(1,3,2), c(2,1,3), c(2,3,1), c(3,1,2), c(3,2,1))
levels_ <- c(-1.3, -0.5, 0.0)   # three threshold positions, assigned to markers by permutation
res <- list(); all_fits <- list()
for (pm in perms) {
  fits <- lapply(1:8, function(i) {
    p0 <- c(log(0.4), log(0.25), log(0.6), qlogis(0.55), levels_[order(pm)][1:3] * 0 + levels_[pm], log(0.4), log(0.5), log(0.45))
    p0 <- p0 + rnorm(10, sd = ifelse(i == 1, 0, 0.25)); p0[5:7] <- pmin(pmax(p0[5:7], -2.9), 0.9); fit1(p0) })
  fits <- Filter(Negate(is.null), fits)
  b <- fits[[which.min(sapply(fits, `[[`, "value"))]]
  ord <- paste(MARKERS_ORDERED[order(b$par[5:7])], collapse = " < ")
  res[[length(res) + 1]] <- data.frame(start = paste(pm, collapse = ""), neg_log_post = round(b$value, 2),
    nll = round(neg_log_lik_relaxed(b$par, crit), 2), fitted_order = ord)
  all_fits[[length(all_fits) + 1]] <- b
}
print(do.call(rbind, res))
best <- all_fits[[which.min(sapply(all_fits, `[[`, "value"))]]
cat("\nBest thresholds (soviel, ja, bek):", round(best$par[5:7], 3), "\n")
V <- tryCatch(solve(best$hessian), error = function(e) NULL)
if (!is.null(V) && all(eigen(V, only.values = TRUE)$values > 0)) {
  d <- MASS::mvrnorm(4000, best$par, V)
  g1 <- d[,6] - d[,5]; g2 <- d[,7] - d[,6]
  cat("gap ja - soviel:", round(best$par[6]-best$par[5],3), "[", round(quantile(g1, c(.025,.975)),3), "]  P(>0) =", round(mean(g1>0),3), "\n")
  cat("gap bek - ja:   ", round(best$par[7]-best$par[6],3), "[", round(quantile(g2, c(.025,.975)),3), "]  P(>0) =", round(mean(g2>0),3), "\n")
  cat("P(full order soviel<ja<bek) =", round(mean(g1>0 & g2>0),3), "\n")
} else cat("Hessian not usable\n")
bp <- decode_par_relaxed(best$par)
cat("w_pc", round(bp$w_pc,3), "w_g", round(bp$w_g,3), "w_int", round(bp$w_int,3), "sigma", round(bp$sigma,3), "\n")
if (exists("d")) { wi <- exp(d[,3]); cat("w_int 95%:", round(quantile(wi, c(.025,.975)),3), "\n") }
write.csv(do.call(rbind, res), file.path(DATA_DIR, "rsa_threshold_order_check.csv"), row.names = FALSE)

# ── Figure: marker probabilities along the fitted utility scale ─────────
# Curves come from the best unconstrained fit; ticks mark the utility of every
# topic x condition cell, and points show the observed marker proportions of each
# condition at the mean utility of its cells.
suppressMessages({ library(ggplot2); library(tidyr) })
saveRDS(list(fit = best, transformed = bp, lambda = lambda_fixed),
        file.path(DATA_DIR, "fit_rsa_threshold_order_check.rds"))

marker_probs <- function(util, p) {
  thr_sorted <- sort(p$thr)
  probs <- choice_prob_matrix(util = util, thr = thr_sorted, uthr = c(thr_sorted[-1], Inf),
                              sig = rep(p$sigma, 3), usig = c(p$sigma, p$sigma, 0),
                              lambda = lambda_fixed, costs = p$costs)
  probs[, order(order(p$thr)), drop = FALSE]
}

cell_util <- crit |>
  mutate(pc = PC(pc_prop, ifelse(pc_prag_high == 1, 1, bp$pc_prag_low)),
         util = U(pc, g_high, bp$w_pc, bp$w_g, bp$w_int),
         condition = paste0(ifelse(pc_prag == "low", "Agreeing", "Divided"),
                            ", ", g, " goal"))
cells <- cell_util |> distinct(topic, condition, util)
observed <- cell_util |>
  group_by(condition) |>
  summarise(util = mean(util), n = n(),
            `soviel ich weiß` = mean(selected_marker == "soviel ich weiß"),
            ja = mean(selected_marker == "ja"),
            bekanntlich = mean(selected_marker == "bekanntlich"), .groups = "drop") |>
  pivot_longer(all_of(MARKERS_ORDERED), names_to = "marker", values_to = "prop") |>
  mutate(marker = factor(marker, levels = MARKERS_ORDERED))

grid_u <- seq(min(bp$thr) - 0.25, max(cells$util) + 0.15, length.out = 400)
curve_df <- as.data.frame(marker_probs(grid_u, bp))
names(curve_df) <- MARKERS_ORDERED
curve_df <- curve_df |>
  mutate(util = grid_u) |>
  pivot_longer(all_of(MARKERS_ORDERED), names_to = "marker", values_to = "prob") |>
  mutate(marker = factor(marker, levels = MARKERS_ORDERED))
thr_df <- tibble(marker = factor(MARKERS_ORDERED, levels = MARKERS_ORDERED), thr = bp$thr)

CSP_colors <- c("#7581B3", "#99C2C2", "#C65353")
marker_colors <- setNames(CSP_colors, MARKERS_ORDERED)

fig20 <- ggplot() +
  geom_vline(data = thr_df, aes(xintercept = thr, colour = marker),
             linetype = "dashed", linewidth = 0.5, show.legend = FALSE) +
  geom_line(data = curve_df, aes(util, prob, colour = marker), linewidth = 1) +
  geom_point(data = observed, aes(util, prop, colour = marker, shape = condition), size = 2.2) +
  geom_rug(data = cells, aes(x = util), sides = "b", length = unit(0.03, "npc"),
           colour = "grey40", linewidth = 0.4) +
  scale_colour_manual(values = marker_colors, name = "Marker") +
  scale_shape_manual(values = c(16, 17, 1, 2), name = "Observed (community, goal)") +
  scale_y_continuous(labels = scales::percent, limits = c(0, 1)) +
  labs(x = "Utility U(pc, g)", y = "Probability of marker choice") +
  theme_minimal() +
  theme(legend.position = "right", panel.grid.minor = element_blank())
ggsave(file.path("plots", "fig20_threshold_scale.pdf"), fig20, width = 8, height = 4.5)
