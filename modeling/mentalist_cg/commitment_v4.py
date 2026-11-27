"""Commitment RSA v4, built from the settled definitions (2026-11-26).

D1 belief levels   personal credence x; a community's mean m; p's room for disagreement
                   (disputability delta). Truth of p is not a variable.
D2 commitment      u makes S answerable to H for objects: content (p) and standing (whose
                   belief makes p available). Liability = expected cost of answering the
                   challenges H can warrant from its own evidence. No detection parameter.
D3 lexicon         bare: content; sviw: content, standing = S's own evidence;
                   ja: content, standing = H would accept p without dispute;
                   bek: content, standing = established in the wider public.
D4 mentalist       S chooses u given its credence x_S, goal g and a signal o about H's credence
                   (familiarity n sets how informative o is); H inverts S given its own x_H.
D5 common ground   accepted objects of commitment; a challenge removes the challenged object.
                   S anticipates H's response; accepting an object commits H to it (all markers).
Self-sampling      S and H each treat their own credence as evidence about their community.
G3                 H's own community is evidence about the public, weighted 1 - disputability.

The support relation (object c) is carried by discourse structure for every marker and is
constant across markers, so it is left out here.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.special import expit, logit
from scipy.stats import beta as beta_dist

MESSAGES = (0, 1, 2, 3, 4)
UTTERANCES = ("null", "bare", "sviw", "ja", "bek")
NULL, BARE, SVIW, JA, BEK = MESSAGES
OBJECTS = {NULL: (), BARE: ("content",), SVIW: ("content", "own"), JA: ("content", "hearer"), BEK: ("content", "public")}
RESPONSES = ("accept", "challenge_content", "challenge_standing")

X = np.linspace(0.05, 0.95, 10)  # credence grid (x_S, x_H, signal o)
G = np.linspace(0.0, 1.0, 5)  # goal grid: 0 = wants H to match S's credence, 1 = wants H to act
TINY = 1e-12


@dataclass(frozen=True)
class Context:
    """What the situation fixes: the local group's mean belief, general acceptance, familiarity."""

    local_mean: float  # D1 pragmatic controversy (mean of the local community)
    acceptance: float  # D1 general acceptance of p in the wider public (norming)
    familiarity: float = 0.0  # D4 n: 0 = stranger


@dataclass(frozen=True)
class Params:
    alpha: float = 3.0  # speaker rationality
    response_alpha: float = 6.0  # hearer rationality in responding
    kappa: float = 6.0  # D1 within-community concentration
    disputability: float = 0.5  # D1 room for disagreement about p, in (0, 1)
    challenge_cost: float = 2.0  # D2 lambda: cost of answering a warranted challenge
    response_cost: float = 0.3  # cost for H of raising a challenge
    claim_strength: float = 0.9  # credence an unhedged commitment presents
    public_weight: float = 2.0  # weight of the wider public as a source when H pools
    goal_mean: float = 0.5
    goal_concentration: float = 2.0
    cost_bare: float = 0.1
    cost_sviw: float = 0.3
    cost_ja: float = 0.15
    cost_bek: float = 0.25
    accountability: bool = True  # False = mentalist variant (no liability)
    infer_speaker: bool = True  # False = H takes u at face value


# ---------------------------------------------------------------- D1: belief levels


def _beta_on_grid(mean: float, concentration: float, grid: np.ndarray = X) -> np.ndarray:
    mean = float(np.clip(mean, 1e-3, 1 - 1e-3))
    w = beta_dist.pdf(grid, mean * concentration, (1 - mean) * concentration)
    return w / w.sum()


def community_estimate(params: Params, ctx: Context) -> np.ndarray:
    """An agent's estimate of its community's mean, by its own credence (self-sampling).

    The context counts as kappa members, the agent's own credence as one more member
    (false-consensus: one's own belief is evidence about one's group).
    """
    return (params.kappa * ctx.local_mean + X) / (params.kappa + 1.0)


def credence_given_own(params: Params, ctx: Context) -> np.ndarray:
    """P[own, other]: an agent's belief about another member's credence, given its own.

    Symmetric for S and H: the other is a draw Beta(m_hat(own), kappa).
    """
    return np.stack([_beta_on_grid(m, params.kappa) for m in community_estimate(params, ctx)])


def goal_prior(params: Params) -> np.ndarray:
    return _beta_on_grid(params.goal_mean, params.goal_concentration, np.clip(G, 0.02, 0.98))


def established_given_own(params: Params, ctx: Context) -> np.ndarray:
    """H's estimate that p is established publicly, by x_H (G3).

    H's own community is one sample of the public. How much it says about the public is set by
    D1: disputability d is the room for communities to differ, so the own community carries
    weight 1 - d (undisputable p: every community is the public; fully disputable: none is).
    """
    w = 1.0 - float(np.clip(params.disputability, 0.0, 1.0))
    return w * community_estimate(params, ctx) + (1.0 - w) * ctx.acceptance


