"""Tests for v4.7: lexicon variants of ja's standing condition (ja_condition)."""

from dataclasses import replace

import numpy as np
import pytest

import commitment_v4 as v4

BASE = replace(v4.Params(), evidence_state=True, evidence_sharpens=True, cg_alignment=1.0, presumption="acceptance")
CTX = v4.Context(local_mean=0.6, acceptance=0.75, familiarity=20.0, known=0.9)


def _v(cond: str) -> v4.Params:
    return replace(BASE, ja_condition=cond)


def test_default_is_ours() -> None:
    assert v4.Params().ja_condition == "acceptance"


def test_unknown_condition_rejected() -> None:
    with pytest.raises(ValueError):
        v4.liability(_v("vibes"), CTX)


def test_cg_needs_evidence_state() -> None:
    with pytest.raises(ValueError):
        v4.liability(replace(_v("cg"), evidence_state=False), CTX)


def test_cg_warrant_ignores_credence_and_falls_with_evidence() -> None:
    _, low = v4.warrants(_v("cg"), CTX, v4.JA, 0)
    _, high = v4.warrants(_v("cg"), CTX, v4.JA, v4.E.size - 1)
    assert np.allclose(low, 1.0) and np.allclose(high, 0.0)


def test_doubt_warrant_is_disputability_times_doubt() -> None:
    q = _v("doubt")
    _, st = v4.warrants(q, CTX, v4.JA, 1)
    assert np.allclose(st, q.disputability * (1 - v4.X))


def test_expressive_cost_does_not_scale_with_disputability() -> None:
    lo, hi = replace(_v("expressive"), disputability=0.1), replace(_v("expressive"), disputability=0.9)
    viol_lo, viol_hi = v4.use_condition_violation(lo, CTX), v4.use_condition_violation(hi, CTX)
    assert np.all(viol_hi >= viol_lo - 1e-12)  # only through the basis weight, never through challenges
    assert np.all(v4.liability(lo, CTX)[v4.JA] >= 0)


def test_variants_leave_other_markers_alone() -> None:
    ref = v4.liability(BASE, CTX)
    for cond in ("doubt", "cg", "expressive"):
        lia = v4.liability(_v(cond), CTX)
        for u in (v4.BARE, v4.SVIW, v4.BEK):
            assert np.allclose(lia[u], ref[u])


def test_variant_speakers_normalised() -> None:
    for cond in v4.JA_CONDITIONS:
        assert np.allclose(v4.speaker(_v(cond), CTX).sum(axis=0), 1.0)
