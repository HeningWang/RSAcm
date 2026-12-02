"""Prototype predictions (tree_model.py): own-belief leakage by listener type, and the listener's last move."""
from pathlib import Path
import matplotlib.pyplot as plt
from tree_model import choice

OUT = Path(__file__).parent / "figures" / "fig_result.svg"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif",
                     "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 15})
TYPES = [("stranger, presumed in-group", 0.9, 0.5, 0, "#8B0000"), ("stranger, presumed out-group", 0.1, 0.5, 0, "#7A86B8"),
         ("known listener", 0.5, 0.5, 25, "#102064")]
fig, axes = plt.subplots(1, 2, figsize=(12, 3.9), gridspec_kw=dict(width_ratios=[1.35, 1]))
ax = axes[0]
for lab, q, e, m, col in TYPES:
    ax.plot([0, 1], [choice(0.6, 10, b, q, e, m)["ja"] for b in (0.6, 0.95)], "-o", color=col, lw=3, ms=10, label=lab)
ax.plot([0, 1], [choice(0.6, 10, b, 0.9, 0.5, 0, self_sampling=False)["ja"] for b in (0.6, 0.95)], ":", color="#8B0000", lw=2)
ax.text(1.03, 0.30, "without\nself-sampling", fontsize=11, color="#8B0000", va="center")
ax.set_xticks([0, 1], ["speaker\nfairly sure of p", "speaker\nvery sure of p"]); ax.set_ylabel("P(ja)")
ax.set_title("Speaker's certainty and the use of ja, by listener", fontsize=15, fontweight="bold")
ax.legend(frameon=False, fontsize=12, loc="upper left")
ax = axes[1]
ax.plot([0, 1], [choice(0.6, 10, 0.8, 0.8, 0.5, 0)["ja"], choice(0.6, 10, 0.8, 0.8, 0.2, 4)["ja"]], "-o", color="#102064", lw=3, ms=10)
ax.set_xticks([0, 1], ["listener\nasked", "listener\nsaid not-p"])
ax.set_title("Listener's last move and the use of ja", fontsize=15, fontweight="bold")
for a in axes:
    a.set_ylim(0, 0.8); a.set_xlim(-0.3, 1.45); a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(OUT)
