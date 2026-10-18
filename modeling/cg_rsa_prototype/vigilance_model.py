"""Backdoor vs epistemic vigilance as parameter regimes of one CG-as-distribution model.

Architecture from reports/背景化共识与认知警觉.md (section "推荐架构"), built on
Anderson (2021): common ground and private belief are updated separately, and
consensus markers are updates of the common ground.

Latent state z = (g, p, h, s, psi):
  g    p is community knowledge (g = 1 implies p)
  p    p is true
  h    the hearer already knows p (factive)
  s    the speaker assumes the hearer knows p (her dyadic CG copy)
  psi  speaker type: informative or persuasive (Fang et al. 2026)

Utterances (each followed by the recommendation, which p supports):
  null  recommendation only
  bare  at-issue p; not-at-issue: p is hearer-new (s = 0)
  ja    at-issue p; not-at-issue: p is already shared (s = 1)
  bek   at-issue p and g (bek_layer = "ai", default) or g as not-at-issue (bek_layer = "nai")

Speaker: informative speakers want the literal listener's credence in p to match the truth;
persuasive speakers want it high. Informative speakers respect at-issue truth (hard, eps_truth)
and not-at-issue felicity (soft, eps_nai); persuasive speakers violate at-issue truth with
weight lie_weight and ignore felicity.

Listener, three stages:
  1. layered interpretation   P(z | u) ∝ P(z) · S1(u | z)^ω_u · ∏_ℓ Lit_ℓ(z)^(1 − ω_ℓ)
     ω = 1: reason about why the speaker said it; ω = 0: accept the layer literally.
     ω_u is the scrutiny of the layer carrying u's distinctive content.
  2. probabilistic Table      P(challenge_ℓ) = σ(λ_c · (conflict_ℓ − c_ℓ)); unchallenged
     at-issue p enters the listener's CG copy.
  3. belief and adoption      B = B_vig + leak · (CG_L(p) − B_vig),
     with B_vig = prior + belief_rate · (P(p | u) − prior).

Regimes: backdoor = (ω_NAI ≈ 0, ω_AI ≈ 1, leak > 0); vigilance = (ω_NAI = ω_AI ≈ 1, leak ≈ 0).

Pure library: no I/O.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np

UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek")
BEK_LAYERS: tuple[str, ...] = ("ai", "nai")
NULL, BARE, JA, BEK = range(len(UTTERANCES))
INFORMATIVE, PERSUASIVE = 0, 1


def _make_states() -> dict[str, np.ndarray]:
    rows = np.array(list(itertools.product([0, 1], repeat=5)))
    return {name: rows[:, i] for i, name in enumerate(("g", "p", "h", "s", "psi"))}


STATES: dict[str, np.ndarray] = _make_states()


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0
    # World prior
    prior_community: float = 0.4
    prior_p_private: float = 0.5
    hearer_knows_if_community: float = 0.8
    hearer_knows_if_private: float = 0.2
    speaker_misses_hearer: float = 0.1  # P(s = 0 | h = 1)
    speaker_assumes_if_community: float = 0.3  # P(s = 1 | h = 0, g = 1)
    speaker_assumes_if_private: float = 0.03  # P(s = 1 | h = 0, g = 0)
    # Speaker
    credence_null: float = 0.5  # literal listener's credence in p per utterance
    credence_bare: float = 0.8
    credence_ja: float = 0.88
    credence_bek: float = 0.9
    cost_bare: float = 0.1
    cost_ja: float = 0.1
    cost_bek: float = 0.2
    eps_truth: float = 0.01
    eps_nai: float = 0.1
    lie_weight: float = 0.3
    bek_layer: str = "ai"
    # Listener stage 1: layered interpretation
    omega_ai: float = 1.0
    omega_nai: float = 1.0
    eps_literal: float = 0.02
    # Stage 2: challenge (probabilistic Table)
    challenge_slope: float = 8.0
    challenge_cost_ai: float = 0.3
    challenge_cost_nai: float = 0.7
    # Stage 3: belief update
    belief_rate: float = 0.8
    leak: float = 0.0


def prior(params: Params, speaker_prior: float) -> np.ndarray:
    s = STATES
    p_rate = np.where(s["g"] == 1, 1.0, params.prior_p_private)
    h_rate = np.where(
        s["p"] == 0,
        0.0,
        np.where(s["g"] == 1, params.hearer_knows_if_community, params.hearer_knows_if_private),
    )
    s_rate = np.where(
        s["h"] == 1,
        1.0 - params.speaker_misses_hearer,
        np.where(s["g"] == 1, params.speaker_assumes_if_community, params.speaker_assumes_if_private),
    )

    def bern(x: np.ndarray, rate: np.ndarray | float) -> np.ndarray:
        return np.where(x == 1, rate, 1.0 - rate)

    return (
        bern(s["g"], params.prior_community)
        * bern(s["p"], p_rate)
        * bern(s["h"], h_rate)
        * bern(s["s"], s_rate)
        * bern(s["psi"], speaker_prior)
    )


def _check_bek_layer(params: Params) -> None:
    if params.bek_layer not in BEK_LAYERS:
        raise ValueError(f"bek_layer must be one of {BEK_LAYERS}, got {params.bek_layer!r}")


def _layers(params: Params) -> dict[int, list[tuple[str, np.ndarray]]]:
    """Content layers per utterance: (layer type, truth value per state)."""
    _check_bek_layer(params)
    s = STATES
    p_true = s["p"] == 1
    if params.bek_layer == "ai":
        bek = [("ai", p_true & (s["g"] == 1))]
    else:
        bek = [("ai", p_true), ("nai", s["g"] == 1)]
    return {
        NULL: [],
        BARE: [("ai", p_true), ("nai", s["s"] == 0)],
        JA: [("ai", p_true), ("nai", s["s"] == 1)],
        BEK: bek,
    }


def speaker(params: Params) -> np.ndarray:
    """S1(u | z), shape (state, utterance)."""
    s = STATES
    credence = np.array(
        [params.credence_null, params.credence_bare, params.credence_ja, params.credence_bek]
    )
    cost = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek])
    informative = (s["psi"] == INFORMATIVE)[:, None]
    p_true = (s["p"] == 1)[:, None]
    matched = np.where(p_true, credence[None, :], 1.0 - credence[None, :])
    utility = np.where(informative, np.log(matched), np.log(credence)[None, :]) - cost[None, :]

    weights = np.ones((s["p"].size, len(UTTERANCES)))
    for u, layers in _layers(params).items():
        for layer_type, truth in layers:
            if layer_type == "ai":
                violated = np.where(informative[:, 0], params.eps_truth, params.lie_weight)
            else:
                violated = np.where(informative[:, 0], params.eps_nai, 1.0)
            weights[:, u] *= np.where(truth, 1.0, violated)
    scores = params.alpha * utility
    weights = weights * np.exp(scores - scores.max(axis=1, keepdims=True))
    return weights / weights.sum(axis=1, keepdims=True)


def _distinctive_omega(params: Params) -> np.ndarray:
    bek = params.omega_ai if params.bek_layer == "ai" else params.omega_nai
    return np.array([params.omega_ai, params.omega_ai, params.omega_nai, bek])


def _sigmoid(x: np.ndarray | float) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.asarray(x)))


def condition_summary(params: Params, hearer_knows: int, speaker_prior: float) -> dict[str, np.ndarray]:
    """Listener outputs per utterance, for an observed hearer-knowledge context and speaker prior."""
    if hearer_knows not in (0, 1):
        raise ValueError("hearer_knows must be 0 or 1")
    s = STATES
    base = prior(params, speaker_prior) * (s["h"] == hearer_knows)
    prior_p = float((base * s["p"]).sum() / base.sum())
    s1 = speaker(params)
    omega = {"ai": params.omega_ai, "nai": params.omega_nai}
    layers = _layers(params)
    distinctive = _distinctive_omega(params)

    out = {name: np.zeros(len(UTTERANCES)) for name in (
        "posterior_p", "trust", "community", "challenge_ai", "challenge_claim",
        "cg_acceptance", "vigilant_belief", "belief",
    )}
    for u in range(len(UTTERANCES)):
        weights = base * s1[:, u] ** distinctive[u]
        for layer_type, truth in layers[u]:
            literal = np.where(truth, 1.0, params.eps_literal)
            # At-issue content shares the utterance's scrutiny, so that every layer enters
            # either through speaker reasoning or through literal acceptance.
            exponent = 1.0 - (distinctive[u] if layer_type == "ai" else omega["nai"])
            weights = weights * literal**exponent
        post = weights / weights.sum()
        p_post = float((post * s["p"]).sum())
        out["posterior_p"][u] = p_post
        out["trust"][u] = float((post * (s["psi"] == INFORMATIVE)).sum())
        out["community"][u] = float((post * s["g"]).sum())

        vigilant = prior_p + params.belief_rate * (p_post - prior_p)
        if u == NULL:
            cg_p = prior_p
        else:
            challenge_ai = _sigmoid(params.challenge_slope * ((1.0 - p_post) - params.challenge_cost_ai))
            out["challenge_ai"][u] = challenge_ai
            cg_p = 1.0 - challenge_ai * (1.0 - p_post)
            claim_type, claim_truth = layers[u][-1]
            # Conflict of the CG-status claim with what the hearer knows or now believes
            if u in (BARE, JA):
                conflict = float(hearer_knows) if u == BARE else 1.0 - hearer_knows
            else:
                conflict = 1.0 - out["community"][u]
            cost = params.challenge_cost_ai if claim_type == "ai" else params.challenge_cost_nai
            out["challenge_claim"][u] = _sigmoid(params.challenge_slope * (conflict - cost))
        out["cg_acceptance"][u] = cg_p
        out["vigilant_belief"][u] = vigilant
        out["belief"][u] = vigilant + params.leak * (cg_p - vigilant)
    return out


NEUTRAL_SPEAKER_PRIOR = 0.15
ADVOCATE_SPEAKER_PRIOR = 0.7


def predictions(
    params: Params,
    neutral: float = NEUTRAL_SPEAKER_PRIOR,
    advocate: float = ADVOCATE_SPEAKER_PRIOR,
) -> dict[str, float]:
    """Discriminating predictions (hearer known not to know p unless stated).

    D1  belief/adoption after ja minus bare, neutral speaker
    D2  change of the ja - bek gap from neutral to advocate speaker
    D3  CG acceptance minus private belief after ja (accept but not believe)
    D4  challenge of the CG-status claim, ja minus bek
    Also: the ja - bek adoption gap with a neutral speaker (the observed pattern).
    """
    n = condition_summary(params, hearer_knows=0, speaker_prior=neutral)
    a = condition_summary(params, hearer_knows=0, speaker_prior=advocate)
    gap_n = n["belief"][JA] - n["belief"][BEK]
    gap_a = a["belief"][JA] - a["belief"][BEK]
    return {
        "d1_ja_minus_bare": float(n["belief"][JA] - n["belief"][BARE]),
        "d2_gap_change_advocate": float(gap_a - gap_n),
        "d3_accept_minus_belief_ja": float(n["cg_acceptance"][JA] - n["belief"][JA]),
        "d4_challenge_ja_minus_bek": float(n["challenge_claim"][JA] - n["challenge_claim"][BEK]),
        "observed_gap_ja_minus_bek": float(gap_n),
        "trust_ja_minus_bare": float(n["trust"][JA] - n["trust"][BARE]),
    }
