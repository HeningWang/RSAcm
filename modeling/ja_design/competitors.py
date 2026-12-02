"""Competitor models of German ja on the frozen tree-model framework (poster of 30 Nov 2026).

A model is a pair (use condition, estimator).
  estimator: how the speaker S arrives at a distribution over the listener's belief b_L
  condition: what ja requires, written as a cost on that distribution (surprisal scale)
Everything except the ja cost is shared across models, so models differ only in the ja row.

Utterances: null, bare, ja, bekanntlich, soviel ich weiss.
  U(null) = 0
  U(bare) = v - k
  U(ja)   = v + g - alpha * C_ja - c
  U(bek)  = v + g - alpha * E[-log mu_G] - c + b_bek
  U(sviw) = v - k + hedge - c
  P = softmax(lam * U)
The frozen model has no null utterance; it is this model without the null row (v then cancels).

Source of the tree computations: writing/proposal-poster/tree_model.py, checked against the frozen hash.
"""
import hashlib
import sys
from pathlib import Path

import numpy as np

POSTER = Path(__file__).resolve().parents[2] / "writing" / "proposal-poster"
FROZEN_SHA = "e897484d4370560a6ba3833a03827c2cbcff9fa25ba13b1ee554b136a0783eaf"
_sha = hashlib.sha256((POSTER / "tree_model.py").read_bytes()).hexdigest()
if _sha != FROZEN_SHA:
    raise RuntimeError(f"tree_model.py differs from the frozen poster version ({_sha})")
sys.path.insert(0, str(POSTER))
from tree_model import G, listener_posterior, surprisal_bek  # noqa: E402

UTTERANCES = ["null", "bare", "ja", "bek", "sviw"]

# ---------------------------------------------------------------- design space
PI = {"pi_mid": 0.5, "pi_high": 0.85}            # community acceptance of p
NG = {"divided": 2.0, "agree": 50.0}              # group agreement (controversy across groups)
BS = {"bs_low": 0.6, "bs_high": 0.95}             # speaker's own certainty
LISTENER = {                                      # q: presumed same group; m, e: history with L
    "in_stranger": dict(q=0.9, m=0, k=0.0),
    "out_stranger": dict(q=0.1, m=0, k=0.0),
    "known_agree": dict(q=0.5, m=10, k=8.0),
}
LAST = {                                          # L's last move, as evidence plus discourse state
    "none": dict(m=0, k=0.0, active=0),
    "asked": dict(m=2, k=1.0, active=1),          # a question: weak evidence of uncertainty; activates not-p
    "notp": dict(m=4, k=0.8, active=1),           # an assertion of not-p: evidence against p; activates not-p
}
# Has L heard p before? Graded: each exposure is one observation of L accepting p (personal CG).
HEARD = {"news": 0, "heard": 4}
HEARD_PER_EXPOSURE = 2                            # observations added per exposure
# Salience of p in the current conversation (0: not mentioned, 1: just mentioned). Graded.
SAL = {"not_salient": 0.0}


def cells():
    for pi in PI:
        for ng in NG:
            for bs in BS:
                for li in LISTENER:
                    for la in LAST:
                        for he in HEARD:
                            yield dict(pi=pi, ng=ng, bs=bs, listener=li, last=la, heard=he, sal="not_salient")


def make_inputs(pi, ng, bs, q, m_hist, k_hist, last="none", heard=0.0, sal=0.0):
    """Raw model inputs; heard and sal may be graded."""
    lm = LAST[last]
    m_heard = HEARD_PER_EXPOSURE * heard
    m = m_hist + lm["m"] + m_heard
    k = k_hist + lm["k"] + m_heard
    e = k / m if m > 0 else 0.5
    return dict(pi=pi, ng=ng, bs=bs, q=q, m=m, e=e, active=lm["active"], sal=sal)


def cell_inputs(cell):
    lis = LISTENER[cell["listener"]]
    return make_inputs(PI[cell["pi"]], NG[cell["ng"]], BS[cell["bs"]], lis["q"], lis["m"], lis["k"],
                       last=cell["last"], heard=HEARD[cell.get("heard", "news")],
                       sal=SAL[cell.get("sal", "not_salient")])


# ---------------------------------------------------------------- estimators
def _post(pi, ng, bs, q, e, m):
    return listener_posterior(pi, ng, bs, q, e, m)[0]


