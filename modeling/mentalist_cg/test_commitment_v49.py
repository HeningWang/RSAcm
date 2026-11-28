"""v4.9: Grosz's Mate-Tee item as P9 at its rated world knowledge."""

import numpy as np

import phenomena_v43 as ph


def test_p9_registered_and_finite():
    uids = [p.uid for p in ph.PHENOMENA]
    assert "P9a" in uids and "P9b" in uids
    params = ph.sample_params(np.random.default_rng(0))
    assert np.isfinite(ph.taste_question_vs_denial(params))
    assert np.isfinite(ph.taste_question_felicitous(params))


def test_taste_context_uses_rated_values():
    assert ph.TASTE_D == 0.90
    assert (ph.TASTE.known, ph.TASTE.local_mean, ph.TASTE.acceptance) == (0.40, 0.50, 0.45)
    assert ph.TASTE.familiarity > 0  # the record carries the previous turn
