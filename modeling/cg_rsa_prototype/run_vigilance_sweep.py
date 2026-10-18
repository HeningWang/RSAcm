"""Discriminating-prediction sweeps for the backdoor/vigilance model (vigilance_model.py).

Each nuisance draw is evaluated under both regimes (paired) and both statuses of
bekanntlich's consensus claim. A second sweep scans the (omega_nai x leak) plane.
Writes to results/vigilance/:
  regime_samples.csv.gz  paired draws with signed prediction effects
  regime_summary.csv     sign shares and medians per regime, plus paired discrimination
  plane.csv              D1 and D3 over the (omega_nai, leak) plane (median and sign share)

Usage:
  uv run --with-requirements requirements.txt python run_vigilance_sweep.py [--n-samples 3000] [--n-plane 300]
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

import vigilance_model as m

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "vigilance"

# (low, high, log-scale)
NUISANCE_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 20.0, True),
    "prior_community": (0.1, 0.8, False),
    "prior_p_private": (0.2, 0.8, False),
    "hearer_knows_if_community": (0.5, 0.95, False),
    "hearer_knows_if_private": (0.01, 0.4, False),
    "speaker_misses_hearer": (0.01, 0.3, False),
    "speaker_assumes_if_community": (0.05, 0.6, False),
    "speaker_assumes_if_private": (0.001, 0.1, False),
    "credence_null": (0.3, 0.7, False),
    "credence_bare": (0.6, 0.95, False),
    "credence_ja": (0.6, 0.99, False),
    "credence_bek": (0.6, 0.99, False),
    "cost_bare": (0.0, 1.0, False),
    "cost_ja": (0.0, 1.0, False),
    "cost_bek": (0.0, 1.0, False),
    "eps_truth": (0.001, 0.1, True),
    "eps_nai": (0.01, 0.5, True),
    "lie_weight": (0.05, 1.0, False),
    "eps_literal": (0.005, 0.1, True),
    "challenge_slope": (2.0, 20.0, True),
    "challenge_cost_ai": (0.1, 0.5, False),
    "belief_rate": (0.3, 1.0, False),
}
# Both camps accept that not-at-issue content is costlier to challenge (claims C2/C3).
NAI_COST_SURPLUS = (0.1, 0.6)
NEUTRAL_RANGE = (0.05, 0.3)
ADVOCATE_RANGE = (0.6, 0.9)

PREDICTIONS = (
    "d1_ja_minus_bare",
    "d2_gap_change_advocate",
    "d3_accept_minus_belief_ja",
    "d4_challenge_ja_minus_bek",
    "observed_gap_ja_minus_bek",
    "trust_ja_minus_bare",
)
PLANE_GRID = np.linspace(0.0, 1.0, 11)

logger = logging.getLogger("vigilance_sweep")


def _uniform(rng: np.random.Generator, low: float, high: float, log_scale: bool = False) -> float:
    if log_scale:
        return float(np.exp(rng.uniform(np.log(low), np.log(high))))
    return float(rng.uniform(low, high))


def sample_nuisance(rng: np.random.Generator) -> tuple[dict[str, float], float, float]:
    values = {name: _uniform(rng, *spec) for name, spec in NUISANCE_RANGES.items()}
    values["challenge_cost_nai"] = values["challenge_cost_ai"] + _uniform(rng, *NAI_COST_SURPLUS)
    return values, _uniform(rng, *NEUTRAL_RANGE), _uniform(rng, *ADVOCATE_RANGE)


def sample_regime(rng: np.random.Generator, regime: str) -> dict[str, float]:
    omega_ai = _uniform(rng, 0.8, 1.0)
    if regime == "backdoor":
        return {"omega_ai": omega_ai, "omega_nai": _uniform(rng, 0.0, 0.2), "leak": _uniform(rng, 0.3, 1.0)}
    if regime == "vigilance":
        return {"omega_ai": omega_ai, "omega_nai": omega_ai, "leak": _uniform(rng, 0.0, 0.05)}
    raise ValueError(f"unknown regime {regime!r}")


def run_regime_sweep(n_samples: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for draw in range(n_samples):
        nuisance, neutral, advocate = sample_nuisance(rng)
        for regime in ("backdoor", "vigilance"):
            regime_values = sample_regime(rng, regime)
            for bek_layer in m.BEK_LAYERS:
                params = m.Params(bek_layer=bek_layer, **nuisance, **regime_values)
                rows.append(
                    {"draw": draw, "regime": regime, "bek_layer": bek_layer,
                     "neutral": neutral, "advocate": advocate, **nuisance, **regime_values}
                    | m.predictions(params, neutral=neutral, advocate=advocate)
                )
    return pd.DataFrame(rows)


def summarise(samples: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (bek_layer, regime), group in samples.groupby(["bek_layer", "regime"]):
        for prediction in PREDICTIONS:
            values = group[prediction]
            rows.append({
                "bek_layer": bek_layer, "regime": regime, "prediction": prediction,
                "share_positive": (values > 0).mean(),
                "median": values.median(), "q05": values.quantile(0.05), "q95": values.quantile(0.95),
            })
    summary = pd.DataFrame(rows)
    # Paired discrimination: share of nuisance draws in which backdoor > vigilance
    paired = samples.pivot_table(index=["draw", "bek_layer"], columns="regime", values=list(PREDICTIONS))
    discrimination = []
    for bek_layer in m.BEK_LAYERS:
        sub = paired.xs(bek_layer, level="bek_layer")
        for prediction in PREDICTIONS:
            difference = sub[(prediction, "backdoor")] - sub[(prediction, "vigilance")]
            discrimination.append({
                "bek_layer": bek_layer, "regime": "backdoor_minus_vigilance", "prediction": prediction,
                "share_positive": (difference > 0).mean(), "median": difference.median(),
                "q05": difference.quantile(0.05), "q95": difference.quantile(0.95),
            })
    return pd.concat([summary, pd.DataFrame(discrimination)], ignore_index=True)


def run_plane(n_draws: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    nuisance_draws = [sample_nuisance(rng) for _ in range(n_draws)]
    rows = []
    for omega_nai in PLANE_GRID:
        for leak in PLANE_GRID:
            d1, d3 = [], []
            for nuisance, neutral, advocate in nuisance_draws:
                params = m.Params(omega_ai=1.0, omega_nai=float(omega_nai), leak=float(leak), **nuisance)
                preds = m.predictions(params, neutral=neutral, advocate=advocate)
                d1.append(preds["d1_ja_minus_bare"])
                d3.append(preds["d3_accept_minus_belief_ja"])
            d1, d3 = np.array(d1), np.array(d3)
            rows.append({
                "omega_nai": float(omega_nai), "leak": float(leak),
                "d1_median": float(np.median(d1)), "d1_share_positive": float((d1 > 0).mean()),
                "d3_median": float(np.median(d3)),
            })
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-samples", type=int, default=3000)
    parser.add_argument("--n-plane", type=int, default=300)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_samples < 1 or args.n_plane < 1:
        parser.error("sample sizes must be positive")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    samples = run_regime_sweep(args.n_samples, args.seed)
    samples.to_csv(RESULTS_DIR / "regime_samples.csv.gz", index=False)
    summary = summarise(samples)
    summary.to_csv(RESULTS_DIR / "regime_summary.csv", index=False)
    plane = run_plane(args.n_plane, args.seed + 1)
    plane.to_csv(RESULTS_DIR / "plane.csv", index=False)
    logger.info("%s", summary.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
