"""Figures for the model section of the poster (prototype, sampled parameters).

fig_views.svg: P(ja) in the 2x2 design (listener believes/doubts p x has said nothing/not-p)
               under the mentalist, normative and inclusive variants; median and 10-90% range.
fig_self.svg:  effect of the speaker's own belief on P(ja) as evidence about the listener grows,
               for a proposition with an informative public state (collective) and without one (subjective).
Usage: ~/miniconda3/envs/jax_playground/bin/python make_poster_model_figures.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from ja_bet_model import p_ja, sample_params

OUT = Path(__file__).parent / "figures"
BLUE, RED, INK, MUTED, GRIDC = "#102064", "#8B0000", "#1F2328", "#5B6270", "#D9DCE1"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif",
                     "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 15,
                     "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})
N = 400
rng = np.random.default_rng(7)
SAMPLES = [sample_params(rng) for _ in range(N)]


def views_figure():
    views = [("mentalist", "mentalist  (r = 0)"), ("normative", "normative  (β = 0)"), ("inclusive", "inclusive")]
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.6), sharey=True)
    for ax, (view, title) in zip(axes, views):
        for e, col, lab in [(0.85, BLUE, "L believes p"), (0.25, RED, "L doubts p")]:
            meds, los, his = [], [], []
            for said in (False, True):
                vals = np.array([p_ja({**s, "e": e}, view, said_not_p=said) for s in SAMPLES])
                meds.append(np.median(vals)); los.append(np.quantile(vals, .1)); his.append(np.quantile(vals, .9))
            x = np.array([0, 1])
            ax.fill_between(x, los, his, color=col, alpha=.15, lw=0)
            ax.plot(x, meds, "-o", color=col, lw=2.5, ms=7, label=lab)
        ax.set_title(title, fontsize=16, color=INK)
        ax.set_xticks([0, 1], ["L said\nnothing", "L said\nnot-p"])
        ax.set_xlim(-.3, 1.3); ax.set_ylim(0, 1); ax.grid(axis="y", color=GRIDC)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("P(ja)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, loc="upper center", ncol=2, fontsize=14, bbox_to_anchor=(0.5, 1.02))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(OUT / "fig_views.svg")


def self_figure():
    ms = np.linspace(0, 30, 13)
    fig, ax = plt.subplots(figsize=(5.4, 3.6))
    for (pi_h, n0), col, lab in [((0.8, 60.0), BLUE, "collective (public state informative)"),
                                 ((0.5, 1.0), RED, "subjective (public state uninformative)")]:
        meds = []
        for m in ms:
            eff = [p_ja({**s, "pi_h": pi_h, "n0": n0, "m": m, "e": 0.6, "b_s": 0.9}, "inclusive", said_not_p=False)
                   - p_ja({**s, "pi_h": pi_h, "n0": n0, "m": m, "e": 0.6, "b_s": 0.3}, "inclusive", said_not_p=False)
                   for s in SAMPLES[:150]]
            meds.append(np.median(eff))
        ax.plot(ms, meds, "-", color=col, lw=2.5, label=lab)
    ax.set_xlabel("evidence about this listener (observations)")
    ax.set_ylabel("effect of own belief on P(ja)")
    ax.set_ylim(bottom=0); ax.grid(axis="y", color=GRIDC)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "fig_self.svg")


if __name__ == "__main__":
    views_figure()
    self_figure()
