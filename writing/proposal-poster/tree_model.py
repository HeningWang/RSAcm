"""Community-tree model of the speaker's estimate, with a surprisal cost for ja.

Society -> group -> individual:
  mu_G ~ Beta(pi * n_g, (1 - pi) * n_g)      group view around the society's acceptance pi; n_g = group agreement
  b    ~ Beta(mu_G * kappa, (1 - mu_G) kappa) individual beliefs within a group
The speaker S belongs to group G_S and believes b_S. The listener L belongs to G_S with probability q
(presumed common membership), otherwise to another group drawn from the same society.
Evidence about L: m observations with mean e (personal common ground).
The speaker's estimate of L's belief is the posterior P(b_L | pi, n_g, b_S, q, e, m).
Cost of ja = expected surprisal of p for the listener, E[-log b_L] (the KL from L's belief to accepting p);
0 if p is already settled in the public record. Cost of bekanntlich = E[-log mu_G'] for a community member.
"""
import numpy as np
from scipy.special import gammaln

G = np.linspace(0.005, 0.995, 199)


def lbeta(x, a, b):
    return gammaln(a + b) - gammaln(a) - gammaln(b) + (a - 1) * np.log(x) + (b - 1) * np.log(1 - x)


def listener_posterior(pi, n_g, b_s, q, e, m, kappa=6.0):
    """Posterior over b_L on grid G and the posterior probability that L shares the speaker's group."""
    log_mu = lbeta(G, pi * n_g, (1 - pi) * n_g)                          # prior over a group view
    log_b_given_mu = lbeta(G[None, :], G[:, None] * kappa, (1 - G[:, None]) * kappa)  # rows mu, cols b
    p_b_given_mu = np.exp(log_b_given_mu - log_b_given_mu.max(1, keepdims=True))
    p_b_given_mu /= p_b_given_mu.sum(1, keepdims=True)
    w_other = np.exp(log_mu - log_mu.max()); w_other /= w_other.sum()
    prior_other = w_other @ p_b_given_mu                                  # L from another group
    if b_s is None:
        prior_same = prior_other
    else:
        lw = log_mu + lbeta(np.full_like(G, b_s), G * kappa, (1 - G) * kappa)
        w_same = np.exp(lw - lw.max()); w_same /= w_same.sum()
        prior_same = w_same @ p_b_given_mu                                # L from the speaker's group
    lik = G ** (m * e) * (1 - G) ** (m * (1 - e))
    ms, mo = (prior_same * lik).sum(), (prior_other * lik).sum()
    post_q = q * ms / (q * ms + (1 - q) * mo)
    post = post_q * prior_same * lik / ms + (1 - post_q) * prior_other * lik / mo
    return post / post.sum(), post_q


def surprisal_ja(pi, n_g, b_s, q, e, m, settled=False, kappa=6.0):
    if settled:
        return 0.0
    post, _ = listener_posterior(pi, n_g, b_s, q, e, m, kappa)
    return float((post * -np.log(G)).sum())


def surprisal_bek(pi, n_g):
    w = np.exp(lbeta(G, pi * n_g, (1 - pi) * n_g)); w /= w.sum()
    return float((w * -np.log(G)).sum())


P = dict(k=1.0, a=1.0, alpha=1.5, lam=3.0, hedge=0.3, cost=0.2, g=0.5)


def choice(pi, n_g, b_s, q, e, m, settled=False, self_sampling=True, P=P):
    sj = surprisal_ja(pi, n_g, b_s if self_sampling else None, q, e, m, settled)
    sb = 0.0 if settled else surprisal_bek(pi, n_g)
    U = np.array([-P["k"] - P["a"] * settled, P["g"] - P["alpha"] * sj - P["cost"],
                  P["g"] - P["alpha"] * sb - P["cost"], -P["k"] + P["hedge"] - P["cost"]])
    z = P["lam"] * U; p = np.exp(z - z.max()); p /= p.sum()
    return dict(zip(["bare", "ja", "bek", "sviw"], p))


if __name__ == "__main__":
    print("Own-belief leakage: P(ja) at own belief .6 / .95 (pi=.6, n_g=10)")
    for lab, q, e, m in [("presumed in-group stranger", 0.9, 0.5, 0), ("presumed out-group stranger", 0.1, 0.5, 0), ("known listener", 0.5, 0.5, 25)]:
        lo, hi = choice(0.6, 10, 0.6, q, e, m)["ja"], choice(0.6, 10, 0.95, q, e, m)["ja"]
        lo0, hi0 = choice(0.6, 10, 0.6, q, e, m, self_sampling=False)["ja"], choice(0.6, 10, 0.95, q, e, m, self_sampling=False)["ja"]
        print(f"  {lab:28s} {lo:.2f} -> {hi:.2f} (leak {hi-lo:+.2f});  without self-sampling {lo0:.2f} -> {hi0:.2f}")
    print("\nListener's last move x acceptance: P(ja)")
    for pi in (0.5, 0.85):
        a = choice(pi, 10, 0.8, 0.8, 0.5, 0)["ja"]; s = choice(pi, 10, 0.8, 0.8, 0.2, 4)["ja"]
        print(f"  pi={pi}: asked {a:.2f}, said not-p {s:.2f}")
    print("\nGroup agreement (n_g 20 vs 2) at pi=.75: P(ja), P(bek)")
    for n in (20, 2):
        d = choice(0.75, n, 0.8, 0.8, 0.5, 0); print(f"  n_g={n}: ja {d['ja']:.2f} bek {d['bek']:.2f} sviw {d['sviw']:.2f}")