# ---------------------------------------------------------------- D2/D3: warrants and liability


def content_warrant() -> np.ndarray:
    """H can warrant 'Nein' only with evidence against p: credence below indifference.

    Not knowing p (credence near .5) is not disbelieving it.
    """
    return np.maximum(1.0 - 2.0 * X, 0.0)


def standing_warrant(params: Params, ctx: Context, utt: int) -> np.ndarray:
    """How far H's own evidence warrants challenging u's standing claim, by x_H."""
    d = params.disputability
    if utt == JA:  # 'you would accept p': H's own credence is direct evidence
        return d * (1.0 - X)
    if utt == BEK:  # 'established in public': H's own credence is one sample
        return d * (1.0 - established_given_own(params, ctx))
    return np.zeros_like(X)  # bare has no standing; sviw's standing is S's own evidence


def signal_likelihood(ctx: Context) -> np.ndarray:
    """K[o, x_H]: S's signal about H's credence; familiarity n sharpens it (n = 0: uninformative)."""
    if ctx.familiarity <= 0:
        return np.full((X.size, X.size), 1.0 / X.size)
    sd = 0.5 / np.sqrt(ctx.familiarity)
    k = np.exp(-((X[:, None] - X[None, :]) ** 2) / (2 * sd**2))
    return k / k.sum(axis=0, keepdims=True)


def speaker_belief_about_hearer(params: Params, ctx: Context) -> np.ndarray:
    """B_S[x_S, o, x_H] = P(x_H | x_S, o): self-sampled community prior times the signal."""
    joint = credence_given_own(params, ctx)[:, None, :] * signal_likelihood(ctx)[None, :, :]
    return joint / joint.sum(axis=2, keepdims=True)


def _claimed_credence(params: Params, utt: int) -> np.ndarray:
    """Credence the commitment presents, by x_S: sviw presents exactly S's evidence."""
    return X.copy() if utt == SVIW else np.full_like(X, params.claim_strength)


def liability(params: Params, ctx: Context) -> np.ndarray:
    """Expected cost of answering warranted challenges, shape (U, x_S, o)."""
    out = np.zeros((len(MESSAGES), X.size, X.size))
    if not params.accountability:
        return out
    b = speaker_belief_about_hearer(params, ctx)  # (x_S, o, x_H)
    for u in MESSAGES:
        if "content" not in OBJECTS[u]:
            continue
        overclaim = np.maximum(_claimed_credence(params, u) - X, 0.0)  # (x_S,)
        content = overclaim[:, None] * (b @ content_warrant())
        standing = b @ standing_warrant(params, ctx, u)
        out[u] = params.challenge_cost * (content + standing)
    return out


# ---------------------------------------------------------------- pooling: what u does to H's credence


def _pool(x_h: np.ndarray, sources: list[tuple[float, np.ndarray | float]]) -> np.ndarray:
    """Log-odds average of H's credence and the sources u brings in (weight, credence)."""
    num = logit(np.clip(x_h, 1e-4, 1 - 1e-4))
    den = 1.0
    for weight, cred in sources:
        num = num + weight * logit(np.clip(cred, 1e-4, 1 - 1e-4))
        den += weight
    return expit(num / den)


def response_policy_all(params: Params, ctx: Context, utt: int) -> np.ndarray:
    """P(response | u, x_H) for every x_H, shape (R, x_H)."""
    if "content" not in OBJECTS[utt]:
        out = np.zeros((len(RESPONSES), X.size))
        out[0] = 1.0
        return out
    util = np.stack([np.zeros_like(X), content_warrant(), standing_warrant(params, ctx, utt)])
    util = util - np.array([0.0, params.response_cost, params.response_cost])[:, None]
    if utt in (BARE, SVIW):
        util[2] = -np.inf  # no standing claim H could challenge
    z = params.response_alpha * util
    e = np.exp(z - z.max(axis=0, keepdims=True))
    return e / e.sum(axis=0, keepdims=True)


def response_effects(params: Params, ctx: Context, utt: int, s_cred: np.ndarray | float) -> np.ndarray:
    """H's credence after each response, shape (R, len(s_cred), x_H).

    D5: what H accepts stays in the CG, and accepting an object commits H to it, for every
    marker. H's commitment to the content joins S as a source at the presented credence.
    accept             content and standing stay (bek: plus the public as a source).
    challenge standing content stays, standing leaves.
    challenge content  nothing stays: H keeps its credence.
    """
    s = np.atleast_1d(np.asarray(s_cred, dtype=float))[:, None]
    xh = np.broadcast_to(X[None, :], (s.shape[0], X.size))
    out = np.stack([xh, xh, xh]).astype(float)
    if "content" not in OBJECTS[utt]:
        return out
    content_sources = [(1.0, s), (1.0, s)]  # S's commitment and H's own
    out[2] = _pool(xh, content_sources)
    if utt == BEK:
        public = (params.public_weight, established_given_own(params, ctx)[None, :])
        out[0] = _pool(xh, content_sources + [public])
    else:
        out[0] = out[2]
    return out


