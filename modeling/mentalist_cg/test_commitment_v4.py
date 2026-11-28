"""Tests for commitment RSA v4, written from the settled definitions (2026-11-26).

Each test names the definition it checks: D1 belief levels, D2 commitment, D3 lexicon,
D4 mentalist inference, D5 common ground.
"""

from dataclasses import replace

import numpy as np
import pytest

import commitment_v4 as v4

P = v4.Params()
STRANGER = v4.Context(local_mean=0.6, acceptance=0.75, familiarity=0.0)
FRIEND = replace(STRANGER, familiarity=20.0)
LOW, NEW, HIGH = 1, 4, 8  # credence grid: .15 disbelieves p, .45 has not heard of p, .85 holds p


# ---------------------------------------------------------------- normalisation


def test_speaker_normalises() -> None:
    s1 = v4.speaker(P, STRANGER)
    assert np.allclose(s1.sum(axis=0), 1.0)


@pytest.mark.parametrize("utt", v4.MESSAGES)
def test_listener_posterior_normalises(utt: int) -> None:
    post = v4.listener_posterior(P, STRANGER, utt, LOW)
    assert np.isclose(post.sum(), 1.0)


def test_response_policy_normalises() -> None:
    assert np.isclose(v4.response_policy(P, STRANGER, v4.JA, LOW).sum(), 1.0)


# ---------------------------------------------------------------- D2/D3: challenges follow evidence


def test_hearer_new_disputable_ja_draws_woher() -> None:
    """D3: ja claims H would accept p; a hearer new to a disputable p challenges the standing."""
    params = replace(P, disputability=0.8)
    ja = v4.response_policy(params, STRANGER, v4.JA, NEW)
    assert int(np.argmax(ja)) == v4.RESPONSES.index("challenge_standing")


def test_undisputable_new_p_licenses_ja() -> None:
    """D3 (Viesel): new but undisputable p; ja's standing holds, so no 'Woher?'."""
    params = replace(P, disputability=0.05)
    ja = v4.response_policy(params, STRANGER, v4.JA, NEW)
    assert ja[v4.RESPONSES.index("challenge_standing")] < 0.2


def test_self_sampling_makes_ja_easier_to_challenge_than_bek() -> None:
    """D1+D2: own ignorance is direct evidence against 'you knew', weak evidence against 'everyone knows'."""
    w_ja = v4.standing_warrant(P, STRANGER, v4.JA)[LOW]
    w_bek = v4.standing_warrant(P, STRANGER, v4.BEK)[LOW]
    assert w_ja > w_bek > 0


def test_disbelieving_hearer_says_nein() -> None:
    """D1: only a hearer with evidence against p denies it."""
    bare = v4.response_policy(P, STRANGER, v4.BARE, LOW)
    assert int(np.argmax(bare)) == v4.RESPONSES.index("challenge_content")
    assert int(np.argmax(v4.response_policy(P, STRANGER, v4.BARE, NEW))) == v4.RESPONSES.index("accept")


def test_no_standing_challenge_for_bare() -> None:
    assert np.allclose(v4.standing_warrant(P, STRANGER, v4.BARE), 0.0)


# ---------------------------------------------------------------- D4: production


def test_stranger_uses_ja_more_when_group_agrees() -> None:
    """D1+D4: a stranger guesses H's belief from the group mean."""
    agree = v4.speaker(P, replace(STRANGER, local_mean=0.85))
    divided = v4.speaker(P, replace(STRANGER, local_mean=0.3))
    assert agree[v4.JA, HIGH].mean() > divided[v4.JA, HIGH].mean()


def test_familiarity_licenses_ja_when_hearer_is_known_to_hold_p() -> None:
    """D4: familiarity narrows S's belief about H; a friend who knows H holds p risks less."""
    s_friend = v4.speaker(P, FRIEND)
    s_stranger = v4.speaker(P, STRANGER)
    o_high = len(v4.X) - 1
    assert s_friend[v4.JA, HIGH, :, o_high].mean() > s_stranger[v4.JA, HIGH, :, o_high].mean()


def test_commitment_signals_confidence() -> None:
    """D2+D4: liability rises as S's credence falls, so a bare commitment is evidence of confidence."""
    post = v4.listener_summary(P, STRANGER, v4.BARE, HIGH)
    assert post["E[x_S]"] > v4.credence_given_own(P, STRANGER)[HIGH] @ v4.X


def test_risky_ja_reveals_goal() -> None:
    """D4: a standing claim H can challenge is evidence of a high goal (no ja-specific rule)."""
    params = replace(P, disputability=0.8)
    g_ja = v4.listener_summary(params, STRANGER, v4.JA, NEW)["E[g]"]
    g_bare = v4.listener_summary(params, STRANGER, v4.BARE, NEW)["E[g]"]
    assert g_ja > g_bare


