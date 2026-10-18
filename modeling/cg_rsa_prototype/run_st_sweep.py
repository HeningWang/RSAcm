"""Parameter sweeps for the Scontras & Tonhauser-style consensus-marker model (st_model.py).

Each random parameter draw is evaluated under both update routes and both
statuses of bekanntlich's Known_G (at-issue vs use-conditional; paired), for
both ja semantics. Writes to results/st/:
  sweep_samples.csv.gz   draws with signed prediction effects
  sweep_summary.csv      share of draws in which each prediction holds, per region
  sweep_route_effect.csv paired effects of update route and of bek's at-issue status
  sweep_1d.csv           one-parameter sweeps around the defaults

Usage:
  uv run --with-requirements requirements.txt python run_st_sweep.py [--n-samples 3000] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

import st_model as m

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "st"

# (low, high, log-scale)
SAMPLING_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 20.0, True),
    "qud_prior_act": (0.2, 0.8, False),
    "prior_community": (0.05, 0.95, False),
    "prior_p_private": (0.2, 0.8, False),
    "hearer_knows_if_community": (0.5, 0.95, False),
    "hearer_knows_if_private": (0.01, 0.4, False),
    "act_if_p": (0.6, 0.95, False),
    "act_if_not_p": (0.05, 0.5, False),
    "weight_none": (0.1, 10.0, True),
    "weight_p": (0.1, 10.0, True),
    "weight_dyad": (0.1, 10.0, True),
    "weight_community": (0.1, 10.0, True),
    "weight_both": (0.1, 10.0, True),
    "misjudge_hearer": (0.01, 0.5, False),
    "misjudge_community": (0.01, 0.5, False),
    "eps_use": (0.001, 0.3, True),
    "eps_bare": (0.05, 1.0, False),
    "cost_bare": (0.0, 1.0, False),
    "cost_ja": (0.0, 1.0, False),
    "cost_bek": (0.0, 1.0, False),
    "salience_null": (0.0, 0.8, False),
    "backoff_temperature": (0.5, 10.0, True),
}

ONE_D_GRIDS: dict[str, np.ndarray] = {
    "alpha": np.geomspace(1.0, 20.0, 20),
    "prior_community": np.linspace(0.05, 0.95, 19),
    "backoff_temperature": np.geomspace(0.5, 10.0, 20),
    "misjudge_hearer": np.linspace(0.01, 0.6, 20),
    "salience_null": np.linspace(0.0, 0.9, 19),
}

EQUAL_GOAL_TOLERANCE = 0.02  # |goal ja - goal bek| in the new context, as observed
OBSERVED_ADOPTION_GAP = 0.05  # about 5 points on the 0-100 adoption slider
PRACTICAL_EFFECT = 0.01

logger = logging.getLogger("st_sweep")


def sample_values(rng: np.random.Generator) -> dict[str, float]:
    values = {}
    for name, (low, high, log_scale) in SAMPLING_RANGES.items():
        draw = np.exp(rng.uniform(np.log(low), np.log(high))) if log_scale else rng.uniform(low, high)
        values[name] = float(draw)
    return values


def run_random_sweep(n_samples: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for ja_semantics in m.JA_SEMANTICS:
        for draw in range(n_samples):
            values = sample_values(rng)
            for route in m.UPDATE_ROUTES:
                for bek_at_issue in (True, False):
                    params = m.Params(
                        ja_semantics=ja_semantics,
                        update_route=route,
                        bek_at_issue=bek_at_issue,
                        **values,
                    )
                    rows.append(
                        {
                            "ja_semantics": ja_semantics,
                            "update_route": route,
                            "bek_at_issue": bek_at_issue,
                            "draw": draw,
                            **values,
                        }
                        | m.predictions(params)
                    )
    return pd.DataFrame(rows)


def holding_flags(d: pd.DataFrame, threshold: float = 0.0) -> pd.DataFrame:
    p1 = d[["p1_bare_vs_null", "p1_ja_vs_null", "p1_bek_vs_null"]]
    return pd.DataFrame(
        {
            "P1_mention_raises_goal": (p1 > threshold).all(axis=1),
            "P1_ja_approx_bek": d["p1_ja_minus_bek"].abs() < 0.05,
            "P3_both": (d["p3_ja"] > threshold) & (d["p3_bek"] > threshold),
            "P4_crossover": (d["p4_hearer_ja_minus_bek"] > threshold)
            & (d["p4_community_bek_minus_ja"] > threshold),
            "P5_adoption_ja_gt_bek": d["p5_adoption_ja_minus_bek"] > threshold,
            "P5_interaction": d["p5_interaction"] > threshold,
            "Observed_gap_5pt": d["p5_adoption_ja_minus_bek"] >= OBSERVED_ADOPTION_GAP,
        }
    )


EFFECT_FOR = {
    "P1_mention_raises_goal": "p1_ja_vs_null",
    "P1_ja_approx_bek": "p1_ja_minus_bek",
    "P3_both": "p3_ja",
    "P4_crossover": "p4_hearer_ja_minus_bek",
    "P5_adoption_ja_gt_bek": "p5_adoption_ja_minus_bek",
    "P5_interaction": "p5_interaction",
    "Observed_gap_5pt": "p5_adoption_ja_minus_bek",
}


def with_regions(d: pd.DataFrame) -> pd.DataFrame:
    equal_goal = d["goal_new_ja_minus_bek"].abs() < EQUAL_GOAL_TOLERANCE
    return pd.concat(
        [d.assign(region="all"), d[equal_goal].assign(region="equal_goal")], ignore_index=True
    )


def summarise(samples: pd.DataFrame) -> pd.DataFrame:
    rows = []
    keys = ["ja_semantics", "update_route", "bek_at_issue", "region"]
    for key, group in with_regions(samples).groupby(keys):
        sign = holding_flags(group)
        practical = holding_flags(group, PRACTICAL_EFFECT)
        for prediction, column in EFFECT_FOR.items():
            rows.append(
                dict(zip(keys, key))
                | {
                    "prediction": prediction,
                    "share_holds": sign[prediction].mean(),
                    "share_practically_holds": practical[prediction].mean(),
                    "effect_column": column,
                    "effect_median": group[column].median(),
                    "effect_q05": group[column].quantile(0.05),
                    "effect_q95": group[column].quantile(0.95),
                    "n_samples": len(group),
                }
            )
    return pd.DataFrame(rows)


def _paired_difference(samples: pd.DataFrame, factor: str, high: object, low: object,
                       fixed: dict[str, object]) -> pd.DataFrame:
    subset = samples
    for column, value in fixed.items():
        subset = subset[subset[column] == value]
    wide = subset.pivot_table(
        index=["ja_semantics", "draw"], columns=factor, values="p5_adoption_ja_minus_bek"
    ).reset_index()
    difference = wide[high] - wide[low]
    return (
        wide.assign(difference=difference)
        .groupby("ja_semantics")["difference"]
        .agg(
            median="median",
            q05=lambda x: x.quantile(0.05),
            q95=lambda x: x.quantile(0.95),
            share_positive=lambda x: (x > 0).mean(),
        )
        .reset_index()
    )


def route_effect(samples: pd.DataFrame) -> pd.DataFrame:
    """Paired effects on the ja - bek adoption gap in the new context."""
    route = _paired_difference(
        samples, "update_route", "marker_specific", "uniform", {"bek_at_issue": True}
    ).assign(contrast="marker_specific - uniform route (bek at-issue)")
    status = _paired_difference(
        samples, "bek_at_issue", True, False, {"update_route": "marker_specific"}
    ).assign(contrast="bek at-issue - use-conditional (marker-specific route)")
    return pd.concat([route, status], ignore_index=True)


def run_one_d_sweeps() -> pd.DataFrame:
    rows = []
    for ja_semantics in m.JA_SEMANTICS:
        for route in m.UPDATE_ROUTES:
            base = m.Params(ja_semantics=ja_semantics, update_route=route)
            for parameter, grid in ONE_D_GRIDS.items():
                for value in grid:
                    params = replace(base, **{parameter: float(value)})
                    rows.append(
                        {
                            "ja_semantics": ja_semantics,
                            "update_route": route,
                            "bek_at_issue": True,
                            "parameter": parameter,
                            "value": float(value),
                        }
                        | m.predictions(params)
                    )
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-samples", type=int, default=3000, help="random draws per ja semantics")
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_samples < 1:
        parser.error("--n-samples must be positive")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    samples = run_random_sweep(args.n_samples, args.seed)
    samples.to_csv(RESULTS_DIR / "sweep_samples.csv.gz", index=False)
    summary = summarise(samples)
    summary.to_csv(RESULTS_DIR / "sweep_summary.csv", index=False)
    routes = route_effect(samples)
    routes.to_csv(RESULTS_DIR / "sweep_route_effect.csv", index=False)
    run_one_d_sweeps().to_csv(RESULTS_DIR / "sweep_1d.csv", index=False)

    logger.info("%s", summary.round(3).to_string(index=False))
    logger.info("\nRoute effect on ja-bek adoption gap (marker_specific - uniform):\n%s", routes.round(4))


if __name__ == "__main__":
    main()
