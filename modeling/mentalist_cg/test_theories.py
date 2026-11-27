"""Tests for the four CG theories as model variants and for the use-case diagnostics."""

from dataclasses import replace

import numpy as np
import pytest

import commitment_model as cm
import use_cases as uc


def _p(theory: str) -> cm.Params:
    return replace(cm.Params(), theory=theory)


def test_unknown_theory_rejected() -> None:
    with pytest.raises(ValueError):
        cm.speaker(_p("dialogical"))


def test_box_speaker_knows_whether_p_is_shared() -> None:
    prior = cm.joint_prior(_p("box"), "stranger")
    # with a shared common ground the speaker's source k matches h exactly, and no strategic type
    assert np.isclose(prior[:, :, 0, :, cm.K_YES, :].sum(), 0.0)
    assert np.isclose(prior[:, :, 1, :, cm.K_NO, :].sum(), 0.0)
    assert np.isclose(prior[..., 1].sum(), 0.0)


def test_normative_listener_draws_no_inference_about_the_speaker() -> None:
    params = _p("commitment")
    for utt in (cm.BARE, cm.JA, cm.BEK):
        trust = cm.summarize(cm.pragmatic_listener(params, "stranger", utt, 0), params)["P(sincere)"]
        assert np.isclose(trust, params.prior_sincere)


def test_accountability_follows_commitments() -> None:
    params = _p("inclusive")
    blame = {u: cm.blame_after_falsification(params, "stranger", u) for u in (cm.BARE, cm.JA, cm.MANY)}
    assert blame[cm.BARE] == blame[cm.JA] == 1.0 and blame[cm.MANY] == 0.0


@pytest.mark.parametrize("theory", cm.THEORIES)
def test_all_diagnostics_finite(theory: str) -> None:
    assert all(np.isfinite(v) for v in uc.evaluate(_p(theory)).values())


def test_default_coverage_pattern() -> None:
    """At default parameters: box lacks informative ja, mentalist lacks P3, inclusive has both."""
    passed = {t: {k for k, v in uc.evaluate(_p(t)).items() if v > uc.TOL} for t in cm.THEORIES}
    assert "D2" not in passed["box"] and "D2" in passed["mentalist"]
    assert "P3" not in passed["mentalist"] and "P3" in passed["inclusive"]
    assert "P1" not in passed["commitment"]
    assert {"D2", "D1a", "H1", "H3", "H8r", "D4", "P1", "P3", "P4"} <= passed["inclusive"]


def test_ja_lexicon_switch() -> None:
    assert cm.commitments(replace(cm.Params(), ja_lexicon="weak"), cm.JA) == ("p", "p_established")
    assert cm.commitments(cm.Params(), cm.BEK) == ("p", "consensus")
    with pytest.raises(ValueError):
        cm.commitments(replace(cm.Params(), ja_lexicon="medium"), cm.JA)


def test_self_sampling_switch() -> None:
    off = replace(cm.Params(), self_sampling=False)
    assert np.allclose(cm.hearer_rate(off), off.hearer_base)
    assert np.allclose(cm.hearer_rate(cm.Params()), cm.C_GRID)
    assert np.isclose(cm.world_prior(off).sum(), 1.0)


def test_alternatives_restrict_speaker() -> None:
    assert np.allclose(cm.speaker(cm.Params())[cm.MANY], 0.0)
    with_many = replace(cm.Params(), alternatives=(cm.NULL, cm.BARE, cm.JA, cm.BEK, cm.MANY))
    assert cm.speaker(with_many)[cm.MANY].max() > 0
