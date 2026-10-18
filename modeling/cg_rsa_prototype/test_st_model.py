"""Invariants of the Scontras & Tonhauser (2025)-style consensus-marker model."""

import dataclasses

import numpy as np
import pytest

import st_model as m

VARIANTS = [(sem, route) for sem in m.JA_SEMANTICS for route in m.UPDATE_ROUTES]


def test_world_prior_is_a_distribution_and_knowledge_is_factive():
    prior = m.world_prior(m.Params())
    np.testing.assert_allclose(prior.sum(), 1.0)
    w = m.WORLDS
    assert prior[(w["p"] == 0) & ((w["kg"] == 1) | (w["kh"] == 1))].sum() == 0.0


def test_assumption_sets_all_take_p_for_granted_except_none():
    for name, constraints in zip(m.ASSUMPTIONS, m.ASSUMPTION_CONSTRAINTS):
        assert (name == "none") == (len(constraints) == 0)
        if name != "none":
            assert "p" in constraints


@pytest.mark.parametrize("ja_semantics,route", VARIANTS)
def test_speaker_normalises(ja_semantics, route):
    s1 = m.speaker(m.Params(ja_semantics=ja_semantics, update_route=route))
    np.testing.assert_allclose(s1.sum(axis=-1), 1.0)
    assert np.all(s1 >= 0)


@pytest.mark.parametrize("context", m.CONTEXTS)
def test_listener_normalises(context):
    l1 = m.listener(m.Params(), context)
    np.testing.assert_allclose(l1.sum(axis=(0, 1, 2)), 1.0)


def test_speaker_is_truthful():
    s1 = m.speaker(m.Params())
    false_p = m.WORLDS["p"] == 0
    for u in ("bare", "ja", "bek"):
        assert s1[false_p][..., m.UTTERANCES.index(u)].max() == 0.0
    no_community = m.WORLDS["kg"] == 0
    assert s1[no_community][..., m.UTTERANCES.index("bek")].max() == 0.0


def test_redundancy_under_p_question():
    """If the speaker takes p for granted and the QUD is p?, mentioning p only adds cost."""
    s1 = m.speaker(m.Params())
    q_p = m.QUDS.index("p")
    a_p = m.ASSUMPTIONS.index("p")
    true_p = m.WORLDS["p"] == 1
    null, bare = m.UTTERANCES.index("null"), m.UTTERANCES.index("bare")
    probs = s1[true_p, a_p, q_p]
    assert np.all(probs[:, null] > probs[:, bare])


def test_strong_ja_requires_assumed_hearer_knowledge():
    use = m.use_conditions(m.Params(ja_semantics="strong", eps_use=0.0))
    ja = m.UTTERANCES.index("ja")
    for a, constraints in enumerate(m.ASSUMPTION_CONSTRAINTS):
        assert use[a, ja] == (1.0 if "kh" in constraints else 0.0)


def test_marker_specific_route_scrutinises_only_at_issue_content():
    dims = m.scrutinised_dimensions(m.Params(update_route="marker_specific"))
    assert dims["ja"] == dims["bare"] == ("p",)
    assert dims["bek"] == ("p", "kg")
    assert dims["null"] == ()
    uniform = m.scrutinised_dimensions(m.Params(update_route="uniform"))
    assert uniform["ja"] == uniform["bek"] == ("p", "kg")


def test_bek_ablation_moves_known_g_to_use_condition():
    params = m.Params(bek_at_issue=False, eps_use=0.0)
    bek = m.UTTERANCES.index("bek")
    assert np.array_equal(m.truth(params)[:, bek], (m.WORLDS["p"] == 1).astype(float))
    for a, constraints in enumerate(m.ASSUMPTION_CONSTRAINTS):
        assert m.use_conditions(params)[a, bek] == (1.0 if "kg" in constraints else 0.0)
    assert m.scrutinised_dimensions(params)["bek"] == ("p",)


def test_summary_bounds():
    summary = m.listener_summary(m.Params(), "new")
    for name, values in summary.items():
        assert values.shape == (len(m.UTTERANCES),)
        assert np.all((values >= -1e-12) & (values <= 1 + 1e-12)), name


def test_p1_at_default_parameters():
    preds = m.predictions(m.Params())
    for key in ("p1_bare_vs_null", "p1_ja_vs_null", "p1_bek_vs_null"):
        assert preds[key] > 0, key


def test_params_are_immutable_and_validated():
    params = m.Params()
    with pytest.raises(dataclasses.FrozenInstanceError):
        params.alpha = 1.0  # type: ignore[misc]
    with pytest.raises(ValueError):
        m.use_conditions(m.Params(ja_semantics="medium"))
    with pytest.raises(ValueError):
        m.scrutinised_dimensions(m.Params(update_route="sometimes"))
    with pytest.raises(ValueError):
        m.context_masks("unknown")
