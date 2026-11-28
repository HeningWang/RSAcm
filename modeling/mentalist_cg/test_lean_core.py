"""Lean core: the one standing rule, the two common-ground switches, normalisation."""

from dataclasses import replace

import numpy as np
import pytest

import lean_core as lc

CTX = lc.Context(local_mean=0.6, acceptance=0.75, known=0.5)
P = lc.Params()


def test_one_standing_rule():
    d = P.disputability
    for e in (0.0, 1.0):
        assert np.allclose(lc.warrants(P, CTX, lc.JA, e)[1], d * (1 - lc.X))
        assert np.allclose(lc.warrants(P, CTX, lc.BEK, e)[1], d * (1 - CTX.acceptance))
        assert not lc.warrants(P, CTX, lc.SVIW, e)[1].any()
        assert not lc.warrants(P, CTX, lc.BARE, e)[1].any()


def test_nein_needs_own_counter_evidence():
    assert not lc.warrants(P, CTX, lc.BARE, 0.0)[0].any()
    content = lc.warrants(P, CTX, lc.BARE, 1.0)[0]
    assert content[0] > 0 and content[-1] == 0


def test_policies_and_speaker_normalised():
    for u in lc.MESSAGES:
        assert np.allclose(lc.response_policy_all(P, CTX, u).sum(axis=0), 1.0)
    assert np.allclose(lc.speaker(P, CTX).sum(axis=0), 1.0)


def test_mentalist_has_no_liability():
    assert not lc.liability(replace(P, accountability=False), CTX).any()


def test_record_model_ignores_own_credence():
    b = lc.speaker_belief_about_hearer(replace(P, hearer_model="record"), CTX)
    assert np.allclose(b[0], b[-1])
    b = lc.speaker_belief_about_hearer(P, CTX)
    assert not np.allclose(b[0], b[-1])  # self-sampling


def test_unknown_switch_rejected():
    with pytest.raises(ValueError):
        lc.liability(replace(P, ja_condition="acceptance"), CTX)


def test_violation_basis_drops_d_from_cost_only():
    v = replace(P, liability_basis="violation")
    assert np.allclose(lc.warrants(v, CTX, lc.JA, 0.0)[1], P.disputability * (1 - lc.X))  # L's grounds unchanged
    lo, hi = (lc.liability(replace(v, disputability=d), CTX)[lc.JA] for d in (0.05, 0.9))
    assert np.allclose(lo, hi)  # S's cost for ja no longer depends on d


def test_violation_ja_equals_expressive_for_ja():
    v = replace(P, liability_basis="violation")
    ex = replace(P, ja_condition="expressive")
    assert np.allclose(lc.liability(v, CTX)[lc.JA], lc.liability(ex, CTX)[lc.JA])


def test_p10_margins_run_on_lean_core():
    import phenomena_v4 as ph4
    import phenomena_v43 as ph
    old = ph.v4, ph4.v4
    ph.v4 = ph4.v4 = lc
    try:
        p = replace(P, liability_basis="violation")
        assert ph.ja_diverts_nein(p) > 0 and ph.ja_keeps_p(p) > 0
        assert np.isfinite(ph.persuader_uses_ja_on_doubter(p))
    finally:
        ph.v4, ph4.v4 = old


def test_stated_record_is_separate_from_belief_signal():
    ctx = lc.Context(local_mean=0.6, acceptance=0.75, familiarity=20.0, stated=0.05, record_source="stated")
    rec = lc.speaker_belief_about_hearer(replace(P, hearer_model="record"), ctx)
    assert np.allclose(rec[:, 0], rec[:, -1])  # the narrator's signal o does not move the record
    bel = lc.speaker_belief_about_hearer(P, ctx)
    assert not np.allclose(bel[:, 0], bel[:, -1])  # the belief model follows o and ignores the statement
    assert np.allclose(lc.listener_acceptance(P, ctx), np.minimum(lc.X, 0.05))
    assert np.allclose(lc.listener_acceptance(replace(P, accountability=False), ctx), lc.X)


def test_default_context_keeps_signal_as_record():
    ctx = lc.Context(local_mean=0.6, acceptance=0.75, familiarity=20.0)
    assert np.allclose(lc.recorded_stance(ctx), lc.X)
    assert np.allclose(lc.listener_acceptance(P, ctx), lc.X)
