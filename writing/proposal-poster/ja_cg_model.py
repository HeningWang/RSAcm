"""Prototype: ja as a bet on accommodation into common ground (CG).

CG = what both share; mentalist: mutual belief, normative: mutual commitment.
After the speaker's move, the speaker's own belief and commitment are public, so every level of
mutual belief above "the listener believes p" is supplied by the move itself. What remains:
  belief part:     does the listener believe p?        (private -> estimated from proxies)
  commitment part: has the listener committed to not-p? (public record)
P(accommodate ja p) = E_S[b_L]^[beliefs] * [no commitment to not-p]^[commitments]
P(accommodate bek p) = pi (community acceptance)
Speaker: U(ja) = g - c (1 - P_acc), U(bek) likewise, U(bare) = -k - a[settled], U(sviw) = -k + eta;
S(u) ~ exp(lam (U(u) - cost(u))).
"""
from __future__ import annotations

import numpy as np

from ja_prototype import listener_posterior
from ja_bet_model import GRID

P = dict(k=1.0, a=1.0, c=3.0, lam=3.0, kappa=6.0, hedge=0.3, marker_cost=0.2)
FULL = dict(bet=True, belief=True, commitment=True, self=True, public=True)


def dist(sc, comp, P=P):
    pi_h, n0 = (sc["pi"], sc["n0"]) if comp["public"] else (0.5, 1.0)
    post = listener_posterior(pi_h, n0, P["kappa"], sc["b_s"] if comp["self"] else None, sc["e"], sc["m"])
    belief_part = float((post * GRID).sum()) if comp["belief"] else 1.0
    commit_part = (0.0 if sc["said_not_p"] else 1.0) if comp["commitment"] else 1.0
    acc_ja = 1.0 if sc["settled"] else belief_part * commit_part
    acc_bek = 1.0 if sc["settled"] else (pi_h if comp["belief"] else 1.0)
    g = sc["g"]
    if comp["bet"]:
        U = {"bare": -P["k"] - P["a"] * sc["settled"], "ja": g - P["c"] * (1 - acc_ja) - P["marker_cost"],
             "bek": g - P["c"] * (1 - acc_bek) - P["marker_cost"], "sviw": -P["k"] + P["hedge"] - P["marker_cost"]}
    else:
        U = {"bare": 0.0, "ja": -P["marker_cost"], "bek": -P["marker_cost"], "sviw": -P["marker_cost"]}
    z = np.array(list(U.values())) * P["lam"]
    p = np.exp(z - z.max()); p /= p.sum()
    return dict(zip(U, p))


BASE = dict(settled=False, said_not_p=0, pi=0.6, n0=10.0, b_s=0.8, e=0.5, m=0.0, g=0.5)
sc = lambda **kw: {**BASE, **kw}


def effects(comp):
    """Size of each target effect (positive = target present)."""
    d = dist(sc(settled=True, e=0.85, m=10), comp)
    t1 = d["ja"] - d["bare"]
    t2 = dist(sc(e=0.85, m=10), comp)["ja"] - dist(sc(e=0.25, m=10), comp)["ja"]
    qa = dist(sc(pi=0.5, n0=10.0), comp)["ja"]; aa = dist(sc(pi=0.5, n0=10.0, said_not_p=1, e=0.3, m=4), comp)["ja"]
    t3 = 1 - aa / qa if qa > 0 else 0.0           # share of ja lost after an assertion (1 = ruled out)
    sh = lambda d: (d["ja"] + d["bek"]) / (d["ja"] + d["bek"] + d["sviw"])
    t4 = sh(dist(sc(g=1.5), comp)) - sh(dist(sc(g=0.2), comp))
    d = dist(sc(pi=0.5, n0=1.0, b_s=0.9), comp)
    t5 = d["ja"] - d["bek"]
    s2 = lambda d: d["ja"] + d["bek"]
    t6 = s2(dist(sc(pi=0.85, n0=30.0), comp)) - s2(dist(sc(pi=0.5, n0=30.0), comp))
    return [t1, t2, t3, t4, t5, t6]


TARGETS = ["(1) shared p takes ja", "(2) doubt blocks news", "(3) assertion rules ja out",
           "interest raises ja/bek", "subjective p: ja > bek", "division lowers ja/bek"]
ABLATION = ["bet", "belief", "commitment", "bet", "self", "public"]
ABL_LABEL = {"bet": "no bet", "belief": "no belief (normative)", "commitment": "no commitment (mentalist)",
             "self": "no self-sampling", "public": "no public state"}

if __name__ == "__main__":
    full = effects(FULL)
    for t, a, f in zip(TARGETS, ABLATION, full):
        ab = effects({**FULL, a: False})[TARGETS.index(t)]
        print(f"{t:30s} full {f:+.2f}   {ABL_LABEL[a]:26s} {ab:+.2f}")
    print("\nall ablations x targets:")
    for a in ["bet", "belief", "commitment", "self", "public"]:
        print(f"{ABL_LABEL[a]:26s}", " ".join(f"{x:+.2f}" for x in effects({**FULL, a: False})))
