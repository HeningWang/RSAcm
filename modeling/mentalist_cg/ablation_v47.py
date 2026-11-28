"""Lexicon variants of ja and the alignment lesion, on the v4.5 main model. Writes results/ablation_v47.csv.

Theory route (RQ4): ja's standing condition as stated by each analysis (ja_condition):
  ours        S is committed to 'H would accept p without dispute' (v4.4 acceptance basis)
  doubt       Lindner 1991; Zimmermann 2011: 'H has no reason to doubt p'
  cg          Kaufmann & Kaufmann 2012: 'p is already in the common ground'
  expressive  Doering 2016; Gutzmann 2015: a use-condition S is sincere about, not answerable for
Alignment lesion: is redundancy (P6, P7) carried by commitments or by the alignment term, which
belongs to the reasoning layer (S wants H to read S's presumption about H)?

Declared before the run (2026-11-28):
  without alignment, P6 and P7 fall below 20% in both inclusive and normative;
  cg loses news ja (R2 < 30%) and the correction context (R5 < 30%), since a hearer who has
  just denied p holds own evidence and so cannot say p was not shared;
  doubt keeps R2 and R5 within 10 points of ours;
  expressive keeps 'Woher?' (R1 >= 90%); the rest of expressive is exploratory.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab

MAIN = {"evidence_sharpens": True, "presumption": "acceptance"}
NORM = {**MAIN, "hearer_model": "record"}
VARIANTS = {
    "ours": MAIN,
    "ours_no_align": {**MAIN, "cg_alignment": 0.0},
    "normative": NORM,
    "norm_no_align": {**NORM, "cg_alignment": 0.0},
    "doubt": {**MAIN, "ja_condition": "doubt"},
    "cg": {**MAIN, "ja_condition": "cg"},
    "expressive": {**MAIN, "ja_condition": "expressive"},
}
OUT = Path(__file__).parent / "results" / "ablation_v47.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>13}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:13.0%}" for v in VARIANTS))
