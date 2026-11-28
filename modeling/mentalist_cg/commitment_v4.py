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

from dataclasses import dataclass, replace
from functools import lru_cache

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
E = np.linspace(0.0, 1.0, 3)  # v4.3 evidence grid: how much own evidence about p H holds (0 = none)
EVIDENCE_CONCENTRATION = 4.0  # spread of the evidence prior around ctx.known
UNINFORMED_GAIN = 4.0  # v4.4: an uninformed H's credence is (1 + gain) times as concentrated on the group mean
PRESUMPTIONS = ("known", "evidence", "acceptance")
HEARER_MODELS = ("belief", "record")
JA_CONDITIONS = ("acceptance", "doubt", "cg", "expressive")
K = np.linspace(0.1, 0.9, 5)  # v4.3 grid of S's presumption that H already knows p (H's prior: uniform)
TINY = 1e-12


@dataclass(frozen=True)
class Context:
    """What the situation fixes: the local group's mean belief, general acceptance, familiarity."""

    local_mean: float  # D1 pragmatic controversy (mean of the local community)
    acceptance: float  # D1 general acceptance of p in the wider public (norming)
    familiarity: float = 0.0  # D4 n: 0 = stranger
    known: float = 0.5  # v4.3 world knowledge: how likely H holds own evidence about p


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
    accountability: bool = True  # False = mentalist variant (no liability, no correction or blame)
    standing: bool = True  # False = box lexicon: markers commit to content only
    infer_speaker: bool = True  # False = H takes u at face value
    evidence_state: bool = False  # v4.3: H holds credence and an amount of own evidence
    cg_alignment: float = 0.0  # v4.3: weight of S's wish that H read S's CG presumption right
    evidence_sharpens: bool = False  # v4.4: own evidence is what moves H's credence off the group mean
    presumption_prior: str = "uniform"  # v4.5b: H's prior over S's world-knowledge level: "uniform" or "group" (centred on ctx.local_mean)
    alignment_form: str = "logprob"  # v4.5c: "logprob" = E[log P_H(k_S | u)]; "squared" = -E[(k_S - E_H[k_S | u])^2]
    presumption: str = "known"  # v4.5: what S wants H to read: "known" (ctx.known), "evidence" (E_S[e_H]), "acceptance" (E_S[a(e_H, x_H)])
    ja_condition: str = "acceptance"  # v4.7 lexicon variants of ja's standing: see ja_standing_warrant
    hearer_model: str = "belief"  # v4.6: "belief" = graded, self-sampled belief about the other; "record" = commitments-only lesion


def objects(params: Params, utt: int) -> tuple[str, ...]:
    """D3 objects of commitment; the box lesion keeps only the content."""
    return OBJECTS[utt] if params.standing else tuple(o for o in OBJECTS[utt] if o == "content")


# ---------------------------------------------------------------- D1: belief levels


def _beta_on_grid(mean: float, concentration: float, grid: np.ndarray = X) -> np.ndarray:
    mean = float(np.clip(mean, 1e-3, 1 - 1e-3))
    w = beta_dist.pdf(grid, mean * concentration, (1 - mean) * concentration)
    return w / w.sum()


def community_estimate(params: Params, ctx: Context) -> np.ndarray:
    """An agent's estimate of its community's mean, by its own credence (self-sampling).

    The context counts as kappa members, the agent's own credence as one more member
    (false-consensus: one's own belief is evidence about one's group).
    v4.6 record lesion: the agent reads the group off its public record only, so its own
    credence carries no weight.
    """
    if _record(params):
        return np.full_like(X, ctx.local_mean)
    return (params.kappa * ctx.local_mean + X) / (params.kappa + 1.0)


def _record(params: Params) -> bool:
    if params.hearer_model not in HEARER_MODELS:
        raise ValueError(f"unknown hearer_model {params.hearer_model!r}")
    return params.hearer_model == "record"


