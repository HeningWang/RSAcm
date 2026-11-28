"""Four-model comparison for commitment RSA v4.6: what common ground has to contain for ja.

Each variant implements one position in the common-ground debate (Geurts 2024, 2019) on the
v4.5 main model (evidence state, sharpening, acceptance presumption):
  inclusive   graded beliefs about the other and commitments (the main model)
  mentalist   graded beliefs only: no liability, correction or blame (accountability off)
  normative   commitments only: S places H where the public record puts H (hearer_model="record")
  neither     both removed
  container   neither, plus no standing objects and no inference about the speaker (box)

Declared before the run (2026-11-28), relative to inclusive:
  normative loses P1 (false consensus: < 20%), which needs S's own credence as evidence about H;
  normative keeps the standing and accountability patterns (R1, R3, R4, A1-A3) within 10 points;
  normative keeps P2 (the group position is on the record) and R5 (H's denial is on the record);
  mentalist loses A1, A2 and E3 as in v4 (<= 10%).
Phenomena that both lesions keep are not evidence for either component.
Writes results/ablation_v46.csv.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab

MAIN = {"evidence_sharpens": True, "presumption": "acceptance"}
NO_BELIEF = {"hearer_model": "record"}
NO_COMMIT = {"accountability": False}
VARIANTS = {
    "inclusive": MAIN,
    "mentalist": {**MAIN, **NO_COMMIT},
    "normative": {**MAIN, **NO_BELIEF},
    "neither": {**MAIN, **NO_BELIEF, **NO_COMMIT},
    "container": {**MAIN, **NO_BELIEF, **NO_COMMIT, "standing": False, "infer_speaker": False},
}
OUT = Path(__file__).parent / "results" / "ablation_v46.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>10}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:10.0%}" for v in VARIANTS))
