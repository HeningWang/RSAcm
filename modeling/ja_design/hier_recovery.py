"""Step 3b: model recovery with participant and item heterogeneity.

Generation (per dataset): parameters from the prior as in recovery.py, then per participant
  u_assert += N(0, SD_ASSERT), u_bare += N(0, SD_BARE), u_hedge += N(0, .7), b_bek += N(0, .7),
  alpha *= exp(N(0, .3)); per item a ja offset N(0, .5). Each participant sees TRIALS combinations
  drawn without replacement from the 3888 of recovery.design().
Two fits per dataset and model, selection by BIC on the shared parameters:
  pooled     - population-level model, heterogeneity ignored (recovery.fit on counts);
  intercepts - warm-started from the pooled estimate; shared structure plus participant offsets on u_assert and u_bare, penalised as
               N(0, 2) (penalised ML approximating random intercepts); alpha and item
               heterogeneity stay unmodelled, so the fit remains misspecified.
Usage: python hier_recovery.py N_PARTICIPANTS N_PER_MODEL WORKERS
Writes results/hier_recovery_<P>.csv.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

import recovery as rc
from competitors import G, MODELS

TRIALS, Z_SD = 60, 2.0
SD = dict(u_assert=1.0, u_bare=1.0, u_hedge=0.7, b_bek=0.7, log_alpha=0.3, item_ja=0.5)
OUT = Path(__file__).parent / "results"


def simulate(gen, rng, n_subj):
    feats, common = FEATS
    true = rc.from_prior(gen, rng)
    names = rc.param_names(gen)
    item_of = np.array([c[0] for c in COMBOS])
    item_off = rng.normal(0, SD["item_ja"], 24)[item_of]
    trials, subj, ys = [], [], []
    for s in range(n_subj):
        th = dict(zip(names, true))
        for n in ("u_assert", "u_bare", "u_hedge", "b_bek"):
            th[n] = th[n] + rng.normal(0, SD[n])
        if "alpha" in th:
            th["alpha"] = th["alpha"] * np.exp(rng.normal(0, SD["log_alpha"]))
        lp = rc.logp(gen, np.array([th[n] for n in names]), feats, common)
        lp[:, 2] += item_off                                  # item-specific ja appropriateness
        lp = lp - np.logaddexp.reduce(lp, axis=1, keepdims=True)
        idx = rng.choice(len(COMBOS), TRIALS, replace=False)
        for i in idx:
            trials.append(i)
            subj.append(s)
            ys.append(rng.choice(5, p=np.exp(lp[i])))
    return true, np.array(trials), np.array(subj), np.array(ys)


def fit_intercepts(model, trials, subj, y, n_subj, start):
    feats, common = FEATS
    names = rc.param_names(model)
    nb = len(names)
    rows = np.arange(len(y))

    def nll(theta):
        lp = rc.logp(model, theta[:nb], feats, common)[trials]
        za, zb = theta[nb:nb + n_subj][subj], theta[nb + n_subj:][subj]
        lp = lp.copy()
        lp[:, 2] += za                                         # offset on u_assert (ja and bek)
        lp[:, 3] += za
        lp[:, 1] += zb                                         # offset on u_bare (bare and sviw)
        lp[:, 4] += zb
        lse = np.logaddexp.reduce(lp, axis=1)
        pen = (theta[nb:] ** 2).sum() / (2 * Z_SD ** 2)
        return -(lp[rows, y] - lse).sum() + pen

    def grad_z(theta):
        lp = rc.logp(model, theta[:nb], feats, common)[trials].copy()
        za, zb = theta[nb:nb + n_subj][subj], theta[nb + n_subj:][subj]
        lp[:, 2] += za; lp[:, 3] += za; lp[:, 1] += zb; lp[:, 4] += zb  # noqa: E702
        p = np.exp(lp - np.logaddexp.reduce(lp, axis=1, keepdims=True))
        onehot = np.zeros_like(p); onehot[rows, y] = 1  # noqa: E702
        r = p - onehot                                          # d nll / d utility
        ga = np.bincount(subj, r[:, 2] + r[:, 3], n_subj) + theta[nb:nb + n_subj] / Z_SD ** 2
        gb = np.bincount(subj, r[:, 1] + r[:, 4], n_subj) + theta[nb + n_subj:] / Z_SD ** 2
        return np.concatenate([ga, gb])

    def jac(theta, h=1e-5):
        g = np.empty_like(theta)
        f0 = nll(theta)
        for j in range(nb):                                     # finite differences on shared params
            t = theta.copy(); t[j] += h  # noqa: E702
            g[j] = (nll(t) - f0) / h
        g[nb:] = grad_z(theta)
        return g

    bounds = [rc.FIT_BOUNDS[n] for n in names] + [(None, None)] * (2 * n_subj)
    x0 = np.concatenate([start, np.zeros(2 * n_subj)])           # warm start from the pooled fit
    r = minimize(nll, x0, jac=jac, method="L-BFGS-B", bounds=bounds)
    return r.fun, r.x[:nb]


def run_dataset(args):
    gen, rep, n_subj = args
    rng = np.random.default_rng(7919 * list(MODELS).index(gen) + rep + 100000 * n_subj)
    true, trials, subj, y = simulate(gen, rng, n_subj)
    feats, common = FEATS
    counts = np.zeros((len(COMBOS), 5))
    np.add.at(counts, (trials, y), 1)
    n = len(y)
    rows = []
    for m in MODELS:
        k = len(rc.param_names(m))
        nll_p, est_p = rc.fit(m, counts, feats, common, rng)
        nll_i, _ = fit_intercepts(m, trials, subj, y, n_subj, est_p)
        rows.append(dict(gen=gen, rep=rep, fit=m, k=k, bic_pooled=2 * nll_p + k * np.log(n),
                         bic_intercepts=2 * nll_i + k * np.log(n)))
    return rows


def _init():
    global FEATS, COMBOS
    items, COMBOS = rc.design()
    FEATS = rc.features(items, COMBOS)


def confusion(df, col):
    win = df.loc[df.groupby(["gen", "rep"])[col].idxmin()]
    conf = pd.crosstab(win.gen, win.fit, normalize="index").reindex(index=list(MODELS), columns=list(MODELS), fill_value=0)
    return conf, (win.gen == win.fit).mean()


def main():
    n_subj, n_per, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    jobs = [(g, r, n_subj) for g in MODELS for r in range(n_per)]
    rows = []
    with ProcessPoolExecutor(max_workers=workers, initializer=_init) as ex:
        for i, res in enumerate(ex.map(run_dataset, jobs)):
            rows.extend(res)
            if i % 10 == 0:
                print(f"{i + 1}/{len(jobs)} datasets", flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / f"hier_recovery_{n_subj}.csv", index=False)
    pd.set_option("display.width", 250)
    for col in ("bic_pooled", "bic_intercepts"):
        conf, acc = confusion(df, col)
        print(f"\n== {col}: overall recovery {acc:.3f}; diagonal per generating model:")
        print((100 * pd.Series(np.diag(conf.values), index=conf.index)).round(0).astype(int).to_string())


if __name__ == "__main__":
    main()
