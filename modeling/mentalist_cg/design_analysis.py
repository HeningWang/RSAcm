"""C10: can a new experiment separate the CG theories that the existing data cannot?

Uses each theory's full-data fit (results/fit_existing/full_fits.json) as its generating
model. For a candidate design it simulates participants from each theory and scores the
simulated data under every theory's fitted parameters (no refitting), which gives a
model-recovery matrix: how often the generating theory has the highest likelihood.

Designs:
  existing   the current conditions (marker ja/bek/sviw x local consensus; ratings + production)
  new        marker (null, bare, ja, bek, sviw) x hearer knowledge (new, known)
             x speaker source (stranger, informed); measures: adoption, goal, response choice,
             blame after p is revealed false

Usage: python design_analysis.py [--participants 80] [--sims 200]
"""

from __future__ import annotations

import argparse
import json
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import betaln, expit, logit

import commitment_model as cm
import fit_existing as fe

OUT = Path(__file__).parent / "results" / "design_analysis"
NEW_MARKERS = (cm.NULL, cm.BARE, cm.JA, cm.BEK, cm.SVIW)
TEST_MARKERS = (cm.BARE, cm.JA, cm.BEK, cm.SVIW)  # null carries no content to rate or reject
MEAN_ACCEPTANCE = 0.75  # typical public acceptance of the normed items


def load_fits() -> dict[str, tuple[cm.Params, dict[str, float]]]:
    raw = json.loads((fe.OUT / "full_fits.json").read_text())
    return {t: fe.unpack(np.array(r["theta"]), t) for t, r in raw.items()}


def _mu(link: dict[str, float], measure: str, q: float) -> float:
    q = float(np.clip(q, 1e-4, 1 - 1e-4))
    return float(np.clip(expit(link[f"{measure}_a"] + np.exp(link[f"{measure}_logb"]) * logit(q)), 1e-4, 1 - 1e-4))


def new_design_cells(params: cm.Params, link: dict[str, float]) -> list[dict[str, object]]:
    """Predicted distributions per cell of the new design (one theory)."""
    s = replace(params, truth_baseline=MEAN_ACCEPTANCE, consensus_mean=0.6, alternatives=NEW_MARKERS)
    cells = []
    for relation in cm.RELATIONS:
        s1_all = cm.speaker(s)
        for held in (0, 1):
            for utt in TEST_MARKERS:
                summ = cm.summarize(cm.pragmatic_listener(s, relation, utt, held, s1_all), s)
                blame = cm.blame_after_falsification(s, relation, utt, held) if held == 0 else np.nan
                cells.append({
                    "relation": relation,
                    "held": held,
                    "utt": utt,
                    "mu_adopt": _mu(link, "adopt", summ["P(p)"]),
                    "mu_goal": _mu(link, "goal", 1 - summ["P(sincere)"]),
                    "mu_blame": _mu(link, "adopt", blame) if held == 0 else np.nan,
                    "responses": cm.response_policy(s, relation, utt, held),
                })
    return cells


def _beta_ll(y: np.ndarray, mu: float, phi: float) -> np.ndarray:
    a, b = mu * phi, (1 - mu) * phi
    return (a - 1) * np.log(y) + (b - 1) * np.log(1 - y) - betaln(a, b)


MEASURES = ("ratings", "responses", "blame")


def simulate_and_score(
    fits: dict[str, tuple[cm.Params, dict[str, float]]],
    n_part: int,
    n_sims: int,
    seed: int,
    measures: tuple[str, ...] = MEASURES,
) -> pd.DataFrame:
    """Recovery for the new design: each simulated participant sees every cell once."""
    rng = np.random.default_rng(seed)
    preds = {t: new_design_cells(p, l) for t, (p, l) in fits.items()}
    phis = {t: (np.exp(l["adopt_logphi"]), np.exp(l["goal_logphi"])) for t, (_, l) in fits.items()}
    rows = []
    for gen in fits:
        for sim in range(n_sims):
            ll = {t: 0.0 for t in fits}
            for i, cell in enumerate(preds[gen]):
                pa, pg = phis[gen]
                ya = np.clip(rng.beta(cell["mu_adopt"] * pa, (1 - cell["mu_adopt"]) * pa, n_part), 0.005, 0.995)
                yg = np.clip(rng.beta(cell["mu_goal"] * pg, (1 - cell["mu_goal"]) * pg, n_part), 0.005, 0.995)
                resp = rng.choice(len(cm.RESPONSES), n_part, p=cell["responses"])
                yb = None
                if not np.isnan(cell["mu_blame"]):
                    yb = np.clip(rng.beta(cell["mu_blame"] * pa, (1 - cell["mu_blame"]) * pa, n_part), 0.005, 0.995)
                for t in fits:
                    c, (ta, tg) = preds[t][i], phis[t]
                    if "ratings" in measures:
                        ll[t] += _beta_ll(ya, c["mu_adopt"], ta).sum() + _beta_ll(yg, c["mu_goal"], tg).sum()
                    if "responses" in measures:
                        ll[t] += np.log(np.clip(c["responses"][resp], 1e-9, 1)).sum()
                    if yb is not None and "blame" in measures:
                        ll[t] += _beta_ll(yb, c["mu_blame"], ta).sum()
            best = max(ll, key=ll.get)
            rows.append({"generator": gen, "sim": sim, "winner": best, **{f"ll_{t}": v for t, v in ll.items()}})
    return pd.DataFrame(rows)


