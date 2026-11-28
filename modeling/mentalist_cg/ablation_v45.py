"""Lesion study for commitment RSA v4.5 (endogenous presumption). Writes results/ablation_v45.csv.

v4.5 = v4.4 with the alignment target k_S taken from S's own beliefs instead of ctx.known:
"evidence" = E_S[e_H], "acceptance" = E_S[a(e_H, x_H)] (ja's standing condition).
Declared before the run (2026-11-27): evidence leaves P2 near v4.4 (~32%), since a stranger's
posterior over e_H ignores the group mean; acceptance brings P2/P3 back towards v4.4_no_align
(>= 60%) while P6/P7 stay >= 70%.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab

SHARP = {"evidence_sharpens": True}
VARIANTS = {
    "v4.4": SHARP,
    "v4.4_no_align": {**SHARP, "cg_alignment": 0.0},
    "v4.5_evidence": {**SHARP, "presumption": "evidence"},
    "v4.5_accept": {**SHARP, "presumption": "acceptance"},
    "v4.5_accept_mentalist": {**SHARP, "presumption": "acceptance", "accountability": False},
}
OUT = Path(__file__).parent / "results" / "ablation_v45.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>22}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:22.0%}" for v in VARIANTS))
