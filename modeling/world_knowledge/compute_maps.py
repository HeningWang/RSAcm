"""Prediction maps for the running example: how often each account lets a confident speaker choose ja.

For each account (ja's standing condition, `ja_condition`) and each point of the world-knowledge
plane (known x disputability), we sample the shared reasoning parameters and record r, ja's share
among the two committed assertions without a hedge, r = S(ja) / (S(ja) + S(bare)), for a speaker
with x_S = .85, averaged over goals. Two listener contexts:
  open      a stranger who has said nothing (signal uninformative)
  denied    a familiar listener whose record shows a low belief in p (o = .15; listener asserted not-p)
The items rated in results/ratings_*.csv are evaluated at their own (known, d, m, pi).
Outputs: results/maps.csv, results/item_predictions.csv.

Exploratory: no declared prediction; this lays out the running example.
"""

from __future__ import annotations

import argparse
import csv
import logging
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "mentalist_cg"))
import commitment_v4 as v4  # noqa: E402
import phenomena_v43 as ph  # noqa: E402

MAIN = {"evidence_sharpens": True, "presumption": "acceptance"}
ACCOUNTS = ("acceptance", "doubt", "cg", "expressive")
GRID = np.round(np.linspace(0.05, 0.95, 7), 3)
XS_HIGH = 8  # x_S = .85
DENIED_O = 1  # signal at x = .15
MAP_M, MAP_PI = 0.6, 0.6


def ja_share(params: v4.Params, ctx: v4.Context, context: str) -> float:
    s = v4.speaker(params, ctx)[:, XS_HIGH]  # (U, g, o)
    s = s.mean(axis=2) if context == "open" else s[:, :, DENIED_O]
    s = s.mean(axis=1)
    return float(s[v4.JA] / (s[v4.JA] + s[v4.BARE]))


def context_for(kind: str, known: float, m: float, pi: float) -> v4.Context:
    fam = 0.0 if kind == "open" else 20.0
    return v4.Context(local_mean=m, acceptance=pi, familiarity=fam, known=known)


def evaluate(draws, known: float, d: float, m: float, pi: float) -> dict[tuple[str, str], tuple[float, float]]:
    out = {}
    for acc in ACCOUNTS:
        for kind in ("open", "denied"):
            ctx = context_for(kind, known, m, pi)
            vals = [ja_share(replace(p, **MAIN, ja_condition=acc, disputability=d), ctx, kind) for p in draws]
            out[(acc, kind)] = (float(np.mean(vals)), float(np.std(vals)))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=40)
    ap.add_argument("--ratings", default="results/ratings_prepilot_session.csv")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    rng = np.random.default_rng(3)
    draws = [ph.sample_params(rng) for _ in range(args.draws)]
    out = HERE / "results"

    with (out / "maps.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["account", "context", "known", "disputability", "r_mean", "r_sd"])
        for known in GRID:
            for d in GRID:
                for (acc, kind), (mu, sd) in evaluate(draws, known, d, MAP_M, MAP_PI).items():
                    w.writerow([acc, kind, known, d, f"{mu:.4f}", f"{sd:.4f}"])
            logging.info(f"known={known} done")

    with open(HERE / args.ratings) as fh:
        items = list(csv.DictReader(fh))
    with (out / "item_predictions.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "account", "context", "r_mean", "r_sd"])
        for it in items:
            res = evaluate(draws, float(it["known"]), float(it["disputability"]),
                           float(it["listener_acceptance"]), float(it["public_acceptance"]))
            for (acc, kind), (mu, sd) in res.items():
                w.writerow([it["id"], acc, kind, f"{mu:.4f}", f"{sd:.4f}"])
            logging.info(f"{it['id']} done")


if __name__ == "__main__":
    main()
