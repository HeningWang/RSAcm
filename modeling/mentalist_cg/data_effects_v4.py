"""N4: the qualitative effects of Exp 1-2 as signed margins, and how robustly v4 derives them.

Effects (signs from the Bayesian analyses on the poster):
  Exp 1 (comprehension, listener drawn from the community; 'agree' / 'disagree' contexts)
    G1 goal: ja > sviw          G2 goal: bek > sviw        G3 goal: |bek - ja| small (< .03)
    A1 adoption: bek < ja       A2 adoption: lower when the group disagrees
  Exp 2 (production, speaker drawn from the community)
    S1 strong goal lowers sviw  S2 strong goal raises bek when the group agrees
    S3 that bek shift is larger when the group agrees than when it disagrees
Writes results/data_effects_v4.csv.
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

import commitment_v4 as v4
import phenomena_v4 as ph

AGREE = v4.Context(local_mean=0.8, acceptance=0.75)
DISAGREE = v4.Context(local_mean=0.3, acceptance=0.75)
SMALL = 0.03
OUT = Path(__file__).parent / "results" / "data_effects_v4.csv"


def _listener(p: v4.Params, utt: int, key: str) -> float:
    return 0.5 * (ph._avg(p, AGREE, utt, key) + ph._avg(p, DISAGREE, utt, key))


def _choice(p: v4.Params, ctx: v4.Context, utt: int, g: int) -> float:
    """Share of utt among the three markers (the experiment's options)."""
    shares = np.array([ph._share(p, ctx, u, None, g=g) for u in (v4.SVIW, v4.JA, v4.BEK)])
    return float(shares[(v4.SVIW, v4.JA, v4.BEK).index(utt)] / shares.sum())


def effects(p: v4.Params) -> dict[str, float]:
    g_sviw, g_ja, g_bek = (_listener(p, u, "E[g]") for u in (v4.SVIW, v4.JA, v4.BEK))
    a_ja, a_bek = (_listener(p, u, "adopt") for u in (v4.JA, v4.BEK))
    adopt_agree = np.mean([ph._avg(p, AGREE, u, "adopt") for u in (v4.SVIW, v4.JA, v4.BEK)])
    adopt_dis = np.mean([ph._avg(p, DISAGREE, u, "adopt") for u in (v4.SVIW, v4.JA, v4.BEK)])
    bek_shift = {c: _choice(p, ctx, v4.BEK, -1) - _choice(p, ctx, v4.BEK, 0) for c, ctx in (("agree", AGREE), ("dis", DISAGREE))}
    sviw_shift = np.mean([_choice(p, ctx, v4.SVIW, 0) - _choice(p, ctx, v4.SVIW, -1) for ctx in (AGREE, DISAGREE)])
    return {
        "G1": g_ja - g_sviw,
        "G2": g_bek - g_sviw,
        "G3": SMALL - abs(g_bek - g_ja),
        "A1": a_ja - a_bek,
        "A2": adopt_agree - adopt_dis,
        "S1": float(sviw_shift),
        "S2": bek_shift["agree"],
        "S3": bek_shift["agree"] - bek_shift["dis"],
    }


def run(n: int = 100, seed: int = 5) -> tuple[dict[str, float], dict[str, float]]:
    default = effects(v4.Params())
    rng = np.random.default_rng(seed)
    hits = {k: 0 for k in default}
    for _ in range(n):
        for k, m in effects(ph.sample_params(rng)).items():
            hits[k] += m > ph.TOL
    return default, {k: h / n for k, h in hits.items()}


if __name__ == "__main__":
    default, share = run()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["effect", "default_margin", "share_derived"])
        for k in default:
            w.writerow([k, f"{default[k]:.4f}", f"{share[k]:.2f}"])
    for k in default:
        print(f"{k}: default {default[k]:+.3f}, derived in {share[k]:.0%}")
