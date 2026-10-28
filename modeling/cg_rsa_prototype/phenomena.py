"""Phenomenon library for framework v2 (modeling/framework_design.md, Section 4).

v2: D2-D4 (generic presupposition triggers) use the presupposition utterance with
the presupposition alternative set; all ja phenomena are unchanged from v1.

Each phenomenon is a statistic computed from landscape_model plus a sign
criterion. Criteria are deliberately lenient (sign / ordering only), written
before evaluation. D* = development set (may inform modelling choices);
H* = held out (not used to build the model).
"""

from __future__ import annotations

from dataclasses import replace
from typing import Callable

import numpy as np

import landscape_model as m

# Speaker reliability of the paradigms (prior P(honest))
NEUTRAL, ADVERTISER, UNRELIABLE, DISCUSSANT = 0.85, 0.6, 0.4, 0.7

# Production experiment mapping (experiments/item/items.csv instructions)
CONSENSUS_LOW_CONTROVERSY = 0.8  # "In eurem gemeinsamen Umfeld teilen die meisten die Ansicht"
CONSENSUS_HIGH_CONTROVERSY = 0.3  # "gehen die Meinungen dazu allerdings stark auseinander"
GOAL_LOW = np.array([0.5, 0.5, 0.0, 0.0, 0.0])  # weights over BETA_GRID
GOAL_HIGH = np.array([0.0, 0.0, 0.0, 0.5, 0.5])
PRODUCTION_OPTIONS = (m.SVIW, m.JA, m.BEK)
STRENGTH = np.array([1.0, 2.0, 3.0])
# Sign criteria ignore floating-point noise: under the reasoning ablations some statistics
# (inferred goal, trust) are exactly constant, and differences of order 1e-16 must not count.
TOL = 1e-9


def _gt(a: float, b: float) -> bool:
    return a - b > TOL


def d1_own_comprehension(params: m.Params) -> dict[str, float]:
    post = m.posterior(replace(params, reliability=DISCUSSANT), hearer_knew=0)
    goal_diff = post["goal"][m.JA] - post["goal"][m.BEK]
    belief_diff = post["belief_p"][m.JA] - post["belief_p"][m.BEK]
    return {"goal_ja_minus_bek": goal_diff, "belief_ja_minus_bek": belief_diff,
            "met": abs(goal_diff) < 0.05 and _gt(belief_diff, 0)}


PRESUP_PARADIGM = {"alternatives": m.PRESUP_ALTERNATIVES}  # v2: presupposition triggers, weak reading


def d2_thoma(params: m.Params) -> dict[str, float]:
    ads = replace(params, reliability=ADVERTISER)
    new = m.posterior(ads, hearer_knew=0, **PRESUP_PARADIGM)
    supp = m.posterior(ads, hearer_knew=1, **PRESUP_PARADIGM)
    adv_new = new["belief_p"][m.PRESUP] - new["belief_p"][m.BARE]
    adv_supp = supp["belief_p"][m.PRESUP] - supp["belief_p"][m.BARE]
    return {"advantage_new": adv_new, "interaction": adv_new - adv_supp,
            "met": _gt(adv_new, 0) and _gt(adv_new, adv_supp)}


def d3_giunta(params: m.Params) -> dict[str, float]:
    def gap(reliability: float) -> float:
        post = m.posterior(replace(params, reliability=reliability), hearer_knew=0, memory=0, **PRESUP_PARADIGM)
        return (1.0 - post["belief_p"][m.BARE]) - (1.0 - post["belief_p"][m.PRESUP])
    reliable, unreliable = gap(NEUTRAL), gap(UNRELIABLE)
    return {"gap_reliable": reliable, "gap_shrinks": reliable - unreliable,
            "met": _gt(reliable, 0) and _gt(reliable, unreliable)}


def d4_mazzarella(params: m.Params) -> dict[str, float]:
    trust = m.posterior(replace(params, reliability=NEUTRAL), p_revealed=0, **PRESUP_PARADIGM)["trust"]
    diff = trust[m.PRESUP] - trust[m.BARE]
    implicate = trust[m.MANY] - max(trust[m.PRESUP], trust[m.BARE])
    return {"trust_presup_minus_bare": diff, "implicate_advantage": implicate,
            "met": abs(diff) < 0.10 and _gt(implicate, 0)}


