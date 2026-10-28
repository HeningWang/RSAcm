# make_slide_figures.R
#
# Figures for the October 2026 RSAcm meeting deck (writing/slides-2026-10/).
# Run from the repository root in a UTF-8 locale:
#   LC_ALL=en_US.UTF-8 Rscript writing/slides-2026-10/make_slide_figures.R
# Inputs: comprehension summaries and LOTO contrasts (analysis/comprehension_exp/data/),
# framework v2 results (modeling/cg_rsa_prototype/results/), mechanism_values.csv
# (written by mechanism_values.py).

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

save_png <- function(name, plot, width, height) {
  ggsave(file.path(OUT, name), plot, width = width, height = height, dpi = 200, device = ragg::agg_png)
}

OUT <- file.path("writing", "slides-2026-10", "figures")
COMP <- file.path("analysis", "comprehension_exp", "data")
MODEL <- file.path("modeling", "cg_rsa_prototype", "results")
CSP <- c(blue = "#6082B6", red = "#BF4F51", gold = "#E6BE8A", opal = "#A8C3BC",
         green = "#4F7942", text = "#575463", grey = "#B9B8C2")
MARKERS <- c("soviel ich weiß", "ja", "bekanntlich")
marker_colors <- setNames(c(CSP[["opal"]], CSP[["blue"]], CSP[["red"]]), MARKERS)

theme_slide <- function(base = 17) {
  theme_aida() +
    theme(text = element_text(size = base, colour = CSP[["text"]]),
          axis.text = element_text(size = base - 2, colour = CSP[["text"]]),
          strip.text = element_text(size = base, face = "bold", colour = CSP[["text"]]),
          legend.text = element_text(size = base - 2), legend.title = element_blank(),
          legend.position = "top", plot.margin = margin(4, 8, 4, 4))
}

# ── Comprehension: observed means by marker and pragmatic controversy ──
comp <- read.csv(file.path(COMP, "comprehension_empirical_marker_summary.csv")) |>
  pivot_longer(c(mean_goal, mean_adoption), names_to = "outcome", values_to = "mean") |>
  mutate(lower = ifelse(outcome == "mean_goal", goal_low, adoption_low),
         upper = ifelse(outcome == "mean_goal", goal_high, adoption_high),
         outcome = factor(ifelse(outcome == "mean_goal", "Inferred speaker goal", "Adoption of q"),
                          levels = c("Inferred speaker goal", "Adoption of q")),
         marker = factor(marker, levels = MARKERS),
         pc_prag = factor(paste(pc_prag, "controversy"), levels = c("low controversy", "high controversy")))
p <- ggplot(comp, aes(marker, mean, colour = marker, shape = pc_prag)) +
  geom_pointrange(aes(ymin = lower, ymax = upper), position = position_dodge(.45), size = .7, linewidth = .9) +
  facet_wrap(~outcome) +
  scale_colour_manual(values = marker_colors, guide = "none") +
  scale_shape_manual(values = c(16, 1)) +
  labs(x = NULL, y = "Mean rating (0-100)") + theme_slide()
save_png("comp_means.png", p, 9, 5.8)

# ── bekanntlich − ja contrast across leave-one-topic-out folds ──
loto <- read.csv(file.path(COMP, "marker_contrast_loto.csv")) |>
  filter(spec == "main", contrast == "bek_vs_ja_overall") |>
  mutate(fold = ifelse(dropped_topic == "none", "full data", paste("without", dropped_topic)),
         outcome = factor(ifelse(outcome == "goal", "Inferred speaker goal", "Adoption of q"),
                          levels = c("Inferred speaker goal", "Adoption of q")))
fold_order <- c("full data", sort(unique(loto$fold[loto$fold != "full data"]), decreasing = TRUE))
loto <- mutate(loto, fold = factor(fold, levels = rev(fold_order)), full = dropped_topic == "none")
p <- ggplot(loto, aes(mean, fold, colour = full)) +
  geom_vline(xintercept = 0, linetype = "dashed", colour = CSP[["grey"]]) +
  geom_pointrange(aes(xmin = lower, xmax = upper), size = .55, linewidth = .9) +
  facet_wrap(~outcome) +
  scale_colour_manual(values = c(`TRUE` = CSP[["red"]], `FALSE` = CSP[["blue"]]), guide = "none") +
  labs(x = "bekanntlich - ja (0-100 scale, 95% CrI)", y = NULL) + theme_slide(16)
save_png("contrast_loto.png", p, 11, 4.9)

# ── Model mechanism at default parameters ──
mech <- read.csv(file.path(OUT, "mechanism_values.csv")) |>
  filter(quantity %in% c("trust", "belief_p")) |>
  mutate(quantity = factor(ifelse(quantity == "trust", "Trust", "Belief in p"),
                           levels = c("Trust", "Belief in p")),
         listener = factor(ifelse(hearer_knew == 0, "Listener did not know p", "Listener knew p"),
                           levels = c("Listener did not know p", "Listener knew p")),
         utterance = factor(utterance, levels = c("bare", "ja", "bekanntlich")))
p <- ggplot(mech, aes(utterance, value, fill = utterance)) +
  geom_col(width = .62) +
  geom_text(aes(label = sprintf(".%02.0f", 100 * value)), vjust = -.35, size = 5.2, colour = CSP[["text"]]) +
  facet_grid(quantity ~ listener, switch = "y") +
  scale_fill_manual(values = c(bare = CSP[["grey"]], ja = CSP[["blue"]], bekanntlich = CSP[["red"]]), guide = "none") +
  scale_y_continuous(limits = c(0, 1.08), breaks = c(0, .5, 1)) +
  labs(x = NULL, y = NULL) + theme_slide(16) +
  theme(strip.placement = "outside")
save_png("mechanism.png", p, 10, 5.4)

# ── N4: ja − bare belief for hearer-new p, by reading of ja ──
readings <- c(ja_strong_only = "strong", ja_weak_only = "weak", ja_disjunctive = "disjunctive",
              full = "lexical uncertainty")
n4 <- read.csv(file.path(MODEL, "protocol", "n4.csv")) |>
  filter(variant %in% names(readings)) |>
  mutate(reading = factor(readings[variant], levels = rev(readings)))
shares <- n4 |> group_by(reading) |> summarise(share = mean(ja_minus_bare > 0), .groups = "drop")
p <- ggplot(n4, aes(ja_minus_bare, reading)) +
  geom_vline(xintercept = 0, linetype = "dashed", colour = CSP[["grey"]]) +
  geom_jitter(height = .18, width = 0, alpha = .35, size = 1.6, colour = CSP[["blue"]]) +
  geom_boxplot(outlier.shape = NA, fill = NA, width = .45, colour = CSP[["text"]]) +
  geom_text(data = shares, aes(x = max(n4$ja_minus_bare) * 1.02, label = sprintf(ifelse(share < .1, "%.1f%% > 0", "%.0f%% > 0"), 100 * share)),
            hjust = 0, size = 5.4, colour = CSP[["text"]]) +
  coord_cartesian(clip = "off") +
  labs(x = "belief in p after ja - after bare (listener did not know p)", y = NULL) +
  theme_slide(16) + theme(plot.margin = margin(4, 95, 4, 4))
save_png("n4.png", p, 11, 4.4)
