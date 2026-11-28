"""Scratch OED for Route B: which design cell best separates two ja theories?

Utility of a cell = Jensen-Shannon divergence between the two theories' prior-predictive
response distributions (accept / Nein / Woher), marginalised over the broad parameter prior
of phenomena_v4.sample_params. Production cells use P(ja | ja or bare) as a Bernoulli.
"""
from __future__ import annotations

import itertools
import sys
from dataclasses import replace

import numpy as np

import theory_space as ts
from theory_space import v4, ph

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
rng = np.random.default_rng(11)
draws = [ph.sample_params(rng) for _ in range(N)]
THEORIES = ["T1", "T2", "T3", "T5", "T6"]
D = (0.05, 0.3, 0.6, 0.9)
HEARER = {"disbeliever": 1, "new": 4, "believer": 8}
ACCESS = {"hidden": 0.1, "perceivable": 0.9}
NEG = {"neutral": 0.0, "notp_on_table": 1.0}


def js(p, q):
    p, q = np.clip(p, 1e-9, 1), np.clip(q, 1e-9, 1)
    m = (p + q) / 2
    return float(0.5 * (p * np.log(p / m)).sum() + 0.5 * (q * np.log(q / m)).sum())


def response_pred(theory, d, xh, acc, neg, utt=v4.JA):
    ts.THEORY["ja"] = theory
    ctx = ts.ActiveContext(local_mean=0.6, acceptance=0.75, access=acc, neg_active=neg)
    return np.mean([v4.response_policy(replace(p, disputability=d), ctx, utt, xh) for p in draws], axis=0)


def production_pred(theory, d, o, neg, fam=20.0):
    ts.THEORY["ja"] = theory
    ctx = ts.ActiveContext(local_mean=0.6, acceptance=0.75, familiarity=fam, neg_active=neg)
    vals = [ts.ja_share_vs_bare(replace(p, disputability=d), ctx, ts.HIGH, o) for p in draws]
    m = float(np.mean(vals))
    return np.array([m, 1 - m])


rows = []
preds = {}
for t in THEORIES:
    for d, (hn, xh), (an, acc), (nn, neg) in itertools.product(D, HEARER.items(), ACCESS.items(), NEG.items()):
        preds[(t, "resp", d, hn, an, nn)] = response_pred(t, d, xh, acc, neg)
    for d, (hn, xh), (nn, neg) in itertools.product(D, HEARER.items(), NEG.items()):
        preds[(t, "prod", d, hn, "-", nn)] = production_pred(t, d, xh, neg)
    print("done", t, flush=True)

cells = sorted({k[1:] for k in preds})
pairs = list(itertools.combinations(THEORIES, 2))
import csv
with open("oed_cells.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["measure", "d", "hearer", "access", "neg", *[f"{a}-{b}" for a, b in pairs],
                *[f"{t}_pred" for t in THEORIES]])
    for c in cells:
        w.writerow([*c, *[f"{js(preds[(a, *c)], preds[(b, *c)]):.4f}" for a, b in pairs],
                    *["/".join(f"{x:.2f}" for x in preds[(t, *c)]) for t in THEORIES]])
for a, b in pairs:
    best = sorted(cells, key=lambda c: -js(preds[(a, *c)], preds[(b, *c)]))[:3]
    print(f"{a}-{b}:", "; ".join(f"{c} JS={js(preds[(a, *c)], preds[(b, *c)]):.3f} "
                                  f"[{a}:{'/'.join(f'{x:.2f}' for x in preds[(a, *c)])} {b}:{'/'.join(f'{x:.2f}' for x in preds[(b, *c)])}]" for c in best))
