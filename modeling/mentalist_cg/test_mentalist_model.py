"""Tests for the v3 toy: normalisation plus the derived contrasts in DESIGN.md."""

import numpy as np
import pytest

import mentalist_model as mm

P = mm.Params()


def _summary(relation: str, utt: int, hearer_knew: int) -> dict[str, float]:
    return mm.summarize(mm.pragmatic_listener(P, relation, utt, hearer_knew), P)


@pytest.mark.parametrize("relation", mm.RELATIONS)
def test_distributions_normalise(relation: str) -> None:
    assert np.isclose(mm.world_prior(P).sum(), 1.0)
    assert np.isclose(mm.speaker_state_prior(P, relation).sum(), 1.0)
    possible = mm.speaker_state_prior(P, relation) > 0
    assert np.allclose(mm.speaker(P, relation).sum(axis=0)[possible], 1.0)
    assert np.isclose(mm.pragmatic_listener(P, relation, mm.JA, 0).sum(), 1.0)


def test_unknown_relation_rejected() -> None:
    with pytest.raises(ValueError):
        mm.speaker(P, "colleague")


def test_ja_signals_second_order_belief() -> None:
    for relation in mm.RELATIONS:
        assert _summary(relation, mm.JA, 0)["E[m_S]"] > _summary(relation, mm.BARE, 0)["E[m_S]"]


def test_accommodation_of_consensus_depends_on_speakers_source() -> None:
    """P1: for a hearer-new p, ja raises inferred consensus from a stranger, not from a friend."""
    gain_stranger = _summary("stranger", mm.JA, 0)["E[c]"] - _summary("stranger", mm.BARE, 0)["E[c]"]
    gain_friend = _summary("friend", mm.JA, 0)["E[c]"] - _summary("friend", mm.BARE, 0)["E[c]"]
    assert gain_stranger > 0.05
    assert abs(gain_friend) < gain_stranger / 3


def test_rejection_target_follows_verifiability() -> None:
    """P2: a hearer-new ja draws meta-rejection; bek is denied with plain Nein."""
    assert mm.rejection_target(P, "stranger", mm.JA, 0).startswith("Woher")
    assert mm.rejection_target(P, "stranger", mm.BEK, 0).startswith("Nein")
