# plot_vigilance_sweep.R
#
# Figures for the backdoor/vigilance sweeps (run run_vigilance_sweep.py first).
#
# Inputs:  results/vigilance/regime_summary.csv, results/vigilance/plane.csv
# Outputs: results/vigilance/fig_vigilance_regimes.pdf/png
#          results/vigilance/fig_vigilance_plane.pdf/png
#
# Run from modeling/cg_rsa_prototype/:  Rscript plot_vigilance_sweep.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

RESULTS_DIR <- file.path("results", "vigilance")
stopifnot(file.exists(file.path(RESULTS_DIR, "regime_summary.csv")))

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
  d1_ja_minus_bare = "D1: belief ja - bare (hearer did not know p)",
  trust_ja_minus_bare = "Trust ja - bare (hearer did not know p)",
  d2_gap_change_advocate = "D2: ja - bek gap, advocate - neutral",
  d3_accept_minus_belief_ja = "D3: CG acceptance - belief after ja",
  d4_challenge_ja_minus_bek = "D4: challenge of CG claim, ja - bek",
  observed_gap_ja_minus_bek = "Belief ja - bek, neutral speaker"
)

regimes <- read.csv(file.path(RESULTS_DIR, "regime_summary.csv")) |>
  filter(regime %in% c("backdoor", "vigilance"), prediction %in% names(prediction_labels)) |>
  mutate(
    across(c(median, q05, q95), ~ 100 * .x),
    prediction = factor(prediction_labels[prediction], levels = rev(prediction_labels)),
    regime = factor(regime, levels = c("backdoor", "vigilance")),
    bek_layer = factor(bek_layer, levels = c("ai", "nai"),
                       labels = c("bekanntlich at-issue", "bekanntlich not-at-issue"))
  )

p_regimes <- ggplot(regimes, aes(x = median, y = prediction, colour = regime)) +
  geom_vline(xintercept = 0, colour = "grey50") +
  geom_pointrange(aes(xmin = q05, xmax = q95), position = position_dodge(width = 0.5), size = 0.35) +
  facet_wrap(~ bek_layer) +
  scale_colour_manual(values = c("backdoor" = CSP_colors[3], "vigilance" = CSP_colors[1])) +
  labs(x = "Effect (0-100 scale; median and 90% range over nuisance parameters)", y = NULL, colour = NULL) +
  theme_proto()

save_fig(p_regimes, "fig_vigilance_regimes", width = 11, height = 5)

plane <- read.csv(file.path(RESULTS_DIR, "plane.csv")) |>
  transmute(
    omega_nai, leak,
    `D1: share of draws with ja > bare` = d1_share_positive,
    `D3: accept - belief after ja (x100)` = 100 * d3_median
  ) |>
  pivot_longer(-c(omega_nai, leak), names_to = "measure", values_to = "value")

plot_plane <- function(measure_name, palette_low, palette_high, midpoint) {
  ggplot(filter(plane, measure == measure_name), aes(x = leak, y = omega_nai, fill = value)) +
    geom_tile() +
    geom_text(aes(label = round(value, 2)), size = 2.6) +
    scale_fill_gradient2(low = palette_low, mid = "white", high = palette_high, midpoint = midpoint) +
    labs(x = "leak (CG acceptance -> belief)", y = "omega_NAI (scrutiny of not-at-issue content)",
         fill = NULL, subtitle = NULL) +
    facet_wrap(~ measure) +
    theme_proto() +
    theme(legend.position = "right")
}

patchwork_available <- requireNamespace("patchwork", quietly = TRUE)
p_d1 <- plot_plane("D1: share of draws with ja > bare", CSP_colors[1], CSP_colors[3], 0.5)
p_d3 <- plot_plane("D3: accept - belief after ja (x100)", "white", CSP_colors[1], 0)
if (patchwork_available) {
  save_fig(patchwork::wrap_plots(p_d1, p_d3, nrow = 1), "fig_vigilance_plane", width = 13, height = 5.5)
} else {
  save_fig(p_d1, "fig_vigilance_plane_d1", width = 6.8, height = 5.5)
  save_fig(p_d3, "fig_vigilance_plane_d3", width = 6.8, height = 5.5)
}
