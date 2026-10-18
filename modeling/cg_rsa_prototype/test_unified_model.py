"""Invariants of the unified CG-RSA model."""

import dataclasses

import numpy as np
import pytest

import unified_model as m


def test_prior_normalises_and_knowledge_is_factive():
    pr = m.prior(m.Params(), speaker_prior=0.3)
    np.testing.assert_allclose(pr.sum(), 1.0)
    s = m.STATES
    assert pr[(s["q"] == 0) & ((s["g"] == 1) | (s["h"] == 1))].sum() == 0.0


def test_speaker_normalises():
    s1 = m.speaker(m.Params())
    np.testing.assert_allclose(s1.sum(axis=1), 1.0)
    assert np.all(s1 >= 0)


def test_commitment_to_q_is_equal_for_saying_and_presupposing():
    """Informative speakers avoid a false q equally in at-issue and not-at-issue layers."""
    params = m.Params(eps_truth=1e-4)
    s1 = m.speaker(params)
    s = m.STATES
    false_informative = (s["q"] == 0) & (s["psi"] == m.INFORMATIVE)
    assert s1[false_informative, m.BARE].max() < 0.01
    assert s1[false_informative, m.PRESUP].max() < 0.01


def test_scrutiny_rises_with_suspicion_and_threshold_orders_layers():
    params = m.Params(threshold_ai=-0.2, threshold_nai=0.3)
    low, high = m.scrutiny(params, 0.15), m.scrutiny(params, 0.7)
    assert high["ai"] > low["ai"] and high["nai"] > low["nai"]
    assert low["ai"] > low["nai"]


@pytest.mark.parametrize("context", m.CONTEXTS)
def test_summary_bounds(context):
    out = m.summary(m.Params(leak=0.5), context, 0.3)
    for name, values in out.items():
        assert values.shape == (len(m.ENCODINGS),), name
        assert np.all((values >= -1e-12) & (values <= 1 + 1e-12)), name


def test_ex_post_trust_is_a_probability():
    trust = m.ex_post_trust(m.Params(), m.RELIABLE)
    assert np.all((trust >= 0) & (trust <= 1))


def test_vigilance_regime_has_no_detection_gap():
    t = m.targets(m.Params(threshold_ai=-0.2, threshold_nai=-0.2))
    assert t["t3_detection_gap_reliable"] == pytest.approx(0.0)


def test_params_immutable_and_context_validated():
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.Params().leak = 0.3  # type: ignore[misc]
    with pytest.raises(ValueError):
        m.context_mask("elsewhere")
