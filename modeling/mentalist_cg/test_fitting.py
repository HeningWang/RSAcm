"""Tests for soviel ich weiß, the two-level consensus model and the fitting module."""

from dataclasses import replace

import numpy as np

import commitment_model as cm
import fit_existing as fe

ALT = (cm.NULL, cm.BARE, cm.JA, cm.BEK, cm.SVIW)


def test_belief_states_normalise() -> None:
    assert np.allclose(cm.belief_given_truth(cm.Params()).sum(axis=1), 1.0)


def test_sviw_lowers_inferred_goal_and_blame() -> None:
    """H9 and the hedge: sviw signals a less goal-driven speaker and commits only to belief."""
    p = replace(cm.Params(), alternatives=ALT)
    trust = {u: cm.summarize(cm.pragmatic_listener(p, "stranger", u, 0), p)["P(sincere)"] for u in (cm.JA, cm.SVIW)}
    assert trust[cm.SVIW] > trust[cm.JA]
    assert cm.blame_after_falsification(p, "stranger", cm.SVIW) == 0.0


def test_two_level_separates_public_from_local() -> None:
    p = replace(cm.Params(), two_level=True, public_mean=0.7, consensus_mean=0.4, alternatives=ALT)
    assert cm.n_consensus(p) == cm.C_GRID.size * cm.P_GRID.size
    assert np.isclose(cm.joint_prior(p, "stranger").sum(), 1.0)
    bare = cm.summarize(cm.pragmatic_listener(p, "stranger", cm.BARE, 0), p)
    bek = cm.summarize(cm.pragmatic_listener(p, "stranger", cm.BEK, 0), p)
    assert bek["E[c_public]"] > bare["E[c_public]"]


def test_single_level_unchanged_by_refactor() -> None:
    p = cm.Params()
    assert np.allclose(cm.local_grid(p), cm.public_grid(p))


def test_spec_parsing_and_unpack() -> None:
    assert fe.parse_spec("inclusive/weak/2L") == {"theory": "inclusive", "ja_lexicon": "weak", "two_level": True}
    params, link = fe.unpack(fe.initial_theta(None), "mentalist")
    assert params.theory == "mentalist" and set(link) == set(fe.LINK_PARAMS)
    for name, (_, lo, hi) in fe.MODEL_PARAMS.items():
        assert lo <= getattr(params, name) <= hi


def test_data_load_and_finite_likelihood() -> None:
    data = fe.load_data()
    assert len(data.comp) == 640 and len(data.prod) == 640
    ll = fe.loglik_terms(fe.initial_theta(None), "inclusive", data, data.comp.head(40), data.prod.head(40))
    assert all(np.isfinite(v) for v in ll.values())


def test_production_probabilities_normalise() -> None:
    probs = fe.production_probs(cm.Params(theory="box"), 0.7, "high")
    assert all(np.isclose(v.sum(), 1.0) for v in probs.values())
