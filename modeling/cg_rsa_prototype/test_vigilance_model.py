"""Invariants of the three-parameter backdoor/vigilance model."""

import dataclasses

import numpy as np
import pytest

import vigilance_model as m

BACKDOOR = m.Params(omega_nai=0.0, omega_ai=1.0, leak=0.8)
VIGILANCE = m.Params(omega_nai=1.0, omega_ai=1.0, leak=0.0)


def test_prior_is_a_distribution_with_factive_knowledge():
    prior = m.prior(m.Params(), speaker_prior=0.2)
    np.testing.assert_allclose(prior.sum(), 1.0)
    s = m.STATES
    assert prior[(s["p"] == 0) & ((s["g"] == 1) | (s["h"] == 1))].sum() == 0.0


@pytest.mark.parametrize("bek_layer", m.BEK_LAYERS)
def test_speaker_normalises(bek_layer):
    s1 = m.speaker(m.Params(bek_layer=bek_layer))
    np.testing.assert_allclose(s1.sum(axis=-1), 1.0)
    assert np.all(s1 >= 0)


def test_informative_speaker_avoids_false_p_and_infelicitous_ja():
    params = m.Params(eps_truth=1e-4, eps_nai=1e-4)
    s1 = m.speaker(params)
    s = m.STATES
    informative = s["psi"] == m.INFORMATIVE
    ja = m.UTTERANCES.index("ja")
    assert s1[informative & (s["p"] == 0), m.UTTERANCES.index("bare")].max() < 0.01
    assert s1[informative & (s["s"] == 0), ja].max() < 0.01


def test_omega_zero_is_literal_acceptance():
    """With no speaker reasoning, ja's content (p, and that p is presented as shared) is taken literally."""
    summary = m.condition_summary(BACKDOOR, hearer_knows=0, speaker_prior=0.2)
    ja = m.UTTERANCES.index("ja")
    assert summary["posterior_p"][ja] > 0.95


def test_summary_bounds():
    for params in (BACKDOOR, VIGILANCE, m.Params()):
        summary = m.condition_summary(params, hearer_knows=0, speaker_prior=0.5)
        for name, values in summary.items():
            assert values.shape == (len(m.UTTERANCES),), name
            assert np.all((values >= -1e-12) & (values <= 1 + 1e-12)), name


def test_regimes_give_opposite_d1_at_defaults():
    assert m.predictions(BACKDOOR)["d1_ja_minus_bare"] > 0
    assert m.predictions(VIGILANCE)["d1_ja_minus_bare"] < 0


def test_leak_zero_and_full_omega_ignore_cg_acceptance():
    params = dataclasses.replace(VIGILANCE, challenge_cost_nai=5.0)
    summary = m.condition_summary(params, hearer_knows=0, speaker_prior=0.2)
    np.testing.assert_allclose(summary["belief"], summary["vigilant_belief"])


def test_params_are_immutable_and_validated():
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.Params().leak = 0.5  # type: ignore[misc]
    with pytest.raises(ValueError):
        m.speaker(m.Params(bek_layer="sideways"))
    with pytest.raises(ValueError):
        m.condition_summary(m.Params(), hearer_knows=2, speaker_prior=0.2)
