"""Lean core of commitment RSA (2026-11-28): the fewest parts that state the belief/commitment question.

Design: writing/proposal-poster/research/lean_core_2026-11-28.md.

States       S's credence x_S; L's credence x_L; whether L holds own evidence about p, e_L in {0, 1},
             P(e_L = 1) = known (world knowledge).
Lexicon      every marker commits S to p and names whose acceptance of p makes it available
             (its standing object): bare none, sviw S's own evidence, ja L, bek the public.
One rule     L's ground to challenge a standing claim = disputability x how far the named party
             does not accept p: ja d (1 - x_L) (Lindner 1991; Zimmermann 2011), bek d (1 - pi).
             sviw's standing is S's own evidence, which L cannot check. A 'Nein' needs own
             counter-evidence: e_L (1 - 2 x_L)+.
Commitment   liability = lambda x expected warranted challenges; correction owed; blame.
Speaker      S anticipates L's response; utility g x persuasion + (1 - g) x accuracy - liability - cost.
Listener     L inverts S over (x_S, g, o).
Switches     the common-ground positions only: hearer_model ("belief" = graded, self-sampled belief
             about L; "record" = L's public record) and accountability; standing and infer_speaker
             give the container baseline. ja_condition keeps the alternative lexicons for RQ4.

Removed relative to commitment_v4: alignment and presumption readings, continuous evidence and
evidence sharpening, our acceptance condition, free claim strength and public weight, separate
marker costs. The listener-side machinery (posterior, response effects, blame, common ground)
follows commitment_v4 so that the comparison isolates the removed parts.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.special import expit, logit
from scipy.stats import beta as beta_dist

MESSAGES = (0, 1, 2, 3, 4)
UTTERANCES = ("null", "bare", "sviw", "ja", "bek")
NULL, BARE, SVIW, JA, BEK = MESSAGES
OBJECTS = {NULL: (), BARE: ("content",), SVIW: ("content", "own"), JA: ("content", "hearer"), BEK: ("content", "public")}
RESPONSES = ("accept", "challenge_content", "challenge_standing")
HEARER_MODELS = ("belief", "record")
JA_CONDITIONS = ("doubt", "cg", "expressive")
LIABILITY_BASES = ("warrant", "violation")

X = np.linspace(0.05, 0.95, 10)  # credence grid (x_S, x_L, signal o)
G = np.linspace(0.0, 1.0, 5)  # goal: 0 = L should match S's credence, 1 = L should come to accept p
E = np.array([0.0, 1.0])  # L holds no own evidence / own evidence about p
CLAIM = 1.0  # an unhedged commitment presents p as certain
TINY = 1e-12


@dataclass(frozen=True)
class Context:
    local_mean: float  # m: mean belief of L's community
    acceptance: float  # pi: acceptance of p in the wider public
    familiarity: float = 0.0  # 0 = stranger; sharpens the signal o about L's credence
    known: float = 0.5  # P(e_L = 1)
    stated: float | None = None  # stance L's last turn publicly committed L to; None: L committed to nothing
    record_source: str = "signal"  # "signal": o is what L has said before (one source for belief and record);
    # "stated": o is private information about L's belief (e.g. a narrator) and only `stated` is on record


@dataclass(frozen=True)
class Params:
    alpha: float = 3.0  # speaker rationality
    response_alpha: float = 6.0  # L's rationality in responding
    kappa: float = 6.0  # concentration of a community around its mean
    disputability: float = 0.5  # d
    challenge_cost: float = 2.0  # lambda
    response_cost: float = 0.3  # L's cost of raising a challenge
    cost_marker: float = 0.15  # cost of naming a standing object (sviw, ja, bek); bare costs 0
    goal_mean: float = 0.5
    goal_concentration: float = 2.0  # fixed; varied only by the vigilance phenomenon (E2)
    hearer_model: str = "belief"
    accountability: bool = True
    standing: bool = True
    infer_speaker: bool = True
    ja_condition: str = "doubt"
    liability_basis: str = "warrant"  # "violation": S answers for non-acceptance itself, not scaled by d

    @property
    def claim_strength(self) -> float:
        """Fixed, not a parameter; read by the multi-party record simulation (public_record)."""
        return CLAIM


def objects(params: Params, utt: int) -> tuple[str, ...]:
    return OBJECTS[utt] if params.standing else tuple(o for o in OBJECTS[utt] if o == "content")


def _check(params: Params) -> None:
    if params.hearer_model not in HEARER_MODELS:
        raise ValueError(f"unknown hearer_model {params.hearer_model!r}")
    if params.ja_condition not in JA_CONDITIONS:
        raise ValueError(f"unknown ja_condition {params.ja_condition!r}")
    if params.liability_basis not in LIABILITY_BASES:
        raise ValueError(f"unknown liability_basis {params.liability_basis!r}")


def _frozen(a: np.ndarray) -> np.ndarray:
    a.setflags(write=False)  # cached arrays are shared: never mutate them
    return a


# ---------------------------------------------------------------- beliefs


def _beta_on_grid(mean: float, concentration: float, grid: np.ndarray = X) -> np.ndarray:
    mean = float(np.clip(mean, 1e-3, 1 - 1e-3))
    w = beta_dist.pdf(grid, mean * concentration, (1 - mean) * concentration)
    return w / w.sum()


def _point_on_grid(values: np.ndarray) -> np.ndarray:
    """Linear-interpolation weights of each value on X, shape (len(values), X)."""
    v = np.clip(np.asarray(values, dtype=float), X[0], X[-1])
    pos = (v - X[0]) / (X[1] - X[0])
    lo = np.minimum(np.floor(pos).astype(int), X.size - 2)
    out = np.zeros((v.size, X.size))
    rows = np.arange(v.size)
    out[rows, lo] += 1.0 - (pos - lo)
    out[rows, lo + 1] += pos - lo
    return out


def goal_prior(params: Params) -> np.ndarray:
    return _beta_on_grid(params.goal_mean, params.goal_concentration, np.clip(G, 0.02, 0.98))


def credence_given_own(params: Params, ctx: Context) -> np.ndarray:
    """P[own, other]: belief about another member's credence. Belief model: one's own credence is one
    more member of the community (self-sampling, Ross et al. 1977). Record model: the group's public
    position only."""
    _check(params)
    if params.hearer_model == "record":
        means = np.full_like(X, ctx.local_mean)
    else:
        means = (params.kappa * ctx.local_mean + X) / (params.kappa + 1.0)
    return np.stack([_beta_on_grid(m, params.kappa) for m in means])


def signal_likelihood(ctx: Context) -> np.ndarray:
    """K[o, x_L]: the signal about L's credence; familiarity sharpens it (0: uninformative)."""
    if ctx.familiarity <= 0:
        return np.full((X.size, X.size), 1.0 / X.size)
    sd = 0.5 / np.sqrt(ctx.familiarity)
    k = np.exp(-((X[:, None] - X[None, :]) ** 2) / (2 * sd**2))
    return k / k.sum(axis=0, keepdims=True)


