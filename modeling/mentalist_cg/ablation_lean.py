"""The lean core on the full phenomenon suite. Writes results/ablation_lean.csv.

Design and declared check: writing/proposal-poster/research/lean_core_2026-11-28.md (written before
this run). Reference: commitment_v4 with Zimmermann's condition ('doubt'), with and without the
alignment term, on the same 100 draws (seed 3). Lean variants: the four common-ground models of
ablation_v46 plus the container baseline, and the cg and expressive lexicons on the inclusive model.

Declared: phenomena other than P6 and P7 stay within 10 points of v4 'doubt'; P6 and P7 fail;
C5 and P9b uncertain. The §7 division of labour (commitments carry R5, P2, P3, A1, A2, E3; graded
belief carries C5) is rechecked; if it does not hold the poster's main result narrows.

Draw mapping: the lean parameters take the v4 draw's values; cost_marker takes cost_ja (bare costs
0); claim strength, public weight and goal concentration are fixed. P6 at equal cost sets
cost_marker = 0. P7 needs the presumption inference the lean core removed and scores 0.
"""

from __future__ import annotations

import csv
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np

import ablation_v43 as ab
import commitment_v4 as v4
import lean_core as lc
import phenomena_v4 as ph4
import phenomena_v43 as ph
import public_record as pr

N, SEED = 100, 3
OUT = Path(__file__).parent / "results" / "ablation_lean.csv"
V4_DOUBT = {"evidence_sharpens": True, "presumption": "acceptance", "ja_condition": "doubt"}
REFERENCE = {"v4_doubt": V4_DOUBT, "v4_doubt_no_align": {**V4_DOUBT, "cg_alignment": 0.0}}
NO_BELIEF, NO_COMMIT = {"hearer_model": "record"}, {"accountability": False}
LEAN = {
    "inclusive": {},
    "mentalist": NO_COMMIT,
    "normative": NO_BELIEF,
    "neither": {**NO_BELIEF, **NO_COMMIT},
    "container": {**NO_BELIEF, **NO_COMMIT, "standing": False, "infer_speaker": False},
    "lex_cg": {"ja_condition": "cg"},
    "lex_expressive": {"ja_condition": "expressive"},
}


def to_lean(p: v4.Params) -> lc.Params:
    return lc.Params(
        alpha=p.alpha, response_alpha=p.response_alpha, kappa=p.kappa, disputability=p.disputability,
        challenge_cost=p.challenge_cost, response_cost=p.response_cost, cost_marker=p.cost_ja,
        goal_mean=p.goal_mean,
    )


def lean_redundancy(p: lc.Params) -> float:
    """P6 at equal cost: ja beats bare for a speaker who takes L to know p."""
    s = lc.speaker(replace(p, cost_marker=0.0), ph.KNOWS)[:, ph4.HIGH, :, -1].mean(axis=1)
    return float(s[lc.JA] - s[lc.BARE])


def lean_suite() -> tuple[ph4.Phenomenon, ...]:
    override = {"P6": lean_redundancy, "P7": lambda p: 0.0}
    return tuple(replace(q, margin=override.get(q.uid, q.margin)) for q in ph.PHENOMENA)


def run_lean(draws: list[v4.Params]) -> dict[str, dict[str, float]]:
    for module in (ph4, ph, pr):
        module.v4 = lc  # the suite reads the model through this name
    suite, out = lean_suite(), {}
    for name, switches in LEAN.items():
        hits = {q.uid: 0 for q in suite}
        for d in draws:
            p = replace(to_lean(d), **switches)
            for q in suite:
                hits[q.uid] += q.margin(p) > ph4.TOL
        out[name] = {uid: h / len(draws) for uid, h in hits.items()}
        logging.info("lean %s done", name)
    return out


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ab.VARIANTS = REFERENCE
    res = ab.run(N, SEED)
    rng = np.random.default_rng(SEED)
    draws = [ph.sample_params(rng) for _ in range(N)]
    res.update(run_lean(draws))
    cols = list(res)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["uid", "name", *cols])
        for q in ph.PHENOMENA:
            w.writerow([q.uid, q.name, *(f"{res[c][q.uid]:.2f}" for c in cols)])
    logging.info("uid  " + " ".join(f"{c[:12]:>12}" for c in cols))
    for q in ph.PHENOMENA:
        logging.info(f"{q.uid:4} " + " ".join(f"{res[c][q.uid]:12.0%}" for c in cols))


if __name__ == "__main__":
    main()