def _point_on_grid(values: np.ndarray, grid: np.ndarray) -> np.ndarray:
    """Linear-interpolation weights of each value on an evenly spaced grid, shape (len(values), grid)."""
    v = np.clip(np.asarray(values, dtype=float), grid[0], grid[-1])
    pos = (v - grid[0]) / (grid[1] - grid[0])
    lo = np.minimum(np.floor(pos).astype(int), grid.size - 2)
    frac = pos - lo
    out = np.zeros((v.size, grid.size))
    rows = np.arange(v.size)
    out[rows, lo] += 1.0 - frac
    out[rows, lo + 1] += frac
    return out


def recorded_stance(ctx: Context) -> np.ndarray:
    """v4.6 commitments-only lesion: where the public record puts H, by signal o; shape (o, x_H).

    Normative view (Geurts 2019): S tracks what H is committed to, not H's credence. A stranger
    has only the group's public position (ctx.local_mean); a familiar S has H's own record of
    past commitments, read as the signal o. Either is a single stance, not a graded belief.
    """
    stance = np.full(X.size, ctx.local_mean) if ctx.familiarity <= 0 else X.copy()
    return _point_on_grid(stance, X)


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
    if not params.standing:
        return np.zeros_like(X)
    d = params.disputability
    if utt == JA:  # 'you would accept p': H's own credence is direct evidence
        return d * (1.0 - X)
    if utt == BEK:  # 'established in public': H's own credence is one sample
        return d * (1.0 - established_given_own(params, ctx))
    return np.zeros_like(X)  # bare has no standing; sviw's standing is S's own evidence


def hearer_evidence_prior(ctx: Context) -> np.ndarray:
    """v4.3: P(e_H), how much own evidence about p a hearer holds; centred on world knowledge ctx.known."""
    return _beta_on_grid(ctx.known, EVIDENCE_CONCENTRATION, np.clip(E, 0.02, 0.98))


def warrants(params: Params, ctx: Context, utt: int, e_idx: int | None = None) -> tuple[np.ndarray, np.ndarray]:
    """(content, standing) warrants by x_H, for H with evidence E[e_idx] (None: expected over the prior).

    v4 (evidence_state off): content = 1 - 2x below indifference; ja standing = d (1 - x).
    v4.3: a 'Nein' needs own counter-evidence, e (1 - 2x)+. A reason to doubt ja's standing is
    own counter-evidence for an informed H and knowing that p is contested for an uninformed H:
    e (1 - x) + (1 - e) d.
    v4.4 (evidence_sharpens): H's basis for accepting 'you would accept p' is its credence,
    weighted by how far that credence is its own: 1 for own evidence, 1 - d for a credence
    taken over from the group (the weight D1 gives one's community as a sample of the public).
    Standing doubt = 1 - (e + (1 - e)(1 - d)) x. Rejected: (1 - x)(e + (1 - e) d), which makes
    ja signal 'S thinks H does not know' (writing/proposal-poster/research/v43_results.md).
    """
    content, standing = content_warrant(), standing_warrant(params, ctx, utt)
    if not params.evidence_state:
        return content, standing
    if e_idx is None:
        pairs = [warrants(params, ctx, utt, i) for i in range(E.size)]
        w = hearer_evidence_prior(ctx)
        return sum(wi * c for wi, (c, _) in zip(w, pairs)), sum(wi * st for wi, (_, st) in zip(w, pairs))
    e = float(E[e_idx])
    if utt == JA and params.standing and params.ja_condition in ("doubt", "cg"):
        standing = ja_standing_warrant(params, e)
    elif utt == JA and params.standing:
        d = params.disputability
        if params.evidence_sharpens:  # v4.4: credence borrowed from the group counts only (1 - d)
            standing = d * (1.0 - acceptance_basis(params, e))
        else:
            standing = e * (1.0 - X) + (1.0 - e) * d
    return e * content, standing


def ja_standing_warrant(params: Params, e: float) -> np.ndarray:
    """v4.7: H's ground for challenging ja's standing under the analyses in the literature, by x_H.

    doubt  Lindner 1991; Zimmermann 2011: 'H has no reason to doubt p'; H's doubt, d (1 - x_H).
    cg     Kaufmann & Kaufmann 2012: 'p is already in the common ground'; an H without own
           evidence about p can say it was not, 1 - e_H, whatever H believes.
    acceptance (ours) and expressive keep the v4.4 form (warrants()).
    """
    if params.ja_condition == "doubt":
        return params.disputability * (1.0 - X)
    if params.ja_condition == "cg":
        return np.full_like(X, 1.0 - e)
    raise ValueError(f"no separate warrant for ja_condition {params.ja_condition!r}")


