"""Lesion check for v4.5b: H's prior over S's world-knowledge level centred on the group mean.

Declared before the run (2026-11-27): with presumption = acceptance, the group-centred prior
lifts P2 to >= 60% while P3/E3/P6/P7 stay within 10 points of v4.5 acceptance.
Writes results/ablation_v45b.csv.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab

ACCEPT = {"evidence_sharpens": True, "presumption": "acceptance"}
VARIANTS = {"v4.5_accept": ACCEPT, "v4.5b_accept_group": {**ACCEPT, "presumption_prior": "group"}}
OUT = Path(__file__).parent / "results" / "ablation_v45b.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>20}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:20.0%}" for v in VARIANTS))
