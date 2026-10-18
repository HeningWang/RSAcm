"""Phenomenon library for framework v1 (modeling/framework_design.md, Section 4).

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


def d1_own_comprehension(params: m.Params) -> dict[str, float]:
    post = m.posterior(replace(params, reliability=DISCUSSANT), hearer_knew=0)
    goal_diff = post["goal"][m.JA] - post["goal"][m.BEK]
    belief_diff = post["belief_p"][m.JA] - post["belief_p"][m.BEK]
    return {"goal_ja_minus_bek": goal_diff, "belief_ja_minus_bek": belief_diff,
            "met": abs(goal_diff) < 0.05 and belief_diff > 0}


def d2_thoma(params: m.Params) -> dict[str, float]:
    ads = replace(params, reliability=ADVERTISER)
    new, supp = m.posterior(ads, hearer_knew=0), m.posterior(ads, hearer_knew=1)
    adv_new = new["belief_p"][m.JA] - new["belief_p"][m.BARE]
    adv_supp = supp["belief_p"][m.JA] - supp["belief_p"][m.BARE]
    return {"advantage_new": adv_new, "interaction": adv_new - adv_supp,
            "met": adv_new > 0 and adv_new > adv_supp}


def d3_giunta(params: m.Params) -> dict[str, float]:
    def gap(reliability: float) -> float:
        post = m.posterior(replace(params, reliability=reliability), hearer_knew=0, memory=0)
        return (1.0 - post["belief_p"][m.BARE]) - (1.0 - post["belief_p"][m.JA])
    reliable, unreliable = gap(NEUTRAL), gap(UNRELIABLE)
    return {"gap_reliable": reliable, "gap_shrinks": reliable - unreliable,
            "met": reliable > 0 and reliable > unreliable}


def d4_mazzarella(params: m.Params) -> dict[str, float]:
    trust = m.posterior(replace(params, reliability=NEUTRAL), p_revealed=0)["trust"]
    diff = trust[m.JA] - trust[m.BARE]
    implicate = trust[m.MANY] - max(trust[m.JA], trust[m.BARE])
    return {"trust_presup_minus_bare": diff, "implicate_advantage": implicate,
            "met": abs(diff) < 0.10 and implicate > 0}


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
            "met_goal": goal_effect > 0, "met_consensus": consensus_effect > 0,
            "met_attenuation": attenuation > 0,
            "met": goal_effect > 0 and consensus_effect > 0 and attenuation > 0}


def h9_sviw_goal(params: m.Params) -> dict[str, float]:
    """Own comprehension data, soviel ich weiß condition: lower inferred goal than ja and bek."""
    goal = m.posterior(replace(params, reliability=DISCUSSANT), hearer_knew=0)["goal"]
    margin = min(goal[m.JA], goal[m.BEK]) - goal[m.SVIW]
    return {"goal_margin": margin, "met": margin > 0}


def h5_bare_redundancy(params: m.Params) -> dict[str, float]:
    """Kaufmann & Kaufmann 2012: bare assertion of shared content is odd (relative to ja)."""
    goal = np.full(m.BETA_GRID.size, 1.0 / m.BETA_GRID.size)
    shared = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=0.95)[0]
    new = m.production(params, 0.5, goal, (m.BARE, m.JA), hearer_belief=0.1)[0]
    return {"bare_shared_minus_new": shared - new, "met": shared < new}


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
}


def evaluate(params: m.Params) -> dict[str, float | bool]:
    out: dict[str, float | bool] = {}
    for name, fn in {**DEVELOPMENT, **HELD_OUT}.items():
        for key, value in fn(params).items():
            out[f"{name}.{key}"] = bool(value) if key.startswith("met") else float(value)
    return out
