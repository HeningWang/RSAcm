"""Cross-validation protocol for framework v1 (modeling/framework_design.md, Section 5).

Nuisance parameters are drawn at random (shared across variants). For each
variant, the development-consistent region is the set of draws reproducing D1
(own comprehension data; lenient) or D1-D4 (strict). Held-out phenomena are
evaluated inside each region and across all draws (as a base rate).
Writes to results/protocol/:
  samples.csv.gz    draws x variants with all phenomenon statistics
  heldout.csv       held-out success rates by variant and region

Usage:
  uv run --with-requirements requirements.txt python run_protocol.py [--n-draws 400] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

import landscape_model as m
import phenomena as ph

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "protocol"

NUISANCE_RANGES: dict[str, tuple[float, float, bool]] = {
    "alpha": (1.0, 12.0, True),
    "consensus_mean": (0.3, 0.7, False),
    "consensus_concentration": (2.0, 10.0, True),
    "truth_baseline": (0.1, 0.5, False),
    "prior_strong_evidence": (0.4, 0.8, False),
    "eps_strong": (0.01, 0.1, False),
    "eps_weak": (0.15, 0.35, False),
    "theta_weak": (0.15, 0.45, False),
    "theta_bek": (0.65, 0.9, False),
    "theta_many": (0.4, 0.65, False),
    "prior_strong_lexicon": (0.2, 0.8, False),
    "rho_strong": (0.4, 0.8, False),
    "rho_weak": (0.1, 0.4, False),
    "eps_sincerity": (0.005, 0.1, True),
    "cost_bare": (0.0, 0.4, False),
    "cost_ja": (0.0, 0.4, False),
    "cost_bek": (0.0, 0.4, False),
    "cost_many": (0.0, 0.4, False),
    "cost_sviw": (0.0, 0.4, False),
    "memory_accuracy": (0.6, 0.9, False),
}
DEV = tuple(f"{name}.met" for name in ph.DEVELOPMENT)
HELD = ("H8_production.met", "H8_production.met_goal", "H8_production.met_consensus",
        "H8_production.met_attenuation", "H9_sviw_goal.met", "H5_bare_redundancy.met",
        "H7_consensus_messaging.met", "H1_wh_answer.met", "H4_supporting_unit.met",
        "H3_rejection_target.met", "N2_bek_deniable.met", "H2_perceivable_vs_news.met",
        "H6_manipulative_use.met")

logger = logging.getLogger("protocol")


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
        for variant in m.VARIANTS:
            rows.append({"draw": draw, "variant": variant, **nuisance}
                        | ph.evaluate(m.Params(variant=variant, **nuisance)))
    return pd.DataFrame(rows)


def held_out_rates(samples: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for variant, group in samples.groupby("variant"):
        regions = {
            "all draws": np.ones(len(group), dtype=bool),
            "D1 consistent": group["D1_own_comprehension.met"].to_numpy(dtype=bool),
            "D1-D4 consistent": group[list(DEV)].all(axis=1).to_numpy(),
        }
        for region, mask in regions.items():
            sub = group[mask]
            rows.append({"variant": variant, "region": region, "n": int(mask.sum())}
                        | {key.replace(".met", "").replace("H8_production.met_", "H8_"): sub[key].mean()
                           for key in HELD} | {f"dev_{k.split('_')[0]}": sub[k].mean() for k in DEV})
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-draws", type=int, default=400)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.n_draws < 1:
        parser.error("--n-draws must be positive")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    samples = run(args.n_draws, args.seed)
    samples.to_csv(RESULTS_DIR / "samples.csv.gz", index=False)
    rates = held_out_rates(samples)
    rates.to_csv(RESULTS_DIR / "heldout.csv", index=False)
    logger.info("%s", rates.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
