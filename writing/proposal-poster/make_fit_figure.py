"""Fit to Wang, Guo & Franke (2026): production model comparison (bayes_v3.py) and comprehension predicted
from the production parameters alone (pragmatic listener over the tree-model speaker)."""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from tree_model import surprisal_ja, surprisal_bek

A = Path("/Users/heningwang/Documents/GitHub/Dissertation/agent/projects/RSAcm/artifact/le2026_fit_2026-11-30")
D = Path("/Users/heningwang/Documents/GitHub/RSAcm/data")
OUT = Path(__file__).parent / "figures" / "fig_fit.svg"
TH = json.load(open(A / "v3_tree_medians.json"))
cmp = pd.read_csv(A / "bayes_v3_loo.csv", index_col=0)
norm = pd.read_csv(D / "norming_exp.csv").groupby("topic").pc_prop_rating.mean() / 100
M = ["ja", "bekanntlich", "soviel ich weiß"]; BS = np.linspace(0.5, 0.95, 10)


def S(pi, ng, g, bs, ss):
    U = np.array([g - TH["alpha"] * surprisal_ja(pi, ng, bs if ss else None, 0.8, 0.5, 0),
                  g - TH["alpha"] * surprisal_bek(pi, ng) + TH["b_bek"], TH["h"]])
    z = TH["lam"] * U; p = np.exp(z - z.max()); return p / p.sum()


comp = pd.read_csv(D / "comprehension_exp.csv"); comp = comp[comp.is_critical.astype(str).isin(["True", "true", "1"])]
obs = comp.groupby(["pc_prag", "marker"])[["inferred_goal_strength", "adoption_likelihood"]].mean()
res = {}
for ss in (True, False):
    rows = []
    for pc, lng in (("low", TH["lng_agree"]), ("high", TH["lng_div"])):
        for mi, m in enumerate(M):
            ph, eb = [], []
            for t in norm.index:
                Am = np.array([[S(norm[t], float(np.exp(lng)), g, b, ss)[mi] for b in BS] for g in (TH["g_lo"], TH["g_hi"])]); Am /= Am.sum()
                ph.append(Am[1].sum()); eb.append((Am.sum(0) * BS).sum())
            rows.append(dict(pc=pc, marker=m, p_hi=np.mean(ph), e_bs=np.mean(eb), interest=obs.loc[(pc, m)].iloc[0], adopt=obs.loc[(pc, m)].iloc[1]))
    res[ss] = pd.DataFrame(rows)
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 14})
BLUE, RED, LIGHT, GRAY = "#102064", "#8B0000", "#7A86B8", "#9A9A9A"
MK = {"ja": ("o", RED), "bekanntlich": ("s", BLUE), "soviel ich weiß": ("^", GRAY)}
fig = plt.figure(figsize=(13, 5.0)); gs = GridSpec(1, 3, width_ratios=[1.3, 1, 1], wspace=0.42, figure=fig)
ax = fig.add_subplot(gs[0])
names = {"tree": "full model", "linear": "linear baseline", "tree_no_self": "no self-sampling", "no_bet": "no gain/cost"}
order = ["tree", "linear", "tree_no_self", "no_bet"]; y = np.arange(len(order))[::-1]
for yi, k in zip(y, order):
    d, se = -cmp.loc[k, "elpd_diff"], cmp.loc[k, "dse"]
    col = BLUE if k == "tree" else GRAY if k == "linear" else (RED if d + 2 * se < 0 else LIGHT)
    ax.errorbar(d, yi, xerr=2 * se, fmt="s" if k == "linear" else "o", ms=10, color=col, ecolor=col, elinewidth=2.5, capsize=4)
ax.axvline(0, color="#1F2328", lw=1, ls="--"); ax.set_yticks(y, [names[k] for k in order]); ax.set_xlim(-24, 6)
ax.set_xlabel("ΔELPD (LOO), ± 2 SE"); ax.set_title("Production (fitted)", fontsize=16, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
t1, t0 = res[True], res[False]
def scat(ax, x, yc, xl, yl, title):
    for _, r in t1.iterrows():
        m, col = MK[r.marker]; ax.plot(r[x], r[yc], m, color=col, ms=11, mfc=col if r.pc == "low" else "white", mew=2)
    ax.set_xlabel(xl); ax.set_ylabel(yl); ax.set_title(title, fontsize=15, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
ri = np.corrcoef(t1.p_hi, t1.interest)[0, 1]; r1 = np.corrcoef(t1.e_bs, t1.adopt)[0, 1]; r0 = np.corrcoef(t0.e_bs, t0.adopt)[0, 1]
scat(fig.add_subplot(gs[1]), "p_hi", "interest", "model: P(high interest)", "data: inferred interest", f"Comprehension (predicted)\ninterest   r = {ri:.2f}")
scat(fig.add_subplot(gs[2]), "e_bs", "adopt", "model: inferred speaker belief", "data: adoption", f"Comprehension (predicted)\nadoption   r = {r1:.2f}")
fig.text(0.86, 0.73, f"without self-sampling:\nr = {r0:.2f}", fontsize=12, color=RED, ha="center")
h = [Line2D([], [], marker=MK[k][0], color=MK[k][1], ls="none", ms=10, label=k) for k in MK] + \
    [Line2D([], [], marker="o", color="k", ls="none", ms=10, label="community agrees"), Line2D([], [], marker="o", color="k", mfc="white", ls="none", ms=10, label="divided")]
fig.legend(handles=h, loc="lower center", ncol=5, frameon=False, fontsize=13, bbox_to_anchor=(0.6, 0.0))
fig.subplots_adjust(bottom=0.27, top=0.84, left=0.12, right=0.98)
fig.savefig(OUT); print(round(ri, 2), round(r1, 2), round(r0, 2))
