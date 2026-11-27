"""Tests for the commitment-RSA toy (v3b): record logic, normalisation, derived contrasts."""

import numpy as np
import pytest

import commitment_model as cm

P = cm.Params()


def _s(relation: str, utt: int, held: int) -> dict[str, float]:
    return cm.summarize(cm.pragmatic_listener(P, relation, utt, held), P)


# ---------------------------------------------------------------- normative layer


def test_accepted_ja_puts_both_contents_in_common_ground() -> None:
    rec = cm.Record().propose("S", "L", cm.JA)
    assert rec.common_ground() == frozenset()  # proposals are not yet mutual
    assert rec.respond("accept").common_ground() == {"p", "hearer_holds_p"}


def test_meta_rejection_keeps_p_but_not_the_hearer_claim() -> None:
    rec = cm.Record().propose("S", "L", cm.JA).respond("reject_extra")
    assert rec.common_ground() == {"p"}


def test_record_is_immutable_and_validates_responses() -> None:
    rec = cm.Record().propose("S", "L", cm.BARE)
    rec.respond("accept")
    assert all(c.status == "proposed" for c in rec.commitments)
    with pytest.raises(ValueError):
        rec.respond("shrug")


# ---------------------------------------------------------------- mentalist layer


@pytest.mark.parametrize("relation", cm.RELATIONS)
def test_distributions_normalise(relation: str) -> None:
    assert np.isclose(cm.joint_prior(P, relation).sum(), 1.0)
    assert np.allclose(cm.literal_listener(P).sum(axis=(1, 2, 3)), 1.0)
    assert np.allclose(cm.speaker(P).sum(axis=0), 1.0)
    assert np.isclose(cm.response_policy(P, relation, cm.JA, 0).sum(), 1.0)


def test_unknown_relation_rejected() -> None:
    with pytest.raises(ValueError):
        cm.joint_prior(P, "colleague")


def test_liability_derives_strong_use_condition_for_ja() -> None:
    """A sincere stranger uses ja only when it is likely that the hearer already holds p."""
    s1 = cm.speaker(P)
    low, high = s1[cm.JA, 2, cm.B_STRONG, cm.K_NONE, 0], s1[cm.JA, 9, cm.B_STRONG, cm.K_NONE, 0]
    assert low < 0.01 < high


def test_accommodation_depends_on_speakers_source() -> None:
    """P1: for hearer-new p, ja raises inferred consensus from a stranger, hardly from a friend."""
    gain_stranger = _s("stranger", cm.JA, 0)["E[c]"] - _s("stranger", cm.BARE, 0)["E[c]"]
    gain_friend = _s("friend", cm.JA, 0)["E[c]"] - _s("friend", cm.BARE, 0)["E[c]"]
    assert gain_stranger > 0.05
    assert abs(gain_friend) < gain_stranger / 3


def test_hearer_new_ja_draws_meta_rejection_bek_passes() -> None:
    """P2: L checks ja's hearer claim by introspection, bek's consensus claim it cannot check."""
    ja, bek = cm.response_policy(P, "stranger", cm.JA, 0), cm.response_policy(P, "stranger", cm.BEK, 0)
    assert int(np.argmax(ja)) == cm.RESPONSES.index("reject_extra")
    assert int(np.argmax(bek)) == cm.RESPONSES.index("accept")
    assert cm.response_policy(P, "stranger", cm.JA, 1)[0] > 0.9  # a hearer who held p accepts


def test_speaker_learns_hearer_state_from_response() -> None:
    upd = cm.speaker_update(P, "stranger", cm.JA, 3)
    assert upd["accept"] > upd["prior"] > upd["reject_extra"]
