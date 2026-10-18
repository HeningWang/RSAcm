"""Toy common-ground RSA prototype for German consensus markers.

Builds on Anderson (2021, SCiL), "Tell me everything you know: a conversation
update system for the Rational Speech Acts framework":

- the common ground (CG) is a distribution; the speaker's informational goal is
  Anderson's perspective alignment, i.e. minimising KL(speaker belief || CG);
- speaker and listener keep separate CG copies (Anderson's "approximate CG");
- the listener updates private belief with a learning rate, separately from
  what is accepted into the CG;
- a null utterance is among the alternatives.

Extensions for consensus markers:

- a community-level CG (k_g) next to the speaker's dyadic CG copy (c_s);
- markers whose conventional content is a claim about CG status
  (ja: p is in the speaker's dyadic CG copy; bekanntlich: p is community CG);
- an argumentative goal weight beta (adoption of a recommended action A) and a
  cooperative vs strategic speaker type r.

Every utterance ends with the recommendation "Du solltest A."; the null
utterance gives only the recommendation and does not mention p.

Pure library: no I/O, no global state beyond constant grids.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

AXES: tuple[str, ...] = ("k_g", "p", "k_h", "c_s", "r", "beta")
UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek")
MENTIONS_P = np.array([False, True, True, True])
BETA_GRID = np.linspace(0.0, 1.0, 6)
COOP, STRATEGIC = 0, 1
JA_SEMANTICS: tuple[str, ...] = ("weak", "strong")
CONTEXTS: tuple[str, ...] = ("shared", "new")


def _make_grid() -> dict[str, np.ndarray]:
    binary = [0, 1]
    k_g, p, k_h, c_s, r, beta_index = np.meshgrid(
        binary, binary, binary, binary, binary, np.arange(BETA_GRID.size), indexing="ij"
    )
    return {"k_g": k_g, "p": p, "k_h": k_h, "c_s": c_s, "r": r, "beta": BETA_GRID[beta_index]}


GRID: dict[str, np.ndarray] = _make_grid()
LATENT_AXES = tuple(range(len(AXES)))


@dataclass(frozen=True)
class Params:
    """Model parameters. Probabilities refer to the generative model below."""

    alpha: float = 4.0
    # World and CG priors
    prior_community: float = 0.5  # P(k_g = 1): p is community common ground
    p_given_community: float = 0.98  # P(p | k_g = 1)
    prior_p_private: float = 0.6  # P(p | k_g = 0)
    hearer_knows_if_community: float = 0.8  # P(k_h = 1 | p, k_g = 1)
    hearer_knows_if_private: float = 0.2  # P(k_h = 1 | p, k_g = 0)
    speaker_cg_if_hearer_knows: float = 0.9  # P(c_s = 1 | k_h = 1)
    speaker_cg_if_community: float = 0.3  # P(c_s = 1 | k_h = 0, k_g = 1)
    speaker_cg_if_private: float = 0.03  # P(c_s = 1 | k_h = 0, k_g = 0)
    prior_strategic: float = 0.2  # P(r = strategic)
    # Felicity and quality (cooperative speakers only)
    ja_semantics: str = "weak"
    eps_felicity: float = 0.05
    eps_bare: float = 0.2  # bare assertion of p the speaker takes to be shared
    eps_quality: float = 0.01  # asserting a false p
    # Utilities
    cg_default: float = 0.5  # CG_S(p) when p is not in the speaker's CG copy
    cg_delta: float = 0.01  # smoothing of near-certain beliefs
    salience_null: float = 0.3  # chance that p is considered as a reason without mention
    adoption_baseline: float = 0.3  # adoption of A when p is not considered
    force_bare: float = 0.8  # literal listener's belief in p after the utterance
    force_ja: float = 0.85
    force_bek: float = 0.9
    cost_bare: float = 0.1
    cost_ja: float = 0.1
    cost_bek: float = 0.3
    # Listener-side belief update (Anderson's learning rate)
    learning_rate: float = 0.5


def _bernoulli(value: np.ndarray, rate: np.ndarray | float) -> np.ndarray:
    return np.where(value == 1, rate, 1.0 - rate)


def prior(params: Params) -> np.ndarray:
    """Joint prior over the latent grid (k_g, p, k_h, c_s, r, beta)."""
    g = GRID
    p_true = np.where(g["k_g"] == 1, params.p_given_community, params.prior_p_private)
    hearer_knows = np.where(
        g["p"] == 0,
        0.0,
        np.where(g["k_g"] == 1, params.hearer_knows_if_community, params.hearer_knows_if_private),
    )
    speaker_cg = np.where(
        g["k_h"] == 1,
        params.speaker_cg_if_hearer_knows,
        np.where(g["k_g"] == 1, params.speaker_cg_if_community, params.speaker_cg_if_private),
    )
    return (
        _bernoulli(g["k_g"], params.prior_community)
        * _bernoulli(g["p"], p_true)
        * _bernoulli(g["k_h"], hearer_knows)
        * _bernoulli(g["c_s"], speaker_cg)
        * _bernoulli(g["r"], params.prior_strategic)
        / BETA_GRID.size
    )


def felicity(params: Params) -> np.ndarray:
    """Soft felicity x quality weights, shape grid + (utterance,).

    Cooperative speakers:
      bare: preparatory condition that p is hearer-new (c_s = 0), soft (eps_bare);
      ja (strong, Gutzmann/Doering): p is in the speaker's dyadic CG copy (c_s = 1);
      ja (weak, Kratzer): the speaker does not exclude that the hearer knows p,
        here c_s = 1 or p is community CG (k_g = 1);
      bek: p is community CG (k_g = 1);
      any mention of p: quality, p must be true.
    Strategic speakers ignore felicity and quality.
    """
    if params.ja_semantics not in JA_SEMANTICS:
        raise ValueError(f"ja_semantics must be one of {JA_SEMANTICS}, got {params.ja_semantics!r}")
    g = GRID
    eps = params.eps_felicity
    ja_ok = g["c_s"] == 1
    if params.ja_semantics == "weak":
        ja_ok = ja_ok | (g["k_g"] == 1)
    coop = np.stack(
        [
            np.ones(g["p"].shape),
            np.where(g["c_s"] == 0, 1.0, params.eps_bare),
            np.where(ja_ok, 1.0, eps),
            np.where(g["k_g"] == 1, 1.0, eps),
        ],
        axis=-1,
    )
    quality = np.where(MENTIONS_P & (g["p"][..., None] == 0), params.eps_quality, 1.0)
    return np.where(g["r"][..., None] == STRATEGIC, 1.0, coop * quality)


def _binary_kl(belief: np.ndarray, cg: np.ndarray | float) -> np.ndarray:
    return belief * np.log(belief / cg) + (1.0 - belief) * np.log((1.0 - belief) / (1.0 - cg))


def _cg_before(params: Params) -> np.ndarray:
    delta = params.cg_delta
    return np.where(GRID["c_s"] == 1, 1.0 - delta, params.cg_default)


def informational_utility(params: Params) -> np.ndarray:
    """Anderson's perspective alignment: -KL(speaker belief || speaker's CG copy after u)."""
    delta = params.cg_delta
    belief = np.where(GRID["p"] == 1, 1.0 - delta, delta)
    after_null = -_binary_kl(belief, _cg_before(params))
    after_mention = -_binary_kl(belief, 1.0 - delta)
    return np.stack([after_null] + [after_mention] * 3, axis=-1)


def argumentative_utility(params: Params) -> np.ndarray:
    """Expected adoption of A by a literal listener.

    Mentioning p puts it on the table as a reason (Doering's Table model); the
    null utterance leaves p unconsidered with probability 1 - salience_null.
    """
    s0, a0 = params.salience_null, params.adoption_baseline
    null = s0 * _cg_before(params) + (1.0 - s0) * a0
    shape = null.shape
    return np.stack(
        [
            null,
            np.full(shape, params.force_bare),
            np.full(shape, params.force_ja),
            np.full(shape, params.force_bek),
        ],
        axis=-1,
    )


def mention_gain_shared(params: Params) -> np.ndarray:
    """Argumentative gain of mentioning shared p over null, per mentioning utterance.

    In the shared context mentioning p has no informational value, so the
    mention-vs-null log-odds is alpha * (beta * gain - cost). Inferred goal is
    therefore higher after any mention exactly when its gain is positive (P1).
    """
    s0, a0 = params.salience_null, params.adoption_baseline
    null = s0 * (1.0 - params.cg_delta) + (1.0 - s0) * a0
    forces = np.array([params.force_bare, params.force_ja, params.force_bek])
    return forces - null


def utilities(params: Params) -> np.ndarray:
    beta = GRID["beta"][..., None]
    cost = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek])
    return (
        (1.0 - beta) * informational_utility(params)
        + beta * argumentative_utility(params)
        - cost
    )


def speaker(params: Params) -> np.ndarray:
    """S1(u | k_g, p, k_h, c_s, r, beta), shape grid + (utterance,)."""
    scaled = params.alpha * utilities(params)
    weights = felicity(params) * np.exp(scaled - scaled.max(axis=-1, keepdims=True))
    return weights / weights.sum(axis=-1, keepdims=True)


def context_mask(context: str) -> np.ndarray:
    """Third-person contexts of the planned experiment.

    shared: speaker and hearer read p together (k_h = 1 and c_s = 1 are known);
    new: the hearer has never heard of p (k_h = 0); the speaker's CG copy is latent.
    """
    g = GRID
    if context == "shared":
        return (g["k_h"] == 1) & (g["c_s"] == 1)
    if context == "new":
        return g["k_h"] == 0
    raise ValueError(f"context must be one of {CONTEXTS}, got {context!r}")


def listener(params: Params, context: str) -> np.ndarray:
    """L1(latents | u, context), shape grid + (utterance,)."""
    joint = (prior(params) * context_mask(context))[..., None] * speaker(params)
    return joint / joint.sum(axis=LATENT_AXES, keepdims=True)


def listener_summary(params: Params, context: str) -> dict[str, np.ndarray]:
    """Posterior expectations per utterance, plus Anderson-style belief and adoption update."""
    g = GRID
    posterior = listener(params, context)

    def expect(values: np.ndarray) -> np.ndarray:
        return (posterior * values[..., None]).sum(axis=LATENT_AXES)

    belief_p = expect((g["p"] == 1).astype(float))
    context_prior = prior(params) * context_mask(context)
    belief_before = context_prior[:, 1].sum() / context_prior.sum()
    belief_after = belief_before + params.learning_rate * (belief_p - belief_before)
    salience = np.where(MENTIONS_P, 1.0, params.salience_null)
    adoption = salience * belief_after + (1.0 - salience) * params.adoption_baseline
    return {
        "goal": expect(g["beta"]),
        "trust": expect((g["r"] == COOP).astype(float)),
        "belief_p": belief_p,
        "community": expect((g["k_g"] == 1).astype(float)),
        "speaker_cg": expect((g["c_s"] == 1).astype(float)),
        "adoption": adoption,
    }


def predictions(params: Params) -> dict[str, float]:
    """Signed effect sizes for the qualitative predictions P1, P3 and P5.

    P1: shared context, any mention of p raises inferred goal over null, ja ~ bek.
    P3: the goal increment of ja/bek over bare is larger in the new context.
    P5: new context, ja keeps more trust and adoption than bek.
    """
    shared = listener_summary(params, "shared")
    new = listener_summary(params, "new")
    null, bare, ja, bek = range(len(UTTERANCES))
    goal_s, goal_n = shared["goal"], new["goal"]
    return {
        "p1_bare_vs_null": float(goal_s[bare] - goal_s[null]),
        "p1_ja_vs_null": float(goal_s[ja] - goal_s[null]),
        "p1_bek_vs_null": float(goal_s[bek] - goal_s[null]),
        "p1_ja_minus_bek": float(goal_s[ja] - goal_s[bek]),
        "p3_ja": float((goal_n[ja] - goal_n[bare]) - (goal_s[ja] - goal_s[bare])),
        "p3_bek": float((goal_n[bek] - goal_n[bare]) - (goal_s[bek] - goal_s[bare])),
        "p5_trust_ja_minus_bek": float(new["trust"][ja] - new["trust"][bek]),
        "p5_adoption_ja_minus_bek": float(new["adoption"][ja] - new["adoption"][bek]),
    }
