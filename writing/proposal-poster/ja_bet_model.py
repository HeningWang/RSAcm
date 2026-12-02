"""Prototype of the poster model: German ja as a bet on the listener.

Generative assumptions (all on a grid over beliefs in p):
  mu   ~ Beta(pi_h * n0, (1 - pi_h) * n0)     community view, centred on the public state pi_h
  b_S, b_L ~ Beta(mu * kappa, (1 - mu) * kappa) speaker's and listener's beliefs, drawn from the community
  e_L  : m pseudo-observations of b_L with mean e (evidence about this listener)

The speaker infers P(b_L | pi_h, b_S, e_L); b_S counts as one sample from the community (self-sampling).

Listener's policy (its own model): the listener objects to ja-p with probability
  sigma(beta * (1 - b_L) + r * [L said not-p] - theta)
  mentalist: r = 0;  normative: beta = 0;  inclusive: both > 0.

Speaker: delta_S = E[objection | posterior over b_L],  Delta = k + a*[p settled] - c * delta_S,
P(ja) = sigma(lam * Delta).
"""
from __future__ import annotations

import math

import numpy as np

GRID = np.linspace(0.005, 0.995, 199)


def _log_beta_pdf(x: np.ndarray, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    lnorm = np.vectorize(math.lgamma)(a + b) - np.vectorize(math.lgamma)(a) - np.vectorize(math.lgamma)(b)
    return lnorm + (a - 1) * np.log(x) + (b - 1) * np.log(1 - x)


def sigma(x):
    return 1.0 / (1.0 + np.exp(-x))


def posterior_listener_belief(pi_h: float, n0: float, kappa: float, b_s: float, e: float, m: float) -> np.ndarray:
    """Posterior over the listener's belief b_L on GRID."""
    mu = GRID[:, None]                       # community view (rows)
    log_prior_mu = _log_beta_pdf(GRID, np.full_like(GRID, pi_h * n0), np.full_like(GRID, (1 - pi_h) * n0))
    a, b = mu * kappa, (1 - mu) * kappa
    log_bs = _log_beta_pdf(np.full_like(GRID, b_s), GRID * kappa, (1 - GRID) * kappa)   # p(b_S | mu)
    w_mu = np.exp(log_prior_mu + log_bs - (log_prior_mu + log_bs).max())
    w_mu /= w_mu.sum()
    log_bl_given_mu = _log_beta_pdf(GRID[None, :], a, b)                               # rows mu, cols b_L
    prior_bl = (w_mu[:, None] * np.exp(log_bl_given_mu - log_bl_given_mu.max())).sum(0)
    lik = GRID ** (m * e) * (1 - GRID) ** (m * (1 - e))
    post = prior_bl * lik
    return post / post.sum()


def p_ja(params: dict, view: str, *, said_not_p: bool, settled: bool = False) -> float:
    beta = 0.0 if view == "normative" else params["beta"]
    r = 0.0 if view == "mentalist" else params["r"]
    post = posterior_listener_belief(params["pi_h"], params["n0"], params["kappa"], params["b_s"], params["e"], params["m"])
    objection = sigma(beta * (1 - GRID) + r * float(said_not_p) - params["theta"])
    delta_s = float((post * objection).sum())
    diff = params["k"] + params["a"] * float(settled) - params["c"] * delta_s
    return float(sigma(params["lam"] * diff))


def sample_params(rng: np.random.Generator) -> dict:
    return {
        "k": rng.uniform(0.5, 1.5), "a": rng.uniform(0.5, 1.5), "c": rng.uniform(1.5, 4.0),
        "lam": rng.uniform(1.0, 4.0), "beta": rng.uniform(3.0, 8.0), "r": rng.uniform(3.0, 8.0),
        "theta": rng.uniform(1.0, 3.0), "kappa": rng.uniform(3.0, 20.0), "n0": rng.uniform(2.0, 20.0),
        "m": rng.uniform(5.0, 30.0), "pi_h": 0.6, "b_s": 0.8, "e": 0.5,
    }
