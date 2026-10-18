# plot_unified.R
#
# Figures for the unified model (run run_unified_sweep.py first).
#
# Inputs:  results/unified/calibrated.csv, calibrated_summary.csv, plane.csv
# Outputs: results/unified/fig_unified_calibration.pdf/png
#          results/unified/fig_unified_plane.pdf/png
#
# Run from modeling/cg_rsa_prototype/:  Rscript plot_unified.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

RESULTS_DIR <- file.path("results", "unified")
stopifnot(file.exists(file.path(RESULTS_DIR, "calibrated.csv")))

CSP_colors <- c(
  "#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
  "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
  "#414C76", "#993333"
)

# Observed ja - bekanntlich adoption difference (marker_contrast_loto.csv, full data, main spec;
# sign flipped from bek - ja)
OBSERVED_GAP <- c(estimate = 5.8, lower = 0.9, upper = 10.9)

theme_proto <- function() {
  theme_aida() +
    theme(
      axis.text = element_text(size = 11),
      axis.title = element_text(size = 12),
      strip.text = element_text(size = 11, face = "bold"),
      legend.text = element_text(size = 10),
      legend.position = "top"
    )
}

save_fig <- function(p, name, width, height) {
  ggsave(file.path(RESULTS_DIR, paste0(name, ".pdf")), p, width = width, height = height)
  ggsave(file.path(RESULTS_DIR, paste0(name, ".png")), p, width = width, height = height, dpi = 180)
}

calibrated <- read.csv(file.path(RESULTS_DIR, "calibrated.csv")) |>
  filter(calibrated == "True" | calibrated == TRUE)

# Panel A: implied scrutiny of at-issue vs not-at-issue layers (one row per draw)
scrutiny <- calibrated |>
  filter(leak == 0) |>
  select(draw, omega_ai, omega_nai) |>
  pivot_longer(-draw, names_to = "layer", values_to = "omega") |>
  mutate(layer = factor(layer, levels = c("omega_ai", "omega_nai"),
                        labels = c("at-issue", "not-at-issue")),
         panel = "A: scrutiny implied by equal goal")

p_a <- ggplot(scrutiny, aes(x = omega, fill = layer)) +
  geom_histogram(bins = 30, position = "identity", alpha = 0.7) +
  facet_wrap(~ panel) +
  scale_fill_manual(values = c("at-issue" = CSP_colors[1], "not-at-issue" = CSP_colors[3])) +
  labs(x = "P(layer is checked)", y = "Draws", fill = NULL) +
  theme_proto()

# Panel B: share of calibrated draws reproducing each published pattern, by leak
target_labels <- c(
  share_T1_thoma = "T1 Thoma et al. 2023",
  share_T2_mazzarella = "T2 Mazzarella et al. 2018",
  share_T3_giunta = "T3 Giunta et al. 2024/25",
  share_adoption_ja_gt_bek = "adoption ja > bek",
  share_all = "all"
)
summary_long <- read.csv(file.path(RESULTS_DIR, "calibrated_summary.csv")) |>
  pivot_longer(all_of(names(target_labels)), names_to = "target", values_to = "share") |>
  mutate(target = factor(target_labels[target], levels = target_labels),
         panel = "B: patterns reproduced after calibration")

p_b <- ggplot(summary_long, aes(x = leak, y = share, colour = target, linetype = target == "all")) +
  geom_line(linewidth = 0.9) +
  geom_point(size = 1.8) +
  facet_wrap(~ panel) +
  scale_colour_manual(values = setNames(CSP_colors[c(1, 2, 3, 4, 6)], target_labels)) +
  scale_linetype_manual(values = c(`FALSE` = "solid", `TRUE` = "dashed"), guide = "none") +
  scale_y_continuous(limits = c(0, 1), labels = scales::percent) +
  labs(x = "leak (CG acceptance -> belief)", y = "Share of draws", colour = NULL) +
  guides(colour = guide_legend(nrow = 2)) +
  theme_proto()

# Panel C: predicted ja - bek adoption gap vs observed
predicted_gap <- calibrated |>
  filter(leak %in% c(0, 0.5, 1)) |>
  mutate(gap = 100 * t4_belief_ja_minus_bek, leak = factor(leak),
         panel = "C: predicted ja - bek adoption (not fitted)")

p_c <- ggplot(predicted_gap, aes(x = gap, y = leak)) +
  annotate("rect", xmin = OBSERVED_GAP["lower"], xmax = OBSERVED_GAP["upper"],
           ymin = -Inf, ymax = Inf, fill = CSP_colors[12], alpha = 0.6) +
  geom_vline(xintercept = OBSERVED_GAP["estimate"], colour = CSP_colors[3], linetype = "dashed") +
  geom_boxplot(width = 0.5, outlier.size = 0.4, colour = CSP_colors[1]) +
  facet_wrap(~ panel) +
  labs(x = "ja - bekanntlich adoption (0-100 scale)", y = "leak") +
  theme_proto()

if (requireNamespace("patchwork", quietly = TRUE)) {
  save_fig(patchwork::wrap_plots(p_a, p_b, p_c, nrow = 1), "fig_unified_calibration", width = 15, height = 5)
} else {
  save_fig(p_a, "fig_unified_calibration_a", width = 5, height = 5)
  save_fig(p_b, "fig_unified_calibration_b", width = 5, height = 5)
  save_fig(p_c, "fig_unified_calibration_c", width = 5, height = 5)
}

# Plane: share of draws meeting all targets
plane <- read.csv(file.path(RESULTS_DIR, "plane.csv"))
p_plane <- ggplot(plane, aes(x = leak, y = threshold_gap, fill = all_targets)) +
  geom_tile() +
  scale_fill_gradient(low = "white", high = CSP_colors[1], labels = scales::percent) +
  labs(x = "leak (CG acceptance -> belief)", y = "threshold gap (not-at-issue - at-issue)",
       fill = "All targets") +
  theme_proto() +
  theme(legend.position = "right")

save_fig(p_plane, "fig_unified_plane", width = 7, height = 5)
