"""Lesion study for commitment RSA v4: which ingredient each phenomenon needs.

Variants switch off one theory component each (Geurts 2024 views of the CG):
  inclusive    full model
  mentalist    no accountability: no liability, correction or blame
  no_infer     H takes u at face value (commitments without belief inference)
  no_standing  box lexicon: markers commit to content only
  box          all three off: shared propositions only
Writes results/ablation_v4.csv (share of random parameter settings deriving each phenomenon).
"""

from __future__ import annotations

import csv
from dataclasses import replace
from pathlib import Path

import numpy as np

import phenomena_v4 as ph

VARIANTS = {
    "inclusive": {},
    "mentalist": {"accountability": False},
    "no_infer": {"infer_speaker": False},
    "no_standing": {"standing": False},
    "box": {"accountability": False, "infer_speaker": False, "standing": False},
}
N_DRAWS = 100
SEED = 3
OUT = Path(__file__).parent / "results" / "ablation_v4.csv"


def run(n: int = N_DRAWS, seed: int = SEED) -> dict[str, dict[str, float]]:
    rng = np.random.default_rng(seed)
    draws = [ph.sample_params(rng) for _ in range(n)]
    out = {}
    for name, switches in VARIANTS.items():
        hits = {p.uid: 0 for p in ph.PHENOMENA}
        for d in draws:
            for uid, margin in ph.evaluate(replace(d, **switches)).items():
                hits[uid] += margin > ph.TOL
        out[name] = {uid: h / n for uid, h in hits.items()}
    return out


def write(result: dict[str, dict[str, float]], path: Path = OUT) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["uid", "name", "source", *VARIANTS])
        for p in ph.PHENOMENA:
            w.writerow([p.uid, p.name, p.source, *(f"{result[v][p.uid]:.2f}" for v in VARIANTS)])


if __name__ == "__main__":
    res = run()
    write(res)
    print("uid  " + " ".join(f"{v:>11}" for v in VARIANTS))
    for p in ph.PHENOMENA:
        print(f"{p.uid:4} " + " ".join(f"{res[v][p.uid]:11.0%}" for v in VARIANTS))
