"""Parameter sweeps for the CG-RSA toy prototype (predictions P1, P3, P5).

Writes to results/:
  sweep_samples.csv.gz   random parameter samples with signed prediction effects
  sweep_summary.csv      share of samples in which each prediction holds, per region
  sweep_sensitivity.csv  holding rates by quintile of each sampled parameter (core region)
  sweep_1d.csv           one-parameter sweeps around the default parameters

Usage:
  uv run --with-requirements requirements.txt python run_sweep.py [--n-samples 5000] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

import cg_rsa as m

RESULTS_DIR = Path(__file__).resolve().parent / "results"

# (low, high, log-scale)
SAMPLING_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (0.5, 20.0, True),
    "prior_community": (0.05, 0.95, False),
    "prior_p_private": (0.3, 0.9, False),
    "hearer_knows_if_community": (0.5, 0.95, False),
    "hearer_knows_if_private": (0.01, 0.4, False),
    "speaker_cg_if_community": (0.05, 0.8, False),
    "speaker_cg_if_private": (0.001, 0.05, False),
    "prior_strategic": (0.01, 0.5, False),
    "eps_felicity": (0.001, 0.3, True),
    "eps_bare": (0.05, 1.0, False),
    "eps_quality": (0.001, 0.1, True),
    "cg_default": (0.2, 0.8, False),
    "salience_null": (0.0, 0.8, False),
    "adoption_baseline": (0.1, 0.6, False),
    "force_bare": (0.5, 0.99, False),
    "force_ja": (0.5, 0.99, False),
    "force_bek": (0.5, 0.99, False),
    "cost_bare": (0.0, 1.0, False),
    "cost_ja": (0.0, 1.0, False),
    "cost_bek": (0.0, 1.0, False),
    "learning_rate": (0.05, 1.0, False),
}

ONE_D_GRIDS: dict[str, np.ndarray] = {
    "alpha": np.geomspace(0.5, 20.0, 25),
    "prior_community": np.linspace(0.05, 0.95, 19),
    "prior_strategic": np.linspace(0.01, 0.6, 20),
    "speaker_cg_if_community": np.linspace(0.05, 0.9, 18),
    "eps_felicity": np.geomspace(0.001, 0.5, 19),
}

# Minimal effect (on the 0-1 scale) counted as practically present: 1 point on a 0-100 slider.
PRACTICAL_EFFECT = 0.01
JA_BEK_EQUAL_TOLERANCE = 0.05

GAIN_COLUMNS = ("gain_bare", "gain_ja", "gain_bek")

# Nested regions of parameter space in which predictions are summarised:
#   all          every sample
#   core         mentioning p as a reason raises literal adoption for every marker
#   core_equal   core, and ja and bek raise inferred goal equally (|diff| < EQUAL_GOAL_TOLERANCE),
#                as observed in the comprehension experiment
EQUAL_GOAL_TOLERANCE = 0.02

logger = logging.getLogger("cg_rsa_sweep")


def sample_params(rng: np.random.Generator, ja_semantics: str) -> m.Params:
    values = {}
    for name, (low, high, log_scale) in SAMPLING_RANGES.items():
        if log_scale:
            values[name] = float(np.exp(rng.uniform(np.log(low), np.log(high))))
        else:
            values[name] = float(rng.uniform(low, high))
    return m.Params(ja_semantics=ja_semantics, **values)


def holding_flags(effects: pd.DataFrame, threshold: float = 0.0) -> pd.DataFrame:
    """Boolean columns per prediction; threshold 0 is the sign test."""
    p1_mentions = effects[["p1_bare_vs_null", "p1_ja_vs_null", "p1_bek_vs_null"]]
    return pd.DataFrame(
        {
            "P1_mention_raises_goal": (p1_mentions > threshold).all(axis=1),
            "P1_ja_approx_bek": effects["p1_ja_minus_bek"].abs() < JA_BEK_EQUAL_TOLERANCE,
            "P3_ja": effects["p3_ja"] > threshold,
            "P3_bek": effects["p3_bek"] > threshold,
            "P3_both": (effects["p3_ja"] > threshold) & (effects["p3_bek"] > threshold),
            "P5_trust": effects["p5_trust_ja_minus_bek"] > threshold,
            "P5_adoption": effects["p5_adoption_ja_minus_bek"] > threshold,
            "P5_both": (effects["p5_trust_ja_minus_bek"] > threshold)
            & (effects["p5_adoption_ja_minus_bek"] > threshold),
        }
    )


def run_random_sweep(n_samples: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for ja_semantics in m.JA_SEMANTICS:
        for _ in range(n_samples):
            params = sample_params(rng, ja_semantics)
            row = {name: getattr(params, name) for name in SAMPLING_RANGES}
            gains = dict(zip(GAIN_COLUMNS, m.mention_gain_shared(params)))
            rows.append({"ja_semantics": ja_semantics, **row, **gains, **m.predictions(params)})
    return pd.DataFrame(rows)


def with_regions(samples: pd.DataFrame) -> pd.DataFrame:
    """Stack the samples once per nested region they belong to."""
    core = (samples[list(GAIN_COLUMNS)] > 0).all(axis=1)
    equal_goal = samples["p1_ja_minus_bek"].abs() < EQUAL_GOAL_TOLERANCE
    return pd.concat(
        [
            samples.assign(region="all"),
            samples[core].assign(region="core"),
            samples[core & equal_goal].assign(region="core_equal"),
        ],
        ignore_index=True,
    )


def summarise(samples: pd.DataFrame) -> pd.DataFrame:
    effect_for = {
        "P1_mention_raises_goal": "p1_ja_vs_null",
        "P1_ja_approx_bek": "p1_ja_minus_bek",
        "P3_ja": "p3_ja",
        "P3_bek": "p3_bek",
        "P3_both": "p3_ja",
        "P5_trust": "p5_trust_ja_minus_bek",
        "P5_adoption": "p5_adoption_ja_minus_bek",
        "P5_both": "p5_adoption_ja_minus_bek",
    }
    rows = []
    for (ja_semantics, region), group in with_regions(samples).groupby(["ja_semantics", "region"]):
        sign = holding_flags(group)
        practical = holding_flags(group, PRACTICAL_EFFECT)
        for prediction, effect_column in effect_for.items():
            effect = group[effect_column]
            rows.append(
                {
                    "ja_semantics": ja_semantics,
                    "region": region,
                    "prediction": prediction,
                    "share_sign_holds": sign[prediction].mean(),
                    "share_practically_holds": practical[prediction].mean(),
                    "effect_column": effect_column,
                    "effect_median": effect.median(),
                    "effect_q05": effect.quantile(0.05),
                    "effect_q95": effect.quantile(0.95),
                    "n_samples": len(group),
                }
            )
    return pd.DataFrame(rows)


def sensitivity(samples: pd.DataFrame, n_bins: int = 5) -> pd.DataFrame:
    rows = []
    core = samples[(samples[list(GAIN_COLUMNS)] > 0).all(axis=1)]
    for ja_semantics, group in core.groupby("ja_semantics"):
        flags = holding_flags(group)
        for parameter in SAMPLING_RANGES:
            bins = pd.qcut(group[parameter], n_bins, labels=False, duplicates="drop")
            for bin_index, members in group.groupby(bins).groups.items():
                for prediction in ("P1_mention_raises_goal", "P3_both", "P5_trust", "P5_adoption"):
                    rows.append(
                        {
                            "ja_semantics": ja_semantics,
                            "parameter": parameter,
                            "bin": int(bin_index),
                            "bin_mid": group.loc[members, parameter].median(),
                            "prediction": prediction,
                            "share_sign_holds": flags.loc[members, prediction].mean(),
                        }
                    )
    return pd.DataFrame(rows)


def run_one_d_sweeps() -> pd.DataFrame:
    rows = []
    for ja_semantics in m.JA_SEMANTICS:
        base = m.Params(ja_semantics=ja_semantics)
        for parameter, grid in ONE_D_GRIDS.items():
            for value in grid:
                params = replace(base, **{parameter: float(value)})
                rows.append(
                    {"ja_semantics": ja_semantics, "parameter": parameter, "value": float(value)}
                    | m.predictions(params)
                )
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-samples", type=int, default=5000, help="random samples per ja semantics")
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_samples < 100:
        parser.error("--n-samples must be at least 100 for quintile sensitivity bins")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(exist_ok=True)

    samples = run_random_sweep(args.n_samples, args.seed)
    samples.to_csv(RESULTS_DIR / "sweep_samples.csv.gz", index=False)
    summary = summarise(samples)
    summary.to_csv(RESULTS_DIR / "sweep_summary.csv", index=False)
    sensitivity(samples).to_csv(RESULTS_DIR / "sweep_sensitivity.csv", index=False)
    run_one_d_sweeps().to_csv(RESULTS_DIR / "sweep_1d.csv", index=False)

    logger.info("%s", summary.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
