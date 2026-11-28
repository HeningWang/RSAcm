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


def self_anchored_ja(p: v4.Params) -> float:
    """v4.8 (prediction): a stranger's share of ja among committed assertions (ja vs bare) rises with
    S's own credence. ja and bare commit to the same content, so the ratio removes the content
    commitment; what remains is S's own credence as evidence about H (self-sampling, Ross 1977)."""
    s = v4.speaker(p, ph4.STRANGER).mean(axis=(2, 3))  # (U, x_S)
    ratio = s[v4.JA] / (s[v4.JA] + s[v4.BARE])
    return float(ratio[ph4.HIGH] - ratio[ph4.NEW])


# v4.9: Grosz 2021 Mate-Tee at the item's own world knowledge (pre-pilot ratings, results of
# modeling/world_knowledge; non-blind). A familiar listener: the record carries the previous turn.
TASTE_D = 0.90
TASTE = replace(ph4.STRANGER, local_mean=0.50, acceptance=0.45, familiarity=20.0, known=0.40)
QUESTION_O = 4  # record at x = .45: a question commits the listener to no answer
DENIAL_O = 0  # record at x = .05: the listener has just asserted not-p


def taste_question_vs_denial(p: v4.Params) -> float:
    """Grosz 2021: on a taste claim, ja after a question beats ja after the listener's contrary assertion."""
    q = replace(p, disputability=TASTE_D)
    return _ja_share(q, TASTE, QUESTION_O) - _ja_share(q, TASTE, DENIAL_O)


def taste_question_felicitous(p: v4.Params) -> float:
    """Grosz 2021: ja on a taste claim after a question is felicitous, so it beats the suite's own
    infelicitous case (R5: undisputable p after the listener's contrary assertion)."""
    fact = replace(p, disputability=0.05)
    return _ja_share(replace(p, disputability=TASTE_D), TASTE, QUESTION_O) - _ja_share(fact, KNOWS, DENIAL_O)


# v4.10 (RQ2): what ja gains. Woher? removes only the standing, so p stays in the common ground.
INFORMED = -1  # last evidence index: L holds own evidence about p
DOUBTER = replace(ph4.STRANGER, familiarity=20.0)
DOUBT_O = 1  # a friend whose record puts L at x = .15


def _effect(p: v4.Params, ctx: v4.Context, utt: int, xh: int, e_idx: int) -> tuple[np.ndarray, float]:
    """(P(r | u, x_L, e_L), L's expected credence after its response) for S's unhedged claim."""
    pol = v4.response_policy(p, ctx, utt, xh, e_idx=e_idx)
    after = v4.response_effects(p, ctx, utt, v4._claimed_credence(p, utt)[0])[:, 0, xh]
    return pol, float(pol @ after)


def ja_diverts_nein(p: v4.Params) -> float:
    """RQ2: an informed doubter says Nein less often to ja than to a bare assertion."""
    nein = v4.RESPONSES.index("challenge_content")
    return float(_effect(p, ph4.STRANGER, v4.BARE, ph4.LOW, INFORMED)[0][nein] - _effect(p, ph4.STRANGER, v4.JA, ph4.LOW, INFORMED)[0][nein])


def ja_keeps_p(p: v4.Params) -> float:
    """RQ2: after its own response, an informed doubter believes p more after ja than after bare."""
    return _effect(p, ph4.STRANGER, v4.JA, ph4.LOW, INFORMED)[1] - _effect(p, ph4.STRANGER, v4.BARE, ph4.LOW, INFORMED)[1]


def persuader_uses_ja_on_doubter(p: v4.Params) -> float:
    """RQ2 (speaker side): facing a friend who doubts p, a persuasion goal raises ja's share over bare."""
    s = v4.speaker(p, DOUBTER)[:, ph4.HIGH, :, DOUBT_O]  # (U, g)
    r = s[v4.JA] / (s[v4.JA] + s[v4.BARE])
    return float(r[-1] - r[0])


NEW = (
    ph4.Phenomenon("R5", "correction context lowers ja (undisputable p)", "Zimmermann 2011", correction_context),
    ph4.Phenomenon("R6", "'Woher?' graded by disputability", "prediction", graded_woher),
    ph4.Phenomenon("P6", "ja beats bare at equal cost (redundancy)", "Kaufmann & Kaufmann 2012", redundancy_value),
    ph4.Phenomenon("P7", "bare read as 'S thinks I do not know'", "prediction", bare_reads_as_lecturing),
    ph4.Phenomenon("P8", "self-anchored ja: ja/(ja+bare) rises with S's credence", "prediction", self_anchored_ja),
    ph4.Phenomenon("P9a", "taste: ja after a question beats ja after a denial", "Grosz 2021", taste_question_vs_denial),
    ph4.Phenomenon("P9b", "taste: ja after a question beats the R5 infelicitous case", "Grosz 2021", taste_question_felicitous),
    ph4.Phenomenon("P10a", "ja turns an informed doubter's Nein into Woher?", "prediction (RQ2)", ja_diverts_nein),
    ph4.Phenomenon("P10b", "an informed doubter ends closer to p after ja", "prediction (RQ2)", ja_keeps_p),
    ph4.Phenomenon("P10c", "a persuading speaker uses ja more on a doubting friend", "prediction (RQ2)", persuader_uses_ja_on_doubter),
)
PHENOMENA = ph4.PHENOMENA + NEW


def evaluate(params: v4.Params) -> dict[str, float]:
    return {p.uid: p.margin(params) for p in PHENOMENA}


def sample_params(rng: np.random.Generator) -> v4.Params:
    """v4 ranges plus the alignment weight; the evidence state is on."""
    return replace(ph4.sample_params(rng), evidence_state=True, cg_alignment=float(rng.uniform(0.0, 1.5)))
