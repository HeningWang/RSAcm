# plot_cg_update_sweep.R
#
# Figures for the CG-as-distribution model (run run_cg_update_sweep.py first).
#
# Inputs:  results/cg_update/default_conditions.csv, sweep_summary.csv, sweep_1d.csv
# Outputs: results/cg_update/fig_cg_update_predictions.pdf/png   (default parameters)
#          results/cg_update/fig_cg_update_robustness.pdf/png
#          results/cg_update/fig_cg_update_one_d.pdf/png
#
# Run from modeling/cg_rsa_prototype/:  Rscript plot_cg_update_sweep.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

RESULTS_DIR <- file.path("results", "cg_update")
stopifnot(file.exists(file.path(RESULTS_DIR, "default_conditions.csv")))

CSP_colors <- c(
  "#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
  "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
  "#414C76", "#993333"
)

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

# ── Predicted pattern at the default parameters ─────────────────────────
conditions <- read.csv(file.path(RESULTS_DIR, "default_conditions.csv")) |>
  mutate(
    utterance = factor(utterance, levels = c("null", "bare", "ja", "bek"),
                       labels = c("null", "bare", "ja", "bekanntlich")),
    prior = factor(prior, levels = c("low", "high"),
                   labels = c("p rarely known", "p widely known")),
    qud = factor(qud, levels = c("p", "act"), labels = c("QUD: p?", "QUD: A?")),
    measure = factor(measure, levels = c("naturalness", "cg_inference", "community"),
                     labels = c("Naturalness P(u)", "Speaker assumes hearer knows p",
                                "Speaker takes p to be widely known"))
  )

p_pred <- ggplot(conditions, aes(x = utterance, y = value, colour = prior, shape = qud,
                                 group = interaction(prior, qud), linetype = qud)) +
  geom_line(linewidth = 0.7, position = position_dodge(width = 0.3)) +
  geom_point(size = 2.6, position = position_dodge(width = 0.3)) +
  facet_wrap(~ measure, scales = "free_y") +
  scale_colour_manual(values = c("p rarely known" = CSP_colors[1], "p widely known" = CSP_colors[3])) +
  scale_linetype_manual(values = c("QUD: p?" = "dashed", "QUD: A?" = "solid")) +
  labs(x = NULL, y = "Model prediction", colour = NULL, shape = NULL, linetype = NULL) +
  theme_proto()

save_fig(p_pred, "fig_cg_update_predictions", width = 12, height = 4.6)

# ── Robustness across sampled parameter settings ────────────────────────
prediction_labels <- c(
  G1_prior_effect_on_ja_cg = "G1: prior raises CG inference after ja",
  G1_graded_not_ceiling = "G1: ... and stays below ceiling (< .9)",
  G2_ja_more_natural_as_reason = "G2: ja more natural under A? than p?",
  G3_qud_penalty_larger_for_ja = "G3: QUD penalty larger for ja than bek",
  G4_ja_cg_higher_as_reason = "G4: CG inference after ja higher under A?",
  G5_anti_presupposition = "G5: bare lowers CG inference below null",
  G5_stronger_under_high_prior = "G5: ... more so when p is widely known",
  G6_dyadic_ja_gt_bek = "G6: dyadic CG inference ja > bek",
  G6_community_bek_gt_ja = "G6: community inference bek > ja"
)

robustness <- read.csv(file.path(RESULTS_DIR, "sweep_summary.csv")) |>
  filter(prediction %in% names(prediction_labels)) |>
  pivot_longer(c(share_holds, share_practically_holds), names_to = "criterion", values_to = "share") |>
  mutate(
    prediction = factor(prediction_labels[prediction], levels = rev(prediction_labels)),
    criterion = factor(criterion, levels = c("share_holds", "share_practically_holds"),
                       labels = c("Sign", "Effect >= .01"))
  )

p_robust <- ggplot(robustness, aes(x = share, y = prediction, shape = criterion)) +
  geom_vline(xintercept = c(0.5, 0.95), linetype = "dashed", colour = "grey60") +
  geom_point(size = 2.8, colour = CSP_colors[1]) +
  scale_shape_manual(values = c("Sign" = 16, "Effect >= .01" = 1)) +
  scale_x_continuous(limits = c(0, 1), labels = scales::percent) +
  labs(x = "Share of sampled parameter settings", y = NULL, shape = NULL) +
  theme_proto()

save_fig(p_robust, "fig_cg_update_robustness", width = 8.5, height = 4.8)

# ── One-parameter sweeps ────────────────────────────────────────────────
metric_labels <- c(
  g1_prior_effect_ja_cg = "G1 prior effect (ja)",
  g3_qud_penalty_ja_minus_bek = "G3 QUD penalty ja - bek (log)",
  g5_anti_presupposition_high = "G5 anti-presupposition",
  g6_dyadic_ja_minus_bek = "G6 dyadic ja - bek",
  g6_community_bek_minus_ja = "G6 community bek - ja"
)
parameter_labels <- c(
  alpha = "alpha",
  eps = "epsilon (softness of CG update)",
  salience_null = "salience of p under null",
  cg_concentration = "concentration of CG prior",
  l0_community = "L0 prior on community knowledge"
)

one_d <- read.csv(file.path(RESULTS_DIR, "sweep_1d.csv")) |>
  pivot_longer(all_of(names(metric_labels)), names_to = "metric", values_to = "effect") |>
  mutate(
    metric = factor(metric_labels[metric], levels = metric_labels),
    parameter = factor(parameter_labels[parameter], levels = parameter_labels)
  )

p_one_d <- ggplot(one_d, aes(x = value, y = effect)) +
  geom_hline(yintercept = 0, colour = "grey50") +
  geom_line(linewidth = 0.8, colour = CSP_colors[1]) +
  facet_grid(metric ~ parameter, scales = "free") +
  labs(x = "Parameter value", y = "Effect") +
  theme_proto() +
  theme(strip.text.y = element_text(size = 9), strip.text.x = element_text(size = 9))

save_fig(p_one_d, "fig_cg_update_one_d", width = 12, height = 9)
