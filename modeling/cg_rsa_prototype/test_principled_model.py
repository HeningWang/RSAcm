"""Invariants of the principled consensus-marker model."""

import dataclasses

import numpy as np
import pytest

import principled_model as m


def test_world_prior_normalises_and_hearer_is_a_sample():
    prior = m.world_prior(m.Params())
    np.testing.assert_allclose(prior.sum(), 1.0)
    h_given_c = prior.sum(axis=0)[:, 1] / prior.sum(axis=(0, 2))
    np.testing.assert_allclose(h_given_c, m.C_GRID)


@pytest.mark.parametrize("lexicon", m.LEXICA)
def test_literal_listener_and_speaker_normalise(lexicon):
    params = m.Params()
    l0 = m.literal_listener(params, lexicon)
    np.testing.assert_allclose(l0.sum(axis=(1, 2, 3)), 1.0)
    s1 = m.speaker(params, lexicon)
    np.testing.assert_allclose(s1.sum(axis=-1), 1.0)


def test_meanings_are_truth_conditional():
    weak = m.meanings(m.Params(), "weak")
    strong = m.meanings(m.Params(), "strong")
    assert weak[m.BARE, 0].sum() == 0  # bare entails p
    assert weak[m.BEK][:, m.C_GRID < m.Params().theta_bek].sum() == 0
    assert strong[m.JA][:, :, 0].sum() == 0  # strong ja: hearer knows p
    assert weak[m.MANY, 0].sum() > 0  # "many believe p" does not entail p


def test_honest_speaker_rarely_asserts_what_she_disbelieves():
    s1 = m.speaker(m.Params(eps_sincerity=1e-4), "weak")
    assert s1[0, :, 1, :, m.BARE].max() < 0.01  # b = 0, honest


@pytest.mark.parametrize("variant", m.VARIANTS)
def test_posterior_outputs_are_probabilities(variant):
    out = m.posterior(m.Params(variant=variant), hearer_knew=0)
    for name in ("belief_p", "trust", "goal", "consensus", "strong_lexicon"):
        assert np.all((out[name] >= -1e-9) & (out[name] <= 1 + 1e-9)), name


def test_params_immutable_and_variant_validated():
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.Params().alpha = 2.0  # type: ignore[misc]
    with pytest.raises(ValueError):
        m.listener_joint(m.Params(variant="half"))
