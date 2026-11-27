"""C9: fit the four CG theories to the existing comprehension and production data.

Task mapping (task-derived, fixed before fitting):
  local consensus c      pc_prag low ("die meisten teilen ...") -> Beta prior with mean .8;
                         pc_prag high ("Meinungen gehen auseinander") -> mean .4
  public acceptance      norming ("allgemein anerkannt", 0-100) / 100 -> truth_baseline of the item
  comprehension          participant = hearer, interlocutor = stranger, hearer's own state
                         mixed over its prior; adoption <-> P(p), goal <-> P(strategic)
  production             participant = speaker who believes p; goal high <-> strategic type,
                         goal low <-> sincere; forced choice among ja / bek / sviw
Ratings use a Beta likelihood with an affine-logit link (intercept, positive slope, precision)
per measure. Scoring: 5-fold cross-validation with participants kept intact.

Usage: python fit_existing.py [--folds 5] [--restarts 2] [--workers 10] [--theories box mentalist ...]
"""

from __future__ import annotations

import argparse
import os
import json
import logging
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import betaln, expit, logit

import commitment_model as cm

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent / "results" / "fit_existing"
MARKERS = {"ja": cm.JA, "bekanntlich": cm.BEK, "soviel ich weiß": cm.SVIW}
COMPREHENSION_ALTERNATIVES = (cm.NULL, cm.BARE, cm.JA, cm.BEK, cm.SVIW)
PRODUCTION_ALTERNATIVES = (cm.JA, cm.BEK, cm.SVIW)
LOCAL_CONSENSUS = {"low": 0.8, "high": 0.4}  # pc_prag level -> mean of the prior over c
Y_CLIP = 0.005

# Free model parameters: name -> (transform, lower, upper) on the natural scale
MODEL_PARAMS: dict[str, tuple[str, float, float]] = {
    "alpha": ("log", 0.2, 15.0),
    "default_trust": ("logit", 0.5, 0.99),
    "rho_hedge": ("logit", 0.5, 0.99),
    "goal_sincere": ("log", 0.01, 5.0),
    "goal_strategic": ("log", 0.01, 8.0),
    "liability_sincere": ("log", 0.01, 10.0),
    "liability_strategic": ("log", 0.01, 10.0),
    "prior_sincere": ("logit", 0.05, 0.95),
    "detect_world": ("logit", 0.02, 0.98),
    "credence_weak": ("logit", 0.51, 0.95),
    "prior_weak_evidence": ("logit", 0.02, 0.98),
    "cost_bare": ("log", 0.001, 3.0),
    "cost_ja": ("log", 0.001, 3.0),
    "cost_bek": ("log", 0.001, 3.0),
    "cost_sviw": ("log", 0.001, 3.0),
}
LINK_PARAMS = ("adopt_a", "adopt_logb", "adopt_logphi", "goal_a", "goal_logb", "goal_logphi")


# ---------------------------------------------------------------- data


@dataclass(frozen=True)
class Data:
    comp: pd.DataFrame  # participant, topic, pc_prag, utt, y_adopt, y_goal
    prod: pd.DataFrame  # participant, topic, pc_prag, goal, utt
    acceptance: dict[str, float]  # topic -> public acceptance


def load_data() -> Data:
    norming = pd.read_csv(ROOT / "data" / "norming_exp.csv")
    acceptance = (norming.groupby("topic").pc_prop_rating.mean() / 100).to_dict()
    c = pd.read_csv(ROOT / "analysis" / "comprehension_exp" / "data" / "analysis_data.csv")
    comp = pd.DataFrame({
        "participant": "c" + c.submission_id.astype(str),
        "topic": c.topic,
        "pc_prag": c.pc_prag,
        "utt": c.marker.map(MARKERS),
        "y_adopt": (c.rating_adopt / 100).clip(Y_CLIP, 1 - Y_CLIP),
        "y_goal": (c.rating_g / 100).clip(Y_CLIP, 1 - Y_CLIP),
    })
    p = pd.read_csv(ROOT / "data" / "production_exp.csv")
    p = p[(p.is_training == False) & (p.is_filler == False)]  # noqa: E712 (pandas boolean columns)
    prod = pd.DataFrame({
        "participant": "p" + p.submission_id.astype(str),
        "topic": p.topic,
        "pc_prag": p.pc_prag,
        "goal": p.g,
        "utt": p.selected_marker.map(MARKERS),
    })
    for name, df in (("comprehension", comp), ("production", prod)):
        if df.isna().any().any():
            raise ValueError(f"{name} data contain unmapped values")
    return Data(comp.reset_index(drop=True), prod.reset_index(drop=True), acceptance)


