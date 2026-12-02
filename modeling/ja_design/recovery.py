"""Step 3: model recovery and parameter recovery for the graded ja production design.

Design (one production trial = one choice among null, bare, ja, bek, sviw):
  24 items with community acceptance pi ~ U(.3, .95) and group agreement log n_g ~ U(log 1, log 50),
  crossed at random per trial with speaker certainty {.6, .95}, listener {in-group stranger,
  out-group stranger, known listener}, L's prior exposure {0, 1, 4}, salience of p {0, .5, 1}
  and L's last move {none, asked, not-p}.
Each dataset: N_TRIALS choices generated from one model with parameters drawn from the prior.
Population-level simulation: no participant or item random effects.
Every dataset is fitted by maximum likelihood with all models; selection by BIC.
Writes results/recovery_<n>.csv (one row per dataset x fitted model).
Usage: python recovery.py N_TRIALS N_PER_MODEL WORKERS
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from competitors import ESTIMATORS, G, LISTENER, MODELS, PRIOR, make_inputs, surprisal, surprisal_bek

OUT = Path(__file__).parent / "results"
# Identifiable parametrisation: lam scales every utility and v, k, g, c, hedge enter only through
# three differences, so the fit uses lam-scaled combinations (lam fixed at 1).
BASE = ["alpha", "u_bare", "u_assert", "b_bek", "u_hedge"]
EXTRA = {"CG": ["theta"], "CGSAL": ["theta", "sigma"], "UNCD": ["delta"], "MIX": ["w"], "UNC": [], "NONE": []}
FIT_BOUNDS = dict(alpha=(0, 25), u_bare=(-10, 10), u_assert=(-10, 15), b_bek=(-5, 5), u_hedge=(-5, 5),
                  theta=(0.5, 0.97), delta=(0, 6), sigma=(0, 6), w=(0, 1))
N_STARTS = 4


def design(seed=5):
    rng = np.random.default_rng(seed)
    items = [(float(p), float(n)) for p, n in zip(rng.uniform(0.3, 0.95, 24), np.exp(rng.uniform(0, np.log(50), 24)))]
    combos = list(product(range(24), [0.6, 0.95], list(LISTENER), [0, 1, 4], [0.0, 0.5, 1.0], ["none", "asked", "notp"]))
    return items, combos


def features(items, combos):
    """Per combo and estimator: surprisal of the b_L estimate and P(b_L > theta) on the grid."""
    feats = {est: {"surp": np.zeros(len(combos)), "above": np.zeros((len(combos), len(G)))} for est in ESTIMATORS}
    cache = {}
    xs = []
    for i, (it, bs, li, heard, sal, last) in enumerate(combos):
        lis = LISTENER[li]
        x = make_inputs(items[it][0], items[it][1], bs, lis["q"], lis["m"], lis["k"], last=last, heard=heard, sal=sal)
        xs.append(x)
        for est, f in ESTIMATORS.items():
            key = (est, x["pi"], x["ng"], x["bs"], x["q"], round(x["e"], 9), x["m"])
            if key not in cache:
                post = f(x)
                cache[key] = (surprisal(post), np.cumsum(post[::-1])[::-1])
            feats[est]["surp"][i], feats[est]["above"][i] = cache[key]
    common = dict(active=np.array([x["active"] for x in xs], float), sal=np.array([x["sal"] for x in xs]),
                  bs=np.array([x["bs"] for x in xs]),
                  cbek=np.array([surprisal_bek(x["pi"], x["ng"]) for x in xs]))
    return feats, common


def param_names(model):
    base = [b for b in BASE if not (b == "alpha" and MODELS[model][0] == "NONE")]
    return base + EXTRA[MODELS[model][0]]


def from_prior(model, rng):
    """Draw from the substantive prior and map to the identifiable parametrisation."""
    d = {n: rng.uniform(*PRIOR[n]) for n in PRIOR}
    eff = dict(alpha=d["lam"] * d["alpha"], u_bare=d["lam"] * (d["v"] - d["k"]),
               u_assert=d["lam"] * (d["v"] + d["g"] - d["c"]), b_bek=d["lam"] * d["b_bek"],
               u_hedge=d["lam"] * (d["hedge"] - d["c"]), theta=d["theta"], delta=d["delta"],
               sigma=d["sigma"], w=d["w"])
    return np.array([eff[n] for n in param_names(model)])


def logp(model, theta, feats, common):
    cond, est = MODELS[model]
    p = dict(zip(param_names(model), theta))
    f = feats[est]
    if cond in ("CG", "CGSAL"):
        above = _interp_rows(f["above"], p["theta"])
        cost = -np.log(np.maximum(above, 1e-4)) + (p["sigma"] * common["sal"] if cond == "CGSAL" else 0)
    elif cond == "UNC":
        cost = f["surp"]
    elif cond == "UNCD":
        cost = f["surp"] + p["delta"] * common["active"]
    elif cond == "MIX":
        cost = p["w"] * -np.log(common["bs"]) + (1 - p["w"]) * f["surp"]
    else:
        cost = np.zeros(len(common["bs"]))
    alpha = p.get("alpha", 0.0)
    z = np.stack([np.zeros_like(cost), np.full_like(cost, p["u_bare"]),
                  p["u_assert"] - alpha * cost,
                  p["u_assert"] - alpha * common["cbek"] + p["b_bek"],
                  np.full_like(cost, p["u_bare"] + p["u_hedge"])], axis=1)
    z = z - z.max(1, keepdims=True)
    return z - np.log(np.exp(z).sum(1, keepdims=True))


def _interp_rows(above, theta):
    j = np.searchsorted(G, theta)
    j = int(np.clip(j, 1, len(G) - 1))
    t = (theta - G[j - 1]) / (G[j] - G[j - 1])
    return (1 - t) * above[:, j - 1] + t * above[:, j]


def fit(model, counts, feats, common, rng):
    names = param_names(model)
    bounds = [FIT_BOUNDS[n] for n in names]
    nll = lambda th: -(counts * logp(model, th, feats, common)).sum()  # noqa: E731
    best = None
    for _ in range(N_STARTS):
        x0 = [rng.uniform(lo, hi) for lo, hi in bounds]
        r = minimize(nll, x0, method="L-BFGS-B", bounds=bounds)
        if best is None or r.fun < best.fun:
            best = r
    return best.fun, best.x


def run_dataset(args):
    gen, rep, n_trials = args
    rng = np.random.default_rng(1000 * list(MODELS).index(gen) + rep)
    items, combos = design()
    feats, common = FEATS
    true = from_prior(gen, rng)
    probs = np.exp(logp(gen, true, feats, common))
    idx = rng.integers(0, len(combos), n_trials)
    counts = np.zeros_like(probs)
    for i in idx:
        counts[i, rng.choice(5, p=probs[i])] += 1
    rows = []
    for m in MODELS:
        nll, est = fit(m, counts, feats, common, rng)
        k = len(param_names(m))
        rows.append(dict(gen=gen, rep=rep, fit=m, nll=nll, k=k, bic=2 * nll + k * np.log(n_trials),
                         aic=2 * nll + 2 * k, true=list(np.round(true, 4)) if m == gen else None,
                         est=list(np.round(est, 4))))
    return rows


def _init():
    global FEATS
    items, combos = design()
    FEATS = features(items, combos)


def main():
    n_trials, n_per, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    OUT.mkdir(exist_ok=True)
    jobs = [(g, r, n_trials) for g in MODELS for r in range(n_per)]
    rows = []
    with ProcessPoolExecutor(max_workers=workers, initializer=_init) as ex:
        for i, res in enumerate(ex.map(run_dataset, jobs)):
            rows.extend(res)
            if i % 10 == 0:
                print(f"{i + 1}/{len(jobs)} datasets", flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / f"recovery_{n_trials}.csv", index=False)
    win = df.loc[df.groupby(["gen", "rep"]).bic.idxmin()]
    conf = pd.crosstab(win.gen, win.fit, normalize="index").reindex(index=list(MODELS), columns=list(MODELS), fill_value=0)
    pd.set_option("display.width", 250)
    print((100 * conf).round(0).astype(int).to_string())
    print("overall recovery:", (win.gen == win.fit).mean().round(3))


if __name__ == "__main__":
    main()
