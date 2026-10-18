"""Consensus markers as a test ground for Scontras & Tonhauser (2025)-style CG-RSA.

Architecture of Scontras & Tonhauser (2025, SuB 29), "Projection without
lexically-specified presupposition: A model for know" (WebPPL code:
github.com/judith-tonhauser/SuB29-Scontras-Tonhauser, models/2-backoff-to-prior):

- worlds are tuples of binary features;
- the speaker holds private assumptions A about the common ground, drawn from a
  small set of observation-based assumption sets with hand-set prior weights;
- the literal listener interprets relative to A and returns the answer to the QUD;
- the speaker is truthful and maximises alpha * (log L0(QUD answer) - cost);
- the pragmatic listener jointly infers the world and A;
- slider responses back off to the prior with probability 1 - exp(-KL / tau).

Consensus-marker instantiation and extensions:

- worlds w = (p, kg, kh, act): p true; p is community knowledge (kg); the hearer
  knows p (kh); the recommended action is good (act). Knowledge is factive.
- bekanntlich asserts kg (at-issue, part of its truth conditions); ja and bare
  carry use conditions on A (not-at-issue); null gives only the recommendation.
- the QUD (p? vs act?) is inferred by the listener (Kao et al. 2014); inferred
  goal strength is P(QUD = act?).
- CG content is linked to the action only when put on the table: without
  mentioning p, the literal listener uses p for act with probability salience_null.
- marker-specific update routes (cf. Anderson 2021, CG vs private belief): only
  at-issue content is scrutinised by the KL back-off before it updates private
  belief and adoption; not-at-issue content is accommodated. The "uniform" route
  scrutinises all conveyed content for every marker.

Pure library: no I/O.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np

FEATURES: tuple[str, ...] = ("p", "kg", "kh", "act")
UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek")
QUDS: tuple[str, ...] = ("p", "act")
ASSUMPTIONS: tuple[str, ...] = ("none", "p", "dyad", "community", "both")
ASSUMPTION_CONSTRAINTS: tuple[tuple[str, ...], ...] = (
    (),
    ("p",),
    ("p", "kh"),
    ("p", "kg"),
    ("p", "kh", "kg"),
)
JA_SEMANTICS: tuple[str, ...] = ("weak", "strong")
UPDATE_ROUTES: tuple[str, ...] = ("marker_specific", "uniform")
CONTEXTS: tuple[str, ...] = ("shared", "new")
NULL, BARE, JA, BEK = range(len(UTTERANCES))
ACT_QUD = QUDS.index("act")
LISTENER_AXES = (0, 1, 2)  # world, assumption set, QUD


def _make_worlds() -> dict[str, np.ndarray]:
    rows = np.array(list(itertools.product([0, 1], repeat=len(FEATURES))))
    return {name: rows[:, i] for i, name in enumerate(FEATURES)}


WORLDS: dict[str, np.ndarray] = _make_worlds()
N_WORLDS = WORLDS["p"].size
# Membership of each world in each assumption set (hard, as interpreted by L0).
MEMBERSHIP = np.array(
    [[all(WORLDS[f][w] == 1 for f in cons) for w in range(N_WORLDS)] for cons in ASSUMPTION_CONSTRAINTS],
    dtype=float,
)


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0  # Scontras & Tonhauser's back-off model
    qud_prior_act: float = 0.5
    # World prior
    prior_community: float = 0.5  # P(kg = 1); kg = 1 implies p
    prior_p_private: float = 0.5  # P(p | kg = 0)
    hearer_knows_if_community: float = 0.8  # P(kh = 1 | p, kg = 1)
    hearer_knows_if_private: float = 0.2  # P(kh = 1 | p, kg = 0)
    act_if_p: float = 0.8
    act_if_not_p: float = 0.3
    # Prior weights over assumption sets (none, p, dyad, community, both)
    weight_none: float = 1.0
    weight_p: float = 2.0
    weight_dyad: float = 2.0
    weight_community: float = 2.0
    weight_both: float = 1.0
    # Speaker's assumptions may misjudge hearer or community knowledge
    misjudge_hearer: float = 0.2
    misjudge_community: float = 0.1
    # Use conditions and costs
    ja_semantics: str = "weak"
    eps_use: float = 0.05
    eps_bare: float = 0.3
    cost_bare: float = 0.2
    cost_ja: float = 0.2
    cost_bek: float = 0.4
    salience_null: float = 0.3
    # Response back-off (Scontras & Tonhauser use exp(-KL / 3))
    update_route: str = "marker_specific"
    backoff_temperature: float = 3.0
    # Ablation: bekanntlich's Known_G as at-issue truth condition (default) or as a
    # not-at-issue use condition on A, like ja
    bek_at_issue: bool = True


def world_prior(params: Params) -> np.ndarray:
    w = WORLDS
    p_true = np.where(w["kg"] == 1, 1.0, params.prior_p_private)
    hearer = np.where(
        w["p"] == 0,
        0.0,
        np.where(w["kg"] == 1, params.hearer_knows_if_community, params.hearer_knows_if_private),
    )
    act = np.where(w["p"] == 1, params.act_if_p, params.act_if_not_p)

    def bern(x: np.ndarray, rate: np.ndarray | float) -> np.ndarray:
        return np.where(x == 1, rate, 1.0 - rate)

    return (
        bern(w["kg"], params.prior_community)
        * bern(w["p"], p_true)
        * bern(w["kh"], hearer)
        * bern(w["act"], act)
    )


def assumption_prior(params: Params) -> np.ndarray:
    weights = np.array(
        [params.weight_none, params.weight_p, params.weight_dyad, params.weight_community, params.weight_both]
    )
    return weights / weights.sum()


def veridicality(params: Params) -> np.ndarray:
    """Soft version of S&T's condition that the world is in A, shape (world, A).

    The speaker never takes a false p for granted; assumptions about hearer or
    community knowledge can be wrong with the misjudgment rates.
    """
    rates = {"p": 0.0, "kh": params.misjudge_hearer, "kg": params.misjudge_community}
    out = np.ones((N_WORLDS, len(ASSUMPTIONS)))
    for a, constraints in enumerate(ASSUMPTION_CONSTRAINTS):
        for feature in constraints:
            out[:, a] *= np.where(WORLDS[feature] == 1, 1.0, rates[feature])
    return out


def truth(params: Params) -> np.ndarray:
    """At-issue truth conditions, shape (world, utterance)."""
    w = WORLDS
    bek = (w["p"] == 1) & (w["kg"] == 1) if params.bek_at_issue else w["p"] == 1
    return np.stack([np.ones(N_WORLDS), w["p"] == 1, w["p"] == 1, bek], axis=-1).astype(float)


def use_conditions(params: Params) -> np.ndarray:
    """Not-at-issue use conditions on the speaker's assumptions, shape (A, utterance)."""
    if params.ja_semantics not in JA_SEMANTICS:
        raise ValueError(f"ja_semantics must be one of {JA_SEMANTICS}, got {params.ja_semantics!r}")
    out = np.ones((len(ASSUMPTIONS), len(UTTERANCES)))
    for a, constraints in enumerate(ASSUMPTION_CONSTRAINTS):
        assumes_hearer = "kh" in constraints
        if params.ja_semantics == "strong":
            ja_ok = assumes_hearer
        else:
            ja_ok = assumes_hearer or "kg" in constraints
        out[a, JA] = 1.0 if ja_ok else params.eps_use
        out[a, BARE] = params.eps_bare if assumes_hearer else 1.0
        if not params.bek_at_issue:
            out[a, BEK] = 1.0 if "kg" in constraints else params.eps_use
    return out