@lru_cache(maxsize=4096)
def speaker_belief_about_hearer(params: Params, ctx: Context) -> np.ndarray:
    """B[x_S, o, x_L]. Belief: self-sampled community prior times the signal. Record: L's recorded stance
    (the group's position for a stranger, L's own record o for a familiar L)."""
    _check(params)
    if params.hearer_model == "record":
        stance = recorded_stance(ctx)
        return _frozen(np.broadcast_to(_point_on_grid(stance)[None], (X.size, X.size, X.size)).copy())
    joint = credence_given_own(params, ctx)[:, None, :] * signal_likelihood(ctx)[None, :, :]
    return _frozen(joint / joint.sum(axis=2, keepdims=True))


def _stated(ctx: Context) -> float | None:
    """The shared phenomenon suite passes commitment_v4 contexts, which have no record fields."""
    return getattr(ctx, "stated", None)


def recorded_stance(ctx: Context) -> np.ndarray:
    """Where L's public record puts L, by signal o. With record_source "stated", only L's own statement
    counts, and without one the group's public position; otherwise o itself is L's record."""
    source = getattr(ctx, "record_source", "signal")
    if source == "stated":
        return np.full(X.size, ctx.local_mean if _stated(ctx) is None else _stated(ctx))
    if source != "signal":
        raise ValueError(f"unknown record_source {source!r}")
    return np.full(X.size, ctx.local_mean) if ctx.familiarity <= 0 else X.copy()


def listener_acceptance(params: Params, ctx: Context) -> np.ndarray:
    """How far L accepts p, by x_L: its belief, capped by what L has publicly committed to. Without
    commitments (accountability off) a statement binds L to nothing, and only the belief counts."""
    if _stated(ctx) is None or not params.accountability:
        return X.copy()
    return np.minimum(X, _stated(ctx))


def evidence_prior(ctx: Context) -> np.ndarray:
    return np.array([1.0 - ctx.known, ctx.known])


# ---------------------------------------------------------------- warrants, responses, liability


