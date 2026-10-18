# plot_sweep.R
#
# Figures for the CG-RSA toy prototype sweeps (run run_sweep.py first).
#
# Inputs:  results/sweep_summary.csv, results/sweep_1d.csv
# Outputs: results/fig_prediction_robustness.pdf/png
#          results/fig_one_d_sweeps.pdf/png
#
# Run from modeling/cg_rsa_prototype/:  Rscript plot_sweep.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

RESULTS_DIR <- "results"
stopifnot(file.exists(file.path(RESULTS_DIR, "sweep_summary.csv")))

CSP_colors <- c(
  "#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
  "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
  "#414C76", "#993333"
)
semantics_colors <- c("weak ja" = CSP_colors[1], "strong ja" = CSP_colors[3])

theme_proto <- function() {
  theme_aida() +
    theme(
      axis.text = element_text(size = 11),
      axis.title = element_text(size = 13),
      strip.text = element_text(size = 11, face = "bold"),
      legend.text = element_text(size = 11),
      legend.position = "top"
    )
}

save_fig <- function(p, name, width, height) {
  ggsave(file.path(RESULTS_DIR, paste0(name, ".pdf")), p, width = width, height = height)
  ggsave(file.path(RESULTS_DIR, paste0(name, ".png")), p, width = width, height = height, dpi = 180)
}

label_semantics <- function(x) factor(paste(x, "ja"), levels = c("weak ja", "strong ja"))

prediction_labels <- c(
  P1_mention_raises_goal = "P1: mention > null (goal)",
  P3_both = "P3: ja/bek - bare larger when p is new",
  P5_trust = "P5: trust ja > bek",
  P5_adoption = "P5: adoption ja > bek"
)

# ── Share of sampled parameter space in which each prediction holds ──────
robustness <- read.csv(file.path(RESULTS_DIR, "sweep_summary.csv")) |>
  filter(prediction %in% names(prediction_labels), region %in% c("core", "core_equal")) |>
  pivot_longer(c(share_sign_holds, share_practically_holds),
               names_to = "criterion", values_to = "share") |>
  mutate(
    ja_semantics = label_semantics(ja_semantics),
    prediction = factor(prediction_labels[prediction], levels = rev(prediction_labels)),
    region = factor(region, levels = c("core", "core_equal"),
                    labels = c("Mention helps argument", "+ equal goal for ja/bek")),
    criterion = factor(criterion, levels = c("share_sign_holds", "share_practically_holds"),
                       labels = c("Sign", "Effect >= 1 point"))
  )

p_robust <- ggplot(robustness, aes(x = share, y = prediction, colour = ja_semantics, shape = criterion)) +
  geom_vline(xintercept = c(0.5, 0.95), linetype = "dashed", colour = "grey60") +
  geom_point(size = 2.8, position = position_dodge(width = 0.5)) +
  facet_wrap(~ region) +
  scale_colour_manual(values = semantics_colors) +
  scale_shape_manual(values = c("Sign" = 16, "Effect >= 1 point" = 1)) +
  scale_x_continuous(limits = c(0, 1), labels = scales::percent) +
  labs(x = "Share of sampled parameter settings", y = NULL, colour = NULL, shape = NULL) +
  theme_proto()

save_fig(p_robust, "fig_prediction_robustness", width = 10, height = 4.8)

# ── One-parameter sweeps around the default parameters ───────────────────
metric_labels <- c(
  p1_ja_vs_null = "P1: ja - null (goal)",
  p3_ja = "P3: ja",
  p3_bek = "P3: bek",
  p5_trust_ja_minus_bek = "P5: trust ja - bek",
  p5_adoption_ja_minus_bek = "P5: adoption ja - bek"
)
parameter_labels <- c(
  alpha = "alpha",
  prior_community = "P(p community CG)",
  prior_strategic = "P(strategic speaker)",
  speaker_cg_if_community = "P(c_s = 1 | k_h = 0, k_g = 1)",
  eps_felicity = "felicity epsilon"
)

one_d <- read.csv(file.path(RESULTS_DIR, "sweep_1d.csv")) |>
  pivot_longer(all_of(names(metric_labels)), names_to = "metric", values_to = "effect") |>
  mutate(
    effect = 100 * effect,
    ja_semantics = label_semantics(ja_semantics),
    metric = factor(metric_labels[metric], levels = metric_labels),
    parameter = factor(parameter_labels[parameter], levels = parameter_labels)
  )

p_one_d <- ggplot(one_d, aes(x = value, y = effect, colour = ja_semantics)) +
  geom_hline(yintercept = 0, colour = "grey50") +
  geom_line(linewidth = 0.8) +
  facet_grid(metric ~ parameter, scales = "free") +
  scale_colour_manual(values = semantics_colors) +
  labs(x = "Parameter value", y = "Effect (0-100 scale)", colour = NULL) +
  theme_proto() +
  theme(strip.text.y = element_text(size = 9), strip.text.x = element_text(size = 9))

save_fig(p_one_d, "fig_one_d_sweeps", width = 12, height = 9)