def test_acceptance_commits_hearer_alike_for_every_marker() -> None:
    """D5: accepting p commits H to p, whatever the marker; only bek adds a further source."""
    effect = {u: v4.response_effects(P, STRANGER, u, 0.9)[0, 0, NEW] for u in (v4.BARE, v4.SVIW, v4.JA)}
    assert len({round(e, 12) for e in effect.values()}) == 1
    assert effect[v4.BARE] > v4.X[NEW]


def test_self_sampling_speaker_expects_hearer_like_itself() -> None:
    """D1 (false consensus): a believing S expects a more believing H than a doubting S does."""
    b = v4.speaker_belief_about_hearer(P, STRANGER)  # (x_S, o, x_H)
    assert b[HIGH, 0] @ v4.X > b[LOW, 0] @ v4.X


def test_undisputable_p_own_community_is_the_public() -> None:
    """D1 (G3): with no room for disagreement, the own community fully informs about the public."""
    est = v4.established_given_own(replace(P, disputability=0.0), replace(STRANGER, local_mean=0.3))
    assert np.allclose(est, v4.community_estimate(P, replace(STRANGER, local_mean=0.3)))


def test_challenged_content_leaves_hearer_unmoved() -> None:
    effects = v4.response_effects(P, STRANGER, v4.JA, 0.9)
    assert np.allclose(effects[1, 0], v4.X)


def test_disagreeing_group_discounts_the_public() -> None:
    """D1 (G3): H's own community is its evidence about the wider public."""
    agree = v4.established_given_own(P, replace(STRANGER, local_mean=0.85))
    divided = v4.established_given_own(P, replace(STRANGER, local_mean=0.3))
    assert np.all(agree > divided)


# ---------------------------------------------------------------- D2: correction vs blame


def test_correction_owed_alike_blame_lower_for_hedge() -> None:
    owed = {u: v4.correction_owed(u) for u in (v4.BARE, v4.SVIW, v4.JA, v4.BEK)}
    assert len(set(owed.values())) == 1 and v4.correction_owed(v4.NULL) == 0.0
    assert v4.blame(P, STRANGER, v4.SVIW, LOW) < v4.blame(P, STRANGER, v4.BARE, LOW)


# ---------------------------------------------------------------- theory switches


def test_no_accountability_removes_liability() -> None:
    off = replace(P, accountability=False)
    assert np.allclose(v4.liability(off, STRANGER), 0.0)


def test_no_speaker_inference_keeps_goal_prior() -> None:
    off = replace(P, infer_speaker=False)
    g = v4.listener_summary(off, STRANGER, v4.JA, LOW)["E[g]"]
    assert np.isclose(g, v4.goal_prior(off) @ v4.G)


# ---------------------------------------------------------------- D5: common ground


def test_standing_challenge_keeps_content_in_common_ground() -> None:
    cg = v4.common_ground(v4.JA, "challenge_standing")
    assert cg == frozenset({"content"})
    assert v4.common_ground(v4.JA, "accept") == frozenset({"content", "hearer"})
    assert v4.common_ground(v4.JA, "challenge_content") == frozenset()


def test_phenomena_suite_runs_and_derives_core_patterns() -> None:
    import phenomena_v4 as ph

    margins = ph.evaluate(P)
    assert all(np.isfinite(m) for m in margins.values())
    for uid in ("R1", "R3", "R4", "C2", "C3", "A1", "A2", "A3"):
        assert margins[uid] > ph.TOL, uid


def test_extensions_derive_their_representative_phenomenon() -> None:
    """E1-E3 at default parameters, with no extension-specific parameter in commitment_v4."""
    import phenomena_v4 as ph

    margins = ph.evaluate(P)
    for uid in ("E1a", "E1b", "E2", "E3"):
        assert margins[uid] > ph.TOL, uid


def test_public_record_drift_comes_from_silent_dissent() -> None:
    """E1: hearers' 'Nein' pulls the record back; speaker self-selection drives the drift."""
    import public_record as pr

    both = pr.simulate(P, 0.5)[-1].perceived_mean
    speakers_only = pr.simulate(P, 0.5, count_hearers=False)[-1].perceived_mean
    assert 0.5 < both < speakers_only


def test_box_lexicon_cannot_draw_woher() -> None:
    """N2 lesion: without standing objects, no marker can be met with 'Woher?'."""
    box = replace(P, standing=False, disputability=0.8)
    for utt in (v4.JA, v4.BEK):
        assert v4.response_policy(box, STRANGER, utt, NEW)[v4.RESPONSES.index("challenge_standing")] == 0.0
    assert v4.common_ground(v4.JA, "accept", box) == frozenset({"content"})


def test_mentalist_lesion_drops_correction_and_blame() -> None:
    off = replace(P, accountability=False)
    assert v4.correction_owed(v4.BARE, off) == 0.0
    assert v4.blame(off, STRANGER, v4.BARE, LOW) == 0.0
