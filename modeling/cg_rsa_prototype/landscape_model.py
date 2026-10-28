"""Framework v2: truth conditions over an epistemic landscape (modeling/framework_design.md).

v1 (commit 8354222c) extended principled_model.py with the speaker's evidence
(for soviel ich weiß) and the speaker's belief about the hearer. v2 adds
item-specific lexica: presupposition triggers (auch, wieder, factives) carry
only the weak "established" meaning, while ja keeps lexical uncertainty between
its weak and strong readings. Presupposition triggers and ja are not
alternatives to each other, so each paradigm declares its alternative set;
on every ja paradigm v2 is identical to v1.

Landscape components (listener's state space):
  p   p is true
  c   share of the community that accepts p (grid)
  h   the hearer already knew p; h ~ Bern(c) (the hearer is a community member)
  e   the speaker's evidence about p: strong or weak
  b   the speaker's belief about p (wrong with rate eps_strong / eps_weak by evidence)
Speaker-side latents: tau (honest / deceptive), beta (goal weight), lexicon of ja.

Utterances, with truth-conditional conjuncts over the landscape:
  null  —
  bare  p
  ja    p, and (weak lexicon) c >= theta_weak | (strong lexicon) h
  bek   p, and c >= theta_bek
  many  c >= theta_many                 ("many believe p")
  sviw  p, and e = weak                 ("soviel ich weiß": limited evidence)
  presup p, and c >= theta_weak         (presupposition trigger; weak reading only)

Literal listener: each conjunct is fallible testimony. The conjunct p is
accepted with credence rho_strong or rho_weak depending on the speaker's
evidence (a hedge lowers credence); other conjuncts with rho_strong.

Pure library: no I/O.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek", "many", "sviw", "presup")
NULL, BARE, JA, BEK, MANY, SVIW, PRESUP = range(len(UTTERANCES))
# Alternative sets per paradigm: ja paradigms (v1 set) and presupposition paradigms
JA_ALTERNATIVES: tuple[int, ...] = (NULL, BARE, JA, BEK, MANY, SVIW)
PRESUP_ALTERNATIVES: tuple[int, ...] = (NULL, BARE, PRESUP, BEK, MANY, SVIW)
C_GRID = np.linspace(0.05, 0.95, 10)
BETA_GRID = np.linspace(0.0, 1.0, 5)
LEXICA: tuple[str, ...] = ("weak", "strong")
VARIANTS: tuple[str, ...] = ("full", "no_self_sampling", "no_reliability", "ja_weak_only", "ja_strong_only")
# Reasoning ablations (added after the v2 freeze; frozen variants are unchanged):
#   literal_speaker   the speaker says true things at least cost, with no informativeness or goal term
#   literal_listener  the listener updates on the utterance as fallible testimony (L0) and draws
#                     no inference about the speaker's type, goal or reading of ja
ABLATIONS: tuple[str, ...] = ("literal_speaker", "literal_listener")
# Further reading of ja (added after the v2 freeze): the disjunctive condition of Gutzmann
# (common knowledge or verifiable on the spot) and Lindner/Zimmermann (shared, or the hearer has
# sufficient evidence): p and (the hearer knows p or p is established). It occupies the strong slot.
READING_VARIANTS: tuple[str, ...] = ("ja_disjunctive",)
LOG_FLOOR = np.log(1e-12)
WEAK, STRONG = 0, 1  # evidence index


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0
    consensus_mean: float = 0.5
    consensus_concentration: float = 4.0
    truth_baseline: float = 0.3
    prior_strong_evidence: float = 0.6
    eps_strong: float = 0.05  # honest speaker's error rate with strong evidence
    eps_weak: float = 0.25  # ... with weak evidence
    theta_weak: float = 0.3
    theta_bek: float = 0.8
    theta_many: float = 0.5
    prior_strong_lexicon: float = 0.5
    rho_strong: float = 0.6  # literal credence for testimony backed by strong evidence
    rho_weak: float = 0.3  # ... by weak evidence
    eps_sincerity: float = 0.02
    cost_bare: float = 0.1
    cost_ja: float = 0.15
    cost_bek: float = 0.25
    cost_many: float = 0.25
    cost_sviw: float = 0.3
    cost_presup: float = 0.15
    reliability: float = 0.8
    memory_accuracy: float = 0.75
    variant: str = "full"


def _check_variant(params: Params) -> None:
    allowed = VARIANTS + ABLATIONS + READING_VARIANTS
    if params.variant not in allowed:
        raise ValueError(f"variant must be one of {allowed}, got {params.variant!r}")


def consensus_prior(params: Params) -> np.ndarray:
    a = params.consensus_mean * params.consensus_concentration
    b = (1.0 - params.consensus_mean) * params.consensus_concentration
    dens = C_GRID ** (a - 1.0) * (1.0 - C_GRID) ** (b - 1.0)
    return dens / dens.sum()


def world_prior(params: Params, known_consensus: int | None = None) -> np.ndarray:
    """P(p, c, h, e), shape (2, C, 2, 2).

    known_consensus: grid index of a consensus level that is common ground in the context
    (both interlocutors were told it), so the prior over c is a point mass.
    """
    pc = consensus_prior(params)
    if known_consensus is not None:
        pc = (np.arange(C_GRID.size) == known_consensus).astype(float)
    p_true = params.truth_baseline + (1.0 - params.truth_baseline) * C_GRID
    p_dist = np.stack([1.0 - p_true, p_true])
    h_dist = np.stack([1.0 - C_GRID, C_GRID]).T  # (C, h)
    e_dist = np.array([1.0 - params.prior_strong_evidence, params.prior_strong_evidence])
    return p_dist[:, :, None, None] * pc[None, :, None, None] * h_dist[None, :, :, None] * e_dist[None, None, None, :]


def _grids() -> dict[str, np.ndarray]:
    shape = (2, C_GRID.size, 2, 2)
    p, c, h, e = np.meshgrid(np.arange(2), C_GRID, np.arange(2), np.arange(2), indexing="ij")
    return {"p": p == 1, "c": c, "h": h == 1, "weak_evidence": e == WEAK, "shape": shape}


def conjuncts(params: Params, lexicon: str) -> list[list[tuple[str, np.ndarray]]]:
    """Per utterance: (kind, truth over (p, c, h, e)); kind 'p' uses evidence-dependent credence."""
    g = _grids()
    established = g["c"] >= params.theta_weak
    if lexicon == "weak":
        ja_extra = established
    elif params.variant == "ja_disjunctive":
        ja_extra = g["h"] | established
    else:
        ja_extra = g["h"]
    return [
        [],
        [("p", g["p"])],
        [("p", g["p"]), ("other", ja_extra)],
        [("p", g["p"]), ("other", g["c"] >= params.theta_bek)],
        [("other", g["c"] >= params.theta_many)],
        [("p", g["p"]), ("other", g["weak_evidence"])],
        [("p", g["p"]), ("other", g["c"] >= params.theta_weak)],
    ]


def _soft_truth(params: Params, lexicon: str) -> np.ndarray:
    """Fallible-testimony factor of each utterance over (p, c, h, e), shape (U, 2, C, 2, 2)."""
    g = _grids()
    rho_p = np.where(g["weak_evidence"], params.rho_weak, params.rho_strong)
    soft = []
    for parts in conjuncts(params, lexicon):
        factor = np.ones(g["shape"])
        for kind, truth in parts:
            rho = rho_p if kind == "p" else params.rho_strong
            factor = factor * (rho * truth + (1.0 - rho))
        soft.append(factor)
    return np.stack(soft)


def _literal_likelihood(params: Params, lexicon: str, known_consensus: int | None = None) -> np.ndarray:
    """Factor f_u(w) / Z_u with Z_u = sum_w P(w) f_u(w), so that P(w) times it is L0(w | u)."""
    soft = _soft_truth(params, lexicon)
    totals = (soft * world_prior(params, known_consensus)[None]).sum(axis=(1, 2, 3, 4), keepdims=True)
    return soft / np.where(totals > 0, totals, 1.0)


def literal_listener(params: Params, lexicon: str, known_consensus: int | None = None) -> np.ndarray:
    """L0(p, c, h, e | u), shape (U, 2, C, 2, 2)."""
    return _literal_likelihood(params, lexicon, known_consensus) * world_prior(params, known_consensus)[None]


def truth_table(params: Params, lexicon: str) -> np.ndarray:
    """Hard truth of each utterance over (p, c, h, e), shape (U, 2, C, 2, 2)."""
    g = _grids()
    out = []
    for parts in conjuncts(params, lexicon):
        truth = np.ones(g["shape"], dtype=bool)
        for _, t in parts:
            truth = truth & t
        out.append(truth)
    return np.stack(out).astype(float)


def speaker(params: Params, lexicon: str, hearer_belief: float | None = None,
            known_consensus: int | None = None,
            alternatives: tuple[int, ...] = JA_ALTERNATIVES) -> np.ndarray:
    """S1(u | b, e, c, tau, beta), shape (2 b, 2 e, C, 2 tau, B, U).

    hearer_belief: the speaker's probability that the hearer knows p; default c.
    known_consensus: grid index of a consensus level that is already common ground, so
    conveying it is uninformative (production experiment contexts).
    alternatives: utterances available in the paradigm; others get probability 0.
    """
    l0 = literal_listener(params, lexicon, known_consensus)
    truth = truth_table(params, lexicon)
    cost = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek, params.cost_many, params.cost_sviw,
                     params.cost_presup])
    available = np.isin(np.arange(len(UTTERANCES)), alternatives).astype(float)[:, None, None, None]
    # Informativeness about (p, c, e) as the speaker sees them; hearer knowledge marginalised in L0
    inform = np.maximum(np.log(np.maximum(l0.sum(axis=3), 1e-12)), LOG_FLOOR)  # (U, p, C, e)
    persuade = np.maximum(np.log(np.maximum(l0[:, 1].sum(axis=(1, 2, 3)), 1e-12)), LOG_FLOOR)  # (U,)
    h_prob = C_GRID if hearer_belief is None else np.full(C_GRID.size, hearer_belief)
    h_given = np.stack([1.0 - h_prob, h_prob])  # (h, C)
    sincerity = np.einsum("upche,hc->upce", truth, h_given)  # (U, b, C, e)

    pragmatic = 0.0 if params.variant == "literal_speaker" else 1.0
    out = np.zeros((2, 2, C_GRID.size, 2, BETA_GRID.size, len(UTTERANCES)))
    for bi, beta in enumerate(BETA_GRID):
        gain = (1.0 - beta) * inform + beta * persuade[:, None, None, None]
        utility = pragmatic * gain - cost[:, None, None, None]
        scores = params.alpha * utility
        base = available * np.exp(scores - scores.max(axis=0, keepdims=True))  # (U, b, C, e)
        honest = (params.eps_sincerity + (1.0 - params.eps_sincerity) * sincerity) * base
        for tau, weights in ((0, base), (1, honest)):
            normalised = weights / weights.sum(axis=0, keepdims=True)  # (U, b, C, e)
            out[:, :, :, tau, bi, :] = np.transpose(normalised, (1, 3, 2, 0))  # (b, e, C, U)
    return out


def _lexicon_prior(params: Params) -> np.ndarray:
    if params.variant == "ja_weak_only":
        return np.array([1.0, 0.0])
    if params.variant in ("ja_strong_only", "ja_disjunctive"):
        return np.array([0.0, 1.0])
    return np.array([1.0 - params.prior_strong_lexicon, params.prior_strong_lexicon])


def listener_joint(params: Params, known_consensus: int | None = None,
                   alternatives: tuple[int, ...] = JA_ALTERNATIVES) -> np.ndarray:
    """Unnormalised P(p, c, h, e, b, tau, beta, lexicon, u), shape (2, C, 2, 2, 2, 2, B, L, U).

    known_consensus: grid index of a consensus level that is common ground in the context
    (the comprehension and production instructions state it); both the listener's prior
    and the speaker's literal listener then treat c as known.
    """
    _check_variant(params)
    prior = world_prior(params, known_consensus)  # (p, C, h, e)
    if params.variant == "no_self_sampling":
        h_marginal = prior.sum(axis=(0, 1, 3))
        prior = prior.sum(axis=2, keepdims=True) * (h_marginal / h_marginal.sum())[None, None, :, None]
    eps = np.array([params.eps_weak, params.eps_strong])  # by e
    b_given = np.zeros((2, 2, 2))  # (p, e, b)
    for p in range(2):
        for e in range(2):
            b_given[p, e, p] = 1.0 - eps[e]
            b_given[p, e, 1 - p] = eps[e]
    reliability = 1.0 if params.variant == "no_reliability" else params.reliability
    tau_prior = np.array([1.0 - reliability, reliability])
    beta_prior = np.full(BETA_GRID.size, 1.0 / BETA_GRID.size)
    lex_prior = _lexicon_prior(params)

    if params.variant == "literal_listener":
        # L0 per reading of ja, mixed by the lexicon prior; speaker latents keep their priors
        lik = np.stack([_literal_likelihood(params, lex, known_consensus) for lex in LEXICA])  # (L, U, p, C, h, e)
        s1 = np.transpose(lik, (2, 3, 4, 5, 0, 1))[:, :, :, :, None, None, None]  # (p, C, h, e, 1, 1, 1, L, U)
    else:
        s1 = np.stack([speaker(params, lex, known_consensus=known_consensus, alternatives=alternatives)
                       for lex in LEXICA])  # (L, b, e, C, tau, B, U)
        # -> (C, e, b, tau, B, L, U), then align to (p, C, h, e, b, tau, B, L, U)
        s1 = np.transpose(s1, (3, 2, 1, 4, 5, 0, 6))[None, :, None]  # (1, C, 1, e, b, tau, B, L, U)
    joint = (
        prior[:, :, :, :, None, None, None, None, None]
        * b_given[:, None, None, :, :, None, None, None, None]
        * tau_prior[None, None, None, None, None, :, None, None, None]
        * beta_prior[None, None, None, None, None, None, :, None, None]
        * lex_prior[None, None, None, None, None, None, None, :, None]
    )
    return joint * s1


AXES = "pchebtgl"  # p, c, h, e, b, tau, beta(goal), lexicon; utterance u last


def posterior(params: Params, hearer_knew: int | None = None, memory: int | None = None,
              p_revealed: int | None = None, known_consensus: int | None = None,
              alternatives: tuple[int, ...] = JA_ALTERNATIVES) -> dict[str, np.ndarray]:
    joint = listener_joint(params, known_consensus, alternatives)
    if hearer_knew is not None:
        joint = joint * (np.arange(2) == hearer_knew)[None, None, :, None, None, None, None, None, None]
    if memory is not None:
        acc = params.memory_accuracy
        joint = joint * np.where(np.arange(2) == memory, acc, 1.0 - acc)[:, None, None, None, None, None, None, None, None]
    if p_revealed is not None:
        joint = joint * (np.arange(2) == p_revealed)[:, None, None, None, None, None, None, None, None]
    total = joint.sum(axis=tuple(range(8)))
    post = joint / np.where(total > 0, total, 1.0)
    spec = AXES + "u"
    return {
        "belief_p": np.einsum(f"{spec},p->u", post, np.arange(2.0)),
        "trust": np.einsum(f"{spec},t->u", post, np.arange(2.0)),
        "goal": np.einsum(f"{spec},g->u", post, BETA_GRID),
        "consensus": np.einsum(f"{spec},c->u", post, C_GRID),
        "strong_lexicon": np.einsum(f"{spec},l->u", post, np.arange(2.0)),
        "weak_evidence": np.einsum(f"{spec},e->u", post, (np.arange(2) == WEAK).astype(float)),
    }


def production(params: Params, consensus: float, goal_weights: np.ndarray, options: tuple[int, ...],
               hearer_belief: float | None = None, consensus_in_cg: bool = True) -> np.ndarray:
    """Choice probabilities of an honest speaker who believes p, over a restricted option set.

    consensus: the community acceptance the speaker knows (nearest grid value);
    consensus_in_cg: whether that level is already common ground (true in the experiment);
    goal_weights: distribution over BETA_GRID; marginalises evidence and ja's lexicon.
    """
    ci = int(np.argmin(np.abs(C_GRID - consensus)))
    e_prior = np.array([1.0 - params.prior_strong_evidence, params.prior_strong_evidence])
    probs = np.zeros(len(options))
    lex_prior = _lexicon_prior(params)
    for li, lex in enumerate(LEXICA):
        if lex_prior[li] == 0:
            continue
        s1 = speaker(params, lex, hearer_belief=hearer_belief,
                     known_consensus=ci if consensus_in_cg else None)[1, :, ci, 1]  # b = 1, honest: (e, B, U)
        restricted = s1[..., list(options)]
        restricted = restricted / restricted.sum(axis=-1, keepdims=True)
        probs += lex_prior[li] * np.einsum("e,g,egu->u", e_prior, goal_weights, restricted)
    return probs


def with_reliability(params: Params, reliability: float) -> Params:
    return replace(params, reliability=reliability)
