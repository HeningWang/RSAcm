# plot_st_sweep.R
#
# Figures for the Scontras & Tonhauser-style sweeps (run run_st_sweep.py first).
#
# Inputs:  results/st/sweep_summary.csv, results/st/sweep_1d.csv
# Outputs: results/st/fig_st_prediction_robustness.pdf/png
#          results/st/fig_st_one_d_sweeps.pdf/png
#
# Run from modeling/cg_rsa_prototype/:  Rscript plot_st_sweep.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

RESULTS_DIR <- file.path("results", "st")
stopifnot(file.exists(file.path(RESULTS_DIR, "sweep_summary.csv")))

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

prediction_labels <- c(
  P1_mention_raises_goal = "P1: mention > null (goal)",
  P3_both = "P3: ja/bek - bare larger when p is new",
  P4_crossover = "P4: hearer ja > bek, community bek > ja",
  P5_adoption_ja_gt_bek = "P5: adoption ja > bek (new)",
  P5_interaction = "P5: adoption gap larger when p is new",
  Observed_gap_5pt = "ja - bek adoption >= 5 points (new)"
)
variant_colors <- c(
  "weak ja, bek at-issue" = CSP_colors[1],
  "strong ja, bek at-issue" = CSP_colors[3],
  "weak ja, bek use-conditional" = CSP_colors[7],
  "strong ja, bek use-conditional" = CSP_colors[9]
)

robustness <- read.csv(file.path(RESULTS_DIR, "sweep_summary.csv")) |>
  filter(update_route == "marker_specific", prediction %in% names(prediction_labels)) |>
  mutate(
    variant = factor(
      paste0(ja_semantics, " ja, bek ", ifelse(bek_at_issue == "True" | bek_at_issue == TRUE,
                                                "at-issue", "use-conditional")),
      levels = names(variant_colors)
    ),
    prediction = factor(prediction_labels[prediction], levels = rev(prediction_labels)),
    region = factor(region, levels = c("all", "equal_goal"),
                    labels = c("All draws", "Equal goal for ja/bek (new context)"))
  )

p_robust <- ggplot(robustness, aes(x = share_holds, y = prediction, colour = variant)) +
  geom_vline(xintercept = c(0.5, 0.95), linetype = "dashed", colour = "grey60") +
  geom_point(size = 2.6, position = position_dodge(width = 0.6)) +
  facet_wrap(~ region) +
  scale_colour_manual(values = variant_colors) +
  scale_x_continuous(limits = c(0, 1), labels = scales::percent) +
  labs(x = "Share of sampled parameter settings", y = NULL, colour = NULL) +
  guides(colour = guide_legend(nrow = 2)) +
  theme_proto()

save_fig(p_robust, "fig_st_prediction_robustness", width = 11, height = 5.5)

metric_labels <- c(
  p1_ja_vs_null = "P1: ja - null (goal)",
  p3_ja = "P3: ja",
  goal_new_ja_minus_bek = "Goal ja - bek (new)",
  p5_adoption_ja_minus_bek = "P5: adoption ja - bek (new)",
  p5_interaction = "P5: gap new - shared"
)
parameter_labels <- c(
  alpha = "alpha",
  prior_community = "P(p community knowledge)",
  backoff_temperature = "back-off temperature tau",
  misjudge_hearer = "speaker misjudges hearer",
  salience_null = "salience of p under null"
)

one_d <- read.csv(file.path(RESULTS_DIR, "sweep_1d.csv")) |>
  pivot_longer(all_of(names(metric_labels)), names_to = "metric", values_to = "effect") |>
  mutate(
    effect = 100 * effect,
    ja_semantics = factor(paste(ja_semantics, "ja"), levels = c("weak ja", "strong ja")),
    update_route = factor(update_route, levels = c("marker_specific", "uniform"),
                          labels = c("marker-specific route", "uniform route")),
    metric = factor(metric_labels[metric], levels = metric_labels),
    parameter = factor(parameter_labels[parameter], levels = parameter_labels)
  )

p_one_d <- ggplot(one_d, aes(x = value, y = effect, colour = ja_semantics, linetype = update_route)) +
  geom_hline(yintercept = 0, colour = "grey50") +
  geom_line(linewidth = 0.8) +
  facet_grid(metric ~ parameter, scales = "free") +
  scale_colour_manual(values = c("weak ja" = CSP_colors[1], "strong ja" = CSP_colors[3])) +
  labs(x = "Parameter value", y = "Effect (0-100 scale)", colour = NULL, linetype = NULL) +
  theme_proto() +
  theme(strip.text.y = element_text(size = 9), strip.text.x = element_text(size = 9))

save_fig(p_one_d, "fig_st_one_d_sweeps", width = 12, height = 9)
