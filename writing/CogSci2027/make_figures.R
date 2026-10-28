# make_figures.R
#
# Figure and table for the CogSci 2027 draft, built from framework v2 results
# (modeling/cg_rsa_prototype/results/protocol/heldout.csv, frozen at commit 7aeb1cca)
# and the production transfer test (results/q1/; labelled "v1" in that file, but v2 is
# identical on all ja paradigms, as checked by test_v2_equals_v1_on_ja_paradigms).
#
# Outputs (writing/CogSci2027/):
#   figures/fig_heldout.pdf        Figure 1, full width
#   tables/tab_production.tex      production effects, observed vs predicted
#   tables/tab_ablation.tex        reasoning ablations; needs results/ablation/samples.csv.gz
#                                  (git-ignored; regenerate with run_ablation.py, about 20 s)
#
# Run from the repository root:  Rscript writing/CogSci2027/make_figures.R

library(dplyr)
library(tidyr)
library(ggplot2)
library(aida)

OUT_DIR <- file.path("writing", "CogSci2027")
RESULTS <- file.path("modeling", "cg_rsa_prototype", "results")
stopifnot(file.exists(file.path(RESULTS, "protocol", "heldout.csv")),
          file.exists(file.path(RESULTS, "q1", "production_predictions.csv")),
          file.exists(file.path(RESULTS, "readings", "readings.csv")),
          file.exists(file.path(RESULTS, "ablation", "samples.csv.gz")))

CSP_colors <- c("#7581B3", "#99C2C2", "#C65353", "#E2BA78", "#5C7457", "#575463",
                "#B0B7D4", "#66A3A3", "#DB9494", "#D49735", "#9BB096", "#D4D3D9",
                "#414C76", "#993333")

# ── Figure 1: held-out phenomena by variant ─────────────────────────────
phenomena <- c(
  H8_production = "H8\nproduct.", H9_sviw_goal = "H9\nsviw",
  H5_bare_redundancy = "H5\nbare", H1_wh_answer = "H1\nwh-ans.",
  H3_rejection_target = "H3\nreject.", H4_supporting_unit = "H4\nsupport",
  H2_perceivable_vs_news = "H2\nperceiv.", H7_consensus_messaging = "H7\nconsens.",
  H6_manipulative_use = "H6\nmanip.", N2_bek_deniable = "N2\nbek deny"
)
variants <- c(full = "lexical uncertainty", ja_strong_only = "ja: strong only",
              ja_weak_only = "ja: weak only", ja_disjunctive = "ja: disjunctive",
              no_self_sampling = "no self-sampling", no_reliability = "no reliability")

# Frozen protocol variants, plus the post-freeze disjunctive reading (run_ablation.py --set readings),
# evaluated on the same 400 draws
frozen <- read.csv(file.path(RESULTS, "protocol", "heldout.csv")) |>
  filter(region == "D1-D4 consistent") |>
  select(variant, n, all_of(names(phenomena))) |>
  pivot_longer(all_of(names(phenomena)), names_to = "phenomenon", values_to = "share")
disjunctive <- read.csv(file.path(RESULTS, "readings", "readings.csv")) |>
  filter(variant == "ja_disjunctive", phenomenon %in% names(phenomena)) |>
  transmute(variant, n = n_dev_region, phenomenon, share = share_dev_region)
heldout <- bind_rows(frozen, disjunctive) |>
  mutate(phenomenon = factor(phenomena[phenomenon], levels = phenomena),
         variant = factor(sprintf("%s (n = %d)", variants[variant], n),
                          levels = sprintf("%s (n = %d)", variants, n[match(names(variants), variant)])),
         label = ifelse(is.na(share), "", sprintf("%.0f", 100 * share)))

p <- ggplot(heldout, aes(x = phenomenon, y = variant, fill = share)) +
  geom_tile(colour = "white") +
  geom_text(aes(label = label), size = 2.4) +
  scale_fill_gradient(low = "white", high = CSP_colors[1], limits = c(0, 1),
                      labels = scales::percent, na.value = "grey90") +
  scale_y_discrete(limits = rev) +
  labs(x = NULL, y = NULL, fill = NULL) +
  theme_aida() +
  theme(axis.text.x = element_text(size = 6.5, lineheight = 0.85),
        axis.text.y = element_text(size = 7),
        legend.text = element_text(size = 6.5),
        legend.key.height = unit(0.35, "cm"),
        legend.position = "right",
        plot.margin = margin(1, 1, 1, 1))

ggsave(file.path(OUT_DIR, "figures", "fig_heldout.pdf"), p, width = 7, height = 2.35)

# ── Table 2: production effects on mean marker strength ─────────────────
strength <- read.csv(file.path(RESULTS, "q1", "production_predictions.csv"), check.names = FALSE) |>
  mutate(strength = 1 * `soviel ich weiß` + 2 * ja + 3 * bekanntlich) |>
  select(source, pc_prag, g, strength) |>
  pivot_wider(names_from = c(pc_prag, g), values_from = strength)

