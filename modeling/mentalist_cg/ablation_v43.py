"""Lesion study for commitment RSA v4.3. Writes results/ablation_v43.csv.

Variants: full v4.3; each extension removed; v4 (both removed); and the v4 lesions applied
to v4.3 (mentalist, no_infer, no_standing, box).
"""

from __future__ import annotations

import csv
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np

import phenomena_v43 as ph

VARIANTS = {
    "v4.3": {},
    "no_align": {"cg_alignment": 0.0},
    "no_evid": {"evidence_state": False},
    "v4": {"cg_alignment": 0.0, "evidence_state": False},
    "mentalist": {"accountability": False},
    "no_infer": {"infer_speaker": False},
    "no_standing": {"standing": False},
    "box": {"accountability": False, "infer_speaker": False, "standing": False},
}
N_DRAWS = 100
SEED = 3
OUT = Path(__file__).parent / "results" / "ablation_v43.csv"


def run(n: int = N_DRAWS, seed: int = SEED) -> dict[str, dict[str, float]]:
    rng = np.random.default_rng(seed)
    draws = [ph.sample_params(rng) for _ in range(n)]
    out = {}
    for name, switches in VARIANTS.items():
        hits = {p.uid: 0 for p in ph.PHENOMENA}
        for d in draws:
            for uid, margin in ph.evaluate(replace(d, **switches)).items():
                hits[uid] += margin > ph.ph4.TOL
        out[name] = {uid: h / n for uid, h in hits.items()}
        logging.info("%s done", name)
    return out


def write(result: dict[str, dict[str, float]], path: Path = OUT) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["uid", "name", "source", *VARIANTS])
        for p in ph.PHENOMENA:
            w.writerow([p.uid, p.name, p.source, *(f"{result[v][p.uid]:.2f}" for v in VARIANTS)])


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    res = run()
    write(res)
    logging.info("uid  " + " ".join(f"{v:>11}" for v in VARIANTS))
    for p in ph.PHENOMENA:
        logging.info(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:11.0%}" for v in VARIANTS))
