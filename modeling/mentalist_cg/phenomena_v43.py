"""Phenomena for commitment RSA v4.3: the v4 suite plus the patterns the two extensions target.

v4.3 = v4 with evidence_state (H holds credence and own evidence) and cg_alignment (S wants H
to read S's presumption about H's knowledge right). New phenomena:
  R5  correction context: ja drops when S knows H has just denied p, even for undisputable p
  R6  graded 'Woher?': an uninformed hearer's challenges of ja rise with disputability
  P6  redundancy: at equal cost, ja beats bare when S takes H to know p already
  P7  bare from someone who takes H to know p is read as 'S thinks I do not know' (prediction)
"""

from __future__ import annotations

from dataclasses import replace

import numpy as np

import commitment_v4 as v4
import phenomena_v4 as ph4

UNINFORMED = 0
KNOWS = replace(ph4.STRANGER, local_mean=0.85, familiarity=20.0, known=0.9)


def _ja_share(p: v4.Params, ctx: v4.Context, o_idx: int) -> float:
    s = v4.speaker(p, ctx)[:, ph4.HIGH, :, o_idx].mean(axis=1)
    return float(s[v4.JA] / (s[v4.JA] + s[v4.BARE]))


def correction_context(p: v4.Params) -> float:
    """Grosz/Zimmermann Mate-Tee: S knows H just said not-p; ja drops even when p is undisputable."""
    q = replace(p, disputability=0.05)
    return _ja_share(q, KNOWS, -1) - _ja_share(q, KNOWS, 0)


def graded_woher(p: v4.Params) -> float:
    """Prediction: for an uninformed hearer, challenges of ja rise with disputability."""
    woher = v4.RESPONSES.index("challenge_standing")
    rate = lambda d: v4.response_policy(replace(p, disputability=d), ph4.STRANGER, v4.JA, ph4.NEW, e_idx=UNINFORMED)[woher]
    return float(rate(0.9) - rate(0.1))


def redundancy_value(p: v4.Params) -> float:
    """Kaufmann & Kaufmann 2012 redundancy: at equal cost, ja beats bare when S takes H to know p."""
    q = replace(p, cost_ja=p.cost_bare)
    s = v4.speaker(q, KNOWS)[:, ph4.HIGH, :, -1].mean(axis=1)
    return float(s[v4.JA] - s[v4.BARE])


def bare_reads_as_lecturing(p: v4.Params) -> float:
    """Prediction: after bare, H infers that S presumes H's knowledge less than after ja."""
    post = v4.known_posterior(p, KNOWS)[:, :, ph4.HIGH]  # (K, U)
    expect = v4.K @ post
    return float(expect[v4.JA] - expect[v4.BARE])


NEW = (
    ph4.Phenomenon("R5", "correction context lowers ja (undisputable p)", "Zimmermann 2011", correction_context),
    ph4.Phenomenon("R6", "'Woher?' graded by disputability", "prediction", graded_woher),
    ph4.Phenomenon("P6", "ja beats bare at equal cost (redundancy)", "Kaufmann & Kaufmann 2012", redundancy_value),
    ph4.Phenomenon("P7", "bare read as 'S thinks I do not know'", "prediction", bare_reads_as_lecturing),
)
PHENOMENA = ph4.PHENOMENA + NEW


def evaluate(params: v4.Params) -> dict[str, float]:
    return {p.uid: p.margin(params) for p in PHENOMENA}


def sample_params(rng: np.random.Generator) -> v4.Params:
    """v4 ranges plus the alignment weight; the evidence state is on."""
    return replace(ph4.sample_params(rng), evidence_state=True, cg_alignment=float(rng.uniform(0.0, 1.5)))
