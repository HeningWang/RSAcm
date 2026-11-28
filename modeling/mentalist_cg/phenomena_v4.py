"""General phenomena as signed margins for commitment RSA v4 (margin > TOL = derived).

Each phenomenon is a qualitative pattern reported in the literature (or our experiments),
stated without reference to a fitted dataset. `robustness` samples parameters to show how much
of the parameter space derives each pattern.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable

import numpy as np

import commitment_v4 as v4
import public_record as pr

TOL = 1e-6
LOW, NEW, HIGH = 1, 4, 8
STRANGER = v4.Context(local_mean=0.6, acceptance=0.75)
AGREE = replace(STRANGER, local_mean=0.85)
DIVIDED = replace(STRANGER, local_mean=0.3)


@dataclass(frozen=True)
class Phenomenon:
    uid: str
    name: str
    source: str
    margin: Callable[[v4.Params], float]


def _avg(params: v4.Params, ctx: v4.Context, utt: int, key: str) -> float:
    """Listener summary averaged over hearers drawn from the local community."""
    w = v4._beta_on_grid(ctx.local_mean, params.kappa)
    return float(sum(wi * v4.listener_summary(params, ctx, utt, i)[key] for i, wi in enumerate(w)))


def _resp(params: v4.Params, ctx: v4.Context, utt: int, xh: int, name: str) -> float:
    return float(v4.response_policy(params, ctx, utt, xh)[v4.RESPONSES.index(name)])


def _share(params: v4.Params, ctx: v4.Context, utt: int, xs: int | None, g: int | None = None) -> float:
    """P(u) for a speaker with credence index xs (None: drawn from the community)."""
    s1 = v4.speaker(params, ctx)  # (U, x_S, g, o)
    w = v4._beta_on_grid(ctx.local_mean, params.kappa) if xs is None else np.eye(v4.X.size)[xs]
    s1 = np.einsum("uxgo,x->ugo", s1, w)
    s1 = s1.mean(axis=(1, 2)) if g is None else s1[:, g].mean(axis=-1)
    return float(s1[utt])


# ---------------------------------------------------------------- responses


def woher_not_nein(p: v4.Params) -> float:
    """Doring 2016: a hearer new to a disputable p meets ja with 'Woher?', not 'Nein'."""
    q = replace(p, disputability=max(p.disputability, 0.6))
    return _resp(q, STRANGER, v4.JA, NEW, "challenge_standing") - _resp(q, STRANGER, v4.JA, NEW, "challenge_content")


def explanatory_ja(p: v4.Params) -> float:
    """Viesel 2015: new but undisputable p: ja is accepted, not met with 'Woher?'."""
    q = replace(p, disputability=0.05)
    return _resp(q, STRANGER, v4.JA, NEW, "accept") - 0.5


def disbeliever_denies(p: v4.Params) -> float:
    """Only a hearer with evidence against p answers 'Nein' (to any commitment)."""
    return _resp(p, STRANGER, v4.BARE, LOW, "challenge_content") - _resp(p, STRANGER, v4.BARE, NEW, "challenge_content")


def ja_easier_challenged_than_bek(p: v4.Params) -> float:
    """'You knew p' is checkable by H's own mind; 'everyone knows p' is not."""
    return _resp(p, STRANGER, v4.JA, LOW, "challenge_standing") - _resp(p, STRANGER, v4.BEK, LOW, "challenge_standing")


# ---------------------------------------------------------------- production


def believers_presuppose_more(p: v4.Params) -> float:
    """Ross 1977 false consensus: a confident S treats H as sharing p and uses ja more."""
    return _share(p, STRANGER, v4.JA, HIGH) - _share(p, STRANGER, v4.JA, 5)


def community_cg(p: v4.Params) -> float:
    """Clark & Marshall 1981: a stranger draws on community membership; ja rises with agreement."""
    return _share(p, AGREE, v4.JA, HIGH) - _share(p, DIVIDED, v4.JA, HIGH)


def personal_cg(p: v4.Params) -> float:
    """Clark & Marshall 1981: a friend who knows H holds p uses ja more than a stranger."""
    friend = replace(STRANGER, familiarity=20.0)
    s_f = v4.speaker(p, friend)[v4.JA, HIGH, :, -1].mean()
    s_s = v4.speaker(p, STRANGER)[v4.JA, HIGH, :, -1].mean()
    return float(s_f - s_s)


