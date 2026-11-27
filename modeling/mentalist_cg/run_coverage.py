"""Prototype-level evaluation: share of parameter space in which each theory covers each use case.

The same random parameter draws are used for all four theories. Writes
results/coverage/draws.csv (one row per draw x theory) and summary.csv.

Usage: python run_coverage.py [--draws 400] [--seed 1] [--factorial]
"""

from __future__ import annotations

import argparse
import csv
import logging
from dataclasses import asdict, replace
from pathlib import Path

import numpy as np

import commitment_model as cm
import use_cases as uc

OUT = Path(__file__).parent / "results" / "coverage"
RANGES: dict[str, tuple[float, float]] = {
    "alpha": (1.0, 6.0),
    "truth_baseline": (0.1, 0.5),
    "eps": (0.01, 0.15),
    "memory_accuracy": (0.7, 0.98),
    "default_trust": (0.6, 0.95),
    "goal_sincere": (0.0, 1.0),
    "goal_strategic": (1.0, 3.0),
    "liability_sincere": (0.5, 5.0),
    "liability_strategic": (0.0, 1.0),
    "prior_sincere": (0.5, 0.95),
    "detect_world": (0.1, 0.6),
    "rejection_cost": (0.05, 0.6),
    "cost_bare": (0.0, 0.3),
    "cost_ja": (0.0, 0.3),
    "cost_bek": (0.0, 0.3),
    "cost_many": (0.0, 0.3),
}
OBSERVED = tuple(u.uid for u in uc.USE_CASES if u.status.startswith("observed"))


def sample_params(rng: np.random.Generator, n: int) -> list[cm.Params]:
    return [cm.Params(**{k: float(rng.uniform(lo, hi)) for k, (lo, hi) in RANGES.items()}) for _ in range(n)]


def model_space(factorial: bool) -> list[dict[str, object]]:
    """Model variants: CG theory, crossed (if factorial) with ja lexicon and self-sampling."""
    lexica = tuple(cm.JA_LEXICA) if factorial else ("strong",)
    sampling = (True, False) if factorial else (True,)
    return [
        {"theory": t, "ja_lexicon": lx, "self_sampling": ss} for t in cm.THEORIES for lx in lexica for ss in sampling
    ]


def model_name(spec: dict[str, object]) -> str:
    return f"{spec['theory']}/{spec['ja_lexicon']}/{'ss' if spec['self_sampling'] else 'no-ss'}"


def run(n_draws: int, seed: int, factorial: bool = False) -> list[dict[str, object]]:
    rng = np.random.default_rng(seed)
    rows = []
    specs = model_space(factorial)
    for i, base in enumerate(sample_params(rng, n_draws)):
        for spec in specs:
            params = replace(base, **spec)
            margins = uc.evaluate(params)
            row = {k: v for k, v in asdict(params).items() if k != "alternatives"}
            rows.append({"draw": i, "model": model_name(spec), **row, **{f"m_{k}": v for k, v in margins.items()}})
    return rows


def summarize(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    out = []
    uids = [u.uid for u in uc.USE_CASES]
    for model in dict.fromkeys(r["model"] for r in rows):
        sub = [r for r in rows if r["model"] == model]
        passed = np.array([[r[f"m_{u}"] > uc.TOL for u in uids] for r in sub])
        obs = passed[:, [uids.index(u) for u in OBSERVED]]
        row: dict[str, object] = {"model": model, "draws": len(sub)}
        row.update({u: round(float(passed[:, j].mean()), 3) for j, u in enumerate(uids)})
        row["mean_covered"] = round(float(passed.sum(axis=1).mean()), 2)
        row["all_observed"] = round(float(obs.all(axis=1).mean()), 3)
        row["all"] = round(float(passed.all(axis=1).mean()), 3)
        out.append(row)
    return out


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--factorial", action="store_true", help="cross theories with ja lexicon and self-sampling")
    args = ap.parse_args()
    rows = run(args.draws, args.seed, args.factorial)
    summary = summarize(rows)
    tag = "factorial_" if args.factorial else ""
    write_csv(OUT / f"{tag}draws.csv", rows)
    write_csv(OUT / f"{tag}summary.csv", summary)
    for row in summary:
        logging.info(row)


if __name__ == "__main__":
    main()
