"""RQ2, what ja gains: P10 on the lean core with the d-free liability. Writes results/ablation_lean_v3.csv.

P10a  an informed listener who doubts p (x_L = .15, own evidence) says Nein less often to ja than to bare;
P10b  that listener's credence after its own response is higher after ja than after bare;
P10c  facing a friend whose record shows doubt (o = .15), a speaker with a persuasion goal (g = 1)
      chooses ja over bare more than a speaker with an accuracy goal (g = 0).

Declared before the run (2026-11-29):
  P10a, P10b: >= 95% in every variant with a standing object for ja (violation inclusive, mentalist,
    normative, expressive, cg) and 0% in the container. Both follow from the response model alone
    (Woher? is a further option that keeps p), so they do not separate the views of common ground.
  P10c: the speaker-side test. No directional prediction for the inclusive model: the gain of P10b
    competes with the liability 1 - x_L, which is high for a doubting friend. Mentalist (no liability)
    >= 70%. If inclusive >= 50%, the answer to RQ2 is yes on both sides; if it is low while mentalist
    is high, ja's gain is real for the listener but the commitment makes it too costly to use.
"""

from __future__ import annotations

import csv
import logging
from pathlib import Path

import numpy as np

import ablation_lean as al
import phenomena_v43 as ph

OUT = Path(__file__).parent / "results" / "ablation_lean_v3.csv"
VIOL = {"liability_basis": "violation"}
al.LEAN = {
    "inclusive": VIOL,
    "mentalist": {**VIOL, "accountability": False},
    "normative": {**VIOL, "hearer_model": "record"},
    "container": {**VIOL, "hearer_model": "record", "accountability": False, "standing": False, "infer_speaker": False},
    "lex_expressive": {"ja_condition": "expressive"},
    "lex_cg": {**VIOL, "ja_condition": "cg"},
}


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ph.PHENOMENA = tuple(q for q in ph.PHENOMENA if q.uid.startswith("P10"))
    rng = np.random.default_rng(al.SEED)
    draws = [ph.sample_params(rng) for _ in range(al.N)]
    res = al.run_lean(draws)
    cols = list(res)
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["uid", "name", *cols])
        for q in ph.PHENOMENA:
            w.writerow([q.uid, q.name, *(f"{res[c][q.uid]:.2f}" for c in cols)])
    logging.info("uid   " + " ".join(f"{c[:12]:>12}" for c in cols))
    for q in ph.PHENOMENA:
        logging.info(f"{q.uid:5} " + " ".join(f"{res[c][q.uid]:12.0%}" for c in cols))


if __name__ == "__main__":
    main()
