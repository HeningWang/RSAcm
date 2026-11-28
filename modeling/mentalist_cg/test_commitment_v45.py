"""Tests for v4.5: S's presumption about H (the alignment target) comes from S's own beliefs.

v4.3/v4.4 used the world-knowledge constant ctx.known as k_S. v4.5 offers two endogenous
readings: S's posterior mean of H's evidence, and S's posterior mean of ja's standing condition.
"""

from dataclasses import replace

import numpy as np
import pytest

import commitment_v4 as v4

V44 = replace(v4.Params(), evidence_state=True, evidence_sharpens=True, cg_alignment=1.0)
STRANGER = v4.Context(local_mean=0.6, acceptance=0.75, familiarity=0.0)
AGREE, DIVIDED = replace(STRANGER, local_mean=0.85), replace(STRANGER, local_mean=0.3)
KNOWS = replace(STRANGER, local_mean=0.85, familiarity=20.0, known=0.9)
HIGH = 8


def test_known_presumption_reproduces_v44() -> None:
    """The default keeps the v4.4 alignment target (ctx.known on the grid)."""
    assert v4.Params().presumption == "known"
    k = v4.known_posterior(V44, KNOWS)
    assert k.shape == (v4.K.size, len(v4.MESSAGES), v4.X.size)
    assert np.allclose(k.sum(axis=0), 1.0)


def test_soft_bins_interpolate_and_normalise() -> None:
    w = v4._soft_bins(np.array([0.1, 0.4, 0.9, 1.5]))
    assert np.allclose(w.sum(axis=0), 1.0)
    assert np.allclose(v4.K @ w, [0.1, 0.4, 0.9, 0.9])


def test_unknown_presumption_rejected() -> None:
    with pytest.raises(ValueError):
        v4.presumption(replace(V44, presumption="vibes"), KNOWS)


def test_endogenous_presumption_needs_evidence_state() -> None:
    with pytest.raises(ValueError):
        v4.presumption(replace(V44, presumption="acceptance", evidence_state=False), KNOWS)


def test_evidence_presumption_ignores_group_mean_for_strangers() -> None:
    """Without a signal, S's posterior over e_H is its prior: the group mean does not enter."""
    q = replace(V44, presumption="evidence")
    assert np.allclose(v4.presumption(q, AGREE), v4.presumption(q, DIVIDED))


def test_acceptance_presumption_rises_with_group_agreement() -> None:
    """S presumes more acceptance in an agreeing group: the route back to P2."""
    q = replace(V44, presumption="acceptance")
    assert v4.presumption(q, AGREE)[HIGH].mean() > v4.presumption(q, DIVIDED)[HIGH].mean()


def test_acceptance_presumption_follows_the_signal() -> None:
    """A friend who sees H believe p presumes more acceptance than one who sees H doubt it."""
    pres = v4.presumption(replace(V44, presumption="acceptance"), KNOWS)
    assert pres[HIGH, -1] > pres[HIGH, 0]


def test_endogenous_alignment_is_normalised_speaker() -> None:
    for kind in ("evidence", "acceptance"):
        s = v4.speaker(replace(V44, presumption=kind), KNOWS)
        assert np.allclose(s.sum(axis=0), 1.0)


def test_presumption_prior_uniform_by_default_and_group_centred() -> None:
    assert np.allclose(v4.presumption_prior(V44, AGREE), 1.0 / v4.K.size)
    g = replace(V44, presumption_prior="group")
    assert v4.K @ v4.presumption_prior(g, AGREE) > v4.K @ v4.presumption_prior(g, DIVIDED)
    with pytest.raises(ValueError):
        v4.presumption_prior(replace(V44, presumption_prior="flat"), AGREE)


def test_squared_alignment_is_nonpositive_and_form_validated() -> None:
    q = replace(V44, presumption="acceptance", alignment_form="squared")
    assert np.all(v4.cg_alignment_utility(q, AGREE) <= 0.0)
    with pytest.raises(ValueError):
        v4.cg_alignment_utility(replace(q, alignment_form="hinge"), AGREE)
