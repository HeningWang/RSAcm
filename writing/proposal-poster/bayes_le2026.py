"""Hierarchical Bayesian fit of the CG-bet model to the LE 2026 production data (NumPyro, NUTS).

Trial-level categorical likelihood over {ja, bekanntlich, soviel ich weiss}.
  community view: agree -> norm_t ; divided -> 0.5 + d (norm_t - 0.5)        (norm_t: human norming)
  P(acc|ja)  = E[b_L | pi, b_S]  (self-sampling; precomputed on a grid of pi, interpolated)
  P(acc|bek) = pi
  U(ja)   = g_c - c (1 - P(acc|ja))
  U(bek)  = g_c - c (1 - P(acc|bek)) + b_bek + z_bek[subj]
  U(sviw) = h + z_sviw[subj]
  P(u) = softmax(lam * U)
Variants: full; no_bet (no g, no acceptance terms); no_public (pi = .5); no_self (no b_S in the estimate).
Compared by PSIS-LOO over trials. Usage: python bayes_le2026.py
"""
import sys
from pathlib import Path

import arviz as az
import jax
import jax.numpy as jnp
import numpy as np
import numpyro
import numpyro.distributions as dist
import pandas as pd
from numpyro.infer import MCMC, NUTS, Predictive

sys.path.insert(0, "/Users/heningwang/Documents/GitHub/RSAcm/writing/proposal-poster")
from ja_prototype import listener_posterior  # noqa: E402
from ja_bet_model import GRID  # noqa: E402

numpyro.set_host_device_count(1)
D = Path("/Users/heningwang/Documents/GitHub/RSAcm/data")
prod = pd.read_csv(D / "production_exp.csv")
prod = prod[(prod.is_training.astype(str) == "False") & (prod.is_filler.astype(str) == "False")].reset_index(drop=True)
norm = pd.read_csv(D / "norming_exp.csv").groupby("topic").pc_prop_rating.mean() / 100
MARKERS = ["ja", "bekanntlich", "soviel ich weiß"]
y = prod.selected_marker.map({m: i for i, m in enumerate(MARKERS)}).values
subj = pd.factorize(prod.submission_id)[0]
n_subj = subj.max() + 1
hi_g = (prod.g == "high").values.astype(float)
divided = (prod.pc_prag == "high").values.astype(float)
norm_t = prod.topic.map(norm).values
KAPPA, N0, B_S = 6.0, 20.0, 0.9
PI_GRID = np.linspace(0.02, 0.98, 97)
EBL_SELF = np.array([float((listener_posterior(p, N0, KAPPA, B_S, 0.5, 0.0) * GRID).sum()) for p in PI_GRID])
EBL_NOSELF = np.array([float((listener_posterior(p, N0, KAPPA, None, 0.5, 0.0) * GRID).sum()) for p in PI_GRID])


def model(variant, y=None):
    b_bek = numpyro.sample("b_bek", dist.Normal(0, 1))
    h = numpyro.sample("h", dist.Normal(0, 2))
    lam = numpyro.sample("lam", dist.HalfNormal(3))
    sd = numpyro.sample("sd_subj", dist.HalfNormal(1).expand([2]).to_event(1))
    z = numpyro.sample("z", dist.Normal(0, 1).expand([n_subj, 2]).to_event(2)) * sd
    if variant == "no_bet":
        U_ja = jnp.zeros(len(y_all)); U_bek = b_bek + z[subj, 0]
    else:
        g_lo = numpyro.sample("g_lo", dist.Normal(0, 1))
        g_hi = numpyro.sample("g_hi", dist.Normal(0, 1))
        c = numpyro.sample("c", dist.HalfNormal(3))
        if variant == "no_public":
            pi = jnp.full(len(y_all), 0.5)
        else:
            d = numpyro.sample("d", dist.Beta(2, 2))
            pi = jnp.where(divided == 1, 0.5 + d * (norm_t - 0.5), norm_t)
        ebl = jnp.interp(pi, PI_GRID, EBL_NOSELF if variant == "no_self" else EBL_SELF)
        g = jnp.where(hi_g == 1, g_hi, g_lo)
        U_ja = g - c * (1 - ebl)
        U_bek = g - c * (1 - pi) + b_bek + z[subj, 0]
    U_sv = h + z[subj, 1]
    logits = lam * jnp.stack([U_ja, U_bek, U_sv], -1)
    with numpyro.plate("trials", len(y_all)):
        numpyro.sample("y", dist.Categorical(logits=logits), obs=y)


y_all = y


def run(variant, seed=0):
    mcmc = MCMC(NUTS(model, target_accept_prob=0.9), num_warmup=1000, num_samples=1000, num_chains=4,
                chain_method="sequential", progress_bar=False)
    mcmc.run(jax.random.PRNGKey(seed), variant, y=jnp.array(y))
    idata = az.from_numpyro(mcmc)
    return mcmc, idata


if __name__ == "__main__":
    out = {}
    for v in ["full", "no_bet", "no_public", "no_self"]:
        mcmc, idata = run(v)
        rhat = float(az.rhat(idata).to_array().max())
        print(f"{v}: max R-hat {rhat:.3f}, divergences {int(idata.sample_stats.diverging.sum())}")
        out[v] = (mcmc, idata)
    cmp = az.compare({v: out[v][1] for v in out}, ic="loo")
    print(cmp[["rank", "elpd_loo", "elpd_diff", "dse", "weight"]].round(1))
    post = out["full"][0].get_samples()
    for k in ["g_lo", "g_hi", "c", "lam", "d", "b_bek", "h"]:
        q = np.quantile(post[k], [0.05, 0.5, 0.95])
        print(f"{k:6s} median {q[1]:.2f}  90% [{q[0]:.2f}, {q[2]:.2f}]")
    dg = post["g_hi"] - post["g_lo"]
    print(f"g_hi - g_lo: median {np.median(dg):.2f}, P(>0) = {(dg > 0).mean():.3f}")
    # posterior predictive by condition
    pp = Predictive(model, post)(jax.random.PRNGKey(1), "full")["y"]
    rows = []
    for g in ["low", "high"]:
        for pc in ["low", "high"]:
            idx = np.where((prod.g == g).values & (prod.pc_prag == pc).values)[0]
            for mi, m in enumerate(MARKERS):
                share = (np.asarray(pp)[:, idx] == mi).mean(1)
                rows.append(dict(g=g, pc=pc, marker=m, obs=(y[idx] == mi).mean(),
                                 med=np.median(share), lo=np.quantile(share, .05), hi=np.quantile(share, .95)))
    ppc = pd.DataFrame(rows); ppc.to_csv("bayes_ppc.csv", index=False)
    print(ppc.round(3).to_string(index=False))
    cmp.to_csv("bayes_loo.csv")
