"""Scratch prototype for Route B: theories of ja's standing condition as switches on v4.

Monkeypatches commitment_v4.standing_warrant / response_policy_all with a global THEORY.
Not part of the repo; used to fill the theory x phenomenon table of B_theory.md.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, replace

import numpy as np

sys.path.insert(0, "/Users/heningwang/Documents/GitHub/RSAcm/modeling/mentalist_cg")
import commitment_v4 as v4  # noqa: E402
import phenomena_v4 as ph  # noqa: E402

X = v4.X
_ORIG_WARRANT = v4.standing_warrant
_ORIG_RESP = v4.response_policy_all


@dataclass(frozen=True)
class ActiveContext(v4.Context):
    neg_active: float = 0.0  # T3: has not-p been put on the table (e.g. H just asserted it)?
    access: float | None = None  # T5: evidence accessibility; None -> 1 - disputability


THEORY = {"ja": "T2"}


def knows(x: np.ndarray) -> np.ndarray:
    """Degree to which H already knows p: credence above indifference (T1/T4 'p in CG')."""
    return np.maximum(2.0 * x - 1.0, 0.0)


def ja_warrant(params: v4.Params, ctx: v4.Context) -> np.ndarray:
    t, d = THEORY["ja"], params.disputability
    if t == "T0":  # no standing (box lexicon for ja only)
        return np.zeros_like(X)
    if t in ("T1", "T4"):  # p already in CG / already H's commitment: d plays no role
        return 1.0 - knows(X)
    if t == "T2":  # Lindner/Zimmermann/Jacobs: H shares p or has no reason to doubt (v4)
        return d * (1.0 - X)
    if t == "T3":  # weak: not-p not on the table; only an activated not-p warrants a challenge
        return getattr(ctx, "neg_active", 0.0) * (1.0 - X)
    if t == "T5":  # K&K 2012: normally any rational agent seeking p finds p out
        acc = getattr(ctx, "access", None)
        acc = 1.0 - d if acc is None else acc
        return (1.0 - acc) * (1.0 - knows(X))
    if t == "T6":  # Gutzmann use-conditional: same violation as T2, but no challenge move
        return d * (1.0 - X)
    raise ValueError(t)


def standing_warrant(params, ctx, utt):
    if params.standing and utt == v4.JA:
        return ja_warrant(params, ctx)
    return _ORIG_WARRANT(params, ctx, utt)


def response_policy_all(params, ctx, utt):
    out = _ORIG_RESP(params, ctx, utt)
    if THEORY["ja"] == "T6" and utt == v4.JA and params.standing:
        # expressive content cannot be challenged: renormalise over accept / Nein
        util = np.stack([np.zeros_like(X), v4.content_warrant() - params.response_cost])
        z = params.response_alpha * util
        e = np.exp(z - z.max(axis=0, keepdims=True))
        e = e / e.sum(axis=0, keepdims=True)
        out = np.stack([e[0], e[1], np.zeros_like(X)])
    return out


v4.standing_warrant = standing_warrant
v4.response_policy_all = response_policy_all

STRANGER = ActiveContext(local_mean=0.6, acceptance=0.75)
LOW, NEW, HIGH = 1, 4, 8


def resp(p, ctx, utt, xh, name):
    return float(v4.response_policy(p, ctx, utt, xh)[v4.RESPONSES.index(name)])


# ------------------------------------------------ extra phenomena for Route B

def woher_gradient(p):
    """Woher rate for a hearer-new H rises with disputability (R1/R2 graded)."""
    lo = resp(replace(p, disputability=0.2), STRANGER, v4.JA, NEW, "challenge_standing")
    hi = resp(replace(p, disputability=0.8), STRANGER, v4.JA, NEW, "challenge_standing")
    return hi - lo


def nein_flat_in_d(p):
    """'Nein' rate does not depend on disputability (margin: -|difference| + small tol)."""
    lo = resp(replace(p, disputability=0.2), STRANGER, v4.JA, NEW, "challenge_content")
    hi = resp(replace(p, disputability=0.8), STRANGER, v4.JA, NEW, "challenge_content")
    return 0.02 - abs(hi - lo)


def ja_share_vs_bare(p, ctx, xs, o):
    s1 = v4.speaker(p, ctx)[:, xs, :, o].mean(axis=-1)
    return float(s1[v4.JA] / (s1[v4.JA] + s1[v4.BARE]))


def correction_context(p):
    """A familiar S who knows H doubts p (H just said not-p) avoids ja relative to bare."""
    fam = replace(STRANGER, familiarity=20.0)
    cor = replace(fam, neg_active=1.0)
    return ja_share_vs_bare(p, fam, HIGH, NEW) - ja_share_vs_bare(p, cor, HIGH, LOW)


def hearer_new_production(p):
    """A stranger S uses ja to a hearer-new H for undisputable p at least as readily as for disputable p."""
    lo = ja_share_vs_bare(replace(p, disputability=0.05), STRANGER, HIGH, NEW)
    hi = ja_share_vs_bare(replace(p, disputability=0.8), STRANGER, HIGH, NEW)
    return lo - hi


def access_dissociation(p):
    """Accessible evidence (perceivable p) at fixed high disputability lowers Woher (only T5)."""
    q = replace(p, disputability=0.8)
    a0 = resp(q, replace(STRANGER, access=0.1), v4.JA, NEW, "challenge_standing")
    a1 = resp(q, replace(STRANGER, access=0.9), v4.JA, NEW, "challenge_standing")
    return a0 - a1


EXTRA = {
    "W1": ("Woher rises with disputability", woher_gradient),
    "W2": ("Nein flat in disputability", nein_flat_in_d),
    "K1": ("correction context lowers ja", correction_context),
    "K2": ("hearer-new ja easier when undisputable", hearer_new_production),
    "K3": ("evidence access lowers Woher at fixed d", access_dissociation),
}


def evaluate_all(p):
    out = ph.evaluate(p)
    out.update({k: f(p) for k, (_, f) in EXTRA.items()})
    return out


SKIP = {"E1a", "E1b"}  # public-record simulations: slow and not ja-specific


def evaluate_fast(p):
    out = {x.uid: x.margin(p) for x in ph.PHENOMENA if x.uid not in SKIP}
    out.update({k: f(p) for k, (_, f) in EXTRA.items()})
    return out


CG = {"incl": {}, "ment": {"accountability": False}, "noinf": {"infer_speaker": False}}

if __name__ == "__main__":
    import time
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rng = np.random.default_rng(7)
    draws = [ph.sample_params(rng) for _ in range(n)]
    theories = ["T0", "T1", "T2", "T3", "T5", "T6"]
    rows = {}
    t0 = time.time()
    for cg, sw in CG.items():
        for t in theories:
            THEORY["ja"] = t
            hits = None
            for d in draws:
                m = evaluate_fast(replace(d, **sw))
                hits = {k: 0 for k in m} if hits is None else hits
                for k, v in m.items():
                    hits[k] += v > ph.TOL
            rows[(cg, t)] = {k: h / n for k, h in hits.items()}
            print(cg, t, f"{time.time()-t0:.0f}s", flush=True)
    keys = list(rows[("incl", "T2")])
    import csv
    with open(sys.argv[2] if len(sys.argv) > 2 else "theory_table.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["uid", *[f"{c}_{t}" for (c, t) in rows]])
        for k in keys:
            w.writerow([k, *[f"{rows[r][k]:.2f}" for r in rows]])
    print("done")
