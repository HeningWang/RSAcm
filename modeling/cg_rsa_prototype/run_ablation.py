"""Reasoning ablations for framework v2: which phenomena need pragmatic reasoning?

Same nuisance draws as run_protocol.py (same sampler and seed). Variants:
  full              the frozen v2 model
  literal_speaker   S1 replaced by a truthful speaker who minimises cost (no informativeness, no goal)
  literal_listener  L1 replaced by L0: fallible testimony, no inference about the speaker
A phenomenon whose statistic is constant across draws (e.g. inferred goal under a literal
listener) is flagged as not computable: the ablated model has no such inference.
Writes to results/ablation/:
  samples.csv.gz   draws x variants with all phenomenon statistics
  ablation.csv     success rates by variant (all draws), with the constant-statistic flags

The same machinery evaluates post-freeze reading variants of ja (--set readings, written to
results/readings/), e.g. the disjunctive reading ja_disjunctive.

Usage:
  uv run --with-requirements requirements.txt python run_ablation.py [--set ablations|readings] [--n-draws 400] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

import landscape_model as m
import phenomena as ph
from run_protocol import sample_nuisance

RESULTS_ROOT = Path(__file__).resolve().parent / "results"
VARIANT_SETS: dict[str, tuple[tuple[str, ...], str]] = {
    "ablations": (("full",) + m.ABLATIONS, "ablation"),
    "readings": (("full", "ja_strong_only") + m.READING_VARIANTS, "readings"),
}
PHENOMENA = tuple(ph.DEVELOPMENT) + tuple(ph.HELD_OUT)

logger = logging.getLogger("ablation")


def run(n_draws: int, seed: int, variants: tuple[str, ...]) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for draw in range(n_draws):
        nuisance = sample_nuisance(rng)
        for variant in variants:
            rows.append({"draw": draw, "variant": variant, **nuisance}
                        | ph.evaluate(m.Params(variant=variant, **nuisance)))
    return pd.DataFrame(rows)


def constant_statistics(group: pd.DataFrame, phenomenon: str) -> bool:
    """True if every non-criterion statistic of the phenomenon is constant across draws."""
    stats = [c for c in group.columns if c.startswith(f"{phenomenon}.") and not c.split(".")[1].startswith("met")]
    return all(group[c].std() < 1e-9 for c in stats)


def rates(samples: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for variant, group in samples.groupby("variant", sort=False):
        dev = group[[f"{name}.met" for name in ph.DEVELOPMENT]].all(axis=1)
        for name in PHENOMENA:
            rows.append({"variant": variant, "phenomenon": name,
                         "share_all": group[f"{name}.met"].mean(),
                         "share_dev_region": group.loc[dev, f"{name}.met"].mean() if dev.any() else np.nan,
                         "n_dev_region": int(dev.sum()),
                         "constant_statistic": constant_statistics(group, name)})
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-draws", type=int, default=400)
    parser.add_argument("--seed", type=int, default=2027)
    parser.add_argument("--set", choices=sorted(VARIANT_SETS), default="ablations")
    args = parser.parse_args()
    if args.n_draws < 2:
        parser.error("--n-draws must be at least 2")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    variants, subdir = VARIANT_SETS[args.set]
    out_dir = RESULTS_ROOT / subdir
    out_dir.mkdir(parents=True, exist_ok=True)
    samples = run(args.n_draws, args.seed, variants)
    samples.to_csv(out_dir / "samples.csv.gz", index=False)
    table = rates(samples)
    table.to_csv(out_dir / f"{subdir}.csv", index=False)
    for column in ("share_all", "share_dev_region"):
        wide = table.pivot(index="phenomenon", columns="variant", values=column).loc[list(PHENOMENA)]
        logger.info("%s\n%s", column, wide.round(2).to_string())
    logger.info("development-consistent region: %s", table.groupby("variant").n_dev_region.first().to_dict())


if __name__ == "__main__":
    main()
