# make_figures.R
#
# Paper-ready figure and tables for the SCiL 2027 draft, built from the unified-model
# results in modeling/cg_rsa_prototype/results/unified/ (run run_unified_sweep.py first).
#
# Outputs (writing/SCiL2027/):
#   figures/fig_calibration.pdf      Figure 2, full width (ACL two-column, 6.3 in)
#   tables/tab_encodings.tex         Table 1: encodings as layer bundles
#   tables/tab_regimes.tex           Table 2: published patterns at the regime corners
#   tables/tab_calibration.tex       Table 3: calibration to equal inferred goal
#
# Run from the repository root:  Rscript writing/SCiL2027/make_figures.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

OUT_DIR <- file.path("writing", "SCiL2027")
RESULTS_DIR <- file.path("modeling", "cg_rsa_prototype", "results", "unified")
stopifnot(file.exists(file.path(RESULTS_DIR, "calibrated.csv")))
dir.create(file.path(OUT_DIR, "figures"), showWarnings = FALSE, recursive = TRUE)
dir.create(file.path(OUT_DIR, "tables"), showWarnings = FALSE, recursive = TRUE)

CSP_colors <- c(
  "#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
  "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
  "#414C76", "#993333"
)
# Observed ja - bekanntlich adoption difference (analysis/comprehension_exp/data/
# marker_contrast_loto.csv, full data, main specification; sign flipped from bek - ja)
OBSERVED_GAP <- c(estimate = 5.8, lower = 0.9, upper = 10.9)

theme_paper <- function() {
  theme_aida() +
    theme(
      axis.text = element_text(size = 7),
      axis.title = element_text(size = 8),
      strip.text = element_text(size = 8, face = "bold"),
      legend.text = element_text(size = 7),
      legend.key.size = unit(0.3, "cm"),
      legend.position = "top",
      plot.margin = margin(2, 4, 2, 2)
    )
}

calibrated <- read.csv(file.path(RESULTS_DIR, "calibrated.csv")) |>
  filter(calibrated == "True" | calibrated == TRUE)
calibration_summary <- read.csv(file.path(RESULTS_DIR, "calibrated_summary.csv"))
corners <- read.csv(file.path(RESULTS_DIR, "regime_corners.csv"))

# ── Figure 2 ─────────────────────────────────────────────────────────────
scrutiny <- calibrated |>
  filter(leak == 0) |>
  select(draw, omega_ai, omega_nai) |>
  pivot_longer(-draw, names_to = "layer", values_to = "omega") |>
  mutate(layer = factor(layer, levels = c("omega_ai", "omega_nai"),
                        labels = c("at-issue", "not-at-issue")),
         panel = "(a) Implied scrutiny")

p_a <- ggplot(scrutiny, aes(x = omega, fill = layer)) +
  geom_histogram(bins = 25, position = "identity", alpha = 0.75) +
  facet_wrap(~ panel) +
  scale_fill_manual(values = c("at-issue" = CSP_colors[1], "not-at-issue" = CSP_colors[3])) +
  labs(x = expression(omega~"(P(layer checked))"), y = "Draws", fill = NULL) +
  theme_paper()

target_labels <- c(
  share_T1_thoma = "T1",
  share_T2_mazzarella = "T2",
  share_T3_giunta = "T3",
  share_adoption_ja_gt_bek = "ja > bek",
  share_all = "all"
)
summary_long <- calibration_summary |>
  pivot_longer(all_of(names(target_labels)), names_to = "target", values_to = "share") |>
  mutate(target = factor(target_labels[target], levels = target_labels),
         panel = "(b) Patterns reproduced")

p_b <- ggplot(summary_long, aes(x = leak, y = share, colour = target)) +
  geom_line(aes(linetype = target == "all"), linewidth = 0.6) +
  geom_point(size = 1) +
  facet_wrap(~ panel) +
  scale_colour_manual(values = setNames(CSP_colors[c(1, 2, 3, 4, 6)], target_labels)) +
  scale_linetype_manual(values = c(`FALSE` = "solid", `TRUE` = "dashed"), guide = "none") +
  scale_y_continuous(limits = c(0, 1), labels = scales::percent) +
  labs(x = expression(lambda[leak]), y = "Share of draws", colour = NULL) +
  guides(colour = guide_legend(nrow = 1)) +
  theme_paper()

