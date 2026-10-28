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


def test_presupposition_has_weak_meaning_independent_of_ja_lexicon():
    params = m.Params()
    weak = m.truth_table(params, "weak")[m.PRESUP]
    strong = m.truth_table(params, "strong")[m.PRESUP]
    np.testing.assert_array_equal(weak, strong)
    np.testing.assert_array_equal(weak, m.truth_table(params, "weak")[m.JA])


def test_alternative_sets_exclude_utterances():
    params = m.Params()
    ja_set = m.speaker(params, "weak")
    presup_set = m.speaker(params, "weak", alternatives=m.PRESUP_ALTERNATIVES)
    assert ja_set[..., m.PRESUP].max() == 0.0
    assert presup_set[..., m.JA].max() == 0.0
    np.testing.assert_allclose(presup_set.sum(axis=-1), 1.0)


def test_v2_equals_v1_on_ja_paradigms():
    """The ja alternative set is the v1 set: presup has zero weight, and D1 at default
    parameters reproduces the v1 values (goal ja-bek -0.026, belief ja-bek +0.116)."""
    assert m.listener_joint(m.Params())[..., m.PRESUP].max() == 0.0
    d1 = ph.d1_own_comprehension(m.Params())
    assert d1["goal_ja_minus_bek"] == pytest.approx(-0.026, abs=1e-3)
    assert d1["belief_ja_minus_bek"] == pytest.approx(0.116, abs=1e-3)


# ── Reasoning ablations (literal speaker, literal listener) ─────────────────


@pytest.mark.parametrize("variant", m.ABLATIONS)
def test_ablation_posterior_quantities_are_probabilities(variant):
    out = m.posterior(m.Params(variant=variant), hearer_knew=0)
    for name in ("belief_p", "trust", "goal", "consensus", "strong_lexicon", "weak_evidence"):
        assert np.all((out[name] >= -1e-9) & (out[name] <= 1 + 1e-9)), name


def test_literal_speaker_ignores_goal_and_stays_truthful():
    s = m.speaker(m.Params(variant="literal_speaker"), "strong", hearer_belief=0.9)
    np.testing.assert_allclose(s[..., 0, :], s[..., -1, :])  # same choice for every goal weight
    unlikely = m.speaker(m.Params(variant="literal_speaker"), "strong", hearer_belief=0.1)
    honest = (1, slice(None), slice(None), 1, 0, m.JA)  # b = 1, honest, beta = 0
    assert np.all(s[honest] > unlikely[honest])  # strong ja tracks the belief that the hearer knows p


def test_literal_listener_returns_l0_and_prior_speaker_latents():
    params = m.Params(variant="literal_listener")
    post = m.posterior(params)
    lex = m._lexicon_prior(params)
    l0 = sum(w * m.literal_listener(params, name) for w, name in zip(lex, m.LEXICA))
    np.testing.assert_allclose(post["belief_p"][list(m.JA_ALTERNATIVES[1:])], l0[list(m.JA_ALTERNATIVES[1:]), 1].sum(axis=(1, 2, 3)))
    np.testing.assert_allclose(post["trust"][list(m.JA_ALTERNATIVES)], params.reliability)
    np.testing.assert_allclose(post["goal"][list(m.JA_ALTERNATIVES)], m.BETA_GRID.mean())


def test_ablations_leave_frozen_variants_unchanged():
    assert set(m.ABLATIONS).isdisjoint(m.VARIANTS)
    assert m.VARIANTS == ("full", "no_self_sampling", "no_reliability", "ja_weak_only", "ja_strong_only")


# ── Disjunctive reading of ja (Gutzmann; Zimmermann/Lindner) ────────────────


def test_disjunctive_ja_is_listener_knowledge_or_established():
    params = m.Params(variant="ja_disjunctive")
    g = m._grids()
    expected = g["p"] & (g["h"] | (g["c"] >= params.theta_weak))
    np.testing.assert_array_equal(m.truth_table(params, "strong")[m.JA].astype(bool), expected)
    np.testing.assert_array_equal(m._lexicon_prior(params), [0.0, 1.0])
    # other variants keep the plain strong reading
    np.testing.assert_array_equal(m.truth_table(m.Params(), "strong")[m.JA].astype(bool), g["p"] & g["h"])


def test_disjunctive_ja_posterior_and_doubt():
    params = m.Params(variant="ja_disjunctive")
    out = m.posterior(params, hearer_knew=0)
    assert np.all((out["belief_p"] >= 0) & (out["belief_p"] <= 1))
    d = ph._doubt(params, m.JA)
    strong = ph._doubt(m.Params(variant="ja_strong_only"), m.JA)
    assert d["ja_claim_false"] < strong["ja_claim_false"]  # the disjunct c >= theta can still hold
