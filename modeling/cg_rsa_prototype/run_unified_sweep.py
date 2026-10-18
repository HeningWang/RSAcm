"""Which regimes of the unified model reproduce the published patterns T1-T4?

Scans the plane of (threshold_nai - threshold_ai) x leak. For each cell, nuisance
parameters are drawn at random and the share of draws meeting each target
(criteria fixed in unified_model.targets_met) is recorded.
Writes to results/unified/:
  plane.csv          share meeting each target and all targets, per cell
  plane_effects.csv  median target statistics per cell
  regime_corners.csv targets at the four regime corners (default nuisance parameters)
  calibrated.csv     per nuisance draw: the threshold gap at which ja and bek yield equal
                     inferred goal (own data), and the remaining targets at that gap
  calibrated_summary.csv  shares and medians over draws, per leak value

Usage:
  uv run --with-requirements requirements.txt python run_unified_sweep.py [--n-draws 200] [--n-calibration 1000] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

import unified_model as m

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "unified"

# (low, high, log-scale)
NUISANCE_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 20.0, True),
    "prior_community": (0.1, 0.8, False),
    "prior_q_private": (0.2, 0.8, False),
    "hearer_knows_if_community": (0.5, 0.95, False),
    "hearer_knows_if_private": (0.01, 0.4, False),
    "speaker_misses_hearer": (0.01, 0.3, False),
    "speaker_assumes_if_community": (0.05, 0.6, False),
    "speaker_assumes_if_private": (0.001, 0.1, False),
    "credence_null": (0.3, 0.7, False),
    "credence_bare": (0.6, 0.95, False),
    "credence_presup": (0.6, 0.99, False),
    "credence_ja": (0.6, 0.99, False),
    "credence_bek": (0.6, 0.99, False),
    "credence_implicate": (0.5, 0.9, False),
    "cost_bare": (0.0, 0.5, False),
    "cost_presup": (0.0, 0.5, False),
    "cost_ja": (0.0, 0.5, False),
    "cost_bek": (0.0, 0.5, False),
    "cost_implicate": (0.0, 0.5, False),
    "eps_truth": (0.001, 0.05, True),
    "eps_felicity": (0.02, 0.5, True),
    "lie_weight": (0.05, 1.0, False),
    "scrutiny_slope": (4.0, 20.0, True),
    "threshold_ai": (-0.5, 0.0, False),
    "eps_literal": (0.005, 0.1, True),
    "challenge_slope": (2.0, 20.0, True),
    "challenge_cost_ai": (0.1, 0.5, False),
    "belief_rate": (0.3, 1.0, False),
}
NAI_COST_SURPLUS = (0.1, 0.6)
THRESHOLD_GAPS = np.linspace(-0.2, 1.0, 13)
LEAKS = np.linspace(0.0, 1.0, 11)
TARGETS = ("T1_thoma", "T2_mazzarella", "T3_giunta", "T4_own_data")
STATISTICS = (
    "t1_presup_advantage_new", "t1_interaction", "t2_trust_presup_minus_bare",
    "t2_trust_implicate_minus_said", "t3_detection_gap_reliable", "t3_gap_shrinks_unreliable",
    "t4_goal_ja_minus_bek", "t4_belief_ja_minus_bek",
)
CORNERS = {
    "vigilance": {"threshold_nai": -0.2, "leak": 0.0},
    "backdoor": {"threshold_nai": 0.6, "leak": 0.7},
    "scrutiny_only": {"threshold_nai": 0.4, "leak": 0.0},
    "leak_only": {"threshold_nai": -0.2, "leak": 0.7},
}

logger = logging.getLogger("unified_sweep")


def _uniform(rng: np.random.Generator, low: float, high: float, log_scale: bool = False) -> float:
    if log_scale:
        return float(np.exp(rng.uniform(np.log(low), np.log(high))))
    return float(rng.uniform(low, high))


def sample_nuisance(rng: np.random.Generator) -> dict[str, float]:
    values = {name: _uniform(rng, *spec) for name, spec in NUISANCE_RANGES.items()}
    values["challenge_cost_nai"] = values["challenge_cost_ai"] + _uniform(rng, *NAI_COST_SURPLUS)
    return values


def run_plane(n_draws: int, seed: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    rng = np.random.default_rng(seed)
    draws = [sample_nuisance(rng) for _ in range(n_draws)]
    share_rows, effect_rows = [], []
    for gap in THRESHOLD_GAPS:
        for leak in LEAKS:
            met, stats = [], []
            for nuisance in draws:
                params = m.Params(
                    **{**nuisance, "threshold_nai": nuisance["threshold_ai"] + float(gap), "leak": float(leak)}
                )
                t = m.targets(params)
                stats.append([t[k] for k in STATISTICS])
                met.append([m.targets_met(t)[k] for k in TARGETS])
            met_arr, stats_arr = np.array(met), np.array(stats)
            cell = {"threshold_gap": float(gap), "leak": float(leak)}
            share_rows.append(
                cell | {k: float(met_arr[:, i].mean()) for i, k in enumerate(TARGETS)}
                | {"all_targets": float(met_arr.all(axis=1).mean())}
            )
            effect_rows.append(cell | {k: float(np.median(stats_arr[:, i])) for i, k in enumerate(STATISTICS)})
    return pd.DataFrame(share_rows), pd.DataFrame(effect_rows)


CALIBRATION_BOUNDS = (-0.5, 1.5)
CALIBRATION_LEAKS = (0.0, 0.25, 0.5, 0.75, 1.0)


def _goal_difference(nuisance: dict[str, float], gap: float) -> float:
    params = m.Params(**{**nuisance, "threshold_nai": nuisance["threshold_ai"] + gap})
    return m.targets(params)["t4_goal_ja_minus_bek"]


def equal_goal_gap(nuisance: dict[str, float], tol: float = 1e-4) -> float | None:
    """Threshold gap at which ja and bek yield equal inferred goal (bisection); None if no root.

    The goal statistic does not depend on leak, so the gap is calibrated once per draw.
    """
    low, high = CALIBRATION_BOUNDS
    f_low, f_high = _goal_difference(nuisance, low), _goal_difference(nuisance, high)
    if np.sign(f_low) == np.sign(f_high):
        return None
    while high - low > tol:
        mid = 0.5 * (low + high)
        f_mid = _goal_difference(nuisance, mid)
        if np.sign(f_mid) == np.sign(f_low):
            low, f_low = mid, f_mid
        else:
            high = mid
    return 0.5 * (low + high)


def run_calibration(n_draws: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for draw in range(n_draws):
        nuisance = sample_nuisance(rng)
        gap = equal_goal_gap(nuisance)
        if gap is None:
            rows.append({"draw": draw, "calibrated": False})
            continue
        for leak in CALIBRATION_LEAKS:
            params = m.Params(**{**nuisance, "threshold_nai": nuisance["threshold_ai"] + gap, "leak": leak})
            t = m.targets(params)
            omega = m.scrutiny(params, m.DISCUSSANT)
            rows.append(
                {"draw": draw, "calibrated": True, "threshold_gap": gap, "leak": leak,
                 "omega_ai": omega["ai"], "omega_nai": omega["nai"]}
                | t | m.targets_met(t)
            )
    return pd.DataFrame(rows)


def summarise_calibration(calibrated: pd.DataFrame) -> pd.DataFrame:
    n_total = calibrated["draw"].nunique()
    solved = calibrated[calibrated["calibrated"]]
    rows = []
    for leak, group in solved.groupby("leak"):
        rows.append({
            "leak": leak,
            "share_draws_with_equal_goal_solution": group["draw"].nunique() / n_total,
            "median_threshold_gap": group["threshold_gap"].median(),
            "share_gap_positive": (group["threshold_gap"] > 0).mean(),
            "median_omega_ai": group["omega_ai"].median(),
            "median_omega_nai": group["omega_nai"].median(),
            "share_T1_thoma": group["T1_thoma"].mean(),
            "share_T2_mazzarella": group["T2_mazzarella"].mean(),
            "share_T3_giunta": group["T3_giunta"].mean(),
            "share_adoption_ja_gt_bek": (group["t4_belief_ja_minus_bek"] > 0).mean(),
            "median_adoption_ja_minus_bek": group["t4_belief_ja_minus_bek"].median(),
            "share_all": (group["T1_thoma"] & group["T2_mazzarella"] & group["T3_giunta"]
                          & (group["t4_belief_ja_minus_bek"] > 0)).mean(),
        })
    return pd.DataFrame(rows)


def regime_corners() -> pd.DataFrame:
    rows = []
    for name, values in CORNERS.items():
        t = m.targets(m.Params(**values))
        rows.append({"regime": name, **values, **t, **m.targets_met(t)})
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-draws", type=int, default=200)
    parser.add_argument("--n-calibration", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_draws < 1 or args.n_calibration < 1:
        parser.error("--n-draws must be positive")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    corners = regime_corners()
    corners.to_csv(RESULTS_DIR / "regime_corners.csv", index=False)
    shares, effects = run_plane(args.n_draws, args.seed)
    shares.to_csv(RESULTS_DIR / "plane.csv", index=False)
    effects.to_csv(RESULTS_DIR / "plane_effects.csv", index=False)
    calibrated = run_calibration(args.n_calibration, args.seed + 1)
    calibrated.to_csv(RESULTS_DIR / "calibrated.csv", index=False)
    calibration_summary = summarise_calibration(calibrated)
    calibration_summary.to_csv(RESULTS_DIR / "calibrated_summary.csv", index=False)
    logger.info("Calibrated to equal goal (own data):\n%s", calibration_summary.round(3).T.to_string())

    logger.info("All targets met (rows: threshold gap, cols: leak):\n%s",
                shares.pivot(index="threshold_gap", columns="leak", values="all_targets").round(2).to_string())
    for target in TARGETS:
        logger.info("\n%s:\n%s", target,
                    shares.pivot(index="threshold_gap", columns="leak", values=target).round(2).iloc[:, ::2].to_string())


if __name__ == "__main__":
    main()