def _check_ja_condition(params: Params) -> None:
    if params.ja_condition not in JA_CONDITIONS:
        raise ValueError(f"unknown ja_condition {params.ja_condition!r}")
    if params.ja_condition == "cg" and not params.evidence_state:
        raise ValueError("the cg condition needs evidence_state")


def acceptance_basis(params: Params, e: float) -> np.ndarray:
    """v4.4: H's basis for accepting p without dispute, by x_H: its credence, weighted by how far it is
    H's own (1 for own evidence, 1 - d for a credence taken over from the group). Ja's standing claim."""
    d = float(np.clip(params.disputability, 0.0, 1.0))
    return (e + (1.0 - e) * (1.0 - d)) * X


def evidence_kappa(params: Params, e: float) -> float:
    """v4.4: concentration of a hearer's credence around the group mean, by its evidence e.

    Without own evidence H's credence is the group's (concentrated on the mean); own evidence
    is what spreads it, so an informed H is as dispersed as a v4 community member.
    """
    return params.kappa * (1.0 + UNINFORMED_GAIN * (1.0 - e)) if params.evidence_sharpens else params.kappa


def _frozen(a: np.ndarray) -> np.ndarray:
    a.setflags(write=False)  # cached arrays are shared: never mutate them
    return a


@lru_cache(maxsize=4096)
def hearer_state_belief(params: Params, ctx: Context) -> np.ndarray:
    """v4.3/v4.4: B_S[x_S, o, e_H, x_H] = P(e_H, x_H | x_S, o).

    Off sharpening, e_H and x_H are independent and the x_H marginal equals the v4 belief.
    """
    if _record(params):
        joint = hearer_evidence_prior(ctx)[None, None, :, None] * recorded_stance(ctx)[None, :, None, :]
        joint = np.broadcast_to(joint, (X.size, X.size, E.size, X.size)).copy()
        return _frozen(joint / joint.sum(axis=(2, 3), keepdims=True))
    means = community_estimate(params, ctx)  # by x_S
    cond = np.stack([np.stack([_beta_on_grid(m, evidence_kappa(params, float(e))) for m in means]) for e in E])
    joint = (
        hearer_evidence_prior(ctx)[None, None, :, None]
        * cond.transpose(1, 0, 2)[:, None, :, :]
        * signal_likelihood(ctx)[None, :, None, :]
    )
    return _frozen(joint / joint.sum(axis=(2, 3), keepdims=True))


@lru_cache(maxsize=4096)
def evidence_given_credence(params: Params, ctx: Context) -> np.ndarray:
    """P(e_H | x_H), shape (E, x_H): an outside view of how informed a hearer of credence x_H is."""
    lik = np.stack([_beta_on_grid(ctx.local_mean, evidence_kappa(params, float(e))) for e in E])
    post = hearer_evidence_prior(ctx)[:, None] * lik
    return _frozen(post / post.sum(axis=0, keepdims=True))


def _expect_over_hearer(params: Params, ctx: Context, per_state) -> np.ndarray:
    """S's expectation of per_state(e_idx) -> (x_S, x_H) over its belief about H; shape (x_S, o)."""
    if not params.evidence_state:
        return np.einsum("sh,soh->so", per_state(None), speaker_belief_about_hearer(params, ctx))
    bj = hearer_state_belief(params, ctx)
    return sum(np.einsum("sh,soh->so", per_state(i), bj[:, :, i, :]) for i in range(E.size))


def signal_likelihood(ctx: Context) -> np.ndarray:
    """K[o, x_H]: S's signal about H's credence; familiarity n sharpens it (n = 0: uninformative)."""
    if ctx.familiarity <= 0:
        return np.full((X.size, X.size), 1.0 / X.size)
    sd = 0.5 / np.sqrt(ctx.familiarity)
    k = np.exp(-((X[:, None] - X[None, :]) ** 2) / (2 * sd**2))
    return k / k.sum(axis=0, keepdims=True)


