"""Parameter sweeps for the CG-as-distribution model (cg_update_model.py, candidate phenomenon 1).

Writes to results/cg_update/:
  default_conditions.csv  predicted naturalness / CG inference / community inference
                          per utterance x prior x QUD at the default parameters
  sweep_samples.csv.gz    random parameter draws with signed prediction effects
  sweep_summary.csv       share of draws in which each prediction holds
  sweep_1d.csv            one-parameter sweeps around the defaults

Usage:
  uv run --with-requirements requirements.txt python run_cg_update_sweep.py [--n-samples 3000] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

import cg_update_model as m

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "cg_update"

# (low, high, log-scale)
SAMPLING_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 20.0, True),
    "eps": (0.005, 0.3, True),
    "prior_p": (0.2, 0.8, False),
    "l0_community": (0.05, 0.6, False),
    "act_if_p": (0.6, 0.95, False),
    "act_if_not_p": (0.05, 0.5, False),
    "salience_null": (0.0, 0.8, False),
    "cost_bare": (0.0, 1.0, False),
    "cost_ja": (0.0, 1.0, False),
    "cost_bek": (0.0, 1.0, False),
    "community_low": (0.05, 0.4, False),
    "community_high": (0.6, 0.95, False),
    "cg_mean_if_community": (0.55, 0.9, False),
    "cg_mean_if_private": (0.1, 0.45, False),
    "cg_concentration": (2.0, 20.0, True),
}

ONE_D_GRIDS: dict[str, np.ndarray] = {
    "alpha": np.geomspace(1.0, 20.0, 20),
    "eps": np.geomspace(0.005, 0.3, 20),
    "salience_null": np.linspace(0.0, 0.9, 19),
    "cg_concentration": np.geomspace(2.0, 20.0, 20),
    "l0_community": np.linspace(0.05, 0.6, 20),
}

CEILING = 0.9  # a categorical presupposition would put ja's CG inference at ceiling
PRACTICAL_EFFECT = 0.01

logger = logging.getLogger("cg_update_sweep")


def default_conditions(params: m.Params) -> pd.DataFrame:
    rows = []
    for (prior, qud), summary in m.all_conditions(params).items():
        for measure, values in summary.items():
            for u, value in zip(m.UTTERANCES, values):
                rows.append(
                    {"prior": prior, "qud": qud, "measure": measure, "utterance": u, "value": float(value)}
                )
    return pd.DataFrame(rows)


def sample_values(rng: np.random.Generator) -> dict[str, float]:
    values = {}
    for name, (low, high, log_scale) in SAMPLING_RANGES.items():
        draw = np.exp(rng.uniform(np.log(low), np.log(high))) if log_scale else rng.uniform(low, high)
        values[name] = float(draw)
    return values


def run_random_sweep(n_samples: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for draw in range(n_samples):
        values = sample_values(rng)
        rows.append({"draw": draw, **values} | m.predictions(m.Params(**values)))
    return pd.DataFrame(rows)


def holding_flags(d: pd.DataFrame, threshold: float = 0.0) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "G1_prior_effect_on_ja_cg": d["g1_prior_effect_ja_cg"] > threshold,
            "G1_graded_not_ceiling": (d["g1_prior_effect_ja_cg"] > threshold)
            & (d["g1_ja_cg_low_prior"] < CEILING),
            "G2_ja_more_natural_as_reason": d["g2_qud_effect_ja_naturalness"] > threshold,
            "G3_qud_penalty_larger_for_ja": d["g3_qud_penalty_ja_minus_bek"] > threshold,
            "G4_ja_cg_higher_as_reason": d["g4_qud_effect_ja_cg"] > threshold,
            "G4_ja_cg_lower_as_reason": d["g4_qud_effect_ja_cg"] < -threshold,
            "G5_anti_presupposition": d["g5_anti_presupposition_high"] > threshold,
            "G5_stronger_under_high_prior": d["g5_anti_presupposition_interaction"] > threshold,
            "G6_dyadic_ja_gt_bek": d["g6_dyadic_ja_minus_bek"] > threshold,
            "G6_community_bek_gt_ja": d["g6_community_bek_minus_ja"] > threshold,
        }
    )


EFFECT_FOR = {
    "G1_prior_effect_on_ja_cg": "g1_prior_effect_ja_cg",
    "G1_graded_not_ceiling": "g1_ja_cg_low_prior",
    "G2_ja_more_natural_as_reason": "g2_qud_effect_ja_naturalness",
    "G3_qud_penalty_larger_for_ja": "g3_qud_penalty_ja_minus_bek",
    "G4_ja_cg_higher_as_reason": "g4_qud_effect_ja_cg",
    "G4_ja_cg_lower_as_reason": "g4_qud_effect_ja_cg",
    "G5_anti_presupposition": "g5_anti_presupposition_high",
    "G5_stronger_under_high_prior": "g5_anti_presupposition_interaction",
    "G6_dyadic_ja_gt_bek": "g6_dyadic_ja_minus_bek",
    "G6_community_bek_gt_ja": "g6_community_bek_minus_ja",
}


def summarise(samples: pd.DataFrame) -> pd.DataFrame:
    sign = holding_flags(samples)
    practical = holding_flags(samples, PRACTICAL_EFFECT)
    rows = []
    for prediction, column in EFFECT_FOR.items():
        rows.append(
            {
                "prediction": prediction,
                "share_holds": sign[prediction].mean(),
                "share_practically_holds": practical[prediction].mean(),
                "effect_column": column,
                "effect_median": samples[column].median(),
                "effect_q05": samples[column].quantile(0.05),
                "effect_q95": samples[column].quantile(0.95),
                "n_samples": len(samples),
            }
        )
    return pd.DataFrame(rows)


def run_one_d_sweeps() -> pd.DataFrame:
    base = m.Params()
    rows = []
    for parameter, grid in ONE_D_GRIDS.items():
        for value in grid:
            rows.append(
                {"parameter": parameter, "value": float(value)}
                | m.predictions(replace(base, **{parameter: float(value)}))
            )
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-samples", type=int, default=3000)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_samples < 1:
        parser.error("--n-samples must be positive")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    default_conditions(m.Params()).to_csv(RESULTS_DIR / "default_conditions.csv", index=False)
    samples = run_random_sweep(args.n_samples, args.seed)
    samples.to_csv(RESULTS_DIR / "sweep_samples.csv.gz", index=False)
    summary = summarise(samples)
    summary.to_csv(RESULTS_DIR / "sweep_summary.csv", index=False)
    run_one_d_sweeps().to_csv(RESULTS_DIR / "sweep_1d.csv", index=False)
    logger.info("%s", summary.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
