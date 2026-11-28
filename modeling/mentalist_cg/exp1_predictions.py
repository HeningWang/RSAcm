"""Experiment 1 (RQ1) predictions on the lean core: the listener's belief x its last turn. Writes
results/exp1_predictions.csv.

A narrator reveals L's belief: a sharp private signal o (familiarity 20) at .85 (believes p) or .15
(doubts p). L's last turn is on record separately (record_source "stated"): asserted not-p (stated .05)
or committed to nothing (asked whether p / said nothing; the model does not distinguish the two).
Speaker x_S = .85, averaged over goals; generic proposition m = .6, pi = .6, d = .5, known = .5;
100 sampled settings (seed 3), d-free liability.

Expected from the theory (written before the run, exploratory): mentalist follows the belief only;
normative follows the turn only; inclusive drops ja when either the belief or the turn is against p.
"""

from __future__ import annotations

import csv
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np

import ablation_lean as al
import lean_core as lc
import phenomena_v43 as ph

OUT = Path(__file__).parent / "results" / "exp1_predictions.csv"
VIOL = {"liability_basis": "violation", "disputability": 0.5}
VIEWS = {"inclusive": VIOL, "mentalist": {**VIOL, "accountability": False}, "normative": {**VIOL, "hearer_model": "record"}}
BELIEF = {"believes p": 8, "doubts p": 1}
TURN = {"asserted not-p": 0.05, "asked / nothing": None}
HIGH = 8


def cell(p: lc.Params, o: int, stated: float | None) -> tuple[float, float]:
    ctx = lc.Context(local_mean=0.6, acceptance=0.6, familiarity=20.0, known=0.5, stated=stated, record_source="stated")
    s = lc.speaker(p, ctx)[:, HIGH, :, o].mean(axis=1)
    return float(s[lc.JA]), float(s[lc.JA] / (s[lc.JA] + s[lc.BARE]))


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    rng = np.random.default_rng(al.SEED)
    draws = [al.to_lean(ph.sample_params(rng)) for _ in range(al.N)]
    rows = []
    for view, sw in VIEWS.items():
        for b, o in BELIEF.items():
            for t, st in TURN.items():
                vals = np.array([cell(replace(d, **sw), o, st) for d in draws])
                rows.append((view, b, t, *vals.mean(axis=0)))
                logging.info(f"{view:10s} {b:11s} {t:16s} P(ja) {vals[:, 0].mean():.2f}  ja/(ja+bare) {vals[:, 1].mean():.2f}")
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["view", "belief", "turn", "p_ja", "ja_share"])
        w.writerows([(*r[:3], f"{r[3]:.3f}", f"{r[4]:.3f}") for r in rows])


if __name__ == "__main__":
    main()
