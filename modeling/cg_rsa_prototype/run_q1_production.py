"""Q1: quantitative held-out prediction of the production experiment (RESEARCH_LOG.md).

1. Fit framework v1 to the comprehension data only: random search over model
   parameters; for each draw a linear link (positive slope) maps inferred goal
   E[beta] and belief P(p) onto the six marker x pragmatic-controversy cell means
   of the goal and adoption sliders. Consensus is common ground in both contexts.
2. Predict production choice proportions (soviel ich weiß / ja / bekanntlich) in
   the four pragmatic-controversy x goal conditions without refitting, using the
   a-priori mapping fixed in phenomena.py before the production data were inspected.
3. Score all 640 critical production choices against baselines.

Writes to results/q1/: fit_draws.csv.gz, comprehension_fit.csv, production_predictions.csv,
scores.csv, fig_q1_production.pdf/png (via plot_q1.R).

Usage (from modeling/cg_rsa_prototype/):
  uv run --with-requirements requirements.txt python run_q1_production.py [--n-draws 3000] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

import landscape_model as m
import phenomena as ph

ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = Path(__file__).resolve().parent / "results" / "q1"
COMPREHENSION = ROOT / "analysis" / "comprehension_exp" / "data" / "analysis_data.csv"
PRODUCTION = ROOT / "data" / "production_exp.csv"

MARKER_INDEX = {"soviel ich weiß": m.SVIW, "ja": m.JA, "bekanntlich": m.BEK}
OPTIONS = ph.PRODUCTION_OPTIONS  # (sviw, ja, bek)
OPTION_NAMES = ("soviel ich weiß", "ja", "bekanntlich")
CONSENSUS = {"low": ph.CONSENSUS_LOW_CONTROVERSY, "high": ph.CONSENSUS_HIGH_CONTROVERSY}  # by pc_prag
GOAL = {"low": ph.GOAL_LOW, "high": ph.GOAL_HIGH}

FIT_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 12.0, True),
    "rho_strong": (0.3, 0.9, False),
    "rho_weak": (0.05, 0.5, False),
    "reliability": (0.4, 0.95, False),
    "prior_strong_lexicon": (0.1, 0.9, False),
    "cost_ja": (0.0, 0.5, False),
    "cost_bek": (0.0, 0.5, False),
    "cost_sviw": (0.0, 0.5, False),
}
TOP_SHARE = 0.05

logger = logging.getLogger("q1")


def consensus_index(level: str) -> int:
    return int(np.argmin(np.abs(m.C_GRID - CONSENSUS[level])))


def load_comprehension() -> pd.DataFrame:
    data = pd.read_csv(COMPREHENSION)
    cells = (data.groupby(["marker", "pc_prag"])
             .agg(goal=("inferred_goal_strength", "mean"), adoption=("adoption_likelihood", "mean"),
                  n=("inferred_goal_strength", "size"))
             .reset_index())
    if set(cells["marker"]) != set(MARKER_INDEX):
        raise ValueError(f"unexpected markers in comprehension data: {sorted(cells['marker'])}")
    return cells


def load_production() -> pd.DataFrame:
    data = pd.read_csv(PRODUCTION)
    is_false = lambda col: data[col].astype(str).str.lower().isin(["false", "0"])  # noqa: E731
    critical = data[is_false("is_filler") & is_false("is_training")]
    if len(critical) != 640:
        raise ValueError(f"expected 640 critical production trials, found {len(critical)}")
    counts = (critical.groupby(["pc_prag", "g", "selected_marker"]).size()
              .unstack(fill_value=0).reindex(columns=list(OPTION_NAMES), fill_value=0))
    return counts


def model_cells(params: m.Params) -> pd.DataFrame:
    rows = []
    for level in ("low", "high"):
        post = m.posterior(params, known_consensus=consensus_index(level))
        for name, idx in MARKER_INDEX.items():
            rows.append({"marker": name, "pc_prag": level,
                         "model_goal": post["goal"][idx], "model_belief": post["belief_p"][idx]})
    return pd.DataFrame(rows)


def linear_fit(x: np.ndarray, y: np.ndarray, w: np.ndarray) -> tuple[float, float, float]:
    """Weighted least squares y = a + b x; returns (a, b, weighted SSE). b is constrained >= 0."""
    xm, ym = np.average(x, weights=w), np.average(y, weights=w)
    var = np.average((x - xm) ** 2, weights=w)
    b = max(0.0, np.average((x - xm) * (y - ym), weights=w) / var) if var > 1e-12 else 0.0
    a = ym - b * xm
    return a, b, float(np.sum(w * (y - a - b * x) ** 2))


def fit_comprehension(cells: pd.DataFrame, n_draws: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    w = cells["n"].to_numpy(float)
    var_goal = np.average((cells["goal"] - np.average(cells["goal"], weights=w)) ** 2, weights=w)
    var_adopt = np.average((cells["adoption"] - np.average(cells["adoption"], weights=w)) ** 2, weights=w)
    rows = []
    for draw in range(n_draws):
        values = {k: float(np.exp(rng.uniform(np.log(lo), np.log(hi))) if log else rng.uniform(lo, hi))
                  for k, (lo, hi, log) in FIT_RANGES.items()}
        params = m.Params(**values)
        merged = cells.merge(model_cells(params), on=["marker", "pc_prag"])
        a_g, b_g, sse_g = linear_fit(merged["model_goal"].to_numpy(), merged["goal"].to_numpy(), w)
        a_a, b_a, sse_a = linear_fit(merged["model_belief"].to_numpy(), merged["adoption"].to_numpy(), w)
        loss = sse_g / (w.sum() * var_goal) + sse_a / (w.sum() * var_adopt)
        rows.append({"draw": draw, **values, "goal_intercept": a_g, "goal_slope": b_g,
                     "adoption_intercept": a_a, "adoption_slope": b_a,
                     "r2_goal": 1 - sse_g / (w.sum() * var_goal), "r2_adoption": 1 - sse_a / (w.sum() * var_adopt),
                     "loss": loss})
    return pd.DataFrame(rows).sort_values("loss").reset_index(drop=True)


def predict_production(params: m.Params) -> pd.DataFrame:
    rows = []
    for pc_prag in ("low", "high"):
        for goal in ("low", "high"):
            probs = m.production(params, CONSENSUS[pc_prag], GOAL[goal], OPTIONS)
            rows.append({"pc_prag": pc_prag, "g": goal, **dict(zip(OPTION_NAMES, probs))})
    return pd.DataFrame(rows).set_index(["pc_prag", "g"])


def log_likelihood(counts: pd.DataFrame, probs: pd.DataFrame) -> float:
    aligned = probs.reindex(counts.index)[list(OPTION_NAMES)].to_numpy()
    return float(np.sum(counts.to_numpy() * np.log(np.clip(aligned, 1e-12, 1.0))))


def score(counts: pd.DataFrame, predictions: dict[str, pd.DataFrame]) -> pd.DataFrame:
    n = counts.to_numpy().sum()
    marginal = counts.sum(axis=0) / n
    baselines = {
        "uniform (1/3)": pd.DataFrame([[1 / 3] * 3] * len(counts), index=counts.index, columns=list(OPTION_NAMES)),
        "marginal rates (in-sample)": pd.DataFrame([marginal.to_numpy()] * len(counts), index=counts.index,
                                                   columns=list(OPTION_NAMES)),
        "saturated per condition (in-sample)": counts.div(counts.sum(axis=1), axis=0),
    }
    all_preds = {**predictions, **baselines}
    ll_uniform = log_likelihood(counts, baselines["uniform (1/3)"])
    ll_saturated = log_likelihood(counts, baselines["saturated per condition (in-sample)"])
    rows = []
    for name, probs in all_preds.items():
        ll = log_likelihood(counts, probs)
        strength = probs.reindex(counts.index)[list(OPTION_NAMES)].to_numpy() @ np.array([1.0, 2.0, 3.0])
        obs_strength = (counts.to_numpy() @ np.array([1.0, 2.0, 3.0])) / counts.sum(axis=1).to_numpy()
        rows.append({
            "model": name, "log_likelihood": ll, "mean_log_loss": -ll / n,
            "share_of_explainable_ll": (ll - ll_uniform) / (ll_saturated - ll_uniform),
            "strength_corr_with_observed": float(np.corrcoef(strength, obs_strength)[0, 1])
            if np.std(strength) > 1e-9 else np.nan,
        })
    return pd.DataFrame(rows)


def lapse_fit(counts: pd.DataFrame, probs: pd.DataFrame) -> tuple[float, float]:
    """Post hoc: one lapse rate eps fitted on production, p' = (1 - eps) p + eps / 3. Returns (eps, LL)."""
    aligned = probs.reindex(counts.index)[list(OPTION_NAMES)].to_numpy()
    grid = np.linspace(0.0, 1.0, 1001)
    lls = [float(np.sum(counts.to_numpy() * np.log(np.clip((1 - e) * aligned + e / 3, 1e-12, 1.0))))
           for e in grid]
    best = int(np.argmax(lls))
    return float(grid[best]), lls[best]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-draws", type=int, default=3000)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_draws < 20:
        parser.error("--n-draws must be at least 20")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    cells = load_comprehension()
    counts = load_production()
    fits = fit_comprehension(cells, args.n_draws, args.seed)
    fits.to_csv(RESULTS_DIR / "fit_draws.csv.gz", index=False)

    best = fits.iloc[0]
    param_names = list(FIT_RANGES)
    best_params = m.Params(**{k: float(best[k]) for k in param_names})
    top = fits.head(max(1, int(TOP_SHARE * len(fits))))
    ensemble = sum(predict_production(m.Params(**{k: float(r[k]) for k in param_names}))
                   for _, r in top.iterrows()) / len(top)
    predictions = {
        "framework v1, best comprehension fit": predict_production(best_params),
        f"framework v1, top {TOP_SHARE:.0%} ensemble": ensemble,
        "framework v1, default parameters (no fit)": predict_production(m.Params()),
    }

    fitted = cells.merge(model_cells(best_params), on=["marker", "pc_prag"])
    fitted["goal_fitted"] = best["goal_intercept"] + best["goal_slope"] * fitted["model_goal"]
    fitted["adoption_fitted"] = best["adoption_intercept"] + best["adoption_slope"] * fitted["model_belief"]
    fitted.to_csv(RESULTS_DIR / "comprehension_fit.csv", index=False)

    observed = counts.div(counts.sum(axis=1), axis=0).assign(source="observed")
    table = pd.concat([observed] + [p.assign(source=name) for name, p in predictions.items()])
    table.reset_index().to_csv(RESULTS_DIR / "production_predictions.csv", index=False)
    scores = score(counts, predictions)
    scores.to_csv(RESULTS_DIR / "scores.csv", index=False)
    # Post hoc (labelled): one lapse parameter fitted on production, to separate condition
    # structure from response noise. Compare with the 2-parameter marginal-rate baseline.
    ll_uniform = scores.loc[scores["model"] == "uniform (1/3)", "log_likelihood"].item()
    ll_saturated = scores.loc[scores["model"].str.startswith("saturated"), "log_likelihood"].item()
    posthoc = []
    for name, probs in predictions.items():
        eps, ll = lapse_fit(counts, probs)
        posthoc.append({"model": f"{name} + lapse (post hoc, 1 param fitted)", "lapse": eps,
                        "log_likelihood": ll,
                        "share_of_explainable_ll": (ll - ll_uniform) / (ll_saturated - ll_uniform)})
    posthoc = pd.DataFrame(posthoc)
    posthoc.to_csv(RESULTS_DIR / "scores_posthoc_lapse.csv", index=False)

    logger.info("Best comprehension fit: R2 goal %.2f, adoption %.2f; params %s",
                best["r2_goal"], best["r2_adoption"], {k: round(float(best[k]), 3) for k in param_names})
    logger.info("Top-%d median R2 goal %.2f, adoption %.2f", len(top), top["r2_goal"].median(),
                top["r2_adoption"].median())
    logger.info("\n%s", table.round(3).to_string())
    logger.info("\n%s", scores.round(3).to_string(index=False))
    logger.info("\nPost hoc lapse:\n%s", posthoc.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