def speaker_belief_about_hearer(params: Params, ctx: Context) -> np.ndarray:
    """B_S[x_S, o, x_H] = P(x_H | x_S, o): self-sampled community prior times the signal."""
    if params.evidence_state:
        return hearer_state_belief(params, ctx).sum(axis=2)  # a fresh array
    if _record(params):
        return np.broadcast_to(recorded_stance(ctx)[None], (X.size, X.size, X.size)).copy()
    joint = credence_given_own(params, ctx)[:, None, :] * signal_likelihood(ctx)[None, :, :]
    return joint / joint.sum(axis=2, keepdims=True)


def _claimed_credence(params: Params, utt: int) -> np.ndarray:
    """Credence the commitment presents, by x_S: sviw (standing = own evidence) presents exactly S's evidence."""
    hedged = utt == SVIW and params.standing
    return X.copy() if hedged else np.full_like(X, params.claim_strength)


def liability(params: Params, ctx: Context) -> np.ndarray:
    """Expected cost of answering warranted challenges, shape (U, x_S, o)."""
    _check_ja_condition(params)
    out = np.zeros((len(MESSAGES), X.size, X.size))
    if not params.accountability:
        return out
    expressive = params.ja_condition == "expressive" and params.standing
    for u in MESSAGES:
        if "content" not in OBJECTS[u]:
            continue
        overclaim = np.maximum(_claimed_credence(params, u) - X, 0.0)  # (x_S,)
        answerable = not (expressive and u == JA)  # a use-condition is not an object of commitment

        def owed(e_idx: int | None, u: int = u, overclaim: np.ndarray = overclaim, answerable: bool = answerable) -> np.ndarray:
            content_w, standing_w = warrants(params, ctx, u, e_idx)
            return overclaim[:, None] * content_w[None, :] + (standing_w[None, :] if answerable else 0.0)

        out[u] = params.challenge_cost * _expect_over_hearer(params, ctx, owed)
    if expressive:
        out[JA] += params.challenge_cost * use_condition_violation(params, ctx)
    return out


def use_condition_violation(params: Params, ctx: Context) -> np.ndarray:
    """v4.7 expressive variant (Döring 2016; Gutzmann 2015): ja's condition is a use-condition.

    S is sincere about it, so S pays for how far S expects it to fail, 1 - a(e_H, x_H), whether
    or not H could check it; no disputability weight, since a use-condition is not challenged on
    evidence about p. Shape (x_S, o).
    """
    def fail(e_idx: int | None) -> np.ndarray:
        e = 1.0 if e_idx is None else float(E[e_idx])
        basis = acceptance_basis(params, e) if params.evidence_sharpens else X
        return np.broadcast_to(1.0 - basis, (X.size, X.size))

    return _expect_over_hearer(params, ctx, fail)


# ---------------------------------------------------------------- pooling: what u does to H's credence


def _pool(x_h: np.ndarray, sources: list[tuple[float, np.ndarray | float]]) -> np.ndarray:
    """Log-odds average of H's credence and the sources u brings in (weight, credence)."""
    num = logit(np.clip(x_h, 1e-4, 1 - 1e-4))
    den = 1.0
    for weight, cred in sources:
        num = num + weight * logit(np.clip(cred, 1e-4, 1 - 1e-4))
        den += weight
    return expit(num / den)