def hedge_under_controversy(p: v4.Params) -> float:
    """Hedges rise when the group disagrees (our Exp 2; hedging literature)."""
    return _share(p, DIVIDED, v4.SVIW, HIGH) - _share(p, AGREE, v4.SVIW, HIGH)


def goal_moves_away_from_hedge(p: v4.Params) -> float:
    """Our Exp 2: a strong goal lowers the share of the hedge."""
    return _share(p, STRANGER, v4.SVIW, None, g=0) - _share(p, STRANGER, v4.SVIW, None, g=-1)


# ---------------------------------------------------------------- comprehension


def commitment_signals_confidence(p: v4.Params) -> float:
    """A bare commitment conveys more confidence than a hedge."""
    return _avg(p, STRANGER, v4.BARE, "E[x_S]") - _avg(p, STRANGER, v4.SVIW, "E[x_S]")


def commitment_reveals_goal(p: v4.Params) -> float:
    """Our Exp 1: ja and bek reveal a stronger goal than sviw."""
    return min(_avg(p, STRANGER, u, "E[g]") for u in (v4.JA, v4.BEK)) - _avg(p, STRANGER, v4.SVIW, "E[g]")


def consensus_messaging(p: v4.Params) -> float:
    """van der Linden et al. 2015: an appeal to consensus raises a neutral hearer's credence."""
    return v4.listener_summary(p, STRANGER, v4.BEK, NEW)["adopt"] - v4.X[NEW]


def consensus_weaker_in_dissenting_group(p: v4.Params) -> float:
    """Polarisation: a consensus appeal gains less for a hearer whose group disagrees."""
    gain = lambda ctx: v4.listener_summary(p, ctx, v4.BEK, NEW)["adopt"] - v4.listener_summary(p, ctx, v4.BARE, NEW)["adopt"]
    return gain(AGREE) - gain(DIVIDED)


def bek_persuades_less_than_ja(p: v4.Params) -> float:
    """Our Exp 1: bek is less persuasive than ja."""
    return _avg(p, STRANGER, v4.JA, "adopt") - _avg(p, STRANGER, v4.BEK, "adopt")


# ---------------------------------------------------------------- accountability


def hedge_lowers_blame(p: v4.Params) -> float:
    """Lauer 2013, Mazzarella et al. 2018: a hedge lowers blame when p turns out false."""
    return v4.blame(p, STRANGER, v4.BARE, LOW) - v4.blame(p, STRANGER, v4.SVIW, LOW)


def correction_owed_by_all(p: v4.Params) -> float:
    """D2 prediction: every commitment to p, hedged or not, owes a correction."""
    owed = [v4.correction_owed(u, p) for u in (v4.BARE, v4.SVIW, v4.JA, v4.BEK)]
    return 1.0 if len(set(owed)) == 1 and owed[0] > 0 else -1.0


def challenge_keeps_content(p: v4.Params) -> float:
    """'Woher?' removes only the standing: p itself stays in the CG."""
    kept = v4.common_ground(v4.JA, "challenge_standing", p)
    accepted = v4.common_ground(v4.JA, "accept", p)
    return 1.0 if kept == frozenset({"content"}) and accepted > kept else -1.0


# ---------------------------------------------------------------- extensions read off the model


def ja_presumes_agreement(p: v4.Params) -> float:
    """E3 social meaning (Brown & Levinson 1987, 'presuppose common ground'): from an
    acquaintance, ja tells H that S takes H to agree; bare and bek do not."""
    ctx = replace(STRANGER, familiarity=5.0)
    pres = {u: v4.listener_summary(p, ctx, u, 6)["presumed"] for u in (v4.BARE, v4.JA, v4.BEK)}
    return pres[v4.JA] - max(pres[v4.BARE], pres[v4.BEK])


def vigilance(p: v4.Params) -> float:
    """E2 epistemic vigilance (Sperber et al. 2010): the same claim from an interested speaker
    persuades less. Falls out of RSA inversion: a strong goal commits on weaker credence."""
    adopt = lambda m: v4.listener_summary(replace(p, goal_mean=m, goal_concentration=20.0), STRANGER, v4.BARE, NEW)["adopt"]
    return adopt(0.15) - adopt(0.85)


def pluralistic_ignorance(p: v4.Params) -> float:
    """E1 (Prentice & Miller 1993): bystanders who read commitments perceive more consensus
    than private beliefs hold."""
    return pr.simulate(p, 0.5, rounds=6)[-1].perceived_mean - 0.5


