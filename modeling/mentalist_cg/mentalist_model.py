"""Toy v3 prototype: common ground as nested belief computed by RSA recursion.

Design note: modeling/mentalist_cg/DESIGN.md. Pure library, no I/O.

Core claim. Markers are not conditions on the world. They are commitment
conditions on the speaker's epistemic state, including the speaker's belief
about the hearer (second order). The listener inverts the speaker and so
obtains a third-order state: what L thinks S thinks L believes. "Common
ground" for L is the part of that hierarchy L takes to be shared; no box of
propositions is stored.

State space (one proposition p):
  p        p is true
  c        share of the community that accepts p (grid); P(p | c) rises with c
  h        the hearer already believed p (h = 1 only if p); P(h = 1 | p, c) = c
  b        the speaker believes p (error rate eps)
  k        the speaker's source on h: 'none' (stranger) or a memory of h (friend)
Speaker's second-order credence that L believes p:
  stranger: m = c       (only the community base rate is available)
  friend:   m = acc or 1 - acc, from a memory of h with accuracy acc

Lexicon (graded commitment conditions on the speaker state sigma = (b, c, k)):
  null  1
  bare  [b]
  ja    [b] * m          S commits to p and to "you already believe p"
  bek   [b] * c          S commits to p and to "people generally accept p"
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek")
NULL, BARE, JA, BEK = range(len(UTTERANCES))
RELATIONS: tuple[str, ...] = ("stranger", "friend")
C_GRID = np.linspace(0.05, 0.95, 10)
K_NONE, K_NO, K_YES = range(3)  # speaker's source on h


@dataclass(frozen=True)
class Params:
    alpha: float = 4.0
    truth_baseline: float = 0.3
    eps: float = 0.05  # speaker's error about p
    memory_accuracy: float = 0.85  # friend's memory of what the hearer knows
    cost_bare: float = 0.1
    cost_ja: float = 0.15
    cost_bek: float = 0.25


def _check_relation(relation: str) -> None:
    if relation not in RELATIONS:
        raise ValueError(f"relation must be one of {RELATIONS}, got {relation!r}")


def world_prior(params: Params) -> np.ndarray:
    """P(p, c, h), shape (2, C, 2); h = 1 requires p = 1."""
    pc = np.full(C_GRID.size, 1.0 / C_GRID.size)
    p_true = params.truth_baseline + (1.0 - params.truth_baseline) * C_GRID
    prior = np.zeros((2, C_GRID.size, 2))
    prior[0, :, 0] = pc * (1.0 - p_true)
    prior[1, :, 0] = pc * p_true * (1.0 - C_GRID)
    prior[1, :, 1] = pc * p_true * C_GRID
    return prior


def speaker_state_given_world(params: Params, relation: str) -> np.ndarray:
    """P(b, k | p, h), shape (2_p, 2_h, 2_b, 3_k)."""
    _check_relation(relation)
    out = np.zeros((2, 2, 2, 3))
    acc = params.memory_accuracy
    for p in range(2):
        pb = np.array([1.0 - params.eps, params.eps]) if p == 0 else np.array([params.eps, 1.0 - params.eps])
        for h in range(2):
            if relation == "stranger":
                pk = np.array([1.0, 0.0, 0.0])
            else:
                pk = np.array([0.0, acc, 1.0 - acc]) if h == 0 else np.array([0.0, 1.0 - acc, acc])
            out[p, h] = pb[:, None] * pk[None, :]
    return out


def second_order_credence(params: Params) -> np.ndarray:
    """m(c, k): the speaker's credence that L believes p, shape (C, 3)."""
    acc = params.memory_accuracy
    m = np.empty((C_GRID.size, 3))
    m[:, K_NONE] = C_GRID
    m[:, K_NO] = 1.0 - acc
    m[:, K_YES] = acc
    return m