def literal_listener(params: Params) -> np.ndarray:
    """L0(world | u, A), shape (utterance, A, world).

    Mentioning p conditions on A and the utterance. Under null the hearer still
    holds A, but links p to the action only with probability salience_null.
    """
    prior = world_prior(params)
    tr = truth(params)
    act_marginal = (prior * WORLDS["act"]).sum()
    out = np.zeros((len(UTTERANCES), len(ASSUMPTIONS), N_WORLDS))
    for a in range(len(ASSUMPTIONS)):
        for u in range(len(UTTERANCES)):
            weights = prior * MEMBERSHIP[a] * tr[:, u]
            total = weights.sum()
            if total == 0:
                continue
            dist = weights / total
            if u == NULL:
                dist = _unlink_act(dist, params, act_marginal)
            out[u, a] = dist
    return out


def _unlink_act(dist: np.ndarray, params: Params, act_marginal: float) -> np.ndarray:
    """Replace P(act | p) by a salience mixture of P(act | p) and the prior P(act)."""
    w = WORLDS
    act_given_p = np.where(w["p"] == 1, params.act_if_p, params.act_if_not_p)
    linked = np.where(w["act"] == 1, act_given_p, 1.0 - act_given_p)
    unlinked = np.where(w["act"] == 1, act_marginal, 1.0 - act_marginal)
    mixed = params.salience_null * linked + (1.0 - params.salience_null) * unlinked
    return dist / np.where(linked > 0, linked, 1.0) * mixed


