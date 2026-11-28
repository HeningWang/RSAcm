"""Lean core with a d-free standing cost. Writes results/ablation_lean_v2.csv.

Motivation (v43_results §13): S's liability for ja's standing was lambda d E[1 - x_L], so ja was
almost free for undisputable p even right after L denied p, and P9b failed. The 'violation' basis
keeps L's grounds to challenge as before (d x non-acceptance: whether L bothers to say 'Woher?')
but makes S's liability the non-acceptance itself: ja lambda E[1 - x_L], bek lambda (1 - pi).
One rule for both markers; disputability acts only through L's responses.

Declared before the run (2026-11-28):
  1. Analytic identity: for ja alone the violation cost equals the expressive lexicon's cost, so
     the expressive column of §13 already shows ja-only; this run applies the rule to ja and bek.
  2. violation vs §13 expressive: within 10 points on every phenomenon except C3-C5 (bek's cost
     changes); R5 >= 95%, P9a >= 60%, P9b >= 80%.
  3. violation vs lean inclusive: P2, P3, E3, A1, A2 and R1-R4, R6 within 10 points.
  4. normative under violation keeps R5, P2, P3, A1, A2, E3 (>= 70%) and loses C5 (<= 20%):
     the §7 division of labour holds with the new cost.
"""

from __future__ import annotations

import csv
import logging
from pathlib import Path

import numpy as np

import ablation_lean as al
import phenomena_v43 as ph

OUT = Path(__file__).parent / "results" / "ablation_lean_v2.csv"
al.LEAN = {
    "inclusive": {},
    "lex_expressive": {"ja_condition": "expressive"},
    "violation": {"liability_basis": "violation"},
    "violation_normative": {"liability_basis": "violation", "hearer_model": "record"},
    "violation_mentalist": {"liability_basis": "violation", "accountability": False},
}


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    rng = np.random.default_rng(al.SEED)
    draws = [ph.sample_params(rng) for _ in range(al.N)]
    res = al.run_lean(draws)
    cols = list(res)
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["uid", "name", *cols])
        for q in ph.PHENOMENA:
            w.writerow([q.uid, q.name, *(f"{res[c][q.uid]:.2f}" for c in cols)])
    logging.info("uid  " + " ".join(f"{c[:12]:>12}" for c in cols))
    for q in ph.PHENOMENA:
        logging.info(f"{q.uid:4} " + " ".join(f"{res[c][q.uid]:12.0%}" for c in cols))


if __name__ == "__main__":
    main()
