"""Model comparison for the principled model (principled_model.py).

For each variant and literal credence rho_0, nuisance parameters are drawn at
random (shared across variants, so comparisons are paired) and the share of
draws reproducing each target is recorded.
Writes to results/principled/:
  samples.csv.gz   draws x variants x rho_0 with target statistics
  comparison.csv   share of draws meeting each target, per variant and rho_0

Usage:
  uv run --with-requirements requirements.txt python run_principled_sweep.py [--n-draws 300] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

import principled_model as m

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "principled"

NUISANCE_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 15.0, True),
    "consensus_mean": (0.2, 0.7, False),
    "consensus_concentration": (2.0, 10.0, True),
    "truth_baseline": (0.1, 0.5, False),
    "speaker_error": (0.02, 0.25, False),
    "theta_weak": (0.15, 0.45, False),
    "theta_bek": (0.65, 0.9, False),
    "theta_many": (0.4, 0.65, False),
    "prior_strong_lexicon": (0.2, 0.8, False),
    "eps_sincerity": (0.005, 0.1, True),
    "cost_bare": (0.0, 0.4, False),
    "cost_ja": (0.0, 0.4, False),
    "cost_bek": (0.0, 0.4, False),
    "cost_many": (0.0, 0.4, False),
    "memory_accuracy": (0.6, 0.9, False),
}
LITERAL_CREDENCES = (1.0, 0.8, 0.5)
TARGETS = ("T1_thoma", "T2_mazzarella", "T3_giunta", "T4_own_data", "crossover")

logger = logging.getLogger("principled_sweep")


def sample_nuisance(rng: np.random.Generator) -> dict[str, float]:
    values = {}
    for name, (low, high, log_scale) in NUISANCE_RANGES.items():
        values[name] = float(np.exp(rng.uniform(np.log(low), np.log(high))) if log_scale
                             else rng.uniform(low, high))
    return values


def run(n_draws: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for draw in range(n_draws):
        nuisance = sample_nuisance(rng)
        for rho in LITERAL_CREDENCES:
            for variant in m.VARIANTS:
                t = m.targets(m.Params(variant=variant, literal_credence=rho, **nuisance))
                rows.append({"draw": draw, "variant": variant, "literal_credence": rho, **nuisance}
                            | t | m.targets_met(t))
    return pd.DataFrame(rows)


def compare(samples: pd.DataFrame) -> pd.DataFrame:
    grouped = samples.groupby(["literal_credence", "variant"])
    shares = grouped[list(TARGETS)].mean()
    shares["T1_to_T4"] = grouped.apply(lambda g: g[list(TARGETS[:4])].all(axis=1).mean())
    medians = grouped[["t4_goal_ja_minus_bek", "t4_belief_ja_minus_bek", "t1_presup_advantage_new",
                       "t2_trust_presup_minus_bare", "crossover_knower_bek_minus_ja"]].median()
    return shares.join(medians.add_prefix("median_")).reset_index()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-draws", type=int, default=300)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_draws < 1:
        parser.error("--n-draws must be positive")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    samples = run(args.n_draws, args.seed)
    samples.to_csv(RESULTS_DIR / "samples.csv.gz", index=False)
    comparison = compare(samples)
    comparison.to_csv(RESULTS_DIR / "comparison.csv", index=False)
    logger.info("%s", comparison.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
