"""One-figure prototype predictions: each intuition needs one component of the model.

Rows are intuitions, stated as contrasts in P(ja). Columns are the full model and four lesions.
Circle area shows the predicted contrast; an empty ring means the lesioned model predicts no contrast.
Writes figures/fig_components.svg.
"""
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from tree_model import choice

plt.rcParams.update({"font.family": "Helvetica Neue", "svg.fonttype": "none"})
RED, BLUE, GREY = "#8B0000", "#14286E", "#BBBBBB"


def p_ja(pi=0.6, b_s=0.8, q=0.8, e=0.5, m=0, ss=True, kg=10):
    return choice(pi, kg, b_s, q, e, m, self_sampling=ss)["ja"]


def contrasts(no_comm=False, no_ev=False, no_ss=False, no_mem=False):
    pi = (lambda x: 0.6) if no_comm else (lambda x: x)
    mm = (lambda x: 0) if no_ev else (lambda x: x)
    qq = (lambda x: 0.9) if no_mem else (lambda x: x)
    ss = not no_ss

    def leak(q, m):
        return p_ja(b_s=0.95, q=q, m=m, ss=ss) - p_ja(b_s=0.6, q=q, m=m, ss=ss)

    def ally(kg, qq):
        return p_ja(b_s=0.95, q=qq(0.9), kg=kg, ss=ss) - p_ja(b_s=0.95, q=qq(0.1), kg=kg, ss=ss)

    return [
        p_ja(pi=pi(0.85), q=0.5, ss=ss) - p_ja(pi=pi(0.4), q=0.5, ss=ss),
        p_ja(e=0.5, m=mm(0), ss=ss) - p_ja(e=0.2, m=mm(4), ss=ss),
        leak(qq(0.9), 0),
        ally(2, qq) - ally(50, qq),
        leak(qq(0.9), 0) - leak(qq(0.9), mm(25)),
    ]


ROWS = [
    "more ja when the community accepts p",
    "less ja after the listener said not-p (3b)",
    "more ja from a confident speaker to a stranger",
    "on a controversial p, more ja to a presumed ally",
    "with a known listener, own certainty stops mattering",
]
COLS = [
    ("full\nmodel", {}),
    ("no\ncommunity", {"no_comm": True}),
    ("no\nevidence", {"no_ev": True}),
    ("no self-\nsampling", {"no_ss": True}),
    ("no\nmembership", {"no_mem": True}),
]

values = [contrasts(**kw) for _, kw in COLS]
vmax = max(max(v) for v in values)

fig, ax = plt.subplots(figsize=(12.5, 3.9))
for j, (_, _) in enumerate(COLS):
    for i in range(len(ROWS)):
        v = values[j][i]
        y = len(ROWS) - 1 - i
        if v > 0.01:
            ax.scatter(j, y, s=1500 * v / vmax, color=RED if j == 0 else BLUE, zorder=3)
        else:
            ax.scatter(j, y, s=300, facecolor="none", edgecolor=GREY, linewidth=2, zorder=3)
ax.axvspan(-0.5, 0.5, color=RED, alpha=0.06, zorder=0)
ax.set_xticks(range(len(COLS)))
ax.set_xticklabels([c for c, _ in COLS], fontsize=18)
ax.xaxis.tick_top()
ax.set_yticks(range(len(ROWS)))
ax.set_yticklabels(ROWS[::-1], fontsize=18)
ax.set_xlim(-0.5, len(COLS) - 0.5)
ax.set_ylim(-0.6, len(ROWS) - 0.4)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
fig.tight_layout()
fig.savefig("figures/fig_components.svg")
for (c, _), v in zip(COLS, values):
    print(c.replace("\n", " "), [round(x, 2) for x in v])