effects <- strength |>
  transmute(
    source,
    goal_low_controversy = low_high - low_low,
    goal_high_controversy = high_high - high_low,
    controversy = ((low_low + low_high) - (high_low + high_high)) / 2,
    attenuation = goal_low_controversy - goal_high_controversy
  )

labels <- c(observed = "Observed", `framework v1, top 5% ensemble` = "Model, fitted to comprehension",
            `framework v1, default parameters (no fit)` = "Model, default parameters")
rows <- effects |>
  filter(source %in% names(labels)) |>
  mutate(source = factor(labels[source], levels = labels)) |>
  arrange(source) |>
  mutate(row = sprintf("%s & %+.2f & %+.2f & %+.2f & %+.2f \\\\",
                       source, goal_low_controversy, goal_high_controversy, controversy, attenuation))

writeLines(c(
  "\\begin{tabular}{lrrrr}",
  "\\toprule",
  " & \\multicolumn{2}{c}{Goal effect} & Consensus & Atten- \\\\",
  " & low contr. & high contr. & effect & uation \\\\",
  "\\midrule",
  rows$row,
  "\\bottomrule",
  "\\end{tabular}"
), file.path(OUT_DIR, "tables", "tab_production.tex"))

print(effects |> mutate(across(where(is.numeric), ~ round(.x, 3))))

# ── Table: reasoning ablations (share of all 400 draws) ─────────────────
# "--": the ablated model draws no such inference (statistic constant across draws);
# "=": a speaker-side phenomenon, unaffected by replacing the listener.
TOL <- 1e-9
abl <- read.csv(file.path(RESULTS, "ablation", "samples.csv.gz"))
share <- function(d, col, f = function(x) x == "True" | x == TRUE) mean(f(d[[col]]))
constant <- function(d, cols) all(sapply(cols, function(c) sd(d[[c]]) < TOL))
ablation_rows <- list(
  list("D1 adoption: \\ja $>$ \\bek", "D1_own_comprehension.belief_ja_minus_bek", "gt", "L"),
  list("D1 goal: \\ja $\\approx$ \\bek", "D1_own_comprehension.goal_ja_minus_bek", "abs", "L"),
  list("H9 goal: \\sviw lowest", "H9_sviw_goal.goal_margin", "met:H9_sviw_goal", "L"),
  list("D2 presupposition, new content", "D2_thoma.interaction", "met:D2_thoma", "L"),
  list("D3 detection, by reliability", "D3_giunta.gap_shrinks", "met:D3_giunta", "L"),
  list("D4 accountability", c("D4_mazzarella.trust_presup_minus_bare", "D4_mazzarella.implicate_advantage"), "met:D4_mazzarella", "L"),
  list("H3 rejection of \\ja", "H3_rejection_target.ja_claim_doubt", "met:H3_rejection_target", "L"),
  list("N2 denial of \\bek", "N2_bek_deniable.bek_claim_doubt", "met:N2_bek_deniable", "L"),
  list("H7 consensus messaging", "H7_consensus_messaging.consensus_shift", "met:H7_consensus_messaging", "L"),
  list("H8 production", "H8_production.goal_effect", "met:H8_production", "S"),
  list("H5 bare redundancy", "H5_bare_redundancy.bare_shared_minus_new", "met:H5_bare_redundancy", "S"),
  list("H1 wh-answers", "H1_wh_answer.ja_answer", "met:H1_wh_answer", "S"),
  list("H4 supporting units", "H4_supporting_unit.ja_evidence", "met:H4_supporting_unit", "S"),
  list("H2 perceivable content", "H2_perceivable_vs_news.ja_perceivable", "met:H2_perceivable_vs_news", "S"),
  list("H6 manipulative use", "H6_manipulative_use.ja_excess", "met:H6_manipulative_use", "S")
)
cell <- function(variant, row) {
  d <- abl[abl$variant == variant, ]
  if (variant == "literal_listener" && row[[4]] == "S") return("=")
  if (variant != "full" && constant(d, row[[2]])) return("--")
  rule <- row[[3]]
  value <- if (rule == "gt") mean(d[[row[[2]]]] > TOL)
           else if (rule == "abs") mean(abs(d[[row[[2]]]]) < 0.05)
           else share(d, paste0(sub("met:", "", rule), ".met"))
  sprintf("%.0f", 100 * value)
}
ablation_lines <- vapply(ablation_rows, function(row)
  sprintf("%s & %s & %s & %s \\\\", row[[1]], cell("full", row), cell("literal_speaker", row),
          cell("literal_listener", row)), character(1))
writeLines(c(
  "\\begin{tabular}{lrrr}",
  "\\toprule",
  " & Full & Literal & Literal \\\\",
  " & model & speaker & listener \\\\",
  "\\midrule",
  ablation_lines[1:9],
  "\\midrule",
  ablation_lines[10:15],
  "\\bottomrule",
  "\\end{tabular}"
), file.path(OUT_DIR, "tables", "tab_ablation.tex"))
