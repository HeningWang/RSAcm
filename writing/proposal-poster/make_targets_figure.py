"""Qualitative target plots for the poster (prototype in ja_prototype.py, one parameter setting).
Each panel shows one target: two conditions (bars) for the full model and for the ablation that removes
the component the target depends on.
Usage: ~/miniconda3/envs/jax_playground/bin/python make_targets_figure.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from ja_prototype import FULL, sc, speaker_dist

OUT = Path(__file__).parent / "figures" / "fig_targets.svg"
BLUE, RED, INK, GRID = "#102064", "#8B0000", "#1F2328", "#D9DCE1"
LIGHT, DARK = "#9AA3C8", "#102064"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif",
                     "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 13,
                     "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})


def share(d, keys):
    return sum(d[k] for k in keys)


def panel(title, ablation_name, ablation, conds, measure, ylabel):
    vals = []
    for comp in (FULL, {**FULL, **ablation}):
        vals.append([measure(speaker_dist(sc(**c), comp)) for _, c in conds] if measure else [0, 0])
    return dict(title=title, abl=ablation_name, conds=[n for n, _ in conds], vals=vals, ylabel=ylabel)


PANELS = [
    panel("(1) shared p", "no bet", {"bet": False},
          [("ja", dict(settled=True, e=0.85, m=10)), ("bare", dict(settled=True, e=0.85, m=10))],
          None, "P(utterance)"),
    panel("(2) news", "no belief", {"belief": False},
          [("no doubt", dict(e=0.85, m=10)), ("doubt", dict(e=0.25, m=10))], lambda d: d["ja"], "P(ja)"),
    panel("(3) question vs assertion", "no commitment", {"commitment": False},
          [("asked", dict(pi=0.5, n0=10.0)), ("asserted", dict(pi=0.5, n0=10.0, said_not_p=1, e=0.3, m=4))],
          lambda d: d["ja"], "P(ja)"),
    panel("interest (LE 2026)", "no bet", {"bet": False},
          [("low", dict(g=0.2)), ("high", dict(g=1.5))],
          lambda d: (d["ja"] + d["bek"]) / (d["ja"] + d["bek"] + d["sviw"]), "share ja + bek vs sviw"),
    panel("subjective p (Guo & Wang)", "no self-sampling", {"self": False},
          [("ja", dict(pi=0.5, n0=1.0, b_s=0.9)), ("bek", dict(pi=0.5, n0=1.0, b_s=0.9))], None, "P(utterance)"),
    panel("divided community (LE 2026)", "no public state", {"public": False},
          [("agree", dict(pi=0.85, n0=30.0)), ("divided", dict(pi=0.5, n0=30.0))],
          lambda d: d["ja"] + d["bek"], "P(ja) + P(bek)"),
]
# panels whose two bars are two utterances in one situation
for p, keys in ((PANELS[0], ("ja", "bare")), (PANELS[4], ("ja", "bek"))):
    comp_list = (FULL, {**FULL, "bet": False} if p is PANELS[0] else {**FULL, "self": False})
    situation = dict(settled=True, e=0.85, m=10) if p is PANELS[0] else dict(pi=0.5, n0=1.0, b_s=0.9)
    p["vals"] = [[speaker_dist(sc(**situation), c)[k] for k in keys] for c in comp_list]


def main():
    fig, axes = plt.subplots(2, 3, figsize=(11, 6.2))
    for ax, p in zip(axes.flat, PANELS):
        x = np.array([0, 1])
        for gi, (vals, lab) in enumerate(zip(p["vals"], ["full model", p["abl"]])):
            pos = gi * 2.6 + x
            ax.bar(pos, vals, width=0.85, color=[DARK, LIGHT] if gi == 0 else ["#8B0000", "#D9A5A5"])
            for xx, cname in zip(pos, p["conds"]):
                ax.text(xx, -0.07, cname, ha="center", va="top", fontsize=11, rotation=0)
            ax.text(gi * 2.6 + 0.5, 1.04, lab, ha="center", fontsize=12, fontweight="bold",
                    color=BLUE if gi == 0 else RED)
        ax.set_title(p["title"], fontsize=13, pad=22)
        ax.set_ylim(0, 1); ax.set_xlim(-0.7, 4.3); ax.set_xticks([])
        ax.set_ylabel(p["ylabel"], fontsize=11)
        ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color=GRID)
    fig.tight_layout(h_pad=2.2)
    fig.savefig(OUT)


if __name__ == "__main__":
    main()