# ---------------------------------------------------------------- D4: speaker


def _costs(params: Params) -> np.ndarray:
    return np.array([0.0, params.cost_bare, params.cost_sviw, params.cost_ja, params.cost_bek])


def speaker(params: Params, ctx: Context) -> np.ndarray:
    """S(u | x_S, g, o), shape (U, x_S, g, o). S anticipates H's response to u."""
    b = speaker_belief_about_hearer(params, ctx)  # (x_S, o, x_H)
    xs = X[:, None]
    util = np.zeros((len(MESSAGES), X.size, G.size, X.size))
    liab = liability(params, ctx)
    for u in MESSAGES:
        resp = response_policy_all(params, ctx, u)[:, None, :]  # (R, 1, x_H)
        c = np.clip(response_effects(params, ctx, u, _claimed_credence(params, u)), 1e-4, 1 - 1e-4)
        persuade = np.einsum("sh,soh->so", (resp * np.log(c)).sum(axis=0), b)  # expected log credence of H
        score = xs * np.log(c) + (1 - xs) * np.log(1 - c)
        accurate = np.einsum("sh,soh->so", (resp * score).sum(axis=0), b)  # proper score w.r.t. x_S
        util[u] = G[None, :, None] * persuade[:, None, :] + (1 - G)[None, :, None] * accurate[:, None, :]
        util[u] -= liab[u][:, None, :] + _costs(params)[u]
    z = params.alpha * util
    z -= z.max(axis=0, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=0, keepdims=True)


# ---------------------------------------------------------------- D4: listener


def listener_posterior(params: Params, ctx: Context, utt: int, xh_idx: int, s1: np.ndarray | None = None) -> np.ndarray:
    """H's posterior over (x_S, g, o) after u, given its own credence; shape (x_S, g, o)."""
    prior = (
        credence_given_own(params, ctx)[xh_idx][:, None, None]
        * goal_prior(params)[None, :, None]
        * signal_likelihood(ctx)[:, xh_idx][None, None, :]
    )
    if not params.infer_speaker:
        return prior / prior.sum()
    s1 = speaker(params, ctx) if s1 is None else s1
    post = s1[utt] * prior
    return post / max(post.sum(), TINY)


def listener_summary(params: Params, ctx: Context, utt: int, xh_idx: int) -> dict[str, float]:
    """Inferred goal, inferred speaker credence, and adoption (H's credence after its own response)."""
    post = listener_posterior(params, ctx, utt, xh_idx)
    e_xs = float(post.sum(axis=(1, 2)) @ X)
    e_g = float(post.sum(axis=(0, 2)) @ G)
    resp = response_policy_all(params, ctx, utt)[:, xh_idx]
    effects = response_effects(params, ctx, utt, e_xs)[:, 0, xh_idx]
    # E3 social meaning: how much S presumes H agrees, i.e. S's expected credence of H
    presumed = np.einsum("sgo,soh,h->", post, speaker_belief_about_hearer(params, ctx), X)
    return {"E[g]": e_g, "E[x_S]": e_xs, "adopt": float(resp @ effects), "presumed": float(presumed)}


# ---------------------------------------------------------------- D2/D5: responses, correction, blame, CG


def response_policy(params: Params, ctx: Context, utt: int, xh_idx: int) -> np.ndarray:
    """P(accept, challenge content, challenge standing | u, x_H)."""
    return response_policy_all(params, ctx, utt)[:, xh_idx]


def correction_owed(utt: int) -> float:
    """D2: anyone committed to p owes H a correction if p turns out false."""
    return 1.0 if "content" in OBJECTS[utt] else 0.0


def blame(params: Params, ctx: Context, utt: int, xh_idx: int) -> float:
    """D2: blame = how far the commitment overstated S's inferred grounds."""
    if utt == NULL:
        return 0.0
    post = listener_posterior(params, ctx, utt, xh_idx).sum(axis=(1, 2))
    return float(post @ np.maximum(_claimed_credence(params, utt) - X, 0.0))


def common_ground(utt: int, response: str) -> frozenset[str]:
    """D5: accepted objects of commitment; a challenge removes the challenged object."""
    if response not in RESPONSES:
        raise ValueError(f"unknown response {response!r}")
    objects = set(OBJECTS[utt]) - {"own"}  # sviw's standing is S's own; it is not shared
    if response == "challenge_content":
        return frozenset()  # without p, p's standing has nothing to stand on
    if response == "challenge_standing":
        objects -= {"hearer", "public"}
    return frozenset(objects)