def speaker(params: Params) -> np.ndarray:
    """S1(u | world, A, QUD), shape (world, A, QUD, utterance)."""
    l0 = literal_listener(params)
    cost = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek])
    scores = np.zeros((N_WORLDS, len(ASSUMPTIONS), len(QUDS), len(UTTERANCES)))
    for q, feature in enumerate(QUDS):
        same_answer = (WORLDS[feature][:, None] == WORLDS[feature][None, :]).astype(float)
        # P_L0(Q(w) | u, A) for every (u, A, w)
        answer_prob = np.einsum("uav,wv->wau", l0, same_answer)
        scores[:, :, q, :] = answer_prob
    with np.errstate(divide="ignore"):
        log_util = np.where(scores > 0, np.log(np.maximum(scores, 1e-300)), -np.inf)
    weights = (
        truth(params)[:, None, None, :]
        * use_conditions(params)[None, :, None, :]
        * np.exp(params.alpha * (log_util - cost))
    )
    # (world, A) pairs with zero prior weight (a false p taken for granted) have no
    # defined utterance; the speaker stays silent there so S1 is a proper distribution.
    undefined = weights.sum(axis=-1) == 0
    weights[undefined] = np.eye(len(UTTERANCES))[NULL]
    return weights / weights.sum(axis=-1, keepdims=True)


def context_masks(context: str) -> tuple[np.ndarray, np.ndarray]:
    """Masks over worlds and assumption sets for the third-person contexts.

    shared: speaker and hearer read p together, so kh = 1 and A includes kh;
    new: the hearer has never heard of p (kh = 0); A is latent.
    """
    assumes_hearer = np.array(["kh" in c for c in ASSUMPTION_CONSTRAINTS], dtype=float)
    if context == "shared":
        return (WORLDS["kh"] == 1).astype(float), assumes_hearer
    if context == "new":
        return (WORLDS["kh"] == 0).astype(float), np.ones(len(ASSUMPTIONS))
    raise ValueError(f"context must be one of {CONTEXTS}, got {context!r}")


def listener(params: Params, context: str) -> np.ndarray:
    """L1(world, A, QUD | u, context), shape (world, A, QUD, utterance)."""
    world_mask, assumption_mask = context_masks(context)
    qud = np.array([1.0 - params.qud_prior_act, params.qud_prior_act])
    joint = (
        (world_prior(params) * world_mask)[:, None, None]
        * (assumption_prior(params) * assumption_mask)[None, :, None]
        * veridicality(params)[:, :, None]
        * qud[None, None, :]
    )
    posterior = joint[..., None] * speaker(params)
    return posterior / posterior.sum(axis=LISTENER_AXES, keepdims=True)


def scrutinised_dimensions(params: Params) -> dict[str, tuple[str, ...]]:
    if params.update_route == "marker_specific":
        bek = ("p", "kg") if params.bek_at_issue else ("p",)
        return {"null": (), "bare": ("p",), "ja": ("p",), "bek": bek}
    if params.update_route == "uniform":
        return {"null": (), "bare": ("p", "kg"), "ja": ("p", "kg"), "bek": ("p", "kg")}
    raise ValueError(f"update_route must be one of {UPDATE_ROUTES}, got {params.update_route!r}")


