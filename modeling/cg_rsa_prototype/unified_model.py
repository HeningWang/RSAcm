"""Unified CG-RSA model: backgrounded content, epistemic vigilance and consensus markers.

One model for generic presupposition / not-at-issue content and for the German
consensus markers ja and bekanntlich, built on Anderson (2021): the common ground
and private belief are separate, and belief moves towards the common ground at a
learning rate (leak). It supersedes the exploratory versions in this folder
(cg_rsa.py, st_model.py, cg_update_model.py, vigilance_model.py).

Encodings are bundles of layers: content q with a status (at-issue = proposed,
not-at-issue = imposed; AnderBois, Brasoveanu & Henderson 2015), plus optional
claims about the CG status of q.

  null      recommendation only
  bare      q at-issue                     (preparatory: q is hearer-new)
  presup    q not-at-issue + "q is already shared"   (e.g. auch, wieder, factives)
  ja        q at-issue + not-at-issue "q is already shared"
  bek       q and "q is community knowledge", at-issue
  implicate q is not said, only suggested (literal content true either way)

Latent state z = (g, q, h, s, psi): q is community knowledge; q is true; the hearer
knows q (factive); the speaker assumes q is shared; speaker type
(informative / persuasive; Fang et al. 2026).

Speaker: informative speakers want the literal listener's credence in q to match
the truth and respect the truth of q on the record, at-issue or not (commitment is
equal for saying and presupposing; Mazzarella et al. 2018); CG-status claims are
soft felicity conditions. Persuasive speakers want high credence, may state a
false q, and ignore felicity.

Listener:
  scrutiny     a layer is checked with probability ω_status = σ(γ(P(persuasive) − θ_status)):
               resource-rational checking that rises with suspicion. Backdoor:
               θ_NAI > θ_AI; vigilance: θ_NAI = θ_AI.
  inference    P(z | u) ∝ P(z) S1(u | z)^ω_u ∏_ℓ Lit_ℓ(z)^(1 − ω_ℓ)
  challenge    P(challenge) = σ(λ_c((1 − P(q | u)) − c_status)); unchallenged q enters CG_L
  belief       B = B_vig + leak (CG_L(q) − B_vig),  B_vig = B_0 + η (P(q | u) − B_0)
  detection    a known falsehood is detected iff its layer is checked: ω_status

Pure library: no I/O.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np

ENCODINGS: tuple[str, ...] = ("null", "bare", "presup", "ja", "bek", "implicate")
NULL, BARE, PRESUP, JA, BEK, IMPLICATE = range(len(ENCODINGS))
INFORMATIVE, PERSUASIVE = 0, 1
CONTEXTS: tuple[str, ...] = ("new", "supporting", "falsified")


def _make_states() -> dict[str, np.ndarray]:
    rows = np.array(list(itertools.product([0, 1], repeat=5)))
    return {name: rows[:, i] for i, name in enumerate(("g", "q", "h", "s", "psi"))}


STATES: dict[str, np.ndarray] = _make_states()
_S = STATES
# Literal layers per encoding: (status, kind, truth per state). kind is "content"
# (on-record commitment) or "cg_claim" (a soft felicity condition on the speaker's
# CG copy). Implicated content has no literal layer.
LAYERS: dict[int, list[tuple[str, str, np.ndarray]]] = {
    NULL: [],
    BARE: [("ai", "content", _S["q"] == 1)],
    PRESUP: [("nai", "content", _S["q"] == 1), ("nai", "cg_claim", _S["s"] == 1)],
    JA: [("ai", "content", _S["q"] == 1), ("nai", "cg_claim", _S["s"] == 1)],
    BEK: [("ai", "content", (_S["q"] == 1) & (_S["g"] == 1))],
    IMPLICATE: [],
}
# Status of the layer carrying each encoding's packaging (sets the weight on speaker reasoning)
PACKAGING = ("ai", "ai", "nai", "nai", "ai", "ai")
# Status of the layer carrying q (None: q not on the record)
Q_STATUS = (None, "ai", "nai", "ai", "ai", None)


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0
    # World prior
    prior_community: float = 0.4
    prior_q_private: float = 0.5
    hearer_knows_if_community: float = 0.8
    hearer_knows_if_private: float = 0.2
    speaker_misses_hearer: float = 0.1
    speaker_assumes_if_community: float = 0.3
    speaker_assumes_if_private: float = 0.05
    # Speaker: literal listener's credence in q after each encoding, and costs
    credence_null: float = 0.5
    credence_bare: float = 0.8
    credence_presup: float = 0.85
    credence_ja: float = 0.85
    credence_bek: float = 0.88
    credence_implicate: float = 0.7
    cost_bare: float = 0.1
    cost_presup: float = 0.15
    cost_ja: float = 0.15
    cost_bek: float = 0.25
    cost_implicate: float = 0.1
    eps_truth: float = 0.01
    eps_felicity: float = 0.1
    lie_weight: float = 0.3
    # Listener: resource-rational scrutiny
    scrutiny_slope: float = 10.0
    threshold_ai: float = -0.2
    threshold_nai: float = -0.2
    eps_literal: float = 0.02
    # Challenge (probabilistic Table) and belief update (Anderson learning rates)
    challenge_slope: float = 8.0
    challenge_cost_ai: float = 0.3
    challenge_cost_nai: float = 0.7
    belief_rate: float = 0.8
    leak: float = 0.0


def _sigmoid(x: float | np.ndarray) -> float | np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.asarray(x)))


def prior(params: Params, speaker_prior: float) -> np.ndarray:
    s = STATES
    q_rate = np.where(s["g"] == 1, 1.0, params.prior_q_private)
    h_rate = np.where(
        s["q"] == 0, 0.0,
        np.where(s["g"] == 1, params.hearer_knows_if_community, params.hearer_knows_if_private),
    )
    s_rate = np.where(
        s["h"] == 1, 1.0 - params.speaker_misses_hearer,
        np.where(s["g"] == 1, params.speaker_assumes_if_community, params.speaker_assumes_if_private),
    )

    def bern(x: np.ndarray, rate: np.ndarray | float) -> np.ndarray:
        return np.where(x == 1, rate, 1.0 - rate)

    return (
        bern(s["g"], params.prior_community) * bern(s["q"], q_rate) * bern(s["h"], h_rate)
        * bern(s["s"], s_rate) * bern(s["psi"], speaker_prior)
    )


def speaker(params: Params) -> np.ndarray:
    """S1(u | z), shape (state, encoding)."""
    s = STATES
    credence = np.array([
        params.credence_null, params.credence_bare, params.credence_presup,
        params.credence_ja, params.credence_bek, params.credence_implicate,
    ])
    cost = np.array([
        0.0, params.cost_bare, params.cost_presup, params.cost_ja, params.cost_bek, params.cost_implicate,
    ])
    informative = s["psi"] == INFORMATIVE
    matched = np.where((s["q"] == 1)[:, None], credence, 1.0 - credence)
    utility = np.where(informative[:, None], np.log(matched), np.log(credence)) - cost

    weights = np.ones((s["q"].size, len(ENCODINGS)))
    truth_violation = np.where(informative, params.eps_truth, params.lie_weight)
    felicity_violation = np.where(informative, params.eps_felicity, 1.0)
    for u, layers in LAYERS.items():
        for _, kind, truth in layers:
            violation = felicity_violation if kind == "cg_claim" else truth_violation
            weights[:, u] *= np.where(truth, 1.0, violation)
    # Unmarked assertion presents q as hearer-new
    weights[:, BARE] *= np.where(s["s"] == 0, 1.0, felicity_violation)
    scores = params.alpha * utility
    weights = weights * np.exp(scores - scores.max(axis=1, keepdims=True))
    return weights / weights.sum(axis=1, keepdims=True)


def scrutiny(params: Params, speaker_prior: float) -> dict[str, float]:
    """Probability that an at-issue / not-at-issue layer is checked."""
    return {
        "ai": float(_sigmoid(params.scrutiny_slope * (speaker_prior - params.threshold_ai))),
        "nai": float(_sigmoid(params.scrutiny_slope * (speaker_prior - params.threshold_nai))),
    }


def context_mask(context: str) -> np.ndarray:
    """new: hearer did not know q; supporting: q already in the CG; falsified: q new and false."""
    s = STATES
    if context == "new":
        return (s["h"] == 0).astype(float)
    if context == "supporting":
        return (s["s"] == 1).astype(float)
    if context == "falsified":
        return ((s["h"] == 0) & (s["q"] == 0)).astype(float)
    raise ValueError(f"context must be one of {CONTEXTS}, got {context!r}")


def summary(params: Params, context: str, speaker_prior: float) -> dict[str, np.ndarray]:
    """Listener outputs per encoding."""
    s = STATES
    base = prior(params, speaker_prior) * context_mask(context)
    if base.sum() == 0:
        raise ValueError(f"context {context!r} has zero prior mass")
    belief_0 = float((base * s["q"]).sum() / base.sum())
    omega = scrutiny(params, speaker_prior)
    s1 = speaker(params)
    names = ("p_q", "goal", "detection", "cg_acceptance", "belief")
    out = {name: np.zeros(len(ENCODINGS)) for name in names}
    for u in range(len(ENCODINGS)):
        omega_u = omega[PACKAGING[u]]
        weights = base * s1[:, u] ** omega_u
        for status, _, truth in LAYERS[u]:
            exponent = 1.0 - (omega_u if status == "ai" else omega["nai"])
            weights = weights * np.where(truth, 1.0, params.eps_literal) ** exponent
        post = weights / weights.sum()
        p_q = float((post * s["q"]).sum())
        out["p_q"][u] = p_q
        out["goal"][u] = float((post * s["psi"]).sum())
        q_status = Q_STATUS[u]
        out["detection"][u] = omega[q_status] if q_status else 0.0
        if q_status is None:
            cg_q = belief_0
        else:
            cost = params.challenge_cost_ai if q_status == "ai" else params.challenge_cost_nai
            challenge = float(_sigmoid(params.challenge_slope * ((1.0 - p_q) - cost)))
            cg_q = 1.0 - challenge * (1.0 - p_q)
        vigilant = belief_0 + params.belief_rate * (p_q - belief_0)
        out["cg_acceptance"][u] = cg_q
        out["belief"][u] = vigilant + params.leak * (cg_q - vigilant)
    return out


def ex_post_trust(params: Params, speaker_prior: float) -> np.ndarray:
    """P(informative speaker | u, q turned out false), with full reflection (no tempering)."""
    s = STATES
    joint = (prior(params, speaker_prior) * context_mask("falsified"))[:, None] * speaker(params)
    post = joint / joint.sum(axis=0, keepdims=True)
    return (post * (s["psi"] == INFORMATIVE)[:, None]).sum(axis=0)


# Speaker priors of the paradigms (probability of a persuasive speaker)
RELIABLE, UNRELIABLE, ADVERTISER, DISCUSSANT = 0.15, 0.7, 0.5, 0.3


def targets(params: Params) -> dict[str, float]:
    """Signed statistics for the published / observed patterns T1-T4."""
    ads_new = summary(params, "new", ADVERTISER)
    ads_supp = summary(params, "supporting", ADVERTISER)
    adv_new = ads_new["belief"][PRESUP] - ads_new["belief"][BARE]
    adv_supp = ads_supp["belief"][PRESUP] - ads_supp["belief"][BARE]

    trust = ex_post_trust(params, RELIABLE)

    gap_reliable = scrutiny(params, RELIABLE)["ai"] - scrutiny(params, RELIABLE)["nai"]
    gap_unreliable = scrutiny(params, UNRELIABLE)["ai"] - scrutiny(params, UNRELIABLE)["nai"]

    ours = summary(params, "new", DISCUSSANT)
    return {
        "t1_presup_advantage_new": float(adv_new),
        "t1_interaction": float(adv_new - adv_supp),
        "t2_trust_presup_minus_bare": float(trust[PRESUP] - trust[BARE]),
        "t2_trust_implicate_minus_said": float(trust[IMPLICATE] - max(trust[PRESUP], trust[BARE])),
        "t3_detection_gap_reliable": float(gap_reliable),
        "t3_gap_shrinks_unreliable": float(gap_reliable - gap_unreliable),
        "t4_goal_ja_minus_bek": float(ours["goal"][JA] - ours["goal"][BEK]),
        "t4_belief_ja_minus_bek": float(ours["belief"][JA] - ours["belief"][BEK]),
    }


# Acceptance criteria fixed before simulation (see README)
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
    }
