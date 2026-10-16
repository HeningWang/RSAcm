# 12b_adoption_topic_fe_check.R
#
# Supplementary check for 12_marker_contrast_loto.R: refit the adoption model
# with topic as a fixed effect (participant random intercepts kept), so the
# bekanntlich vs ja contrast is identified within topics only. Fitted on the
# full data and without klimawandel, the topic that drives the low-pc_prag
# localisation of the contrast.
#
# Contrasts are averaged over the topics in each fit (0-100 scale).
#
# Output:
#   data/adoption_topic_fe_check.csv

library(dplyr)
library(brms)

UTILS_PATH <- if (file.exists("00_utils.R")) "00_utils.R" else file.path("analysis", "comprehension_exp", "00_utils.R")
source(UTILS_PATH)

SCRIPT_DIR <- get_script_dir()
DATA_DIR <- file.path(SCRIPT_DIR, "data")

crit <- load_comprehension_analysis_data(SCRIPT_DIR, write_csv = FALSE) |>
  mutate(
    marker_cat = factor(as.character(marker), levels = MARKERS_ORDERED, ordered = FALSE),
    adoption_likelihood_beta = make_beta_response(adoption_likelihood, n()),
    topic = factor(as.character(topic))
  )

priors_beta <- c(
  prior(normal(0, 1.5), class = "Intercept"),
  prior(normal(0, 1), class = "b"),
  prior(student_t(3, 0, 2.5), class = "Intercept", dpar = "phi"),
  prior(exponential(1), class = "sd")
)

fit_full <- brm(
  bf(adoption_likelihood_beta ~ marker_cat * pc_prag_c + topic + (1 | submission_id), phi ~ 1),
  data = crit,
  family = Beta(link = "logit"),
  prior = priors_beta,
  backend = "cmdstanr",
  chains = 4,
  cores = min(4, parallel::detectCores()),
  iter = 2500,
  warmup = 1000,
  seed = 99,
  refresh = 0,
  silent = 2,
  control = list(adapt_delta = 0.95, max_treedepth = 12)
)

summarise_bek_vs_ja <- function(fit, dat, dropped) {
  grid <- expand.grid(
    marker_cat = factor(MARKERS_ORDERED, levels = MARKERS_ORDERED),
    pc_prag_c = c(-0.5, 0.5),
    topic = levels(dat$topic)
  )
  ep <- posterior_epred(fit, newdata = grid, re_formula = NA) * 100
  cell <- function(m, pc) rowMeans(ep[, grid$marker_cat == m & grid$pc_prag_c == pc, drop = FALSE])
  draws <- list(
    bek_vs_ja_low = cell("bekanntlich", -0.5) - cell("ja", -0.5),
    bek_vs_ja_high = cell("bekanntlich", 0.5) - cell("ja", 0.5),
    bek_vs_ja_overall = (cell("bekanntlich", -0.5) + cell("bekanntlich", 0.5) -
                           cell("ja", -0.5) - cell("ja", 0.5)) / 2
  )
  bind_rows(lapply(names(draws), function(name) {
    x <- draws[[name]]
    tibble(dropped_topic = dropped, contrast = name, mean = mean(x),
           lower = unname(quantile(x, 0.025)), upper = unname(quantile(x, 0.975)),
           p_lt_0 = mean(x < 0))
  }))
}

crit_no_klima <- droplevels(filter(crit, topic != "klimawandel"))
fit_no_klima <- update(fit_full, newdata = crit_no_klima, recompile = FALSE,
                       seed = 99, refresh = 0, silent = 2)

results <- bind_rows(
  summarise_bek_vs_ja(fit_full, crit, "none"),
  summarise_bek_vs_ja(fit_no_klima, crit_no_klima, "klimawandel")
)

write.csv(results, file.path(DATA_DIR, "adoption_topic_fe_check.csv"), row.names = FALSE)
print(results |> mutate(across(where(is.numeric), ~ round(.x, 2))))