ESTIMATORS = {
    # ours: community tree, self-sampling, membership, evidence
    "ego": lambda x: _post(x["pi"], x["ng"], x["bs"], x["q"], x["e"], x["m"]),
    # lesions of ours (as in fig_components)
    "nocomm": lambda x: _post(0.6, x["ng"], x["bs"], x["q"], x["e"], x["m"]),
    "noev": lambda x: _post(x["pi"], x["ng"], x["bs"], x["q"], 0.5, 0),
    # community to partner without own belief (Hawkins et al. 2023)
    "noss": lambda x: _post(x["pi"], x["ng"], None, x["q"], x["e"], x["m"]),
    # projection without membership (false consensus; Dawes 1989)
    "nomem": lambda x: _post(x["pi"], x["ng"], x["bs"], 0.9, x["e"], x["m"]),
    # shared history only (Anderson 2021; Bohn et al. 2021): flat community, no own belief
    "hist": lambda x: _post(0.5, 2.0, None, x["q"], x["e"], x["m"]),
}


def surprisal(post):
    return float((post * -np.log(G)).sum())


def p_known(post, theta):
    """P_S(b_L > theta) for an array of thresholds."""
    cdf_above = np.cumsum(post[::-1])[::-1]
    idx = np.searchsorted(G, theta)
    return cdf_above[np.clip(idx, 0, len(G) - 1)]


# ---------------------------------------------------------------- models
# condition: UNC  expected surprisal E[-log b_L] (no doubt; Jacobs 1991, graded)
#            CG   -log P(b_L > theta)           (p known / in CG; Karagjosova 2004, Doering 2016)
#            UNCD UNC + delta * [not-p active]  (adds the discourse component; Lindner 1991, Grosz)
#            CGSAL CG + sigma * salience of p   (p in CG but not salient; Doering 2016, (55))
#            MIX  fixed-weight mixture of own belief and shared estimate (Heller et al. 2016)
#            NONE no condition, only form cost   (J0)
MODELS = {
    "ours": ("UNC", "ego"),
    "no_community": ("UNC", "nocomm"),
    "no_evidence": ("UNC", "noev"),
    "no_selfsampling": ("UNC", "noss"),
    "no_membership": ("UNC", "nomem"),
    "fixed_mixture": ("MIX", "noss"),
    "history_only": ("UNC", "hist"),
    "cg_known": ("CG", "ego"),
    "cg_history": ("CG", "hist"),
    "cg_salience": ("CGSAL", "ego"),
    "ours_discourse": ("UNCD", "ego"),
    "noss_discourse": ("UNCD", "noss"),
    "no_condition": ("NONE", "ego"),
}

PRIOR = dict(  # uniform ranges for parameter space partitioning
    alpha=(0.5, 4.0), lam=(1.0, 5.0), v=(0.0, 2.0), k=(0.0, 1.5), g=(0.0, 1.5), c=(0.0, 0.5),
    hedge=(0.0, 1.0), b_bek=(-0.5, 0.5), theta=(0.7, 0.9), delta=(1.0, 5.0), w=(0.1, 0.7),
    sigma=(1.0, 5.0),
)


def sample_params(n, rng):
    return {name: rng.uniform(lo, hi, n) for name, (lo, hi) in PRIOR.items()}


def ja_cost(model, x, post, prm):
    cond, _ = MODELS[model]
    if cond == "UNC":
        return np.full_like(prm["alpha"], surprisal(post))
    if cond == "CG":
        return -np.log(np.maximum(p_known(post, prm["theta"]), 1e-4))
    if cond == "CGSAL":
        return -np.log(np.maximum(p_known(post, prm["theta"]), 1e-4)) + prm["sigma"] * x["sal"]
    if cond == "UNCD":
        return surprisal(post) + prm["delta"] * x["active"]
    if cond == "MIX":
        return prm["w"] * -np.log(x["bs"]) + (1 - prm["w"]) * surprisal(post)
    if cond == "NONE":
        return np.zeros_like(prm["alpha"])
    raise ValueError(cond)


def choice_probs(model, cell, prm, cache):
    """Array (n_params, 5) of utterance probabilities for one model in one cell."""
    return probs_from_inputs(model, cell_inputs(cell), prm, cache)


def probs_from_inputs(model, x, prm, cache):
    est = MODELS[model][1]
    key = (est, x["pi"], x["ng"], x["bs"], x["q"], round(x["e"], 9), x["m"])
    if key not in cache:
        cache[key] = ESTIMATORS[est](x)
    post = cache[key]
    c_bek = surprisal_bek(x["pi"], x["ng"])
    a, v, k, g, c = prm["alpha"], prm["v"], prm["k"], prm["g"], prm["c"]
    U = np.stack([
        np.zeros_like(a),
        v - k,
        v + g - a * ja_cost(model, x, post, prm) - c,
        v + g - a * c_bek - c + prm["b_bek"],
        v - k + prm["hedge"] - c,
    ], axis=1)
    z = prm["lam"][:, None] * U
    z -= z.max(1, keepdims=True)
    p = np.exp(z)
    return p / p.sum(1, keepdims=True)
