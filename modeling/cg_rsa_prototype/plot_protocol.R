# plot_protocol.R
#
# Overview of held-out tests for framework v1 (run run_protocol.py first).
#
# Input:  results/protocol/heldout.csv
# Output: results/protocol/fig_heldout_overview.pdf/png
#
# Run from modeling/cg_rsa_prototype/:  Rscript plot_protocol.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

RESULTS_DIR <- file.path("results", "protocol")
stopifnot(file.exists(file.path(RESULTS_DIR, "heldout.csv")))

CSP_colors <- c("#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
                "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
                "#414C76", "#993333")

phenomenon_labels <- c(
  H8_production = "H8 production patterns",
  H9_sviw_goal = "H9 sviw lowers goal",
  H5_bare_redundancy = "H5 bare redundancy",
  H1_wh_answer = "H1 ja in wh-answers",
  H4_supporting_unit = "H4 ja in supporting units",
  H3_rejection_target = "H3 meta-rejection of ja",
  H2_perceivable_vs_news = "H2 perceivable vs news",
  H7_consensus_messaging = "H7 consensus messaging",
  H6_manipulative_use = "H6 manipulative use",
  N2_bek_deniable = "N2 bek deniable (new)"
)
variant_labels <- c(full = "full (lexical uncertainty)", ja_weak_only = "ja weak only",
                    ja_strong_only = "ja strong only", no_reliability = "no reliability",
                    no_self_sampling = "no self-sampling")

rates <- read.csv(file.path(RESULTS_DIR, "heldout.csv")) |>
  filter(region == "D1 consistent") |>
  select(variant, all_of(names(phenomenon_labels))) |>
  pivot_longer(-variant, names_to = "phenomenon", values_to = "share") |>
  mutate(phenomenon = factor(phenomenon_labels[phenomenon], levels = rev(phenomenon_labels)),
         variant = factor(variant_labels[variant], levels = variant_labels))

p <- ggplot(rates, aes(x = variant, y = phenomenon, fill = share)) +
  geom_tile(colour = "white") +
  geom_text(aes(label = sprintf("%.0f", 100 * share)), size = 3.2) +
  scale_fill_gradient(low = "white", high = CSP_colors[1], limits = c(0, 1), labels = scales::percent) +
  labs(x = NULL, y = NULL, fill = "Held-out\nphenomenon holds") +
  theme_aida() +
  theme(axis.text.x = element_text(angle = 20, hjust = 1, size = 10),
        axis.text.y = element_text(size = 10),
        legend.position = "right")

ggsave(file.path(RESULTS_DIR, "fig_heldout_overview.pdf"), p, width = 8.5, height = 5)
ggsave(file.path(RESULTS_DIR, "fig_heldout_overview.png"), p, width = 8.5, height = 5, dpi = 180)
