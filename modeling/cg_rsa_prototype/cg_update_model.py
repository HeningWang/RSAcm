"""Common ground as a distribution, consensus markers as CG updates (candidate phenomenon 1).

Research strategy after Scontras & Tonhauser (2025): a classical categorical
analysis (ja lexically presupposes that p is common ground) predicts that the
CG content of ja is all-or-nothing. We ask whether, once the common ground is a
distribution (Anderson 2021) and markers are functions that update it, RSA
reasoning derives graded effects of (i) the prior that p is widely known and
(ii) the QUD (p? vs act?), without writing either into the marker meanings.

Speaker state: c = P_S(s = 1), the speaker's CG copy, i.e. her probability that
p is already in the speaker-hearer common ground (s = 1); g = p is community
knowledge. The speaker knows p is true and that the recommended action is good.

Literal listener: the speaker's assumed CG is L0's prior (Anderson 2021): s ~ Bern(c),
g ~ Bern(l0_community), p holds if s or g, else p ~ Bern(prior_p); act | p.
Without mention, p is linked to act only with salience_null (Table model).

Marker functions (updates on L0's CG distribution):
  null  no update
  bare  condition on p, and (softly) on s = 0: p is presented as new
  ja    condition on p, and (softly) on s = 1: p is presented as already shared
  bek   condition on p and g = 1: community knowledge, dyadic status untouched

Speaker utility (Anderson's alignment objective, restricted to the QUD as in
Scontras & Tonhauser): E_{s ~ c}[log L0(QUD answer, s | u)] - cost(u).

Pure library: no I/O.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np

UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek")
QUDS: tuple[str, ...] = ("p", "act")
PRIORS: tuple[str, ...] = ("low", "high")
C_GRID = np.linspace(0.05, 0.95, 9)
NULL, BARE, JA, BEK = range(len(UTTERANCES))


def _make_l0_worlds() -> dict[str, np.ndarray]:
    rows = np.array(list(itertools.product([0, 1], repeat=4)))
    return {name: rows[:, i] for i, name in enumerate(("p", "s", "g", "act"))}


L0_WORLDS: dict[str, np.ndarray] = _make_l0_worlds()


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0
    eps: float = 0.05  # softness of the CG-status update of bare and ja
    prior_p: float = 0.5  # L0: P(p) when p is neither shared nor community knowledge
    l0_community: float = 0.3  # L0: P(g = 1) before the utterance
    act_if_p: float = 0.8
    act_if_not_p: float = 0.3
    salience_null: float = 0.3
    cost_bare: float = 0.2
    cost_ja: float = 0.2
    cost_bek: float = 0.4
    # Prior manipulation (how widely p is known): P(g = 1) and the speaker's CG copy given g
    community_low: float = 0.2
    community_high: float = 0.8
    cg_mean_if_community: float = 0.75
    cg_mean_if_private: float = 0.25
    cg_concentration: float = 6.0


def literal_listener(params: Params, utterance: str, c: float) -> np.ndarray:
    """L0 over worlds (p, s, g, act) after the marker's update of the CG distribution."""
    w = L0_WORLDS
    p_given = np.where((w["s"] == 1) | (w["g"] == 1), 1.0, params.prior_p)
    prior = (
        np.where(w["s"] == 1, c, 1.0 - c)
        * np.where(w["g"] == 1, params.l0_community, 1.0 - params.l0_community)
        * np.where(w["p"] == 1, p_given, 1.0 - p_given)
    )
    act_given_p = np.where(w["p"] == 1, params.act_if_p, params.act_if_not_p)
    if utterance == "null":
        marginal_p = (prior * w["p"]).sum() / prior.sum() / 2  # each (p, s, g) appears twice
        act_marginal = marginal_p * params.act_if_p + (1 - marginal_p) * params.act_if_not_p
        act_given_p = params.salience_null * act_given_p + (1 - params.salience_null) * act_marginal
    weights = prior * np.where(w["act"] == 1, act_given_p, 1.0 - act_given_p)
    eps = params.eps
    if utterance == "bare":
        weights = weights * (w["p"] == 1) * np.where(w["s"] == 0, 1.0, eps)
    elif utterance == "ja":
        weights = weights * (w["p"] == 1) * np.where(w["s"] == 1, 1.0, eps)
    elif utterance == "bek":
        weights = weights * (w["p"] == 1) * (w["g"] == 1)
    elif utterance != "null":
        raise ValueError(f"unknown utterance {utterance!r}")
    return weights / weights.sum()


def _check_qud(qud: str) -> None:
    if qud not in QUDS:
        raise ValueError(f"qud must be one of {QUDS}, got {qud!r}")


