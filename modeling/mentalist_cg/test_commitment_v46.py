"""Tests for v4.6: the commitments-only lesion (hearer_model = "record").

S places H where the public record puts H (group position for strangers, H's own record for
friends) and neither agent's own credence is evidence about the other.
"""

from dataclasses import replace

import numpy as np
import pytest

import commitment_v4 as v4

BASE = replace(v4.Params(), evidence_state=True, evidence_sharpens=True, cg_alignment=1.0, presumption="acceptance")
REC = replace(BASE, hearer_model="record")
STRANGER = v4.Context(local_mean=0.6, acceptance=0.75, familiarity=0.0)
FRIEND = replace(STRANGER, familiarity=20.0, known=0.9)


def test_default_is_belief_model() -> None:
    assert v4.Params().hearer_model == "belief"


def test_unknown_hearer_model_rejected() -> None:
    with pytest.raises(ValueError):
        v4.community_estimate(replace(BASE, hearer_model="telepathy"), STRANGER)


def test_record_removes_self_sampling() -> None:
    assert np.allclose(v4.community_estimate(REC, STRANGER), STRANGER.local_mean)
    b = v4.speaker_belief_about_hearer(REC, STRANGER)
    assert np.allclose(b[0], b[-1])  # S's own credence does not move its view of H


def test_stranger_record_is_a_point_at_the_group_position() -> None:
    b = v4.speaker_belief_about_hearer(REC, STRANGER)[0, 0]
    assert np.isclose(b @ v4.X, STRANGER.local_mean)
    assert np.count_nonzero(b > 1e-9) <= 2


def test_friend_record_follows_the_signal() -> None:
    b = v4.speaker_belief_about_hearer(REC, FRIEND)[0]  # (o, x_H)
    assert np.allclose(b @ v4.X, v4.X)


def test_record_speaker_is_normalised() -> None:
    for ctx in (STRANGER, FRIEND):
        assert np.allclose(v4.speaker(REC, ctx).sum(axis=0), 1.0)
