"""Grosz's Mate-Tee example as phenomenon P9, at the item's rated world knowledge. Writes results/ablation_v49.csv.

R5 tested the question/assertion contrast only for undisputable p (d = .05) and encoded the question
as a record of acceptance. P9 uses the taste item itself: d = .90, known = .40, listener acceptance
.50, public acceptance .45 (pre-pilot, non-blind ratings), a familiar listener, a question as a
neutral record (x = .45) and the contrary assertion as a record at x = .05.
  P9a  ja after the question beats ja after the contrary assertion.
  P9b  ja after the question beats the suite's infelicitous case (R5: d = .05, contrary assertion).

Declared before the run (2026-11-28), informed by the diagnosis in v43_results §11, so this is a
check of that diagnosis rather than a blind test:
  ours, doubt, normative, cg   P9a <= 30%, P9b <= 20%: the disputability term (or, for cg, the
                               missing evidence) makes ja costly whatever the record says.
  expressive                   P9a >= 50% (the use-condition tracks the listener's belief), P9b <= 20%.
  mentalist                    P9a and P9b >= 50%: without commitments d carries no liability for ja.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab
import ablation_v46 as m46
import ablation_v47 as m47

VARIANTS = {**m47.VARIANTS, "mentalist": m46.VARIANTS["mentalist"]}
OUT = Path(__file__).parent / "results" / "ablation_v49.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.ph.PHENOMENA = tuple(p for p in ab.ph.PHENOMENA if p.uid.startswith("P9"))
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>13}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:13.0%}" for v in VARIANTS))