def _marginal(world_probs: np.ndarray, dims: tuple[str, ...]) -> np.ndarray:
    if not dims:
        return np.ones(1)
    keys = np.zeros(N_WORLDS, dtype=int)
    for f in dims:
        keys = keys * 2 + WORLDS[f]
    return np.bincount(keys, weights=world_probs, minlength=2 ** len(dims))


def _kl(p: np.ndarray, q: np.ndarray) -> float:
    support = p > 0
    return float(np.sum(p[support] * np.log(p[support] / np.maximum(q[support], 1e-300))))


def listener_summary(params: Params, context: str) -> dict[str, np.ndarray]:
    """Per-utterance listener inferences and backed-off adoption."""
    posterior = listener(params, context)
    world_post = posterior.sum(axis=(1, 2))  # (world, utterance)
    assumption_post = posterior.sum(axis=(0, 2))  # (A, utterance)
    world_mask, _ = context_masks(context)
    prior_ctx = world_prior(params) * world_mask
    prior_ctx = prior_ctx / prior_ctx.sum()
    prior_act = float((prior_ctx * WORLDS["act"]).sum())

    dims = scrutinised_dimensions(params)
    adoption = np.zeros(len(UTTERANCES))
    keep = np.zeros(len(UTTERANCES))
    for u, name in enumerate(UTTERANCES):
        kl = _kl(_marginal(world_post[:, u], dims[name]), _marginal(prior_ctx, dims[name]))
        keep[u] = np.exp(-kl / params.backoff_temperature)
        posterior_act = float((world_post[:, u] * WORLDS["act"]).sum())
        adoption[u] = keep[u] * posterior_act + (1.0 - keep[u]) * prior_act

    def assumes(feature: str) -> np.ndarray:
        rows = [a for a, c in enumerate(ASSUMPTION_CONSTRAINTS) if feature in c]
        return assumption_post[rows].sum(axis=0)

    return {
        "goal": posterior[:, :, ACT_QUD, :].sum(axis=(0, 1)),
        "belief_p": (world_post * WORLDS["p"][:, None]).sum(axis=0),
        "community": (world_post * WORLDS["kg"][:, None]).sum(axis=0),
        "assumes_hearer_knows": assumes("kh"),
        "assumes_community": assumes("kg"),
        "keep": keep,
        "adoption": adoption,
    }


def predictions(params: Params) -> dict[str, float]:
    """Signed effects for P1, P3, P4, P5 (0-1 scales)."""
    s = listener_summary(params, "shared")
    n = listener_summary(params, "new")
    gs, gn = s["goal"], n["goal"]
    adoption_gap_new = n["adoption"][JA] - n["adoption"][BEK]
    adoption_gap_shared = s["adoption"][JA] - s["adoption"][BEK]
    return {
        "p1_bare_vs_null": float(gs[BARE] - gs[NULL]),
        "p1_ja_vs_null": float(gs[JA] - gs[NULL]),
        "p1_bek_vs_null": float(gs[BEK] - gs[NULL]),
        "p1_ja_minus_bek": float(gs[JA] - gs[BEK]),
        "goal_new_ja_minus_bek": float(gn[JA] - gn[BEK]),
        "p3_ja": float((gn[JA] - gn[BARE]) - (gs[JA] - gs[BARE])),
        "p3_bek": float((gn[BEK] - gn[BARE]) - (gs[BEK] - gs[BARE])),
        "p4_hearer_ja_minus_bek": float(n["assumes_hearer_knows"][JA] - n["assumes_hearer_knows"][BEK]),
        "p4_community_bek_minus_ja": float(n["assumes_community"][BEK] - n["assumes_community"][JA]),
        "p5_adoption_ja_minus_bek": float(adoption_gap_new),
        "p5_interaction": float(adoption_gap_new - adoption_gap_shared),
    }
