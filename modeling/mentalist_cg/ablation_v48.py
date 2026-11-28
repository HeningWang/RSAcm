"""Four models of common ground with the self-anchoring diagnostic P8. Writes results/ablation_v48.csv.

P8: for a stranger, ja's share among committed assertions, ja / (ja + bare), rises with S's own
credence. Content commitment is equal for ja and bare, so P8 isolates S's own credence as evidence
about H (the epistemic self-anchor of the dissertation's Chapter 6). P1 (§7) did not isolate it.

Declared before the run (2026-11-28): P8 holds in inclusive and mentalist (>= 70%) and fails in
normative and neither (<= 20%), where S's view of H does not depend on S's credence.
"""

from __future__ import annotations

import logging
from pathlib import Path

import ablation_v43 as ab
import ablation_v46 as m

VARIANTS = {k: v for k, v in m.VARIANTS.items() if k != "container"}
OUT = Path(__file__).parent / "results" / "ablation_v48.csv"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = VARIANTS
    res = ab.run()
    ab.write(res, OUT)
    logging.info("uid  " + " ".join(f"{v:>10}" for v in VARIANTS))
    for p in ab.ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:10.0%}" for v in VARIANTS))
