"""Lesion study for commitment RSA v4.4 (evidence sharpens credence). Writes results/ablation_v44.csv.

v4.4 = v4.3 + evidence_sharpens: an uninformed hearer's credence sits on the group mean, own
evidence spreads it, and ja's standing doubt is d (1 - (e + (1 - e)(1 - d)) x). v4.3 and v4 columns: results/ablation_v43.csv.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab

VARIANTS = {
    "v4.4": {"evidence_sharpens": True},
    "v4.4_no_align": {"evidence_sharpens": True, "cg_alignment": 0.0},
    "v4.4_mentalist": {"evidence_sharpens": True, "accountability": False},
}
OUT = Path(__file__).parent / "results" / "ablation_v44.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>16}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:16.0%}" for v in VARIANTS))