def meanings(params: Params) -> np.ndarray:
    """Graded commitment conditions over speaker states, shape (U, 2_b, C, 3_k)."""
    m = second_order_credence(params)
    b = np.array([0.0, 1.0])[:, None, None]
    out = np.empty((len(UTTERANCES), 2, C_GRID.size, 3))
    out[NULL] = 1.0
    out[BARE] = b * np.ones_like(m)[None]
    out[JA] = b * m[None]
    out[BEK] = b * C_GRID[None, :, None] * np.ones(3)[None, None, :]
    return out


def speaker_state_prior(params: Params, relation: str) -> np.ndarray:
    """P(b, c, k) under the relation, shape (2_b, C, 3_k)."""
    joint = world_prior(params)[:, :, :, None, None] * _expand_state(params, relation)
    return joint.sum(axis=(0, 2)).transpose(1, 0, 2)


def _expand_state(params: Params, relation: str) -> np.ndarray:
    """P(b, k | p, h) broadcast to (2_p, C, 2_h, 2_b, 3_k)."""
    s = speaker_state_given_world(params, relation)
    return s[:, None, :, :, :]


def literal_listener(params: Params, relation: str) -> np.ndarray:
    """L0(sigma | u), shape (U, 2_b, C, 3_k)."""
    unnorm = meanings(params) * speaker_state_prior(params, relation)[None]
    total = unnorm.sum(axis=(1, 2, 3), keepdims=True)
    return np.divide(unnorm, total, out=np.zeros_like(unnorm), where=total > 0)


def speaker(params: Params, relation: str) -> np.ndarray:
    """S1(u | sigma), shape (U, 2_b, C, 3_k): informativity about S's own state minus cost."""
    costs = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek])
    with np.errstate(divide="ignore"):
        util = np.log(literal_listener(params, relation)) - costs[:, None, None, None]
    scores = np.exp(params.alpha * util)
    total = scores.sum(axis=0, keepdims=True)
    # States with zero prior (e.g. a stranger with a memory of h) get S1 = 0 everywhere.
    return np.divide(scores, total, out=np.zeros_like(scores), where=total > 0)


def pragmatic_listener(params: Params, relation: str, utterance: int, hearer_knew: int) -> np.ndarray:
    """L1(p, c, h, b, k | u, own h), shape (2_p, C, 2_h, 2_b, 3_k).

    L conditions on its own first-order state h, which it knows by introspection.
    """
    s1 = speaker(params, relation)[utterance]  # (2_b, C, 3_k)
    joint = world_prior(params)[:, :, :, None, None] * _expand_state(params, relation)
    joint = joint * s1.transpose(1, 0, 2)[None, :, None, :, :]
    mask = (np.arange(2) == hearer_knew).astype(float)[None, None, :, None, None]
    joint = joint * mask
    total = joint.sum()
    if total <= 0:
        raise ValueError("utterance has zero probability for this hearer")
    return joint / total


def summarize(posterior: np.ndarray, params: Params) -> dict[str, float]:
    """Belief in p, expected consensus, and L's estimate of S's credence that L believes p."""
    m = second_order_credence(params)  # (C, 3)
    return {
        "P(p)": float(posterior[1].sum()),
        "E[c]": float((posterior.sum(axis=(0, 2, 3, 4)) * C_GRID).sum()),
        "E[m_S]": float((posterior.sum(axis=(0, 2, 3)) * m).sum()),
    }


def rejection_target(params: Params, relation: str, utterance: int, hearer_knew: int) -> str:
    """Hearer objects to the commitment whose content it doubts most.

    ja's second commitment is about the hearer's own mind, so L evaluates it by
    introspection (credence = own h). bek's is about the community, so L can only
    use its posterior E[c]. The p commitment uses posterior P(p).
    """
    s = summarize(pragmatic_listener(params, relation, utterance, hearer_knew), params)
    credences = {"Nein (p)": s["P(p)"]}
    if utterance == JA:
        credences["Woher soll ich das wissen (B_L p)"] = float(hearer_knew)
    if utterance == BEK:
        credences["Nein (consensus)"] = s["E[c]"]
    return min(credences, key=credences.get)
