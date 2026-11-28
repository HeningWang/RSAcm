"""Tests for the v4.3 extensions of commitment RSA (2026-11-27).

E  evidence state: H holds a credence and an amount of own evidence about p. A 'Nein' needs
   own counter-evidence; challenging ja's standing needs a reason to doubt, which is own
   counter-evidence for an informed H and knowing that p is contested for an uninformed H.
A  CG alignment: S also wants H's picture of what S presumes about H to be right.
Both switches default to off, so v4 behaviour is unchanged (test_commitment_v4.py).
"""

from dataclasses import replace

import numpy as np
import pytest

import commitment_v4 as v4

BASE = v4.Params()
EVID = replace(BASE, evidence_state=True)
STRANGER = v4.Context(local_mean=0.6, acceptance=0.75, familiarity=0.0)
LOW, NEW, HIGH = 1, 4, 8
UNINFORMED, INFORMED = 0, len(v4.E) - 1


def _ja_vs_bare(params: v4.Params, ctx: v4.Context, o_idx: int) -> tuple[float, float]:
    s = v4.speaker(params, ctx)[:, HIGH, :, o_idx].mean(axis=1)
    return float(s[v4.JA]), float(s[v4.BARE])


# ---------------------------------------------------------------- defaults


def test_switches_default_off() -> None:
    assert not BASE.evidence_state and BASE.cg_alignment == 0.0


@pytest.mark.parametrize("params", [EVID, replace(EVID, cg_alignment=2.0)])
def test_speaker_and_responses_normalise(params: v4.Params) -> None:
    assert np.allclose(v4.speaker(params, STRANGER).sum(axis=0), 1.0)
    for e in range(len(v4.E)):
        assert np.allclose(v4.response_policy_all(params, STRANGER, v4.JA, e).sum(axis=0), 1.0)


# ---------------------------------------------------------------- E: evidence state


def test_uninformed_hearer_cannot_warrant_nein() -> None:
    """Low credence from ignorance is not counter-evidence: 'Nein' stays at the noise floor."""
    nein = v4.RESPONSES.index("challenge_content")
    uninformed = v4.response_policy(EVID, STRANGER, v4.BARE, LOW, e_idx=UNINFORMED)[nein]
    informed = v4.response_policy(EVID, STRANGER, v4.BARE, LOW, e_idx=INFORMED)[nein]
    assert informed > uninformed + 0.3


def test_informed_doubter_challenges_ja_even_when_p_undisputable() -> None:
    """Mate-Tee: H with own counter-evidence has a reason to doubt, whatever the disputability."""
    q = replace(EVID, disputability=0.05)
    new = v4.response_policy(q, STRANGER, v4.JA, LOW, e_idx=INFORMED)[v4.RESPONSES.index("challenge_standing")]
    old = v4.response_policy(replace(BASE, disputability=0.05), STRANGER, v4.JA, LOW)[v4.RESPONSES.index("challenge_standing")]
    assert new > old + 0.2


def test_uninformed_hearer_of_undisputable_new_p_accepts_ja() -> None:
    """Two cats: H knows nothing about p and p is not contested, so ja draws few challenges.

    Compared with a contested p, not with bare: bare has no standing option to choose from.
    """
    woher = v4.RESPONSES.index("challenge_standing")
    rate = lambda d: v4.response_policy(replace(EVID, disputability=d), STRANGER, v4.JA, NEW, e_idx=UNINFORMED)[woher]
    assert rate(0.05) < 0.5 * rate(0.9)


def test_uninformed_hearers_challenge_rises_with_disputability() -> None:
    """Graded prediction: for an uninformed H, challenges of ja rise with disputability."""
    rates = [v4.response_policy(replace(EVID, disputability=d), STRANGER, v4.JA, NEW, e_idx=UNINFORMED)
             [v4.RESPONSES.index("challenge_standing")] for d in (0.05, 0.5, 0.9)]
    assert rates[0] < rates[1] < rates[2]


def test_correction_context_lowers_ja_at_low_disputability() -> None:
    """S knows H has just said not-p: ja drops even for an undisputable p (T2 alone missed this)."""
    ctx = replace(STRANGER, local_mean=0.85, familiarity=20.0, known=0.95)
    def drop(params: v4.Params) -> float:
        q = replace(params, disputability=0.05)
        share = lambda o: _ja_vs_bare(q, ctx, o)[0] / sum(_ja_vs_bare(q, ctx, o))
        return share(-1) - share(0)
    assert drop(EVID) > drop(BASE) + 0.05


# ---------------------------------------------------------------- A: CG alignment


def test_alignment_lets_ja_beat_bare_at_equal_cost() -> None:
    """Redundancy puzzle: with equal costs ja wins only if S cares what H infers about the CG."""
    ctx = replace(STRANGER, local_mean=0.85, familiarity=20.0, known=0.95)
    eq = replace(EVID, cost_ja=0.1, cost_bare=0.1)
    ja0, bare0 = _ja_vs_bare(eq, ctx, -1)
    ja1, bare1 = _ja_vs_bare(replace(eq, cg_alignment=3.0), ctx, -1)
    assert ja0 <= bare0
    assert ja1 > bare1


def test_alignment_effect_needs_hearer_who_holds_p() -> None:
    """Alignment favours ja where S presumes agreement, not where S knows H doubts p."""
    ctx = replace(STRANGER, local_mean=0.85, familiarity=20.0, known=0.95)
    eq = replace(EVID, cost_ja=0.1, cost_bare=0.1)
    gain = lambda o: _ja_vs_bare(replace(eq, cg_alignment=3.0), ctx, o)[0] - _ja_vs_bare(eq, ctx, o)[0]
    assert gain(-1) > gain(0)
