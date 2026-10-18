"""Invariants of the CG-as-distribution model (candidate phenomenon 1)."""

import dataclasses

import numpy as np
import pytest

import cg_update_model as m


@pytest.mark.parametrize("u", m.UTTERANCES)
def test_literal_listener_normalises(u):
    l0 = m.literal_listener(m.Params(), u, c=0.6)
    np.testing.assert_allclose(l0.sum(), 1.0)


def test_literal_updates_encode_marker_functions():
    params = m.Params(eps=0.0)
    w = m.L0_WORLDS
    for c in (0.2, 0.8):
        bare = m.literal_listener(params, "bare", c)
        ja = m.literal_listener(params, "ja", c)
        bek = m.literal_listener(params, "bek", c)
        assert bare[w["s"] == 1].sum() == 0.0  # bare presents p as new
        assert ja[w["s"] == 0].sum() == 0.0  # ja presents p as already shared
        np.testing.assert_allclose(bek[w["s"] == 1].sum(), c)  # bek leaves dyadic status alone
        assert bek[w["g"] == 0].sum() == 0.0
        for dist in (bare, ja, bek):
            assert dist[w["p"] == 0].sum() == 0.0


def test_speaker_normalises_and_bek_requires_community_knowledge():
    params = m.Params()
    for q in m.QUDS:
        s1 = m.speaker(params, q)
        np.testing.assert_allclose(s1.sum(axis=-1), 1.0)
        assert np.all(s1[:, 0, m.UTTERANCES.index("bek")] == 0.0)  # g = 0


def test_speaker_prefers_ja_for_high_and_bare_for_low_cg_copy():
    s1 = m.speaker(m.Params(), "act")
    ja, bare = m.UTTERANCES.index("ja"), m.UTTERANCES.index("bare")
    assert s1[-1, 1, ja] > s1[-1, 1, bare]
    assert s1[0, 1, bare] > s1[0, 1, ja]


@pytest.mark.parametrize("prior", m.PRIORS)
@pytest.mark.parametrize("qud", m.QUDS)
def test_listener_normalises_and_summary_bounds(prior, qud):
    post = m.listener(m.Params(), prior, qud)
    np.testing.assert_allclose(post.sum(axis=(0, 1)), 1.0)
    summary = m.condition_summary(m.Params(), prior, qud)
    np.testing.assert_allclose(summary["naturalness"].sum(), 1.0)
    for values in summary.values():
        assert np.all((values >= -1e-12) & (values <= 1 + 1e-12))


def test_state_prior_differs_by_prior_condition():
    low = m.state_prior(m.Params(), "low")
    high = m.state_prior(m.Params(), "high")
    expected_c = lambda p: (p * m.C_GRID[:, None]).sum()  # noqa: E731
    assert expected_c(high) > expected_c(low)


def test_params_are_immutable_and_validated():
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.Params().alpha = 1.0  # type: ignore[misc]
    with pytest.raises(ValueError):
        m.state_prior(m.Params(), "medium")
    with pytest.raises(ValueError):
        m.speaker(m.Params(), "who")