# ---------------------------------------------------------------- parameters


def _to_unconstrained(name: str, value: float) -> float:
    kind, lo, hi = MODEL_PARAMS[name]
    z = (value - lo) / (hi - lo)
    return float(logit(np.clip(z, 1e-6, 1 - 1e-6)))


def _to_natural(name: str, u: float) -> float:
    _, lo, hi = MODEL_PARAMS[name]
    return float(lo + (hi - lo) * expit(u))


def parse_spec(spec: str) -> dict[str, object]:
    """'inclusive' | 'inclusive/weak' | 'inclusive/strong/2L': theory, ja lexicon, community levels."""
    parts = spec.split("/")
    return {
        "theory": parts[0],
        "ja_lexicon": parts[1] if len(parts) > 1 else "strong",
        "two_level": len(parts) > 2 and parts[2] == "2L",
    }


def unpack(theta: np.ndarray, spec: str) -> tuple[cm.Params, dict[str, float]]:
    names = list(MODEL_PARAMS)
    values = {n: _to_natural(n, theta[i]) for i, n in enumerate(names)}
    link = dict(zip(LINK_PARAMS, theta[len(names):]))
    return replace(cm.Params(), **parse_spec(spec), **values), link


def initial_theta(rng: np.random.Generator | None) -> np.ndarray:
    base = cm.Params()
    model = [_to_unconstrained(n, getattr(base, n)) for n in MODEL_PARAMS]
    link = [0.0, 0.0, np.log(5.0), 0.0, 0.0, np.log(5.0)]
    theta = np.array(model + link)
    if rng is not None:
        theta = theta + rng.normal(0, 0.7, theta.size)
    return theta


# ---------------------------------------------------------------- predictions


TWO_LEVEL_TRUTH_BASELINE = 0.2  # P(p) when both consensus levels are zero (two-level model)


def _setting(params: cm.Params, acceptance: float, pc_prag: str, alternatives: tuple[int, ...]) -> cm.Params:
    """Single-level: public acceptance enters as the item's truth baseline. Two-level: it is the
    prior mean of public acceptance c_P, which bek's consensus commitment is about."""
    common = {"consensus_mean": LOCAL_CONSENSUS[pc_prag], "alternatives": alternatives}
    if params.two_level:
        return replace(params, truth_baseline=TWO_LEVEL_TRUTH_BASELINE, public_mean=acceptance, **common)
    return replace(params, truth_baseline=acceptance, **common)


def comprehension_quantities(params: cm.Params, acceptance: float, pc_prag: str) -> dict[int, tuple[float, float]]:
    """Per marker: (P(p), P(strategic)) for a population of hearers mixed over their own state."""
    s = _setting(params, acceptance, pc_prag, COMPREHENSION_ALTERNATIVES)
    prior_h = cm.world_prior(s).sum(axis=(0, 1))  # P(h)
    s1_all = cm.speaker(s)
    out = {}
    for utt in MARKERS.values():
        adopt = goal = 0.0
        for h in (0, 1):
            summ = cm.summarize(cm.pragmatic_listener(s, "stranger", utt, h, s1_all), s)
            adopt += prior_h[h] * summ["P(p)"]
            goal += prior_h[h] * (1 - summ["P(sincere)"])
        out[utt] = (adopt, goal)
    return out


def production_probs(params: cm.Params, acceptance: float, pc_prag: str) -> dict[str, np.ndarray]:
    """P(marker | goal condition) over ja, bek, sviw for a speaker who believes p.

    The goal manipulation selects the strategic (high) or sincere (low) speaker type. A theory
    without speaker types (box) keeps one type and gives it the strategic goal and liability
    weights in the high-goal condition, so every theory can express the manipulation.
    """
    s = _setting(params, acceptance, pc_prag, PRODUCTION_ALTERNATIVES)
    typed = cm.theory_of(s).speaker_types
    out = {}
    for goal in ("low", "high"):
        tau = 1 if (goal == "high" and typed) else 0
        sg = s
        if goal == "high" and not typed:
            sg = replace(s, goal_sincere=s.goal_strategic, liability_sincere=s.liability_strategic)
        weights = cm.joint_prior(sg, "stranger").sum(axis=(0, 2))[:, :, :, tau]  # (C, b, k)
        weights[:, : cm.B_WEAK] = 0.0  # the participant argues for p
        weights = weights / weights.sum()
        s1 = cm.speaker(sg)[:, :, :, :, tau]  # (U, C, b, k)
        out[goal] = (s1 * weights[None]).sum(axis=(1, 2, 3))[list(PRODUCTION_ALTERNATIVES)]
    return out


