"""Prototype for the poster target table (qualitative, in the style of Scontras & Tonhauser 2025, Table 3).

Three components, each can be switched off:
  bet        the speaker weighs the gain of presenting p as settled against the stake of a challenge
  belief     the listener objects out of private doubt (beta); off = normative view
  commitment the listener objects to avoid retracting a public statement (r); off = mentalist view
  self       the speaker's own belief counts as a sample of the community (self-sampling)
  public     the speaker uses the public state (community view, shared history)

Alternatives: bare p, ja p, bekanntlich p, soviel ich weiss p.
"""
from __future__ import annotations

import numpy as np

from ja_bet_model import GRID, _log_beta_pdf, sigma


def listener_posterior(pi_h, n0, kappa, b_s, e, m):
    """Posterior over the listener's belief; b_s=None drops the self-sample."""
    log_mu = _log_beta_pdf(GRID, np.full_like(GRID, pi_h * n0), np.full_like(GRID, (1 - pi_h) * n0))
    if b_s is not None:
        log_mu = log_mu + _log_beta_pdf(np.full_like(GRID, b_s), GRID * kappa, (1 - GRID) * kappa)
    w = np.exp(log_mu - log_mu.max()); w /= w.sum()
    lb = _log_beta_pdf(GRID[None, :], GRID[:, None] * kappa, (1 - GRID[:, None]) * kappa)
    prior = (w[:, None] * np.exp(lb - lb.max())).sum(0)
    post = prior * GRID ** (m * e) * (1 - GRID) ** (m * (1 - e))
    return post / post.sum()

PARAMS = dict(k=1.0, a=1.0, c=3.0, lam=3.0, beta=6.0, r=6.0, theta=3.0, kappa=6.0,
              hedge=0.3, marker_cost=0.2)
FULL = dict(bet=True, belief=True, commitment=True, self=True, public=True)


def speaker_dist(sc: dict, comp: dict, P: dict | None = None) -> dict:
    P = PARAMS if P is None else P
    pi_h, n0 = (sc["pi"], sc["n0"]) if comp["public"] else (0.5, 1.0)
    post = listener_posterior(pi_h, n0, P["kappa"], sc["b_s"] if comp["self"] else None, sc["e"], sc["m"])
    beta = P["beta"] if comp["belief"] else 0.0
    r = P["r"] if comp["commitment"] else 0.0
    if sc["settled"]:
        delta_ja = 0.0
    else:
        delta_ja = float((post * sigma(beta * (1 - GRID) + r * sc["said_not_p"] - P["theta"])).sum())
    pub_accept = pi_h if comp["public"] else 0.5
    delta_bek = 0.0 if sc["settled"] else float(sigma(P["beta"] * (1 - pub_accept) - P["theta"]))
    g = sc["g"]
    if comp["bet"]:
        U = {
            "bare": -P["k"] - P["a"] * sc["settled"],
            "ja": g - P["c"] * delta_ja - P["marker_cost"],
            "bek": g - P["c"] * delta_bek - P["marker_cost"],
            "sviw": -P["k"] + P["hedge"] - P["marker_cost"],
        }
    else:  # no bet: choice by cost only
        U = {"bare": 0.0, "ja": -P["marker_cost"], "bek": -P["marker_cost"], "sviw": -P["marker_cost"]}
    z = np.array(list(U.values())) * P["lam"]
    p = np.exp(z - z.max()); p /= p.sum()
    out = dict(zip(U.keys(), p))
    out["delta_ja"] = delta_ja
    return out


BASE = dict(settled=False, said_not_p=0, pi=0.6, n0=10.0, b_s=0.8, e=0.5, m=0.0, g=0.5)


def sc(**kw):
    return {**BASE, **kw}


def targets(comp: dict) -> dict:
    res = {}
    # T1 shared p: ja preferred over bare
    d = speaker_dist(sc(settled=True, e=0.85, m=10), comp)
    res["T1"] = d["ja"] > d["bare"]
    # T2 news: ja preferred when listener has no reason to doubt, dispreferred when listener doubts
    d_ok = speaker_dist(sc(e=0.85, m=10), comp)
    d_doubt = speaker_dist(sc(e=0.25, m=10), comp)
    res["T2"] = (d_ok["ja"] > d_ok["bare"]) and (d_doubt["ja"] < d_doubt["bare"])
    # T3 disputable p (taste): after a question (no evidence, uncertain) ja remains usable;
    #    after the listener asserted not-p (weak evidence of belief, but a public commitment) ja is ruled out
    d_q = speaker_dist(sc(pi=0.5, n0=10.0, e=0.5, m=0), comp)
    d_a = speaker_dist(sc(pi=0.5, n0=10.0, said_not_p=1, e=0.3, m=4), comp)
    res["T3"] = (d_a["ja"] < 0.05) and (d_q["ja"] > 4 * d_a["ja"])
    # T5 speaker interest raises ja + bek relative to sviw
    lo, hi = speaker_dist(sc(g=0.2), comp), speaker_dist(sc(g=1.5), comp)
    res["T5"] = (hi["ja"] + hi["bek"]) / hi["sviw"] > 1.5 * (lo["ja"] + lo["bek"]) / lo["sviw"]
    # T6 subjective p (uninformative public state), speaker believes p, nothing known about the listener:
    #    ja is used, and more than bekanntlich
    d = speaker_dist(sc(pi=0.5, n0=1.0, b_s=0.9, e=0.5, m=0), comp)
    res["T6"] = (d["ja"] > d["bare"]) and (d["ja"] > 1.5 * d["bek"])
    # T7 divided community lowers ja + bek
    agree = speaker_dist(sc(pi=0.85, n0=30.0), comp)
    divided = speaker_dist(sc(pi=0.5, n0=30.0), comp)
    res["T7"] = (divided["ja"] + divided["bek"]) < 0.8 * (agree["ja"] + agree["bek"])
    return res


VARIANTS = {
    "full": FULL,
    "no bet": {**FULL, "bet": False},
    "no commitment (mentalist)": {**FULL, "commitment": False},
    "no belief (normative)": {**FULL, "belief": False},
    "no self-sampling": {**FULL, "self": False},
    "no public state": {**FULL, "public": False},
}

def robustness(n=300, seed=1):
    rng = np.random.default_rng(seed)
    ref = {v: targets(c) for v, c in VARIANTS.items()}
    hits = 0
    for _ in range(n):
        P = {k: v * rng.uniform(0.7, 1.3) for k, v in PARAMS.items()}
        same = all(targets_p(c, P) == ref[v] for v, c in VARIANTS.items())
        hits += same
    return hits / n


def targets_p(comp, P):
    global PARAMS
    old, PARAMS = PARAMS, P
    try:
        return targets(comp)
    finally:
        PARAMS = old


if __name__ == "__main__":
    rows = {v: targets(c) for v, c in VARIANTS.items()}
    keys = list(next(iter(rows.values())).keys())
    print("variant".ljust(28), " ".join(k.ljust(4) for k in keys))
    for v, r in rows.items():
        print(v.ljust(28), " ".join(("✓" if r[k] else "✗").ljust(4) for k in keys))
    print("whole table unchanged under +/-30% parameter jitter:", robustness())
