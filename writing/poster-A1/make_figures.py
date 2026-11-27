"""Figures for the A1 poster: experiment results and commitment-RSA model results.

Usage (from this folder):
    ~/miniconda3/envs/jax_playground/bin/python make_figures.py [--cv-tag converged]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
MODEL_DIR = HERE.parents[1] / "modeling" / "mentalist_cg"
sys.path.insert(0, str(MODEL_DIR))
import commitment_model as cm  # noqa: E402
import fit_existing as fe  # noqa: E402

OUT = HERE / "figures"

# palette validated with the dataviz validator (light surface, all pairs pass)
BLUE, RED, GOLD = "#4A5A9C", "#C55353", "#D49A1F"
INK, MUTED, GRID = "#1F2328", "#5B6270", "#D9DCE1"
MARKERS = {cm.SVIW: "soviel ich weiß", cm.JA: "ja", cm.BEK: "bekanntlich"}
MARKER_COLOR = {cm.SVIW: BLUE, cm.JA: GOLD, cm.BEK: RED}
CONTROVERSY_COLOR = {"low": BLUE, "high": RED}

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 13,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": GRID,
    "grid.linewidth": 0.6,
    "legend.frameon": False,
})


def _mean_ci(x: pd.Series) -> tuple[float, float]:
    """Mean and 95% normal-approximation half-width."""
    return float(x.mean()), float(1.96 * x.std(ddof=1) / np.sqrt(len(x)))


def comprehension(data: fe.Data) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6), sharey=False)
    order = [cm.SVIW, cm.JA, cm.BEK]
    for ax, (col, label) in zip(axes, (("y_goal", "Inferred goal strength"), ("y_adopt", "Adoption likelihood"))):
        for k, pc in enumerate(("low", "high")):
            sub = data.comp[data.comp.pc_prag == pc]
            stats = [_mean_ci(100 * sub.loc[sub.utt == u, col]) for u in order]
            xs = np.arange(len(order)) + (k - 0.5) * 0.24
            ax.errorbar(xs, [m for m, _ in stats], yerr=[h for _, h in stats], fmt="o", ms=7,
                        color=CONTROVERSY_COLOR[pc], capsize=3, lw=1.8, label=f"{pc} controversy")
        ax.set_xticks(range(len(order)), [MARKERS[u] for u in order], color=INK)
        ax.set_title(label, loc="left", fontsize=13, color=INK, fontweight="bold")
        ax.set_ylabel("mean rating (0–100)" if ax is axes[0] else "")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2, fontsize=12,
               bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(OUT / "fig_comprehension.pdf", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def production(data: fe.Data) -> None:
    prod = data.prod
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.5), sharey=True)
    for ax, pc in zip(axes, ("low", "high")):
        sub = prod[prod.pc_prag == pc]
        for u in (cm.SVIW, cm.JA, cm.BEK):
            ys = [100 * (sub[sub.goal == g].utt == u).mean() for g in ("low", "high")]
            ax.plot([0, 1], ys, "-o", color=MARKER_COLOR[u], lw=2, ms=7, label=MARKERS[u])
            ax.annotate(MARKERS[u], (1, ys[1]), xytext=(8, 0), textcoords="offset points",
                        va="center", fontsize=12, color=INK)
        ax.set_xticks([0, 1], ["low goal", "high goal"], color=INK)
        ax.set_xlim(-0.15, 1.9)
        ax.set_title(f"{pc} controversy", loc="left", fontsize=13, color=INK, fontweight="bold")
    axes[0].set_ylabel("% of choices")
    axes[0].set_ylim(0, 60)
    fig.tight_layout()
    fig.savefig(OUT / "fig_production.pdf", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def cross_validation(tag: str) -> None:
    path = MODEL_DIR / "results" / "fit_existing" / tag / "cv_summary.csv" if tag else \
        MODEL_DIR / "results" / "fit_existing" / "cv_summary.csv"
    cv = pd.read_csv(path).set_index("theory")
    base = cv.loc["cell_means", "total"]
    rows = [("mentalist", True), ("inclusive", True), ("box", False), ("commitment", False)]
    fig, ax = plt.subplots(figsize=(7.2, 1.9))
    for i, (t, infers) in enumerate(rows):
        d = cv.loc[t, "total"] - base
        ax.barh(i, d, height=0.55, color=BLUE if infers else "#9AA3B5")
        ax.annotate(f"{d:+.1f}", (d, i), xytext=(5, 0), textcoords="offset points",
                    va="center", fontsize=12, color=INK)
    ax.set_yticks(range(len(rows)), [t for t, _ in rows], color=INK)
    ax.invert_yaxis()
    ax.axvline(0, color=MUTED, lw=1)
    ax.set_xlabel("held-out log-likelihood gain over cell means")
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    ax.set_xlim(0, max(cv.loc[[t for t, _ in rows], "total"] - base) * 1.18)
    fig.tight_layout()
    fig.savefig(OUT / "fig_cv.pdf", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def blame_prediction() -> None:
    pred = pd.read_csv(MODEL_DIR / "results" / "design_analysis" / "new_design_predictions.csv")
    pred = pred[(pred.relation == "stranger") & (pred.held == 0)]
    order = [cm.BARE, cm.JA, cm.BEK, cm.SVIW]
    names = {cm.BARE: "bare", cm.JA: "ja", cm.BEK: "bekanntlich", cm.SVIW: "soviel ich weiß"}
    fig, ax = plt.subplots(figsize=(7.2, 2.1))
    for k, (theory, color, label) in enumerate((("mentalist", "#9AA3B5", "mentalist (belief only)"),
                                                 ("inclusive", BLUE, "inclusive (belief + commitment)"))):
        ys = [100 * pred[(pred.theory == theory) & (pred.utt == u)].mu_blame.iloc[0] for u in order]
        xs = np.arange(len(order)) + (k - 0.5) * 0.36
        ax.bar(xs, ys, width=0.34, color=color, label=label)
    ax.set_xticks(range(len(order)), [names[u] for u in order], color=INK)
    ax.set_ylabel("blame (0–100)")
    ax.set_ylim(0, 100)
    ax.legend(loc="lower center", fontsize=12, ncol=2, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout()
    fig.savefig(OUT / "fig_blame.pdf", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cv-tag", default="", help="subfolder of results/fit_existing with cv_summary.csv")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    data = fe.load_data()
    comprehension(data)
    production(data)
    cross_validation(args.cv_tag)
    blame_prediction()


if __name__ == "__main__":
    main()