def _beta_loglik(y: np.ndarray, mu: np.ndarray, phi: float) -> np.ndarray:
    a, b = mu * phi, (1 - mu) * phi
    return (a - 1) * np.log(y) + (b - 1) * np.log(1 - y) - betaln(a, b)


def loglik_terms(theta: np.ndarray, theory: str, data: Data, comp: pd.DataFrame, prod: pd.DataFrame) -> dict[str, float]:
    params, link = unpack(theta, theory)
    ll = {"adopt": 0.0, "goal": 0.0, "production": 0.0}
    for (topic, pc), grp in comp.groupby(["topic", "pc_prag"]):
        q = comprehension_quantities(params, data.acceptance[topic], pc)
        q_adopt = np.clip(np.array([q[u][0] for u in grp.utt]), 1e-4, 1 - 1e-4)
        q_goal = np.clip(np.array([q[u][1] for u in grp.utt]), 1e-4, 1 - 1e-4)
        mu_a = expit(link["adopt_a"] + np.exp(link["adopt_logb"]) * logit(q_adopt))
        mu_g = expit(link["goal_a"] + np.exp(link["goal_logb"]) * logit(q_goal))
        ll["adopt"] += _beta_loglik(grp.y_adopt.to_numpy(), np.clip(mu_a, 1e-4, 1 - 1e-4), np.exp(link["adopt_logphi"])).sum()
        ll["goal"] += _beta_loglik(grp.y_goal.to_numpy(), np.clip(mu_g, 1e-4, 1 - 1e-4), np.exp(link["goal_logphi"])).sum()
    for (topic, pc), grp in prod.groupby(["topic", "pc_prag"]):
        by_goal = production_probs(params, data.acceptance[topic], pc)
        for g, sub in grp.groupby("goal"):
            probs = np.clip(by_goal[g], 1e-9, 1)
            idx = [PRODUCTION_ALTERNATIVES.index(u) for u in sub.utt]
            ll["production"] += np.log(probs[idx]).sum()
    return ll


MAXITER = int(os.environ.get("FIT_MAXITER", "300"))  # L-BFGS-B iteration cap