def warrants(params: Params, ctx: Context, utt: int, e: float) -> tuple[np.ndarray, np.ndarray]:
    """L's grounds, by x_L, to challenge u's content ('Nein') and its standing ('Woher?')."""
    content = e * np.maximum(1.0 - 2.0 * X, 0.0)
    d = params.disputability
    standing = np.zeros_like(X)
    if params.standing and utt == JA:
        standing = np.full_like(X, 1.0 - e) if params.ja_condition == "cg" else d * (1.0 - listener_acceptance(params, ctx))
    elif params.standing and utt == BEK:
        standing = np.full_like(X, d * (1.0 - ctx.acceptance))
    return content, standing


def standing_violation(params: Params, ctx: Context, utt: int, e: float) -> np.ndarray:
    """How far the party u names does not accept p, by x_L: ja 1 - x_L, bek 1 - pi (cg lexicon: 1 - e_L).
    The 'violation' liability basis; L's grounds to challenge (warrants) keep the d weight."""
    if not params.standing or utt not in (JA, BEK):
        return np.zeros_like(X)
    if utt == BEK:
        return np.full_like(X, 1.0 - ctx.acceptance)
    return np.full_like(X, 1.0 - e) if params.ja_condition == "cg" else 1.0 - listener_acceptance(params, ctx)


def _policy(params: Params, ctx: Context, utt: int, e: float) -> np.ndarray:
    """P(r | u, x_L, e_L), shape (R, x_L)."""
    out = np.zeros((len(RESPONSES), X.size))
    if "content" not in OBJECTS[utt]:
        out[0] = 1.0
        return out
    util = np.stack([np.zeros_like(X), *warrants(params, ctx, utt, e)])
    util -= np.array([0.0, params.response_cost, params.response_cost])[:, None]
    if not set(objects(params, utt)) & {"hearer", "public"}:
        util[2] = -np.inf  # nothing L could ask 'Woher?' about
    z = params.response_alpha * util
    z = np.exp(z - z.max(axis=0, keepdims=True))
    return z / z.sum(axis=0, keepdims=True)


def response_policy_all(params: Params, ctx: Context, utt: int, e_idx: int | None = None) -> np.ndarray:
    """P(r | u, x_L), shape (R, x_L); e_idx None averages over L's evidence (prior: known)."""
    if e_idx is not None:
        return _policy(params, ctx, utt, float(E[e_idx]))
    return sum(w * _policy(params, ctx, utt, float(e)) for w, e in zip(evidence_prior(ctx), E))


def response_policy(params: Params, ctx: Context, utt: int, xh_idx: int, e_idx: int | None = None) -> np.ndarray:
    return response_policy_all(params, ctx, utt, e_idx)[:, xh_idx]


def _claimed_credence(params: Params, utt: int) -> np.ndarray:
    """sviw presents S's own credence; every other commitment presents p as certain."""
    return X.copy() if (utt == SVIW and params.standing) else np.full_like(X, CLAIM)


def _expect_over_hearer(params: Params, ctx: Context, per_e) -> np.ndarray:
    """S's expectation of per_e(e) -> (x_S, x_L) over e_L and x_L; shape (x_S, o)."""
    b = speaker_belief_about_hearer(params, ctx)
    return sum(w * np.einsum("sh,soh->so", per_e(float(e)), b) for w, e in zip(evidence_prior(ctx), E))


def liability(params: Params, ctx: Context) -> np.ndarray:
    """lambda x expected warranted challenges, shape (U, x_S, o)."""
    _check(params)
    out = np.zeros((len(MESSAGES), X.size, X.size))
    if not params.accountability:
        return out
    expressive = params.ja_condition == "expressive" and params.standing
    for u in MESSAGES[1:]:
        overclaim = np.maximum(_claimed_credence(params, u) - X, 0.0)
        answerable = not (expressive and u == JA)

        def owed(e: float, u: int = u, overclaim: np.ndarray = overclaim, answerable: bool = answerable) -> np.ndarray:
            content, standing = warrants(params, ctx, u, e)
            if params.liability_basis == "violation":
                standing = standing_violation(params, ctx, u, e)
            return overclaim[:, None] * content[None, :] + (standing[None, :] if answerable else 0.0)

        out[u] = params.challenge_cost * _expect_over_hearer(params, ctx, owed)
    if expressive:  # Döring 2016; Gutzmann 2015: a use-condition S pays for when it fails, unchallenged
        out[JA] += params.challenge_cost * _expect_over_hearer(params, ctx, lambda e: np.broadcast_to(1.0 - listener_acceptance(params, ctx), (X.size, X.size)))
    return out