def existing_design_recovery(
    fits: dict[str, tuple[cm.Params, dict[str, float]]], n_sims: int, seed: int
) -> pd.DataFrame:
    """Recovery for the existing design, simulating data of the same size and structure."""
    rng = np.random.default_rng(seed)
    data = fe.load_data()
    rows = []
    for gen, (gp, gl) in fits.items():
        for sim in range(n_sims):
            comp, prod = data.comp.copy(), data.prod.copy()
            for (topic, pc), idx in comp.groupby(["topic", "pc_prag"]).groups.items():
                q = fe.comprehension_quantities(gp, data.acceptance[topic], pc)
                for j in idx:
                    qa, qg = q[comp.at[j, "utt"]]
                    for col, measure, val in (("y_adopt", "adopt", qa), ("y_goal", "goal", qg)):
                        mu, phi = _mu(gl, measure, val), np.exp(gl[f"{measure}_logphi"])
                        comp.at[j, col] = np.clip(rng.beta(mu * phi, (1 - mu) * phi), 0.005, 0.995)
            for (topic, pc), idx in prod.groupby(["topic", "pc_prag"]).groups.items():
                probs = fe.production_probs(gp, data.acceptance[topic], pc)
                for j in idx:
                    p = probs[prod.at[j, "goal"]]
                    prod.at[j, "utt"] = fe.PRODUCTION_ALTERNATIVES[rng.choice(3, p=p / p.sum())]
            ll = {}
            for t, (tp, tl) in fits.items():
                theta = np.array(json.loads((fe.OUT / "full_fits.json").read_text())[t]["theta"])
                ll[t] = sum(fe.loglik_terms(theta, t, data, comp, prod).values())
            rows.append({"generator": gen, "sim": sim, "winner": max(ll, key=ll.get), **{f"ll_{t}": v for t, v in ll.items()}})
    return pd.DataFrame(rows)


def recovery_matrix(df: pd.DataFrame) -> pd.DataFrame:
    return pd.crosstab(df.generator, df.winner, normalize="index").round(2)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ap = argparse.ArgumentParser()
    ap.add_argument("--participants", type=int, default=80)
    ap.add_argument("--sims", type=int, default=200)
    ap.add_argument("--existing-sims", type=int, default=20)
    ap.add_argument("--seed", type=int, default=3)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    fits = load_fits()
    cells = pd.DataFrame([{"theory": t, **{k: v for k, v in c.items() if k != "responses"},
                           **{f"p_{r}": float(c["responses"][i]) for i, r in enumerate(cm.RESPONSES)}}
                          for t, (p, l) in fits.items() for c in new_design_cells(p, l)])
    cells.to_csv(OUT / "new_design_predictions.csv", index=False)
    new = simulate_and_score(fits, args.participants, args.sims, args.seed)
    new.to_csv(OUT / "recovery_new.csv", index=False)
    logging.info("new design recovery (rows: generator, cols: winner)\n%s", recovery_matrix(new))
    ablations = []
    for measures in (("ratings",), ("responses",), ("blame",), ("ratings", "responses")):
        for n in (20, args.participants):
            sub = simulate_and_score(fits, n, args.sims, args.seed, measures)
            pair = sub[sub.generator.isin(["mentalist", "inclusive"])]
            acc = float((pair.generator == pair.winner).mean())
            ablations.append({"measures": "+".join(measures), "participants": n, "mentalist_vs_inclusive_correct": round(acc, 3),
                              "all_correct": round(float((sub.generator == sub.winner).mean()), 3)})
    abl = pd.DataFrame(ablations)
    abl.to_csv(OUT / "recovery_ablation.csv", index=False)
    logging.info("measure ablation\n%s", abl)
    old = existing_design_recovery(fits, args.existing_sims, args.seed)
    old.to_csv(OUT / "recovery_existing.csv", index=False)
    logging.info("existing design recovery\n%s", recovery_matrix(old))
    recovery_matrix(new).to_csv(OUT / "recovery_matrix_new.csv")
    recovery_matrix(old).to_csv(OUT / "recovery_matrix_existing.csv")


if __name__ == "__main__":
    main()
