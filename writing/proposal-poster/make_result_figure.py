"""Result figure in the style of Scontras & Tonhauser (2025, Fig. 7): the contrasts that create the tension.
Bars: full model. Markers: variants without one component. ja_cg_model.py, one prototype parameter setting."""
from pathlib import Path
import matplotlib.pyplot as plt
from ja_cg_model import FULL, dist, sc

OUT = Path(__file__).parent / "figures" / "fig_result.svg"
BLUE, RED, GRAY, INK = "#102064", "#8B0000", "#7A86B8", "#1F2328"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif",
                     "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 14})
MENT = {**FULL, "commitment": False}
NORM = {**FULL, "belief": False}
NOSELF = {**FULL, "self": False}

panels = [
    ("(2) news: loose, unless doubted", ["listener\nlikely agrees", "listener\ndoubts"],
     [sc(e=0.85, m=10), sc(e=0.25, m=10)], "ja",
     [("without public record", MENT, "D", GRAY), ("without belief estimate", NORM, "o", RED)]),
    ("(3) strict after an assertion", ["after\nquestion", "after\nassertion"],
     [sc(pi=0.5, n0=10.0), sc(pi=0.5, n0=10.0, said_not_p=1, e=0.3, m=4)], "ja",
     [("without public record", MENT, "D", GRAY), ("without belief estimate", NORM, "o", RED)]),
    ("subjective p: ja, not bekanntlich", ["ja", "bekanntlich"],
     [sc(pi=0.5, n0=1.0, b_s=0.9)] * 2, ["ja", "bek"],
     [("no self-sampling", NOSELF, "^", RED)]),
]

fig, axes = plt.subplots(1, 3, figsize=(12, 4.3), sharey=True)
for ax, (title, labels, scs, key, variants) in zip(axes, panels):
    keys = key if isinstance(key, list) else [key, key]
    full = [dist(s, FULL)[k] for s, k in zip(scs, keys)]
    ax.bar([0, 1], full, width=0.6, color=BLUE, label="full model")
    for name, comp, mk, col in variants:
        vals = [dist(s, comp)[k] for s, k in zip(scs, keys)]
        ax.plot([0, 1], vals, mk, color=col, ms=12, mec="white", mew=1.5, label=name, ls="none")
    ax.set_xticks([0, 1], labels, fontsize=13)
    ax.set_title(title, fontsize=14)
    ax.set_ylim(0, 1); ax.set_xlim(-0.6, 1.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=12, loc="upper right")
axes[0].set_ylabel("P(utterance)")
fig.tight_layout(); fig.savefig(OUT)
