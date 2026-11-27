"""E1: multi-party, multi-turn common ground for commitment RSA v4.

Bystanders see commitments, not beliefs. Each round a speaker and a hearer are drawn from the
same community; bystanders read the public record of the exchange (D5: acceptance commits the
hearer; silence leaves no record) and update the community mean they perceive. The next round's
agents use that perceived mean as their context (D1 self-sampling). Private credences stay put.

This relaxes D5's 'conversation does not change community belief' for perceived belief only.
Derived: pluralistic ignorance (Prentice & Miller 1993) and growing public compliance of
dissenting speakers (Kelman 1958). Not derived: a spiral of silence among dissenting hearers,
since a hearer's warrant to say 'Nein' rests on its own credence, not on perceived support.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

import commitment_v4 as v4

LEARNING_RATE = 0.5  # bystanders' update step (Anderson 2021); sets speed, not direction
ROUNDS = 10


@dataclass(frozen=True)
class Round:
    perceived_mean: float  # community mean bystanders perceive before this round
    record_mean: float  # mean credence the public record of this round presents
    dissent_complies: float  # P(a dissenting speaker, x_S < .5, commits to p at all)
    dissent_denies: float  # P(a dissenting hearer, x_H < .5, answers 'Nein' to bare)


def _speaker_marginal(params: v4.Params, ctx: v4.Context) -> np.ndarray:
    """P(u | x_S), averaged over the goal prior and S's signal, shape (U, x_S)."""
    s1 = v4.speaker(params, ctx)  # (U, x_S, g, o)
    return np.einsum("uxgo,g->ux", s1, v4.goal_prior(params)) / v4.X.size


def _presented(params: v4.Params, utt: int) -> np.ndarray:
    return v4._claimed_credence(params, utt)  # (x_S,)


def exchange(params: v4.Params, ctx: v4.Context, true_mean: float, count_hearers: bool = True) -> tuple[float, float, float]:
    """Expected public record of one exchange: (mean presented credence, compliance, denial)."""
    w_true = v4._beta_on_grid(true_mean, params.kappa)  # private credences of S and H
    p_u = _speaker_marginal(params, ctx)
    mass, total = 0.0, 0.0
    for u in v4.MESSAGES:
        if u == v4.NULL:
            continue  # silence: no record
        pres = _presented(params, u)  # (x_S,)
        w_u = p_u[u] * w_true  # (x_S,)
        resp = v4.response_policy_all(params, ctx, u) @ w_true  # (R,) averaged over hearers
        # speaker's commitment
        mass += w_u.sum()
        total += w_u @ pres
        # hearer: accept / 'Woher?' commit to the content at the presented credence; 'Nein' to not-p
        if not count_hearers:
            continue
        agree = resp[0] + resp[2]
        mass += w_u.sum() * (agree + resp[1])
        total += (w_u @ pres) * agree + w_u.sum() * resp[1] * (1.0 - params.claim_strength)
    dissent = v4.X < 0.5
    w_d = w_true[dissent] / w_true[dissent].sum()
    complies = 1.0 - p_u[v4.NULL, dissent] @ w_d
    denies = v4.response_policy_all(params, ctx, v4.BARE)[1, dissent] @ w_d
    return total / max(mass, v4.TINY), float(complies), float(denies)


def simulate(
    params: v4.Params, true_mean: float, acceptance: float = 0.75, rounds: int = ROUNDS, count_hearers: bool = True
) -> list[Round]:
    """Perceived community mean over rounds of public exchanges; starts at the truth."""
    perceived = true_mean
    out = []
    for _ in range(rounds):
        ctx = v4.Context(local_mean=perceived, acceptance=acceptance)
        record, complies, denies = exchange(params, ctx, true_mean, count_hearers)
        out.append(Round(perceived, record, complies, denies))
        perceived = (1 - LEARNING_RATE) * perceived + LEARNING_RATE * record
    return out


if __name__ == "__main__":
    for m in (0.3, 0.5, 0.7):
        run = simulate(v4.Params(), m)
        spk = simulate(v4.Params(), m, count_hearers=False)
        print(f"true {m:.1f}: perceived {run[0].perceived_mean:.2f} -> {run[-1].perceived_mean:.2f} "
              f"(speakers only -> {spk[-1].perceived_mean:.2f}); "
              f"dissenters comply {run[0].dissent_complies:.2f} -> {run[-1].dissent_complies:.2f}; "
              f"deny {run[0].dissent_denies:.2f} -> {run[-1].dissent_denies:.2f}")
