"""Typical use cases of consensus markers as signed diagnostics (margin > TOL = pass).

IDs reuse the v2 phenomenon library (../framework_design.md, sec. 4) where one exists.
`status` says whether the pattern is observed (with source) or a new prediction.
Pure library.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable

import numpy as np

import commitment_model as cm

TOL = 1e-6
MID_C = 5  # consensus grid index used for speaker-side diagnostics (c = .55)
LOW_C = 2  # high controversy (c = .25)


@dataclass(frozen=True)
class UseCase:
    uid: str
    name: str
    status: str
    diagnostic: Callable[[cm.Params], float]


def _listener(params: cm.Params, relation: str, utt: int, held: int) -> dict[str, float]:
    return cm.summarize(cm.pragmatic_listener(params, relation, utt, held), params)


def _s1(params: cm.Params, utt: int, c: int, k: int, tau: int, b: int = cm.B_STRONG) -> float:
    return float(cm.speaker(params)[utt, c, b, k, tau])


def informative_ja(params: cm.Params) -> float:
    """D2: for a hearer who did not know p, ja persuades more than a bare assertion."""
    return _listener(params, "stranger", cm.JA, 0)["P(p)"] - _listener(params, "stranger", cm.BARE, 0)["P(p)"]


def ja_beats_bek_on_adoption(params: cm.Params) -> float:
    """D1 (adoption half): for a hearer who did not know p, ja persuades more than bek."""
    return _listener(params, "stranger", cm.JA, 0)["P(p)"] - _listener(params, "stranger", cm.BEK, 0)["P(p)"]


def ja_for_shared_p(params: cm.Params) -> float:
    """H5: a sincere speaker who takes p to be held by L prefers ja to a bare assertion."""
    return _s1(params, cm.JA, MID_C, cm.K_YES, 0) - _s1(params, cm.BARE, MID_C, cm.K_YES, 0)


def ja_avoided_after_question(params: cm.Params) -> float:
    """H1: after L asked whether p (so L does not hold p), the speaker avoids ja."""
    return _s1(params, cm.JA, MID_C, cm.K_YES, 0) - _s1(params, cm.JA, MID_C, cm.K_NO, 0)


def meta_rejection(params: cm.Params) -> float:
    """H3 + N2: a hearer-new L meta-rejects ja but accepts bek; a hearer who held p accepts ja."""
    ja_new = cm.response_policy(params, "stranger", cm.JA, 0)
    bek_new = cm.response_policy(params, "stranger", cm.BEK, 0)
    ja_old = cm.response_policy(params, "stranger", cm.JA, 1)
    i_meta, i_acc = cm.RESPONSES.index("reject_extra"), cm.RESPONSES.index("accept")
    return min(
        ja_new[i_meta] - np.delete(ja_new, i_meta).max(),
        bek_new[i_acc] - np.delete(bek_new, i_acc).max(),
        ja_old[i_acc] - np.delete(ja_old, i_acc).max(),
    )


def bek_under_controversy(params: cm.Params) -> float:
    """H8 residual (Q1): a goal-driven stranger arguing a controversial p prefers bek to ja."""
    return _s1(params, cm.BEK, LOW_C, cm.K_NONE, 1) - _s1(params, cm.JA, LOW_C, cm.K_NONE, 1)


def implicature_less_accountable(params: cm.Params) -> float:
    """D4 (Mazzarella et al. 2018): "many believe p" conveys p nearly as well as asserting it,
    yet its speaker is blamed less when p turns out false; presupposing (ja) is not blamed less.

    Margin: share of bare's persuasion that the implicature keeps, minus the share of bare's
    blame it keeps (a persuasion/accountability dissociation), and ja's blame over many's.
    """

    params = replace(params, alternatives=tuple(sorted(set(params.alternatives) | {cm.MANY})))

    def persuasion(u: int) -> float:
        return _listener(params, "stranger", u, 0)["P(p)"]

    def blame(u: int) -> float:
        return cm.blame_after_falsification(params, "stranger", u)

    p_null, b_null = persuasion(cm.NULL), blame(cm.NULL)
    p_share = (persuasion(cm.MANY) - p_null) / max(persuasion(cm.BARE) - p_null, 1e-9)
    b_share = (blame(cm.MANY) - b_null) / max(blame(cm.BARE) - b_null, 1e-9)
    return min(p_share - b_share, blame(cm.JA) - blame(cm.MANY), persuasion(cm.MANY) - p_null)


def source_dependent_accommodation(params: cm.Params) -> float:
    """P1 (new): ja raises inferred consensus for hearer-new p from a stranger, not from a friend."""

    def gain(rel: str) -> float:
        return _listener(params, rel, cm.JA, 0)["E[c]"] - _listener(params, rel, cm.BARE, 0)["E[c]"]

    return gain("stranger") - abs(gain("friend"))


def ja_costs_more_trust_than_bek(params: cm.Params) -> float:
    """P3 (new): for hearer-new p, a stranger's ja lowers trust more than bek does."""
    return _listener(params, "stranger", cm.BEK, 0)["P(sincere)"] - _listener(params, "stranger", cm.JA, 0)["P(sincere)"]


def grounding_by_response(params: cm.Params) -> float:
    """P4 (new): the speaker learns from L's response whether p was already shared."""
    upd = cm.speaker_update(params, "stranger", cm.JA, MID_C)
    return upd["accept"] - upd["reject_extra"]


USE_CASES: tuple[UseCase, ...] = (
    UseCase("D2", "informative ja (hearer-new p)", "observed: Thoma et al. 2023", informative_ja),
    UseCase("D1a", "ja > bek on adoption (hearer-new p)", "observed: own comprehension data", ja_beats_bek_on_adoption),
    UseCase("H5", "ja preferred for shared p", "observed: Kaufmann & Kaufmann 2012", ja_for_shared_p),
    UseCase("H1", "ja avoided after a question", "observed: Zimmermann 2011", ja_avoided_after_question),
    UseCase("H3", "meta-rejection of ja, bek accepted", "observed (ja): Döring 2016; bek part new", meta_rejection),
    UseCase("H8r", "bek preferred under controversy", "observed: own production data (Q1 residual)", bek_under_controversy),
    UseCase("D4", "implicature persuades but is less accountable", "observed: Mazzarella et al. 2018", implicature_less_accountable),
    UseCase("P1", "accommodation depends on speaker's source", "new prediction", source_dependent_accommodation),
    UseCase("P3", "ja costs more trust than bek", "new prediction", ja_costs_more_trust_than_bek),
    UseCase("P4", "speaker learns from the response", "new prediction", grounding_by_response),
)


def evaluate(params: cm.Params) -> dict[str, float]:
    """Margins of all use cases for one parameter setting."""
    return {uc.uid: float(uc.diagnostic(params)) for uc in USE_CASES}
