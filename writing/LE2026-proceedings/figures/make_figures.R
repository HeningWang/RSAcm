# make_figures.R — figures of the LE2026 proceedings paper at print size.
#
# Runs the existing analysis plotting scripts, captures their ggplot objects
# instead of letting them write files, and re-exports the paper figures
# at the IDSopen type-area width (14.2 cm) with one text size, so that every
# label prints at TEXT_PT (above the 9 pt footnote size) when the figure is
# included at \textwidth without scaling.
#
# Run from the repository root in a UTF-8 locale (the scripts contain "weiß"):
#   LC_ALL=en_US.UTF-8 Rscript writing/LE2026-proceedings/figures/make_figures.R
# The analysis scripts write nothing: ggsave and the CSV writers are replaced
# by no-ops for the duration of each run.

suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
})

TEXT_PT <- 10
WIDTH_IN <- 14.2 / 2.54
REPO <- normalizePath(".")
OUT_DIR <- file.path(REPO, "writing", "LE2026-proceedings", "figures")

stopifnot(file.exists(file.path(REPO, "analysis")))

captured <- new.env()
save_ggplot <- ggplot2::ggsave  # kept before any patching

capture_ggsave <- function(filename, plot = ggplot2::last_plot(), ...) {
  stem <- tools::file_path_sans_ext(basename(filename))
  assign(stem, plot, envir = captured)
  invisible(filename)
}
no_write <- function(...) invisible(NULL)

with_patched <- function(ns, name, replacement, code) {
  original <- get(name, envir = asNamespace(ns))
  utils::assignInNamespace(name, replacement, ns = ns)
  on.exit(utils::assignInNamespace(name, original, ns = ns), add = TRUE)
  force(code)
}

run_capturing <- function(dir, script) {
  old <- setwd(file.path(REPO, dir))
  on.exit(setwd(old), add = TRUE)
  env <- new.env(parent = globalenv())
  assign("ggsave", capture_ggsave, envir = env)
  assign("write.csv", no_write, envir = env)
  with_patched("ggplot2", "ggsave", capture_ggsave,
    with_patched("readr", "write_csv", no_write,
      sys.source(script, envir = env, chdir = FALSE)))
  invisible(env)
}

get_plot <- function(stem) {
  if (!exists(stem, envir = captured, inherits = FALSE)) {
    stop("Plot '", stem, "' was not produced by the analysis script.", call. = FALSE)
  }
  get(stem, envir = captured)
}

uniform_text <- theme(
  text = element_text(size = TEXT_PT),
  axis.text = element_text(size = TEXT_PT),
  axis.text.x = element_text(size = TEXT_PT),
  axis.text.y = element_text(size = TEXT_PT),
  axis.title = element_text(size = TEXT_PT),
  axis.title.x = element_text(size = TEXT_PT),
  axis.title.y = element_text(size = TEXT_PT),
  strip.text = element_text(size = TEXT_PT, face = "bold"),
  legend.text = element_text(size = TEXT_PT),
  legend.title = element_text(size = TEXT_PT)
)

# Row strips set horizontally, so that long labels are not cut at the panel height.
row_strips_horizontal <- theme(
  strip.text.y = element_text(size = TEXT_PT, face = "bold", angle = 0, hjust = 0)
)

relabel <- function(p, column, from, to) {
  if (!column %in% names(p$data)) {
    stop("Column '", column, "' not found in plot data.", call. = FALSE)
  }
  p$data[[column]] <- factor(p$data[[column]], levels = from, labels = to)
  p
}

save_figure <- function(p, name, height_in) {
  path <- file.path(OUT_DIR, paste0(name, ".pdf"))
  save_ggplot(path, p, width = WIDTH_IN, height = height_in, device = "pdf")
  stopifnot(file.exists(path))
  message("wrote ", path)
}

# Norming ----------------------------------------------------------------
run_capturing("analysis/norming_exp", "01_norming_analysis.R")
fig_norming <- get_plot("norming_topic_means") +
  uniform_text +
  labs(x = "Propositional controversy (higher = more controversial)")
save_figure(fig_norming, "fig_norming", height_in = 3.4)

# Production -------------------------------------------------------------
run_capturing("analysis/production_exp", "08_final_paper_plots.R")
fig_production <- get_plot("fig17_empirical_vs_model_by_condition") |>
  relabel("pc_prag",
          c("Prag. Controversy: low", "Prag. Controversy: high"),
          c("Community\ncontroversy:\nlow", "Community\ncontroversy:\nhigh")) |>
  relabel("g", c("Goal: low", "Goal: high"),
          c("Goal strength: low", "Goal strength: high"))
fig_production <- fig_production +
  uniform_text +
  row_strips_horizontal +
  theme(axis.text.x = element_text(size = TEXT_PT, angle = 18, hjust = 1, vjust = 1))
save_figure(fig_production, "fig_production", height_in = 4.2)

# Utility scale with marker thresholds (fit with the marker order left free) ---
run_capturing("analysis/production_exp", "09_rsa_threshold_order_check.R")
fig_thresholds <- get_plot("fig20_threshold_scale") +
  uniform_text +
  guides(colour = guide_legend(order = 1, ncol = 1), shape = guide_legend(order = 2, ncol = 2)) +
  theme(legend.position = "bottom", legend.box = "horizontal", legend.title.position = "top")
save_figure(fig_thresholds, "fig_thresholds", height_in = 3.8)

# Comprehension ----------------------------------------------------------
run_capturing("analysis/comprehension_exp", "09_categorical_beta_contrasts.R")
fig_comprehension <- get_plot("fig9_cat_beta_posterior_predictions") |>
  relabel("pc_prag",
          c("Prag. Controversy: low", "Prag. Controversy: high"),
          c("Community controversy: low", "Community controversy: high"))
fig_comprehension <- fig_comprehension +
  facet_grid(outcome ~ pc_prag, labeller = labeller(outcome = label_wrap_gen(width = 12))) +
  uniform_text +
  row_strips_horizontal +
  theme(axis.text.x = element_text(size = TEXT_PT, angle = 18, hjust = 1, vjust = 1))
save_figure(fig_comprehension, "fig_comprehension", height_in = 4.2)