predicted_gap <- calibrated |>
  filter(leak %in% c(0, 0.5, 1)) |>
  mutate(gap = 100 * t4_belief_ja_minus_bek, leak = factor(leak),
         panel = "(c) Adoption ja - bek")

p_c <- ggplot(predicted_gap, aes(x = gap, y = leak)) +
  annotate("rect", xmin = OBSERVED_GAP["lower"], xmax = OBSERVED_GAP["upper"],
           ymin = -Inf, ymax = Inf, fill = CSP_colors[12], alpha = 0.7) +
  geom_vline(xintercept = OBSERVED_GAP["estimate"], colour = CSP_colors[3], linetype = "dashed") +
  geom_boxplot(width = 0.5, outlier.size = 0.2, linewidth = 0.3, colour = CSP_colors[1]) +
  coord_cartesian(xlim = c(0, 30)) +
  facet_wrap(~ panel) +
  labs(x = "Predicted difference (0-100)", y = expression(lambda[leak])) +
  theme_paper()

stopifnot(requireNamespace("patchwork", quietly = TRUE))
fig <- patchwork::wrap_plots(p_a, p_b, p_c, nrow = 1, widths = c(1, 1.1, 1))
ggsave(file.path(OUT_DIR, "figures", "fig_calibration.pdf"), fig, width = 6.3, height = 2.3)

# ── Tables ───────────────────────────────────────────────────────────────
write_table <- function(lines, name) writeLines(lines, file.path(OUT_DIR, "tables", name))

write_table(c(
  "\\begin{tabular}{lll}",
  "\\toprule",
  "Encoding & At-issue (proposed) & Not-at-issue (imposed) \\\\",
  "\\midrule",
  "null & --- & --- \\\\",
  "bare & $q$ & --- \\\\",
  "presupposition & --- & $q$; $q$ is shared \\\\",
  "\\emph{ja} & $q$ & $q$ is shared \\\\",
  "\\emph{bekanntlich} & $q \\wedge$ $q$ is community knowledge & --- \\\\",
  "implicature & --- (q suggested only) & --- \\\\",
  "\\bottomrule",
  "\\end{tabular}"
), "tab_encodings.tex")

mark <- function(x) ifelse(x == "True" | x == TRUE, "\\checkmark", "$\\times$")
regime_labels <- c(vigilance = "vigilance", backdoor = "backdoor",
                   scrutiny_only = "scrutiny gap only", leak_only = "leak only")
regime_rows <- corners |>
  mutate(label = regime_labels[regime],
         row = sprintf("%s & %.1f & %.1f & %s & %s & %s & %s \\\\",
                       label, threshold_nai + 0.2, leak,
                       mark(T1_thoma), mark(T2_mazzarella), mark(T3_giunta), mark(T4_own_data)))
write_table(c(
  "\\begin{tabular}{lcccccc}",
  "\\toprule",
  "Regime & $\\theta_{\\textsc{nai}} - \\theta_{\\textsc{ai}}$ & $\\lambda_{\\text{leak}}$ & T1 & T2 & T3 & T4 \\\\",
  "\\midrule",
  regime_rows$row,
  "\\bottomrule",
  "\\end{tabular}"
), "tab_regimes.tex")

pct <- function(x) sprintf("%.0f\\%%", 100 * x)
cal_rows <- calibration_summary |>
  filter(leak %in% c(0, 0.5, 1)) |>
  mutate(row = sprintf("%.1f & %s & %s & %s & %s & %.1f & %s \\\\",
                       leak, pct(share_T1_thoma), pct(share_T2_mazzarella), pct(share_T3_giunta),
                       pct(share_adoption_ja_gt_bek), 100 * median_adoption_ja_minus_bek, pct(share_all)))
write_table(c(
  "\\begin{tabular}{lcccccc}",
  "\\toprule",
  "$\\lambda_{\\text{leak}}$ & T1 & T2 & T3 & \\emph{ja} $>$ \\emph{bek} & median gap & all \\\\",
  "\\midrule",
  cal_rows$row,
  "\\bottomrule",
  "\\end{tabular}"
), "tab_calibration.tex")

cat(sprintf(
  "Calibration: %d of %d draws solved; median threshold gap %.2f; median omega_ai %.2f, omega_nai %.2f\n",
  n_distinct(calibrated$draw), 1000L,
  median(calibrated$threshold_gap), median(calibrated$omega_ai), median(calibrated$omega_nai)
))