def public_compliance(p: v4.Params) -> float:
    """E1 (Kelman 1958): as perceived consensus grows, dissenting speakers commit to p more."""
    run = pr.simulate(p, 0.5, rounds=6)
    return run[-1].dissent_complies - run[0].dissent_complies


PHENOMENA = (
    Phenomenon("R1", "'Woher?' not 'Nein' for hearer-new ja", "Döring 2016", woher_not_nein),
    Phenomenon("R2", "explanatory ja for undisputable new p", "Viesel 2015", explanatory_ja),
    Phenomenon("R3", "only a disbeliever says 'Nein'", "general", disbeliever_denies),
    Phenomenon("R4", "ja easier to challenge than bek", "prediction", ja_easier_challenged_than_bek),
    Phenomenon("P1", "false consensus: believers use ja more", "Ross 1977", believers_presuppose_more),
    Phenomenon("P2", "community CG: ja rises with group agreement", "Clark & Marshall 1981", community_cg),
    Phenomenon("P3", "personal CG: friends use ja more", "Clark & Marshall 1981", personal_cg),
    Phenomenon("P4", "hedge rises under controversy", "our Exp 2", hedge_under_controversy),
    Phenomenon("P5", "strong goal avoids the hedge", "our Exp 2", goal_moves_away_from_hedge),
    Phenomenon("C1", "commitment conveys confidence", "general", commitment_signals_confidence),
    Phenomenon("C2", "ja, bek reveal a stronger goal than sviw", "our Exp 1", commitment_reveals_goal),
    Phenomenon("C3", "consensus appeal persuades a neutral hearer", "van der Linden 2015", consensus_messaging),
    Phenomenon("C4", "consensus appeal weaker in a dissenting group", "polarisation", consensus_weaker_in_dissenting_group),
    Phenomenon("C5", "bek persuades less than ja", "our Exp 1", bek_persuades_less_than_ja),
    Phenomenon("A1", "hedge lowers blame", "Lauer 2013", hedge_lowers_blame),
    Phenomenon("A2", "every commitment owes a correction", "prediction", correction_owed_by_all),
    Phenomenon("A3", "'Woher?' keeps p in the CG", "prediction", challenge_keeps_content),
    Phenomenon("E1a", "pluralistic ignorance", "Prentice & Miller 1993", pluralistic_ignorance),
    Phenomenon("E1b", "dissenters' public compliance grows", "Kelman 1958", public_compliance),
    Phenomenon("E2", "interested speaker persuades less", "Sperber et al. 2010", vigilance),
    Phenomenon("E3", "ja signals presumed agreement", "Brown & Levinson 1987", ja_presumes_agreement),
)


def evaluate(params: v4.Params) -> dict[str, float]:
    return {ph.uid: ph.margin(params) for ph in PHENOMENA}


def sample_params(rng: np.random.Generator) -> v4.Params:
    """Broad, theory-neutral ranges for every continuous parameter."""
    return v4.Params(
        alpha=rng.uniform(1, 8),
        response_alpha=rng.uniform(2, 12),
        kappa=rng.uniform(2, 15),
        disputability=rng.uniform(0.1, 0.9),
        challenge_cost=rng.uniform(0.5, 5),
        response_cost=rng.uniform(0.05, 0.6),
        claim_strength=rng.uniform(0.75, 0.97),
        public_weight=rng.uniform(0.5, 4),
        goal_mean=rng.uniform(0.3, 0.7),
        goal_concentration=rng.uniform(1, 5),
        cost_bare=rng.uniform(0, 0.3),
        cost_sviw=rng.uniform(0, 0.5),
        cost_ja=rng.uniform(0, 0.4),
        cost_bek=rng.uniform(0, 0.5),
    )


def robustness(n: int = 200, seed: int = 1) -> dict[str, float]:
    """Share of sampled parameter settings that derive each phenomenon."""
    rng = np.random.default_rng(seed)
    hits = {ph.uid: 0 for ph in PHENOMENA}
    for _ in range(n):
        for uid, m in evaluate(sample_params(rng)).items():
            hits[uid] += m > TOL
    return {uid: h / n for uid, h in hits.items()}


if __name__ == "__main__":
    default = evaluate(v4.Params())
    share = robustness()
    for ph in PHENOMENA:
        print(f"{ph.uid:4} {ph.name:48} {ph.source:22} default={default[ph.uid]:+.3f}  derived in {share[ph.uid]:.0%}")