def h8_production(params: m.Params) -> dict[str, float]:
    """Own production experiment: goal effect, consensus effect, goal x controversy attenuation."""
    def strength(consensus: float, goal: np.ndarray) -> float:
        return float(m.production(params, consensus, goal, PRODUCTION_OPTIONS) @ STRENGTH)
    s = {(c, g): strength(cv, gv)
         for c, cv in (("low", CONSENSUS_HIGH_CONTROVERSY), ("high", CONSENSUS_LOW_CONTROVERSY))
         for g, gv in (("low", GOAL_LOW), ("high", GOAL_HIGH))}
    goal_at_high_consensus = s[("high", "high")] - s[("high", "low")]
    goal_at_low_consensus = s[("low", "high")] - s[("low", "low")]
    consensus_effect = 0.5 * ((s[("high", "low")] + s[("high", "high")]) - (s[("low", "low")] + s[("low", "high")]))
    goal_effect = 0.5 * (goal_at_high_consensus + goal_at_low_consensus)
    attenuation = goal_at_high_consensus - goal_at_low_consensus
    return {"goal_effect": goal_effect, "consensus_effect": consensus_effect, "attenuation": attenuation,
            "met_goal": _gt(goal_effect, 0), "met_consensus": _gt(consensus_effect, 0),
            "met_attenuation": _gt(attenuation, 0),
            "met": _gt(goal_effect, 0) and _gt(consensus_effect, 0) and _gt(attenuation, 0)}


def h9_sviw_goal(params: m.Params) -> dict[str, float]:
    """Own comprehension data, soviel ich weiß condition: lower inferred goal than ja and bek."""
    goal = m.posterior(replace(params, reliability=DISCUSSANT), hearer_knew=0)["goal"]
    margin = min(goal[m.JA], goal[m.BEK]) - goal[m.SVIW]
    return {"goal_margin": margin, "met": _gt(margin, 0)}


def h5_bare_redundancy(params: m.Params) -> dict[str, float]:
    """Kaufmann & Kaufmann 2012: bare assertion of shared content is odd (relative to ja)."""
    goal = np.full(m.BETA_GRID.size, 1.0 / m.BETA_GRID.size)
    shared = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=0.95)[0]
    new = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=0.1)[0]
    return {"bare_shared_minus_new": shared - new, "met": _gt(new, shared)}


def h7_consensus_messaging(params: m.Params) -> dict[str, float]:
    """Consensus messaging (van Stekelenburg et al. 2022; Većkalov et al. 2024): a message that
    many accept p shifts perceived consensus strongly and belief in p weakly (both positive).
    Partly built in: P(p | c) = b0 + (1 - b0) c makes the belief shift smaller than the
    consensus shift unless speaker-type inference intervenes."""
    post = m.posterior(replace(params, reliability=NEUTRAL))
    d_consensus = post["consensus"][m.MANY] - post["consensus"][m.NULL]
    d_belief = post["belief_p"][m.MANY] - post["belief_p"][m.NULL]
    return {"consensus_shift": d_consensus, "belief_shift": d_belief,
            "met": _gt(d_consensus, d_belief) and _gt(d_belief, 0)}


def h1_wh_answer(params: m.Params) -> dict[str, float]:
    """Zimmermann 2011: ja is degraded in answers to wh-questions. Derived from one assumption:
    asking a question reveals that the asker does not know p (speaker's belief that the hearer
    knows p ~ 0). Same informative goal and consensus in both contexts; only that belief differs."""
    goal = GOAL_LOW
    answer = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=0.02, consensus_in_cg=False)[1]
    statement = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=None, consensus_in_cg=False)[1]
    return {"ja_answer": answer, "ja_statement": statement, "met": _gt(statement, answer)}


def h4_supporting_unit(params: m.Params) -> dict[str, float]:
    """Döring & Repp 2019; Seemann & Scheffler 2025: ja is preferred in supporting units
    (evidence) over claims. Epistemic account: evidence is typically established (high
    consensus), the claim argued for is contested (low consensus). Same goal distribution."""
    goal = np.full(m.BETA_GRID.size, 1.0 / m.BETA_GRID.size)
    evidence = m.production(params, 0.8, goal, (m.BARE, m.JA), consensus_in_cg=False)[1]
    claim = m.production(params, 0.3, goal, (m.BARE, m.JA), consensus_in_cg=False)[1]
    return {"ja_evidence": evidence, "ja_claim": claim, "met": _gt(evidence, claim)}


def _doubt(params: m.Params, utterance: int) -> dict[str, float]:
    """Listener who did not know p: posterior probability that each conjunct of the utterance is false."""
    joint = m.listener_joint(replace(params, reliability=NEUTRAL))[..., utterance]  # (p, C, h, e, b, tau, B, L)
    joint = joint * (np.arange(2) == 0)[None, None, :, None, None, None, None, None]  # hearer did not know p
    post = joint / joint.sum()
    by_p_c_lex = post.sum(axis=(2, 3, 4, 5, 6))  # (p, C, L)
    c = m.C_GRID[None, :, None]
    weak_false = (c < params.theta_weak) & (np.arange(2)[None, None, :] == 0)
    strong_false = np.arange(2)[None, None, :] == 1  # "the hearer knows p" is false for this hearer
    if params.variant == "ja_disjunctive":  # "... or p is established" can still hold
        strong_false = strong_false & (c < params.theta_weak)
    return {
        "p_false": float(by_p_c_lex[0].sum()),
        "ja_claim_false": float((by_p_c_lex * (weak_false | strong_false)).sum()),
        "bek_claim_false": float((by_p_c_lex * (c < params.theta_bek)).sum()),
    }


