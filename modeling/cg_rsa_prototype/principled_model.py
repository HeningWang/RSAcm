"""Consensus markers, presupposition and vigilance from four RSA principles.

1. Standard RSA: the speaker chooses utterances for informativeness about the
   world (here: p and how widely p is accepted) plus a goal weight beta on the
   listener's belief in p; the listener inverts the speaker.
2. Utterance meanings are ordinary truth conditions about who accepts p; there
   is no at-issue / not-at-issue machinery.
       null  T
       bare  p
       ja    p and c >= theta_weak   (weak lexicon: p is accessible / established)
             p and the hearer knows p (strong lexicon: p is already shared)
       bek   p and c >= theta_bek    (p is generally known)
       many  c >= theta_many         ("many believe p"; p only implicated)
   Presupposition triggers convey the same "taken as shared" content as ja.
3. The listener is a member of the community: whether she already knew p is a
   sample, h ~ Bern(c), and so evidence about consensus claims.
4. Testimony is weighed by reliability. At the literal level each conjunct of
   a claim is fallible testimony accepted with credence rho_0, so a claim that
   many people accept p is evidence for p over and above "p" (rho_0 = 1 gives
   classical hard semantics). At the pragmatic level speakers are honest (say
   what they believe is probably true, and can be mistaken) or deceptive.

ja's meaning is not fixed: the listener has lexical uncertainty over the weak
and strong lexicon (Bergen, Levy & Goodman 2016) and infers it jointly.

Model variants switch off principles 3 or 4 or fix ja's lexicon, so that model
comparison shows which assumptions the published patterns require.

Pure library: no I/O.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek", "many")
NULL, BARE, JA, BEK, MANY = range(len(UTTERANCES))
C_GRID = np.linspace(0.05, 0.95, 10)
BETA_GRID = np.linspace(0.0, 1.0, 5)
LEXICA: tuple[str, ...] = ("weak", "strong")
VARIANTS: tuple[str, ...] = ("full", "no_self_sampling", "no_reliability", "ja_weak_only", "ja_strong_only")
LOG_FLOOR = np.log(1e-12)


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0
    # World: consensus prior (discretised Beta), and how consensus tracks truth
    consensus_mean: float = 0.4
    consensus_concentration: float = 4.0
    truth_baseline: float = 0.3  # P(p | nobody accepts p); P(p | c) = b0 + (1 - b0) c
    speaker_error: float = 0.1  # an honest speaker's belief about p is wrong
    # Lexicon
    theta_weak: float = 0.3
    theta_bek: float = 0.8
    theta_many: float = 0.5
    prior_strong_lexicon: float = 0.5
    # Speaker
    literal_credence: float = 0.8  # rho_0: credence the literal listener gives each conjunct
    eps_sincerity: float = 0.02
    cost_bare: float = 0.1
    cost_ja: float = 0.15
    cost_bek: float = 0.25
    cost_many: float = 0.25
    # Listener
    reliability: float = 0.8  # prior P(honest speaker)
    memory_accuracy: float = 0.75  # Giunta paradigm: P(memory trace matches p)
    variant: str = "full"


def _check_variant(params: Params) -> None:
    if params.variant not in VARIANTS:
        raise ValueError(f"variant must be one of {VARIANTS}, got {params.variant!r}")


def consensus_prior(params: Params) -> np.ndarray:
    a = params.consensus_mean * params.consensus_concentration
    b = (1.0 - params.consensus_mean) * params.consensus_concentration
    dens = C_GRID ** (a - 1.0) * (1.0 - C_GRID) ** (b - 1.0)
    return dens / dens.sum()


def _truth_given_consensus(params: Params) -> np.ndarray:
    return params.truth_baseline + (1.0 - params.truth_baseline) * C_GRID


def world_prior(params: Params) -> np.ndarray:
    """P(p, c, h), shape (2, C, 2): h ~ Bern(c) for a listener who is a community member."""
    pc = consensus_prior(params)
    p_true = _truth_given_consensus(params)
    p_dist = np.stack([1.0 - p_true, p_true])  # (p, C)
    h_dist = np.stack([1.0 - C_GRID, C_GRID])  # (h, C)
    return p_dist[:, :, None] * pc[None, :, None] * h_dist.T[None, :, :]


def conjuncts(params: Params, lexicon: str) -> list[list[np.ndarray]]:
    """Truth of each conjunct of each utterance over (p, c, h)."""
    shape = (2, C_GRID.size, 2)
    p = np.broadcast_to(np.arange(2)[:, None, None] == 1, shape)
    c = C_GRID[None, :, None]
    h = np.broadcast_to(np.arange(2)[None, None, :] == 1, shape)
    ja_extra = np.broadcast_to(c >= params.theta_weak, shape) if lexicon == "weak" else h
    return [
        [],
        [p],
        [p, ja_extra],
        [p, np.broadcast_to(c >= params.theta_bek, shape)],
        [np.broadcast_to(c >= params.theta_many, shape)],
    ]


def meanings(params: Params, lexicon: str) -> np.ndarray:
    """Truth of each utterance (conjunction of its conjuncts) in each (p, c, h), shape (U, 2, C, 2)."""
    shape = (2, C_GRID.size, 2)
    return np.stack([
        np.logical_and.reduce(parts) if parts else np.ones(shape, dtype=bool)
        for parts in conjuncts(params, lexicon)
    ]).astype(float)


def literal_listener(params: Params, lexicon: str) -> np.ndarray:
    """L0(p, c, h | u) ∝ P(p, c, h) ∏_conjuncts [rho_0 ⟦conjunct⟧ + (1 − rho_0)], shape (U, 2, C, 2)."""
    rho = params.literal_credence
    soft = np.stack([
        np.prod([rho * part + (1.0 - rho) for part in parts], axis=0) if parts
        else np.ones((2, C_GRID.size, 2))
        for parts in conjuncts(params, lexicon)
    ])
    joint = soft * world_prior(params)[None]
    totals = joint.sum(axis=(1, 2, 3), keepdims=True)
    return joint / np.where(totals > 0, totals, 1.0)


def speaker(params: Params, lexicon: str) -> np.ndarray:
    """S1(u | b, c, honest, beta), shape (2 b, C, 2 tau, B, U); tau 0 = deceptive, 1 = honest."""
    l0 = literal_listener(params, lexicon)
    truth = meanings(params, lexicon)
    cost = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek, params.cost_many])
    # Informativeness about (p, c) as the speaker sees it (her belief b about p; h unknown)
    inform = np.log(np.maximum(l0.sum(axis=3), 1e-12))  # (U, p, C)
    inform = np.maximum(inform, LOG_FLOOR)
    persuade = np.maximum(np.log(np.maximum(l0[:, 1].sum(axis=(1, 2)), 1e-12)), LOG_FLOOR)  # (U,)
    h_given_c = np.stack([1.0 - C_GRID, C_GRID])  # (h, C)
    # Probability the speaker assigns to u being true: believes p = b, hearer knows with prob c
    sincerity = np.einsum("upch,hc->upc", truth, h_given_c)  # (U, b, C)

    out = np.zeros((2, C_GRID.size, 2, BETA_GRID.size, len(UTTERANCES)))
    for bi, beta in enumerate(BETA_GRID):
        utility = (1.0 - beta) * inform + beta * persuade[:, None, None] - cost[:, None, None]  # (U, b, C)
        scores = params.alpha * utility
        scores = scores - scores.max(axis=0, keepdims=True)
        base = np.exp(scores)  # (U, b, C)
        honest = (params.eps_sincerity + (1.0 - params.eps_sincerity) * sincerity) * base
        for tau, weights in ((0, base), (1, honest)):
            normalised = weights / weights.sum(axis=0, keepdims=True)
            out[:, :, tau, bi, :] = np.moveaxis(normalised, 0, -1)
    return out


def listener_joint(params: Params) -> np.ndarray:
    """Unnormalised P(p, c, h, b, tau, beta, lexicon, u), shape (2, C, 2, 2, 2, B, L, U)."""
    _check_variant(params)
    prior_pch = world_prior(params)
    if params.variant == "no_self_sampling":
        # The listener does not treat her own knowledge as a sample of the community
        h_marginal = prior_pch.sum(axis=(0, 1))
        prior_pch = prior_pch.sum(axis=2, keepdims=True) * (h_marginal / h_marginal.sum())[None, None, :]
    error = params.speaker_error
    b_given_p = np.array([[1.0 - error, error], [error, 1.0 - error]])  # (p, b)
    reliability = 1.0 if params.variant == "no_reliability" else params.reliability
    tau_prior = np.array([1.0 - reliability, reliability])
    beta_prior = np.full(BETA_GRID.size, 1.0 / BETA_GRID.size)
    if params.variant == "ja_weak_only":
        lex_prior = np.array([1.0, 0.0])
    elif params.variant == "ja_strong_only":
        lex_prior = np.array([0.0, 1.0])
    else:
        lex_prior = np.array([1.0 - params.prior_strong_lexicon, params.prior_strong_lexicon])

    s1 = np.stack([speaker(params, lex) for lex in LEXICA], axis=0)  # (L, b, C, tau, B, U)
    s1 = np.transpose(s1, (1, 2, 3, 4, 0, 5))  # (b, C, tau, B, L, U)
    joint = (
        prior_pch[:, :, :, None, None, None, None, None]
        * b_given_p[:, None, None, :, None, None, None, None]
        * tau_prior[None, None, None, None, :, None, None, None]
        * beta_prior[None, None, None, None, None, :, None, None]
        * lex_prior[None, None, None, None, None, None, :, None]
    )
    # Align S1 (b, C, tau, B, L, U) to joint axes (p, C, h, b, tau, B, L, U)
    s1_aligned = np.transpose(s1, (1, 0, 2, 3, 4, 5))[None, :, None]  # (1, C, 1, b, tau, B, L, U)
    return joint * s1_aligned


def posterior(params: Params, hearer_knew: int | None = None, memory: int | None = None,
              p_revealed: int | None = None) -> dict[str, np.ndarray]:
    """L1 marginals per utterance given what the listener observes.

    hearer_knew  whether she already accepted p (None: unobserved)
    memory       Giunta paradigm: a memory trace about p, accurate with memory_accuracy
    p_revealed   Mazzarella paradigm: p is later revealed
    """
    joint = listener_joint(params)
    if hearer_knew is not None:
        mask = np.zeros(2)
        mask[hearer_knew] = 1.0
        joint = joint * mask[None, None, :, None, None, None, None, None]
    if memory is not None:
        acc = params.memory_accuracy
        likelihood = np.where(np.arange(2) == memory, acc, 1.0 - acc)  # over p
        joint = joint * likelihood[:, None, None, None, None, None, None, None]
    if p_revealed is not None:
        mask = np.zeros(2)
        mask[p_revealed] = 1.0
        joint = joint * mask[:, None, None, None, None, None, None, None]
    total = joint.sum(axis=(0, 1, 2, 3, 4, 5, 6))
    post = joint / np.where(total > 0, total, 1.0)
    return {
        "belief_p": post[1].sum(axis=(0, 1, 2, 3, 4, 5)),
        "trust": post.sum(axis=(0, 1, 2, 3, 5, 6))[1],
        "goal": np.einsum("pchbtglu,g->u", post, BETA_GRID),
        "consensus": np.einsum("pchbtglu,c->u", post, C_GRID),
        "strong_lexicon": post.sum(axis=(0, 1, 2, 3, 4, 5))[1],
        "naturalness": total,
    }


# Speaker reliability of the paradigms (prior P(honest))
NEUTRAL, ADVERTISER, UNRELIABLE, DISCUSSANT = 0.85, 0.6, 0.4, 0.7


def targets(params: Params) -> dict[str, float]:
    """Signed statistics for T1-T4 and the hearer-knowledge crossover.

    The generic presupposition of T1-T3 is the 'taken as shared' utterance (ja's content).
    """
    from dataclasses import replace

    ads = replace(params, reliability=ADVERTISER)
    new, supp = posterior(ads, hearer_knew=0), posterior(ads, hearer_knew=1)
    adv_new = new["belief_p"][JA] - new["belief_p"][BARE]
    adv_supp = supp["belief_p"][JA] - supp["belief_p"][BARE]

    falsified = posterior(replace(params, reliability=NEUTRAL), p_revealed=0)
    trust = falsified["trust"]

    def detection(reliability: float) -> tuple[float, float]:
        post = posterior(replace(params, reliability=reliability), hearer_knew=0, memory=0)
        return 1.0 - post["belief_p"][BARE], 1.0 - post["belief_p"][JA]

    det_bare_rel, det_ja_rel = detection(NEUTRAL)
    det_bare_unr, det_ja_unr = detection(UNRELIABLE)

    ours = replace(params, reliability=DISCUSSANT)
    naive, knower = posterior(ours, hearer_knew=0), posterior(ours, hearer_knew=1)
    return {
        "t1_presup_advantage_new": float(adv_new),
        "t1_interaction": float(adv_new - adv_supp),
        "t2_trust_presup_minus_bare": float(trust[JA] - trust[BARE]),
        "t2_trust_implicate_minus_said": float(trust[MANY] - max(trust[JA], trust[BARE])),
        "t3_detection_gap_reliable": float(det_bare_rel - det_ja_rel),
        "t3_gap_shrinks_unreliable": float((det_bare_rel - det_ja_rel) - (det_bare_unr - det_ja_unr)),
        "t4_goal_ja_minus_bek": float(naive["goal"][JA] - naive["goal"][BEK]),
        "t4_belief_ja_minus_bek": float(naive["belief_p"][JA] - naive["belief_p"][BEK]),
        "crossover_knower_bek_minus_ja": float(knower["belief_p"][BEK] - knower["belief_p"][JA]),
        "strong_lexicon_after_ja_naive": float(naive["strong_lexicon"][JA]),
    }


EQUAL_TRUST_TOLERANCE = 0.10
EQUAL_GOAL_TOLERANCE = 0.05


def targets_met(t: dict[str, float]) -> dict[str, bool]:
    return {
        "T1_thoma": t["t1_presup_advantage_new"] > 0 and t["t1_interaction"] > 0,
        "T2_mazzarella": abs(t["t2_trust_presup_minus_bare"]) < EQUAL_TRUST_TOLERANCE
        and t["t2_trust_implicate_minus_said"] > 0,
        "T3_giunta": t["t3_detection_gap_reliable"] > 0 and t["t3_gap_shrinks_unreliable"] > 0,
        "T4_own_data": abs(t["t4_goal_ja_minus_bek"]) < EQUAL_GOAL_TOLERANCE
        and t["t4_belief_ja_minus_bek"] > 0,
        "crossover": t["t4_belief_ja_minus_bek"] > 0 and t["crossover_knower_bek_minus_ja"] > 0,
    }
