"""Fair 'neither' baseline for the poster. Writes results/ablation_lean_v4.csv.

The container variant switches off four components (belief about L, commitments, ja's standing
object, the listener's inference about S). As a baseline for "neither beliefs nor commitments" it
removes more than the two components in question. This run adds 'neither': only the belief about L
and the commitments are off; the standing object and speaker inference stay, as in every other view.

Declared before the run (2026-11-29):
  1. With commitments off the liability is zero, so the liability basis has no effect: on every
     phenomenon in ablation_lean.csv, 'neither' here equals the 'neither' column there (same seed).
  2. Hence R1 and C2 >= 95%, and R5, P9a, P2, P3, E3, A1 = 0%.
  3. P10c: no directional prediction.
"""

from __future__ import annotations

import csv
import logging
from pathlib import Path

import numpy as np

import ablation_lean as al
import phenomena_v43 as ph

OUT = Path(__file__).parent / "results" / "ablation_lean_v4.csv"
al.LEAN = {"neither": {"liability_basis": "violation", "hearer_model": "record", "accountability": False}}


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
    for q in ph.PHENOMENA:
        logging.info(f"{q.uid:5} " + " ".join(f"{res[c][q.uid]:6.0%}" for c in cols))


if __name__ == "__main__":
    main()
