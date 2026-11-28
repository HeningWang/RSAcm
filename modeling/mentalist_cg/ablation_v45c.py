"""Lesion check for v4.5c: alignment scored as squared error of H's estimate of k_S.

Declared before the run (2026-11-27): with presumption = acceptance, squared-error alignment
lifts P2 to >= 60% and keeps P6 >= 70%.
Writes results/ablation_v45c.csv.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab

ACCEPT = {"evidence_sharpens": True, "presumption": "acceptance"}
VARIANTS = {"v4.5_accept": ACCEPT, "v4.5c_accept_squared": {**ACCEPT, "alignment_form": "squared"}}
OUT = Path(__file__).parent / "results" / "ablation_v45c.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>20}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:20.0%}" for v in VARIANTS))