def response_policy_all(params: Params, ctx: Context, utt: int, e_idx: int | None = None) -> np.ndarray:
    """P(response | u, x_H) for every x_H, shape (R, x_H); v4.3: for evidence E[e_idx] (None: expected)."""
    if params.evidence_state and e_idx is None and "content" in OBJECTS[utt]:
        w = evidence_given_credence(params, ctx)  # (E, x_H)
        return sum(w[i][None, :] * response_policy_all(params, ctx, utt, i) for i in range(E.size))
    if "content" not in OBJECTS[utt]:
        out = np.zeros((len(RESPONSES), X.size))
        out[0] = 1.0
        return out
    util = np.stack([np.zeros_like(X), *warrants(params, ctx, utt, e_idx)])
    util = util - np.array([0.0, params.response_cost, params.response_cost])[:, None]
    if not set(objects(params, utt)) & {"hearer", "public"}:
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
    if "public" in objects(params, utt):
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
    xs = X[:, None]
    util = np.zeros((len(MESSAGES), X.size, G.size, X.size))
    liab = liability(params, ctx)
    for u in MESSAGES:
        c = np.clip(response_effects(params, ctx, u, _claimed_credence(params, u)), 1e-4, 1 - 1e-4)
        score = xs * np.log(c) + (1 - xs) * np.log(1 - c)
        resp = lambda e_idx, u=u: response_policy_all(params, ctx, u, e_idx)[:, None, :]  # (R, 1, x_H)
        persuade = _expect_over_hearer(params, ctx, lambda e: (resp(e) * np.log(c)).sum(axis=0))
        accurate = _expect_over_hearer(params, ctx, lambda e: (resp(e) * score).sum(axis=0))  # proper score
        util[u] = G[None, :, None] * persuade[:, None, :] + (1 - G)[None, :, None] * accurate[:, None, :]
        util[u] -= liab[u][:, None, :] + _costs(params)[u]
    if params.cg_alignment > 0:
        util += params.cg_alignment * cg_alignment_utility(params, ctx)[:, :, None, :]
    z = params.alpha * util
    z -= z.max(axis=0, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=0, keepdims=True)


def presumption(params: Params, ctx: Context) -> np.ndarray:
    """k_S by (x_S, o): S's presumption about H that S wants H to read off u (v4.3 alignment target).

    known       v4.3: the world-knowledge constant ctx.known, the same for every S.
    evidence    v4.5: S's posterior mean of H's own evidence, E[e_H | x_S, o].
    acceptance  v4.5: S's posterior mean of ja's standing condition, E[a(e_H, x_H) | x_S, o]
                (acceptance_basis): how far S takes H to accept p on grounds H holds.
    """
    if params.presumption not in PRESUMPTIONS:
        raise ValueError(f"unknown presumption {params.presumption!r}")
    if params.presumption == "known":
        return np.full((X.size, X.size), ctx.known)
    if not params.evidence_state:
        raise ValueError("an endogenous presumption needs evidence_state")
    bj = hearer_state_belief(params, ctx)  # (x_S, o, E, x_H)
    if params.presumption == "evidence":
        return np.einsum("soeh,e->so", bj, E)
    basis = np.stack([acceptance_basis(params, float(e)) for e in E])  # (E, x_H)
    return np.einsum("soeh,eh->so", bj, basis)


def _soft_bins(values: np.ndarray) -> np.ndarray:
    """Linear-interpolation weights of each value on the K grid, shape (K, *values.shape)."""
    v = np.clip(values, K[0], K[-1])
    pos = (v - K[0]) / (K[1] - K[0])
    lo = np.minimum(np.floor(pos).astype(int), K.size - 2)
    frac = pos - lo
    out = np.zeros((K.size, *v.shape))
    idx = np.indices(v.shape)
    out[(lo, *idx)] += 1.0 - frac
    out[(lo + 1, *idx)] += frac
    return out


def presumption_prior(params: Params, ctx: Context) -> np.ndarray:
    """H's prior over the world-knowledge level S works with, on K.

    uniform  v4.3: H has no idea how far S takes p to be common knowledge.
    group    v4.5b: H expects it to track how far the local group agrees (centred on
             ctx.local_mean, spread EVIDENCE_CONCENTRATION; no new parameter).
    """
    if params.presumption_prior == "uniform":
        return np.full(K.size, 1.0 / K.size)
    if params.presumption_prior == "group":
        return _beta_on_grid(ctx.local_mean, EVIDENCE_CONCENTRATION, K)
    raise ValueError(f"unknown presumption_prior {params.presumption_prior!r}")


