"""Plot results/maps.csv as one heat map per account and listener context, items overlaid.

Colour: r = S(ja) / (S(ja) + S(bare)), averaged over sampled reasoning parameters.
Writes results/maps.png.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
ACCOUNTS = {"acceptance": "commitment we test", "doubt": "no reason to doubt\n(Lindner; Zimmermann)",
            "cg": "p in common ground\n(Kaufmann & Kaufmann)", "expressive": "use-condition\n(Döring; Gutzmann)"}
CONTEXTS = {"open": "listener has said nothing", "denied": "listener has asserted not-p"}
SHORT = {"kk_hingehen": "K&K", "berlin": "Berlin", "viesel_cedrick": "Cedrick", "doering_yoga": "Yoga",
         "grosz_mate": "Mate", "vaccines": "Vaccines", "smoking": "Smoking", "red_wine": "Wine",
         "zimmermann_daughter": "Daughter", "alt_coffee": "Coffee", "alt_homeoffice": "Home office",
         "alt_organic": "Organic", "rhein_elbe": "Rhein"}


def main() -> None:
    rows = list(csv.DictReader(open(HERE / "results/maps.csv")))
    items = list(csv.DictReader(open(HERE / "results/ratings_prepilot_session.csv")))
    grid = sorted({float(r["known"]) for r in rows})
    vmax = max(float(r["r_mean"]) for r in rows)
    fig, axes = plt.subplots(2, 4, figsize=(15, 7.4), sharex=True, sharey=True, constrained_layout=True)
    for i, ctx in enumerate(CONTEXTS):
        for j, acc in enumerate(ACCOUNTS):
            ax = axes[i, j]
            z = np.zeros((len(grid), len(grid)))
            for r in rows:
                if r["account"] == acc and r["context"] == ctx:
                    z[grid.index(float(r["disputability"])), grid.index(float(r["known"]))] = float(r["r_mean"])
            im = ax.imshow(z, origin="lower", extent=(0, 1, 0, 1), vmin=0, vmax=vmax, cmap="viridis", aspect="auto",
                           interpolation="bilinear")
            for it in items:
                x, y = float(it["known"]), float(it["disputability"])
                ax.plot(x, y, "o", ms=5, mfc="white", mec="black", mew=0.8)
                ax.annotate(SHORT.get(it["id"], it["id"]), (x, y), xytext=(4, 3), textcoords="offset points",
                            fontsize=7, color="white")
            if i == 0:
                ax.set_title(ACCOUNTS[acc], fontsize=10)
            if j == 0:
                ax.set_ylabel(f"{CONTEXTS[ctx]}\n\ndisputability d")
            if i == 1:
                ax.set_xlabel("known (listener has own evidence)")
    fig.colorbar(im, ax=axes, shrink=0.8, label="ja / (ja + bare), confident speaker")
    fig.savefig(HERE / "results/maps.png", dpi=160)


if __name__ == "__main__":
    main()
