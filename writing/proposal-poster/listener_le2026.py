"""Pragmatic listener for the CG-bet model, compared with the LE 2026 comprehension data.

The listener hears a marker in a known context (topic, community agrees/divided) and inverts the speaker:
  L1(g, b_S | u, context) ∝ S(u | g, b_S, context) P(g) P(b_S)
latent: speaker's interest g in {low, high} (prior .5), speaker's own belief b_S on a grid (uniform .5-.95).
Speaker parameters: posterior medians of the hierarchical fit to the production data (bayes_le2026.py).
Predictions: inferred interest P(g = high | u); adoption via inferred speaker belief E[b_S | u].
Comprehension data: inferred_goal_strength and adoption_likelihood (0-100) by marker x controversy.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, "/Users/heningwang/Documents/GitHub/RSAcm/writing/proposal-poster")
from ja_prototype import listener_posterior  # noqa: E402
from ja_bet_model import GRID  # noqa: E402

TH = dict(g_lo=-0.08, g_hi=0.50, c=4.58, lam=0.67, d=0.69, b_bek=0.56, h=-1.68)
KAPPA, N0 = 6.0, 20.0
D = Path("/Users/heningwang/Documents/GitHub/RSAcm/data")
norm = pd.read_csv(D / "norming_exp.csv").groupby("topic").pc_prop_rating.mean() / 100
MARKERS = ["ja", "bekanntlich", "soviel ich weiß"]
BS = np.linspace(0.5, 0.95, 10)


def speaker(pi, g, b_s, self_sampling=True):
    post = listener_posterior(pi, N0, KAPPA, b_s if self_sampling else None, 0.5, 0.0)
    ebl = float((post * GRID).sum())
    U = np.array([g - TH["c"] * (1 - ebl), g - TH["c"] * (1 - pi) + TH["b_bek"], TH["h"]])
    z = TH["lam"] * U
    p = np.exp(z - z.max()); return p / p.sum()


def listener(topic, divided, self_sampling=True):
    nt = norm[topic]; pi = 0.5 + TH["d"] * (nt - 0.5) if divided else nt
    S = np.array([[speaker(pi, g, b, self_sampling) for b in BS] for g in (TH["g_lo"], TH["g_hi"])])  # g x b x u
    out = {}
    for ui, m in enumerate(MARKERS):
        joint = S[:, :, ui]; joint = joint / joint.sum()
        out[m] = dict(p_hi=joint[1].sum(), e_bs=(joint.sum(0) * BS).sum())
    return out


def table(self_sampling=True):
    rows = []
    for divided in (False, True):
        for m in MARKERS:
            vals = [listener(t, divided, self_sampling)[m] for t in norm.index]
            rows.append(dict(controversy="high" if divided else "low", marker=m,
                             p_hi=np.mean([v["p_hi"] for v in vals]), e_bs=np.mean([v["e_bs"] for v in vals])))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    comp = pd.read_csv(D / "comprehension_exp.csv")
    comp = comp[comp.is_critical.astype(str).isin(["True", "true", "1"])]
    obs = comp.groupby(["pc_prag", "marker"])[["inferred_goal_strength", "adoption_likelihood"]].mean().reset_index()
    obs = obs.rename(columns={"pc_prag": "controversy"})
    for ss in (True, False):
        t = table(ss).merge(obs, on=["controversy", "marker"])
        print(f"\nself-sampling = {ss}")
        print(t.round(3).to_string(index=False))
        print("r(inferred interest: model, data) =", round(np.corrcoef(t.p_hi, t.inferred_goal_strength)[0, 1], 2),
              "  r(adoption: E[b_S], data) =", round(np.corrcoef(t.e_bs, t.adoption_likelihood)[0, 1], 2))