def h3_rejection_target(params: m.Params) -> dict[str, float]:
    """Döring 2016: a hearer who did not know p rejects ja's content with a meta-move
    ("Woher soll ich das wissen?") rather than "Nein" (which targets p). Derived rule: object to
    the conjunct most likely false. Met if ja's CG claim is doubted more than p."""
    d = _doubt(params, m.JA)
    return {"ja_claim_doubt": d["ja_claim_false"], "p_doubt_after_ja": d["p_false"],
            "met": _gt(d["ja_claim_false"], d["p_false"])}


def n2_bek_deniable(params: m.Params) -> dict[str, float]:
    """New prediction: bekanntlich's consensus claim is directly doubted ("Nein, das ist nicht
    allgemein bekannt") by a hearer who did not know p, more than p itself."""
    d = _doubt(params, m.BEK)
    return {"bek_claim_doubt": d["bek_claim_false"], "p_doubt_after_bek": d["p_false"],
            "met": _gt(d["bek_claim_false"], d["p_false"])}


def h2_perceivable_vs_news(params: m.Params) -> dict[str, float]:
    """Zimmermann 2011; Döring 2016: discourse-initial ja is fine for perceivable p ("Es schneit ja!")
    but odd for news to a stranger. Same mechanism as H1/H5 (speaker's belief that the hearer
    knows p), so not independent evidence."""
    goal = GOAL_LOW
    perceivable = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=0.95, consensus_in_cg=False)[1]
    news = m.production(params, 0.05, goal, (m.BARE, m.JA), hearer_belief=0.02, consensus_in_cg=False)[1]
    return {"ja_perceivable": perceivable, "ja_news": news, "met": _gt(perceivable, news)}


def _speaker_choice(params: m.Params, tau: int, consensus: float, hearer_belief: float,
                    goal: np.ndarray, options: tuple[int, ...]) -> np.ndarray:
    ci = int(np.argmin(np.abs(m.C_GRID - consensus)))
    e_prior = np.array([1.0 - params.prior_strong_evidence, params.prior_strong_evidence])
    lex_prior = m._lexicon_prior(params)
    probs = np.zeros(len(options))
    for li, lex in enumerate(m.LEXICA):
        if lex_prior[li] == 0:
            continue
        s1 = m.speaker(params, lex, hearer_belief=hearer_belief)[1, :, ci, tau][..., list(options)]
        s1 = s1 / s1.sum(axis=-1, keepdims=True)
        probs += lex_prior[li] * np.einsum("e,g,egu->u", e_prior, goal, s1)
    return probs


def h6_manipulative_use(params: m.Params) -> dict[str, float]:
    """Döring 2016: 'manipulative' uses (claiming shared status that does not hold) occur with
    shared-knowledge items (ja, doch, eben, halt) but not with speaker-only items (wohl, schon).
    Here: when p is contested and new to the hearer, a deceptive persuader uses ja more than an
    honest speaker does, but not soviel ich weiß (the speaker-only item in the model)."""
    options = (m.BARE, m.JA, m.BEK, m.SVIW)
    deceptive = _speaker_choice(params, 0, 0.3, 0.05, GOAL_HIGH, options)
    honest = _speaker_choice(params, 1, 0.3, 0.05, GOAL_HIGH, options)
    ja_excess = deceptive[1] - honest[1]
    sviw_excess = deceptive[3] - honest[3]
    return {"ja_excess": ja_excess, "sviw_excess": sviw_excess, "met": _gt(ja_excess, 0) and not _gt(sviw_excess, 0)}


DEVELOPMENT: dict[str, Callable[[m.Params], dict[str, float]]] = {
    "D1_own_comprehension": d1_own_comprehension,
    "D2_thoma": d2_thoma,
    "D3_giunta": d3_giunta,
    "D4_mazzarella": d4_mazzarella,
}
HELD_OUT: dict[str, Callable[[m.Params], dict[str, float]]] = {
    "H8_production": h8_production,
    "H9_sviw_goal": h9_sviw_goal,
    "H5_bare_redundancy": h5_bare_redundancy,
    "H7_consensus_messaging": h7_consensus_messaging,
    "H1_wh_answer": h1_wh_answer,
    "H4_supporting_unit": h4_supporting_unit,
    "H3_rejection_target": h3_rejection_target,
    "N2_bek_deniable": n2_bek_deniable,
    "H2_perceivable_vs_news": h2_perceivable_vs_news,
    "H6_manipulative_use": h6_manipulative_use,
}


def evaluate(params: m.Params) -> dict[str, float | bool]:
    out: dict[str, float | bool] = {}
    for name, fn in {**DEVELOPMENT, **HELD_OUT}.items():
        for key, value in fn(params).items():
            out[f"{name}.{key}"] = bool(value) if key.startswith("met") else float(value)
    return out
