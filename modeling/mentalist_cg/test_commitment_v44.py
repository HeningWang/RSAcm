"""Tests for v4.4: own evidence is what moves H's credence off the group mean (2026-11-27).

An uninformed hearer's credence is the group's, concentrated on its mean; an informed one is
spread by its evidence. H's basis for accepting ja's 'you would accept p' is its credence,
weighted by how far it is H's own: 1 for own evidence, 1 - d for a credence taken over.
"""

from dataclasses import replace

import numpy as np

import commitment_v4 as v4

V44 = replace(v4.Params(), evidence_state=True, evidence_sharpens=True)
STRANGER = v4.Context(local_mean=0.6, acceptance=0.75, familiarity=0.0)
KNOWS = replace(STRANGER, local_mean=0.85, familiarity=20.0, known=0.95)
NEW, HIGH = 4, 8
UNINFORMED, INFORMED = 0, len(v4.E) - 1
WOHER = v4.RESPONSES.index("challenge_standing")


def test_switch_defaults_off_and_v43_unchanged() -> None:
    assert not v4.Params().evidence_sharpens
    v43 = replace(V44, evidence_sharpens=False)
    np.testing.assert_allclose(v4.hearer_state_belief(v43, STRANGER).sum(axis=2), v4.speaker_belief_about_hearer(replace(v43, evidence_state=False), STRANGER))


def test_uninformed_credence_is_concentrated_on_group_mean() -> None:
    bj = v4.hearer_state_belief(V44, STRANGER)[HIGH, 0]  # (E, x_H), stranger: no signal
    sd = lambda row: float(np.sqrt(row / row.sum() @ (v4.X - row / row.sum() @ v4.X) ** 2))
    assert sd(bj[UNINFORMED]) < 0.7 * sd(bj[INFORMED])


def test_beliefs_normalise() -> None:
    assert np.allclose(v4.hearer_state_belief(V44, KNOWS).sum(axis=(2, 3)), 1.0)
    assert np.allclose(v4.evidence_given_credence(V44, KNOWS).sum(axis=0), 1.0)
    assert np.allclose(v4.speaker(V44, KNOWS).sum(axis=0), 1.0)


def test_informed_believer_doubts_ja_less_than_uninformed_hearer() -> None:
    """The sign that makes ja signal 'S takes H to know p' (P6, P7)."""
    q = replace(V44, disputability=0.5)
    _, informed = v4.warrants(q, KNOWS, v4.JA, INFORMED)
    _, uninformed = v4.warrants(q, KNOWS, v4.JA, UNINFORMED)
    assert informed[HIGH] < uninformed[HIGH]


def test_borrowed_credence_doubt_falls_with_group_agreement() -> None:
    """For an uninformed H, the group's credence is the basis: more agreement, less doubt (P2)."""
    _, st = v4.warrants(V44, STRANGER, v4.JA, UNINFORMED)
    assert np.all(np.diff(st) < 0)


def test_undisputable_new_p_draws_few_challenges() -> None:
    """Two cats (R2): no room for disagreement, nothing to challenge, informed or not."""
    q = replace(V44, disputability=0.05)
    for e in (UNINFORMED, INFORMED):
        assert v4.response_policy(q, STRANGER, v4.JA, NEW, e_idx=e)[v4.RESPONSES.index("accept")] > 0.5


def test_redundancy_ja_beats_bare_at_equal_cost_with_alignment() -> None:
    eq = replace(V44, cost_ja=0.1, cost_bare=0.1)
    s = lambda q: v4.speaker(q, KNOWS)[:, HIGH, :, -1].mean(axis=1)
    off, on = s(eq), s(replace(eq, cg_alignment=3.0))
    assert off[v4.JA] <= off[v4.BARE] and on[v4.JA] > on[v4.BARE]
