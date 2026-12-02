"""Graded sweeps: how P(ja | ja or bare) changes along each graded dimension, per model.

Each theory makes ja depend on some graded quantities and not on others. A sweep varies one
quantity around a reference context and records, per prior draw, the curve's total change and
its shape (step index: largest adjacent jump divided by total change; 1/(levels-1) is linear-ish,
near 1 is a step). Writes results/sweep_curves.csv and results/sweep_summary.csv.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from competitors import MODELS, UTTERANCES, make_inputs, probs_from_inputs, sample_params

N, SEED, EPS = 2000, 11, 0.01
OUT = Path(__file__).parent / "results"
JA, BARE = UTTERANCES.index("ja"), UTTERANCES.index("bare")
REF = dict(pi=0.5, ng=2.0, bs=0.95, q=0.9, m_hist=0, k_hist=0.0, last="none", heard=0.0, sal=0.0)
LISTENERS = {"in_stranger": dict(q=0.9, m_hist=0, k_hist=0.0), "out_stranger": dict(q=0.1, m_hist=0, k_hist=0.0),
             "known_agree": dict(q=0.5, m_hist=10, k_hist=8.0)}

SWEEPS = {  # name: (input, levels, overrides of the reference)
    "heard (exposures)": ("heard", [0, 0.5, 1, 2, 3, 4], {}),
    "salience of p (p heard 4x)": ("sal", [0, 0.25, 0.5, 0.75, 1.0], {"heard": 4.0}),
    "group agreement n_g (pi .5)": ("ng", [1, 2, 5, 15, 50], {}),
    "community acceptance pi": ("pi", [0.2, 0.35, 0.5, 0.65, 0.8, 0.95], {"ng": 15.0}),
    "own certainty b_S, in-group stranger": ("bs", [0.55, 0.65, 0.75, 0.85, 0.95], LISTENERS["in_stranger"]),
    "own certainty b_S, out-group stranger": ("bs", [0.55, 0.65, 0.75, 0.85, 0.95], LISTENERS["out_stranger"]),
    "own certainty b_S, known listener": ("bs", [0.55, 0.65, 0.75, 0.85, 0.95], LISTENERS["known_agree"]),
}


def ja_vs_bare(p):
    return p[:, JA] / (p[:, JA] + p[:, BARE])


def main():
    OUT.mkdir(exist_ok=True)
    prm = sample_params(N, np.random.default_rng(SEED))
    cache, curves, summary = {}, [], []
    for sname, (var, levels, over) in SWEEPS.items():
        for m in MODELS:
            ys = []
            for lv in levels:
                x = make_inputs(**{**REF, **over, var: lv})
                y = ja_vs_bare(probs_from_inputs(m, x, prm, cache))
                ys.append(y)
                curves.append(dict(sweep=sname, model=m, level=lv, median=np.median(y),
                                   q10=np.quantile(y, 0.1), q90=np.quantile(y, 0.9)))
            ys = np.array(ys)                                   # (levels, draws)
            total = ys[-1] - ys[0]
            jumps = np.abs(np.diff(ys, axis=0))
            moving = np.abs(total) > EPS
            step = np.where(moving, jumps.max(0) / np.maximum(np.abs(total), 1e-12), np.nan)
            summary.append(dict(sweep=sname, model=m, up=(total > EPS).mean(), down=(total < -EPS).mean(),
                                median_change=np.median(total), step_index=np.nanmedian(step) if moving.any() else np.nan))
    pd.DataFrame(curves).to_csv(OUT / "sweep_curves.csv", index=False)
    s = pd.DataFrame(summary)
    s.to_csv(OUT / "sweep_summary.csv", index=False)
    pd.set_option("display.width", 200)
    for sname, g in s.groupby("sweep", sort=False):
        print(f"\n== {sname}  (levels {SWEEPS[sname][1]})")
        g = g.set_index("model")[["up", "down", "median_change", "step_index"]]
        g[["up", "down"]] = (100 * g[["up", "down"]]).round(0)
        g["median_change"] = (100 * g["median_change"]).round(1)
        print(g.round(2).to_string())


if __name__ == "__main__":
    main()
