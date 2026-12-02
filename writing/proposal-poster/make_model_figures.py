"""Model figures for the proposal poster.

Reads saved simulation results from modeling/mentalist_cg/results (lean core,
liability not scaled by disputability, 100 parameter settings, seed 3) and writes
figures/fig_coverage.pdf and figures/fig_exp1_pred.pdf.

Usage (from this folder):
    ~/miniconda3/envs/jax_playground/bin/python make_model_figures.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).parent
RESULTS = HERE.parents[1] / "modeling" / "mentalist_cg" / "results"
OUT = HERE / "figures"

BLUE, RED, GOLD = "#4A5A9C", "#C55353", "#D49A1F"
INK, MUTED, GRID = "#1F2328", "#5B6270", "#D9DCE1"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 13,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
})

# Rows: (phenomenon id, label shown on the poster, which observation it belongs to).
ROWS = [
    ("R1", "Woher? rather than Nein", "Obs. 5"),
    ("R2", "ja for news", "Obs. 2"),
    ("R5", "correction context blocks ja", "Obs. 3"),
    ("P9a", "taste: ja after a question, not a denial", "Obs. 3"),
    ("P10c", "ja persuades a doubting friend", "Obs. 6"),
    ("C2", "ja, bek reveal the speaker's goal", "Obs. 7"),
    ("C5", "ja persuades more than bek", "Obs. 7"),
    ("P2", "ja rises with group agreement", "CG"),
    ("P3", "friends get more ja", "CG"),
    ("E3", "ja signals presumed agreement", "CG"),
    ("A1", "hedge lowers blame", "blame"),
    ("P8", "ja rises with S's own confidence", "belief"),
]
VIEWS = ["inclusive", "mentalist", "normative", "container"]


def coverage_table() -> pd.DataFrame:
    """Share of parameter settings deriving each pattern, per view of common ground."""
    v2 = pd.read_csv(RESULTS / "ablation_lean_v2.csv").set_index("uid")
    v3 = pd.read_csv(RESULTS / "ablation_lean_v3.csv").set_index("uid")
    v4 = pd.read_csv(RESULTS / "ablation_lean_v4.csv").set_index("uid")
    rows = []
    for uid, _, _ in ROWS:
        if uid in v3.index:
            vals = [v3.loc[uid, v] for v in VIEWS[:3]]
        else:
            vals = [v2.loc[uid, "violation"], v2.loc[uid, "violation_mentalist"],
                    v2.loc[uid, "violation_normative"]]
        # container (Stalnaker 2002): no belief about L and no commitments. Taken from the run in
        # ablation_lean_v4.csv, which turns off only these two components and keeps the standing
        # object and speaker inference, so that it differs from the other views in the same way.
        vals.append(v4.loc[uid, "neither"])
        rows.append([float(x) for x in vals])
    return pd.DataFrame(rows, index=[r[0] for r in ROWS], columns=VIEWS)


def fig_coverage() -> None:
    tab = coverage_table()
    cmap = LinearSegmentedColormap.from_list("blues", ["#FFFFFF", BLUE])
    fig, ax = plt.subplots(figsize=(8.6, 8.2))
    ax.imshow(tab.values, cmap=cmap, vmin=0, vmax=1, aspect="auto")
    for i in range(tab.shape[0]):
        for j in range(tab.shape[1]):
            v = tab.values[i, j]
            ax.text(j, i, f"{100 * v:.0f}", ha="center", va="center", fontsize=17,
                    color="white" if v > 0.6 else INK)
    ax.set_xticks(range(len(VIEWS)), VIEWS, fontsize=17, fontweight="bold", rotation=25, ha="left")
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(ROWS)), [lab for _, lab, _ in ROWS], fontsize=16)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks(np.arange(-0.5, len(VIEWS)), minor=True)
    ax.set_yticks(np.arange(-0.5, len(ROWS)), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    fig.tight_layout()
    for ext in ("pdf", "svg"):
        fig.savefig(OUT / f"fig_coverage.{ext}", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def fig_exp1_pred() -> None:
    df = pd.read_csv(RESULTS / "exp1_predictions.csv")
    turns = ["asserted not-p", "asked / nothing"]
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.6), sharey=True)
    for ax, view in zip(axes, ["inclusive", "mentalist", "normative"]):
        sub = df[df.view == view]
        for k, (belief, col) in enumerate((("believes p", BLUE), ("doubts p", RED))):
            ys = [sub[(sub.belief == belief) & (sub.turn == t)].ja_share.iloc[0] for t in turns]
            xs = np.arange(len(turns)) + (k - 0.5) * 0.36
            ax.bar(xs, ys, width=0.34, color=col, label=f"listener {belief}")
        ax.set_xticks(range(len(turns)), ["asserted not-p", "asked / silent"], fontsize=12)
        ax.set_title(view, loc="left", fontsize=13, fontweight="bold", color=INK)
        ax.grid(axis="y", color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("ja / (ja + bare)")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2, fontsize=12,
               bbox_to_anchor=(0.5, 1.02))
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    for ext in ("pdf", "svg"):
        fig.savefig(OUT / f"fig_exp1_pred.{ext}", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    fig_coverage()
    fig_exp1_pred()
    print(coverage_table().round(2).to_string())