def speaker(params: Params, qud: str) -> np.ndarray:
    """S1(u | c, g, QUD), shape (c, g, utterance)."""
    _check_qud(qud)
    w = L0_WORLDS
    answer = w["p"] == 1 if qud == "p" else w["act"] == 1
    cost = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek])
    out = np.zeros((C_GRID.size, 2, len(UTTERANCES)))
    for i, c in enumerate(C_GRID):
        utility = np.empty(len(UTTERANCES))
        for k, u in enumerate(UTTERANCES):
            l0 = literal_listener(params, u, c)
            # E_{s ~ c} log L0(answer, s | u): QUD answer jointly with CG-status alignment
            mass_s1 = l0[answer & (w["s"] == 1)].sum()
            mass_s0 = l0[answer & (w["s"] == 0)].sum()
            utility[k] = c * np.log(max(mass_s1, 1e-300)) + (1 - c) * np.log(max(mass_s0, 1e-300))
        scores = params.alpha * (utility - cost)
        for g in (0, 1):
            allowed = np.array([True, True, True, g == 1])
            weights = np.where(allowed, np.exp(scores - scores[allowed].max()), 0.0)
            out[i, g] = weights / weights.sum()
    return out


def state_prior(params: Params, prior: str) -> np.ndarray:
    """P(c, g) for the low / high prior that p is widely known, shape (c, g)."""
    if prior not in PRIORS:
        raise ValueError(f"prior must be one of {PRIORS}, got {prior!r}")
    community = params.community_high if prior == "high" else params.community_low

    def discretised_beta(mean: float) -> np.ndarray:
        a = mean * params.cg_concentration
        b = (1 - mean) * params.cg_concentration
        dens = C_GRID ** (a - 1) * (1 - C_GRID) ** (b - 1)
        return dens / dens.sum()

    return np.stack(
        [
            (1 - community) * discretised_beta(params.cg_mean_if_private),
            community * discretised_beta(params.cg_mean_if_community),
        ],
        axis=-1,
    )


def listener(params: Params, prior: str, qud: str) -> np.ndarray:
    """L1(c, g | u, prior, QUD), shape (c, g, utterance)."""
    joint = state_prior(params, prior)[..., None] * speaker(params, qud)
    return joint / joint.sum(axis=(0, 1), keepdims=True)


def condition_summary(params: Params, prior: str, qud: str) -> dict[str, np.ndarray]:
    """Per-utterance predictions for one prior x QUD condition.

    naturalness   P(u | condition): how likely a speaker in this situation says u
    cg_inference  E_L1[c | u]: "Does the speaker assume the hearer already knows p?"
    community     P_L1(g = 1 | u): "Does the speaker take p to be widely known?"
    """
    joint = state_prior(params, prior)[..., None] * speaker(params, qud)
    naturalness = joint.sum(axis=(0, 1))
    posterior = joint / joint.sum(axis=(0, 1), keepdims=True)
    return {
        "naturalness": naturalness,
        "cg_inference": (posterior * C_GRID[:, None, None]).sum(axis=(0, 1)),
        "community": posterior[:, 1, :].sum(axis=0),
    }


def all_conditions(params: Params) -> dict[tuple[str, str], dict[str, np.ndarray]]:
    return {(prior, qud): condition_summary(params, prior, qud) for prior in PRIORS for qud in QUDS}


def predictions(params: Params) -> dict[str, float]:
    """Signed effects for the candidate-1 predictions.

    G1  prior effect on ja's CG inference (graded, not at ceiling)
    G2  QUD effect on ja's naturalness: more natural when p is a reason (act?) than an answer (p?)
    G3  marker x QUD: the QUD penalty is larger for ja than for bek (log-ratio scale)
    G4  QUD effect on ja's CG inference (analogue of S&T's QUD effect on projection)
    G5  anti-presupposition: bare lowers the inferred CG status below null, more so under the high prior
    G6  anchor: ja signals dyadic CG more than bek; bek signals community knowledge more than ja
    """
    r = all_conditions(params)
    nat = lambda prior, qud, u: r[(prior, qud)]["naturalness"][u]  # noqa: E731
    cg = lambda prior, qud, u: r[(prior, qud)]["cg_inference"][u]  # noqa: E731
    com = lambda prior, qud, u: r[(prior, qud)]["community"][u]  # noqa: E731

    def mean_over(f, u: int) -> float:
        return float(np.mean([f(p, q, u) for p in PRIORS for q in QUDS]))

    def log_qud_ratio(u: int) -> float:
        return float(np.mean([np.log(nat(p, "act", u) / nat(p, "p", u)) for p in PRIORS]))

    def anti(prior: str) -> float:
        return float(np.mean([cg(prior, q, NULL) - cg(prior, q, BARE) for q in QUDS]))

    return {
        "g1_prior_effect_ja_cg": float(np.mean([cg("high", q, JA) - cg("low", q, JA) for q in QUDS])),
        "g1_ja_cg_low_prior": float(np.mean([cg("low", q, JA) for q in QUDS])),
        "g2_qud_effect_ja_naturalness": float(
            np.mean([nat(p, "act", JA) - nat(p, "p", JA) for p in PRIORS])
        ),
        "g3_qud_penalty_ja_minus_bek": log_qud_ratio(JA) - log_qud_ratio(BEK),
        "g4_qud_effect_ja_cg": float(np.mean([cg(p, "act", JA) - cg(p, "p", JA) for p in PRIORS])),
        "g5_anti_presupposition_high": anti("high"),
        "g5_anti_presupposition_interaction": anti("high") - anti("low"),
        "g6_dyadic_ja_minus_bek": mean_over(cg, JA) - mean_over(cg, BEK),
        "g6_community_bek_minus_ja": mean_over(com, BEK) - mean_over(com, JA),
    }
