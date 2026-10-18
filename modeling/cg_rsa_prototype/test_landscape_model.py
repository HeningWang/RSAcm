"""Invariants of framework v1 (landscape_model) and the phenomenon library."""

import dataclasses

import numpy as np
import pytest

import landscape_model as m
import phenomena as ph


def test_world_prior_normalises_and_point_mass_for_known_consensus():
    np.testing.assert_allclose(m.world_prior(m.Params()).sum(), 1.0)
    known = m.world_prior(m.Params(), known_consensus=3)
    np.testing.assert_allclose(known.sum(), 1.0)
    assert known[:, [i for i in range(m.C_GRID.size) if i != 3]].sum() == 0.0


@pytest.mark.parametrize("lexicon", m.LEXICA)
def test_literal_listener_and_speaker_normalise(lexicon):
    params = m.Params()
    np.testing.assert_allclose(m.literal_listener(params, lexicon).sum(axis=(1, 2, 3, 4)), 1.0)
    np.testing.assert_allclose(m.speaker(params, lexicon).sum(axis=-1), 1.0)


def test_hedge_lowers_literal_credence_in_p():
    l0 = m.literal_listener(m.Params(), "weak")
    belief = l0[:, 1].sum(axis=(1, 2, 3))
    assert belief[m.SVIW] < belief[m.BARE]


def test_production_is_a_distribution_over_options():
    probs = m.production(m.Params(), 0.8, ph.GOAL_HIGH, ph.PRODUCTION_OPTIONS)
    np.testing.assert_allclose(probs.sum(), 1.0)
    assert probs.shape == (3,)


@pytest.mark.parametrize("variant", m.VARIANTS)
def test_posterior_quantities_are_probabilities(variant):
    out = m.posterior(m.Params(variant=variant), hearer_knew=0)
    for name in ("belief_p", "trust", "goal", "consensus", "strong_lexicon", "weak_evidence"):
        assert np.all((out[name] >= -1e-9) & (out[name] <= 1 + 1e-9)), name


def test_evaluate_returns_every_phenomenon():
    out = ph.evaluate(m.Params())
    for name in list(ph.DEVELOPMENT) + list(ph.HELD_OUT):
        assert f"{name}.met" in out


def test_params_immutable_and_variant_validated():
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.Params().alpha = 2.0  # type: ignore[misc]
    with pytest.raises(ValueError):
        m.listener_joint(m.Params(variant="half"))
