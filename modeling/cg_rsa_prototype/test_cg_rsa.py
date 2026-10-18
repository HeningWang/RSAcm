"""Invariants and default-parameter behaviour of the CG-RSA toy prototype."""

import dataclasses

import numpy as np
import pytest

import cg_rsa as m

LATENT_AXES = tuple(range(len(m.AXES)))


@pytest.mark.parametrize("ja_semantics", m.JA_SEMANTICS)
def test_speaker_is_a_distribution_over_utterances(ja_semantics):
    params = m.Params(ja_semantics=ja_semantics)
    speaker = m.speaker(params)
    assert speaker.shape[-1] == len(m.UTTERANCES)
    assert np.all(speaker >= 0)
    np.testing.assert_allclose(speaker.sum(axis=-1), 1.0)


def test_prior_is_a_distribution():
    np.testing.assert_allclose(m.prior(m.Params()).sum(), 1.0)


@pytest.mark.parametrize("context", m.CONTEXTS)
def test_listener_posterior_normalises_per_utterance(context):
    posterior = m.listener(m.Params(), context)
    np.testing.assert_allclose(posterior.sum(axis=LATENT_AXES), 1.0)


def test_hearer_cannot_know_a_false_p():
    prior = m.prior(m.Params())
    assert prior[:, 0, 1].sum() == 0.0  # p = 0, k_h = 1


def test_mentioning_shared_p_has_no_informational_value():
    """Anderson-style alignment utility: repeating CG content is (almost) worthless."""
    u_inf = m.informational_utility(m.Params())
    shared = (m.GRID["c_s"] == 1) & (m.GRID["p"] == 1)
    gain = u_inf[..., 1] - u_inf[..., 0]  # bare vs null
    assert np.all(np.abs(gain[shared]) < 0.05)


def test_mentioning_new_true_p_is_informative():
    u_inf = m.informational_utility(m.Params())
    new_true = (m.GRID["c_s"] == 0) & (m.GRID["p"] == 1)
    gain = u_inf[..., 1] - u_inf[..., 0]
    assert np.all(gain[new_true] > 0.3)


def test_cooperative_strong_ja_avoids_hearer_new_p():
    params = m.Params(ja_semantics="strong", eps_felicity=0.001)
    speaker = m.speaker(params)
    mask = (m.GRID["r"] == m.COOP) & (m.GRID["c_s"] == 0) & (m.GRID["p"] == 1)
    ja = m.UTTERANCES.index("ja")
    assert speaker[..., ja][mask].max() < 0.01


def test_strategic_speaker_ignores_felicity():
    felicity = m.felicity(m.Params(ja_semantics="strong"))
    strategic = m.GRID["r"] == m.STRATEGIC
    assert np.all(felicity[strategic] == 1.0)


def test_listener_summary_bounds():
    summary = m.listener_summary(m.Params(), "new")
    for name in ("goal", "trust", "belief_p", "community", "speaker_cg", "adoption"):
        values = summary[name]
        assert values.shape == (len(m.UTTERANCES),)
        assert np.all((values >= 0) & (values <= 1)), name


def test_redundant_mention_signals_argumentative_goal_by_default():
    """P1 at default parameters: in the shared context any mention of p raises inferred goal."""
    preds = m.predictions(m.Params())
    for key in ("p1_bare_vs_null", "p1_ja_vs_null", "p1_bek_vs_null"):
        assert preds[key] > 0, key


@pytest.mark.parametrize("ja_semantics", m.JA_SEMANTICS)
def test_p1_holds_exactly_when_mention_has_argumentative_gain(ja_semantics):
    helps = m.Params(ja_semantics=ja_semantics, salience_null=0.2, adoption_baseline=0.2)
    hurts = m.Params(
        ja_semantics=ja_semantics,
        salience_null=0.8,
        adoption_baseline=0.6,
        force_bare=0.6,
        force_ja=0.6,
        force_bek=0.6,
    )
    assert np.all(m.mention_gain_shared(helps) > 0)
    assert np.all(m.mention_gain_shared(hurts) < 0)
    keys = ("p1_bare_vs_null", "p1_ja_vs_null", "p1_bek_vs_null")
    assert all(m.predictions(helps)[k] > 0 for k in keys)
    assert all(m.predictions(hurts)[k] < 0 for k in keys)


def test_params_are_immutable():
    params = m.Params()
    with pytest.raises(dataclasses.FrozenInstanceError):
        params.alpha = 1.0  # type: ignore[misc]


def test_invalid_ja_semantics_rejected():
    with pytest.raises(ValueError):
        m.felicity(m.Params(ja_semantics="medium"))