def fit(theory: str, data: Data, comp: pd.DataFrame, prod: pd.DataFrame, restarts: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    best, best_val = None, np.inf
    for r in range(restarts):
        theta0 = initial_theta(None if r == 0 else rng)

        def objective(theta: np.ndarray) -> float:
            val = -sum(loglik_terms(theta, theory, data, comp, prod).values())
            return val if np.isfinite(val) else 1e12

        res = minimize(objective, theta0, method="L-BFGS-B", options={"maxiter": MAXITER})
        logging.info("  %s restart %d: -LL %.1f (%s)", theory, r, res.fun, res.message)
        if res.fun < best_val:
            best, best_val = res.x, res.fun
    return best


# ---------------------------------------------------------------- baselines


def baseline_terms(train_c: pd.DataFrame, train_p: pd.DataFrame, test_c: pd.DataFrame, test_p: pd.DataFrame) -> dict[str, dict[str, float]]:
    """Intercept-only and per-cell descriptive baselines (Beta method of moments, choice rates)."""

    def beta_mom(y: np.ndarray) -> tuple[float, float]:
        m, v = y.mean(), y.var()
        return m, max(m * (1 - m) / v - 1, 0.5)

    out = {}
    for name, keys_c, keys_p in (("intercept", [], []), ("cell_means", ["utt", "pc_prag"], ["pc_prag", "goal"])):
        ll = {"adopt": 0.0, "goal": 0.0, "production": 0.0}
        for col, key in (("y_adopt", "adopt"), ("y_goal", "goal")):
            groups = train_c.groupby(keys_c) if keys_c else [((), train_c)]
            stats = {k if isinstance(k, tuple) else (k,): beta_mom(g[col].to_numpy()) for k, g in groups}
            for _, row in test_c.iterrows():
                k = tuple(row[c] for c in keys_c)
                m, phi = stats.get(k, beta_mom(train_c[col].to_numpy()))
                ll[key] += float(_beta_loglik(np.array([row[col]]), np.array([m]), phi)[0])
        groups = train_p.groupby(keys_p) if keys_p else [((), train_p)]
        rates = {}
        for k, g in groups:
            counts = g.utt.value_counts()
            rates[k if isinstance(k, tuple) else (k,)] = {u: (counts.get(u, 0) + 0.5) / (len(g) + 1.5) for u in PRODUCTION_ALTERNATIVES}
        for _, row in test_p.iterrows():
            k = tuple(row[c] for c in keys_p)
            ll["production"] += float(np.log(rates[k][row.utt]))
        out[name] = ll
    return out


# ---------------------------------------------------------------- cross-validation


def participant_folds(df: pd.DataFrame, n_folds: int, rng: np.random.Generator) -> dict[str, int]:
    people = np.array(sorted(df.participant.unique()))
    rng.shuffle(people)
    return {p: i % n_folds for i, p in enumerate(people)}


def _fold_split(data: Data, n_folds: int, seed: int) -> tuple[pd.Series, pd.Series]:
    rng = np.random.default_rng(seed)
    fold_c = data.comp.participant.map(participant_folds(data.comp, n_folds, rng))
    fold_p = data.prod.participant.map(participant_folds(data.prod, n_folds, rng))
    return fold_c, fold_p


def _job(args: tuple[str, int, int, int, int]) -> dict[str, object]:
    """Fit one theory on one training fold (fold = -1: all data) and score the held-out fold."""
    theory, k, n_folds, restarts, seed = args
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    data = load_data()
    fold_c, fold_p = _fold_split(data, n_folds, seed)
    if k < 0:
        theta = fit(theory, data, data.comp, data.prod, restarts, seed)
        params, link = unpack(theta, theory)
        return {
            "theory": theory,
            "fold": k,
            "params": {n: getattr(params, n) for n in MODEL_PARAMS},
            "link": {a: float(b) for a, b in link.items()},
            "theta": theta.tolist(),
            **loglik_terms(theta, theory, data, data.comp, data.prod),
        }
    theta = fit(theory, data, data.comp[fold_c != k], data.prod[fold_p != k], restarts, seed + k)
    return {"theory": theory, "fold": k, **loglik_terms(theta, theory, data, data.comp[fold_c == k], data.prod[fold_p == k])}


def run(theories: list[str], n_folds: int, restarts: int, seed: int, workers: int, tag: str = "") -> None:
    from concurrent.futures import ProcessPoolExecutor

    data = load_data()
    fold_c, fold_p = _fold_split(data, n_folds, seed)
    rows = []
    for k in range(n_folds):
        base = baseline_terms(data.comp[fold_c != k], data.prod[fold_p != k], data.comp[fold_c == k], data.prod[fold_p == k])
        rows += [{"theory": name, "fold": k, **ll} for name, ll in base.items()]
    jobs = [(t, k, n_folds, restarts, seed) for t in theories for k in [-1, *range(n_folds)]]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(_job, jobs))
    out = OUT / tag if tag else OUT
    out.mkdir(parents=True, exist_ok=True)
    full = {r["theory"]: r for r in results if r["fold"] == -1}
    (out / "full_fits.json").write_text(json.dumps(full, indent=2))
    rows += [{k: r[k] for k in ("theory", "fold", "adopt", "goal", "production")} for r in results if r["fold"] >= 0]
    folds = pd.DataFrame(rows)
    folds.to_csv(out / "cv_folds.csv", index=False)
    summary = folds.groupby("theory")[["adopt", "goal", "production"]].sum()
    summary["total"] = summary.sum(axis=1)
    summary = summary.sort_values("total", ascending=False).round(1)
    summary.to_csv(out / "cv_summary.csv")
    logging.info("\n%s", summary)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ap = argparse.ArgumentParser()
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--restarts", type=int, default=2)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--theories", nargs="+", default=list(cm.THEORIES))
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--tag", default="", help="output subfolder of results/fit_existing")
    args = ap.parse_args()
    run(args.theories, args.folds, args.restarts, args.seed, args.workers, args.tag)


if __name__ == "__main__":
    main()