def known_posterior(params: Params, ctx: Context) -> np.ndarray:
    """P_H(k_S | u, x_H), shape (K, U, x_H): what H infers S presumes about H (on the K grid).

    H does not observe how much S takes p to be common knowledge (uniform prior over the
    world-knowledge level ctx.known on K) and reads k_S off the speaker without alignment, one
    level down as in RSA. v4.3: k_S = ctx.known. v4.5: k_S = presumption(), which also varies with
    x_S and o, so H's posterior combines both sources of uncertainty.
    """
    flat = replace(params, cg_alignment=0.0)
    own = credence_given_own(params, ctx)  # (x_H, x_S)
    prior = own[:, :, None, None] * goal_prior(params)[None, None, :, None] * signal_likelihood(ctx).T[:, None, None, :]
    lik = np.zeros((K.size, len(MESSAGES), X.size))
    for k, w_k in zip(K, presumption_prior(params, ctx)):
        ctx_k = replace(ctx, known=float(k))
        base = speaker(flat, ctx_k) if params.infer_speaker else np.ones((len(MESSAGES), X.size, G.size, X.size))
        bins = _soft_bins(presumption(flat, ctx_k))  # (K, x_S, o)
        lik += w_k * np.einsum("usgo,hsgo,kso->kuh", base, prior, bins)
    return lik / np.maximum(lik.sum(axis=0, keepdims=True), TINY)


def cg_alignment_utility(params: Params, ctx: Context) -> np.ndarray:
    """E[log P_H(k_S | u)], shape (U, x_S, o): how well H recovers S's presumption about H.

    Using bare for a p that S takes H to know tells H that S thinks H may not know it.
    """
    b = speaker_belief_about_hearer(params, ctx)  # (x_S, o, x_H)
    post = known_posterior(params, ctx)  # (K, U, x_H)
    if params.alignment_form == "squared":  # v4.5c: how close H's estimate comes, so the push follows k_S's level
        k_true = np.clip(presumption(params, ctx), K[0], K[-1])  # (x_S, o)
        k_read = np.einsum("k,kuh->uh", K, post)  # (U, x_H)
        err = (k_true[None, :, :, None] - k_read[:, None, None, :]) ** 2  # (U, x_S, o, x_H)
        return -np.einsum("soh,usoh->uso", b, err)
    if params.alignment_form != "logprob":
        raise ValueError(f"unknown alignment_form {params.alignment_form!r}")
    bins = _soft_bins(presumption(params, ctx))  # (K, x_S, o): S's true k_S
    log_post = np.log(np.maximum(post, TINY))
    return np.einsum("soh,kso,kuh->uso", b, bins, log_post)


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


def response_policy(params: Params, ctx: Context, utt: int, xh_idx: int, e_idx: int | None = None) -> np.ndarray:
    """P(accept, challenge content, challenge standing | u, x_H[, e_H])."""
    return response_policy_all(params, ctx, utt, e_idx)[:, xh_idx]


def correction_owed(utt: int, params: Params | None = None) -> float:
    """D2: anyone committed to p owes H a correction if p turns out false (none without accountability)."""
    if params is not None and not params.accountability:
        return 0.0
    return 1.0 if "content" in OBJECTS[utt] else 0.0


def blame(params: Params, ctx: Context, utt: int, xh_idx: int) -> float:
    """D2: blame = how far the commitment overstated S's inferred grounds (none without accountability)."""
    if utt == NULL or not params.accountability:
        return 0.0
    post = listener_posterior(params, ctx, utt, xh_idx).sum(axis=(1, 2))
    return float(post @ np.maximum(_claimed_credence(params, utt) - X, 0.0))


def common_ground(utt: int, response: str, params: Params | None = None) -> frozenset[str]:
    """D5: accepted objects of commitment; a challenge removes the challenged object."""
    if response not in RESPONSES:
        raise ValueError(f"unknown response {response!r}")
    objs = OBJECTS[utt] if params is None else objects(params, utt)
    kept = set(objs) - {"own"}  # sviw's standing is S's own; it is not shared
    if response == "challenge_content":
        return frozenset()  # without p, p's standing has nothing to stand on
    if response == "challenge_standing":
        kept -= {"hearer", "public"}
    return frozenset(kept)