# ---------------------------------------------------------------- what u does to L's credence


def _pool(x_l: np.ndarray, sources: list[tuple[float, np.ndarray | float]]) -> np.ndarray:
    num, den = logit(np.clip(x_l, 1e-4, 1 - 1e-4)), 1.0
    for weight, cred in sources:
        num = num + weight * logit(np.clip(cred, 1e-4, 1 - 1e-4))
        den += weight
    return expit(num / den)


def response_effects(params: Params, ctx: Context, utt: int, s_cred: np.ndarray | float) -> np.ndarray:
    """L's credence after each response, shape (R, len(s_cred), x_L). Accepting commits L to the
    content (S and L as sources); bek adds the public at acceptance pi; 'Nein' leaves L's credence."""
    s = np.atleast_1d(np.asarray(s_cred, dtype=float))[:, None]
    xl = np.broadcast_to(X[None, :], (s.shape[0], X.size))
    out = np.stack([xl, xl, xl]).astype(float)
    if "content" not in OBJECTS[utt]:
        return out
    content = [(1.0, s), (1.0, s)]
    out[2] = _pool(xl, content)
    public = [(1.0, ctx.acceptance)] if "public" in objects(params, utt) else []
    out[0] = _pool(xl, content + public)
    return out


# ---------------------------------------------------------------- speaker and listener


def _costs(params: Params) -> np.ndarray:
    return np.array([0.0, 0.0, params.cost_marker, params.cost_marker, params.cost_marker])


def speaker(params: Params, ctx: Context) -> np.ndarray:
    """S(u | x_S, g, o), shape (U, x_S, g, o)."""
    xs = X[:, None]
    util = np.zeros((len(MESSAGES), X.size, G.size, X.size))
    liab = liability(params, ctx)
    for u in MESSAGES:
        c = np.clip(response_effects(params, ctx, u, _claimed_credence(params, u)), 1e-4, 1 - 1e-4)
        score = xs * np.log(c) + (1 - xs) * np.log(1 - c)

        def expect(f, u: int = u) -> np.ndarray:
            return _expect_over_hearer(params, ctx, lambda e: (_policy(params, ctx, u, e)[:, None, :] * f).sum(axis=0))

        persuade, accurate = expect(np.log(c)), expect(score)
        util[u] = G[None, :, None] * persuade[:, None, :] + (1 - G)[None, :, None] * accurate[:, None, :]
        util[u] -= liab[u][:, None, :] + _costs(params)[u]
    z = params.alpha * util
    z = np.exp(z - z.max(axis=0, keepdims=True))
    return z / z.sum(axis=0, keepdims=True)


def listener_posterior(params: Params, ctx: Context, utt: int, xh_idx: int, s1: np.ndarray | None = None) -> np.ndarray:
    """L's posterior over (x_S, g, o) after u, given its own credence."""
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
    post = listener_posterior(params, ctx, utt, xh_idx)
    e_xs = float(post.sum(axis=(1, 2)) @ X)
    resp = response_policy_all(params, ctx, utt)[:, xh_idx]
    effects = response_effects(params, ctx, utt, e_xs)[:, 0, xh_idx]
    presumed = np.einsum("sgo,soh,h->", post, speaker_belief_about_hearer(params, ctx), X)
    return {
        "E[g]": float(post.sum(axis=(0, 2)) @ G),
        "E[x_S]": e_xs,
        "adopt": float(resp @ effects),
        "presumed": float(presumed),
    }


# ---------------------------------------------------------------- correction, blame, common ground


def correction_owed(utt: int, params: Params | None = None) -> float:
    if params is not None and not params.accountability:
        return 0.0
    return 1.0 if "content" in OBJECTS[utt] else 0.0


def blame(params: Params, ctx: Context, utt: int, xh_idx: int) -> float:
    if utt == NULL or not params.accountability:
        return 0.0
    post = listener_posterior(params, ctx, utt, xh_idx).sum(axis=(1, 2))
    return float(post @ np.maximum(_claimed_credence(params, utt) - X, 0.0))


def common_ground(utt: int, response: str, params: Params | None = None) -> frozenset[str]:
    if response not in RESPONSES:
        raise ValueError(f"unknown response {response!r}")
    kept = set(OBJECTS[utt] if params is None else objects(params, utt)) - {"own"}
    if response == "challenge_content":
        return frozenset()
    if response == "challenge_standing":
        kept -= {"hearer", "public"}
    return frozenset(kept)
