"""Toy v3b: commitment RSA. Utterances update a public commitment record; RSA links
commitments to (bounded, nested) beliefs. Design note: DESIGN.md. Pure library.

Two layers, following the inclusive view of Geurts (SEP 2024, sec. 5):
  normative  a public record of commitments C_xy(phi) (Krifka; Farkas & Bruce).
             A commitment the hearer accepts is mutual, and by Geurts' Acceptance
             principle mutual commitment is common ground, unbounded by construction.
  mentalist  each agent's beliefs about the world and about the other's beliefs,
             computed to bounded depth by RSA.
The nexus "commitment implies belief by default" is not stipulated: the listener
infers how far a commitment reflects belief by inverting a speaker whose
commitments carry liability.

Lexicon (commitment change potential; no truth conditions for markers):
  null  —
  bare  C_SL(p)
  ja    C_SL(p), C_SL(L holds p)        content about the hearer's own mind
  bek   C_SL(p), C_SL(p is generally accepted)

One principle on both sides: a commitment is a liability. Its expected cost is the
probability that its content is false times the probability the addressee can
detect that. L checks claims about its own mind by introspection (detection 1)
and claims about the world only with probability `detect_world`.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

UTTERANCES: tuple[str, ...] = ("null", "bare", "ja", "bek", "many", "sviw")
NULL, BARE, JA, BEK, MANY, SVIW = range(len(UTTERANCES))
CONTENTS: tuple[str, ...] = ("p", "hearer_holds_p", "consensus", "p_established", "held_or_established", "p_hedged")
# Strong lexicon of ja; see `commitments` for the weak and disjunctive readings.
COMMITMENTS: dict[int, tuple[str, ...]] = {
    NULL: (),
    BARE: ("p",),
    JA: ("p", "hearer_holds_p"),
    BEK: ("p", "consensus"),
    MANY: ("consensus",),  # "Viele glauben, dass p": p itself is only implicated
    SVIW: ("p_hedged",),  # "soviel ich weiß p": S commits to believing p, not to p
}
RESPONSES: tuple[str, ...] = ("accept", "reject_p", "reject_extra")  # reject_extra: "Woher...?" / "Nein, nicht alle"
RELATIONS: tuple[str, ...] = ("stranger", "friend")
TYPES: tuple[str, ...] = ("sincere", "strategic")
C_GRID = np.linspace(0.05, 0.95, 10)  # local consensus (the interlocutors' environment)
P_GRID = np.linspace(0.1, 0.9, 5)  # public acceptance, used only in the two-level model
K_NONE, K_NO, K_YES = range(3)  # speaker's source on whether L holds p
# Speaker belief states b: (believes not-p, weak), (not-p, strong), (p, weak), (p, strong)
B_NOT_WEAK, B_NOT_STRONG, B_WEAK, B_STRONG = range(4)
N_B = 4
SHAPE = (2, C_GRID.size, 2, N_B, 3, 2)  # p, c, h, b, k, tau (single-level consensus axis)


@dataclass(frozen=True)
class Theory:
    """One theory of common ground, as switches on the shared RSA machinery.

    shared_cg       container view: the common ground is one shared object, so the speaker
                    knows exactly whether p is in it for the hearer (no perspective gap)
    accountability  normative view: commitments can be challenged, so their cost scales with
                    the addressee's ability to check them; otherwise a uniform sincerity cost
    infer_speaker   mentalist view: the listener inverts the speaker over its private state
                    (beliefs, source on the hearer, type); otherwise commitments are taken
                    at face value with default trust
    speaker_types   speakers may be sincere or strategic
    """

    shared_cg: bool
    accountability: bool
    infer_speaker: bool
    speaker_types: bool


THEORIES: dict[str, Theory] = {
    "box": Theory(shared_cg=True, accountability=False, infer_speaker=True, speaker_types=False),
    "mentalist": Theory(shared_cg=False, accountability=False, infer_speaker=True, speaker_types=True),
    "commitment": Theory(shared_cg=False, accountability=True, infer_speaker=False, speaker_types=True),
    "inclusive": Theory(shared_cg=False, accountability=True, infer_speaker=True, speaker_types=True),
}


@dataclass(frozen=True)
class Params:
    alpha: float = 3.0
    truth_baseline: float = 0.3
    eps: float = 0.05  # speaker's error about p
    memory_accuracy: float = 0.85
    default_trust: float = 0.8  # L0's default nexus from commitment to belief
    goal_sincere: float = 0.5  # weight on L coming to believe p
    goal_strategic: float = 2.0
    liability_sincere: float = 4.0
    liability_strategic: float = 0.5
    prior_sincere: float = 0.8
    detect_world: float = 0.3
    rejection_cost: float = 0.3  # social cost of a rejection move
    cost_bare: float = 0.1
    cost_ja: float = 0.15
    cost_bek: float = 0.25
    cost_many: float = 0.25
    cost_sviw: float = 0.3
    rho_hedge: float = 0.65  # L0's default trust in a hedged commitment
    prior_weak_evidence: float = 0.3
    credence_weak: float = 0.7  # how sure a speaker with weak evidence is
    consensus_mean: float | None = None  # prior over c: uniform if None, else Beta with this mean
    consensus_concentration: float = 10.0
    theory: str = "inclusive"
    # Model-space switches orthogonal to the CG theory:
    ja_lexicon: str = "strong"  # strong: L holds p | weak: p is established | disjunctive: either
    self_sampling: bool = True  # L is a member of the community: P(L holds p | p, c) = c
    hearer_base: float = 0.5  # P(L holds p | p) without self-sampling
    alternatives: tuple[int, ...] = (NULL, BARE, JA, BEK)  # the alternatives of our experiments
    # Two community levels (C12): local consensus c_L (the shared environment; L samples from it)
    # and public acceptance c_P (society). bek's consensus content is public; ja's weak
    # reading is local. Single-level (default): one consensus variable serves both.
    two_level: bool = False
    public_mean: float | None = None  # prior mean of c_P (e.g. the norming value of the item)
    public_concentration: float = 10.0
    public_weight: float = 0.5  # weight of c_P against c_L in P(p | c)


JA_LEXICA: dict[str, tuple[str, ...]] = {
    "strong": ("p", "hearer_holds_p"),
    "weak": ("p", "p_established"),
    "disjunctive": ("p", "held_or_established"),
}


def commitments(params: Params, utterance: int) -> tuple[str, ...]:
    """Commitments proposed by an utterance under the chosen lexicon of ja."""
    if utterance == JA:
        if params.ja_lexicon not in JA_LEXICA:
            raise ValueError(f"ja_lexicon must be one of {tuple(JA_LEXICA)}, got {params.ja_lexicon!r}")
        return JA_LEXICA[params.ja_lexicon]
    return COMMITMENTS[utterance]


def local_grid(params: Params) -> np.ndarray:
    """Local consensus at each point of the (flattened) consensus axis."""
    return np.repeat(C_GRID, P_GRID.size) if params.two_level else C_GRID.copy()


def public_grid(params: Params) -> np.ndarray:
    """Public acceptance at each point of the consensus axis (= local in the single-level model)."""
    return np.tile(P_GRID, C_GRID.size) if params.two_level else C_GRID.copy()


def n_consensus(params: Params) -> int:
    return local_grid(params).size


def hearer_rate(params: Params) -> np.ndarray:
    """P(L holds p | p, c): L is a member of the local community (self-sampling)."""
    if params.self_sampling:
        return local_grid(params)
    return np.full(n_consensus(params), params.hearer_base)


def theory_of(params: Params) -> Theory:
    if params.theory not in THEORIES:
        raise ValueError(f"theory must be one of {tuple(THEORIES)}, got {params.theory!r}")
    return THEORIES[params.theory]


def _accuracy(params: Params) -> float:
    """The speaker's access to whether L holds p: perfect when the common ground is shared."""
    return 1.0 if theory_of(params).shared_cg else params.memory_accuracy


# ---------------------------------------------------------------- normative layer


@dataclass(frozen=True)
class Commitment:
    debtor: str  # who is committed
    creditor: str  # to whom
    content: str
    status: str  # "proposed" | "accepted" | "rejected"


@dataclass(frozen=True)
class Record:
    commitments: tuple[Commitment, ...] = ()

    def propose(self, speaker: str, hearer: str, utterance: int, params: Params | None = None) -> "Record":
        contents = commitments(params or Params(), utterance)
        new = tuple(Commitment(speaker, hearer, c, "proposed") for c in contents)
        return Record(self.commitments + new)

    def respond(self, response: str) -> "Record":
        """Hearer's move on the open proposals; acceptance makes a commitment mutual."""
        if response not in RESPONSES:
            raise ValueError(f"response must be one of {RESPONSES}, got {response!r}")
        updated = []
        for cm in self.commitments:
            if cm.status != "proposed":
                updated.append(cm)
                continue
            rejected = response == "reject_p" or (response == "reject_extra" and cm.content != "p")
            updated.append(Commitment(cm.debtor, cm.creditor, cm.content, "rejected" if rejected else "accepted"))
            if not rejected:
                updated.append(Commitment(cm.creditor, cm.debtor, cm.content, "accepted"))
        return Record(tuple(updated))

    def common_ground(self) -> frozenset[str]:
        """Contents both parties are committed to: mutual commitment = common ground (Geurts)."""
        accepted = [(c.debtor, c.content) for c in self.commitments if c.status == "accepted"]
        debtors_by_content: dict[str, set[str]] = {}
        for debtor, content in accepted:
            debtors_by_content.setdefault(content, set()).add(debtor)
        return frozenset(k for k, v in debtors_by_content.items() if len(v) >= 2)


# ---------------------------------------------------------------- mentalist layer


def _check(relation: str) -> None:
    if relation not in RELATIONS:
        raise ValueError(f"relation must be one of {RELATIONS}, got {relation!r}")


def consensus_prior(params: Params) -> np.ndarray:
    """P(c): uniform, or a Beta with the given mean when the context states the local consensus."""
    def beta(grid: np.ndarray, mu: float | None, k: float) -> np.ndarray:
        if mu is None:
            return np.ones_like(grid)
        return grid ** (k * mu - 1) * (1 - grid) ** (k * (1 - mu) - 1)

    dens = beta(local_grid(params), params.consensus_mean, params.consensus_concentration)
    if params.two_level:
        dens = dens * beta(public_grid(params), params.public_mean, params.public_concentration)
    return dens / dens.sum()


def truth_rate(params: Params) -> np.ndarray:
    """P(p | c): rises with the consensus that bears on p."""
    c = local_grid(params)
    if params.two_level:
        c = params.public_weight * public_grid(params) + (1 - params.public_weight) * c
    return params.truth_baseline + (1.0 - params.truth_baseline) * c


def belief_credence(params: Params) -> np.ndarray:
    """The speaker's credence in p in each belief state b."""
    qs, qw = 1 - params.eps, params.credence_weak
    return np.array([1 - qw, 1 - qs, qw, qs])


def belief_given_truth(params: Params) -> np.ndarray:
    """P(b | p), shape (2, N_B): evidence strength e, then a belief that is right with rate q_e."""
    qs, qw, w = 1 - params.eps, params.credence_weak, params.prior_weak_evidence
    right = np.array([w * qw, (1 - w) * qs])
    wrong = np.array([w * (1 - qw), (1 - w) * (1 - qs)])
    return np.array([np.concatenate([right, wrong]), np.concatenate([wrong, right])])


def world_prior(params: Params) -> np.ndarray:
    """P(p, c, h), shape (2, C, 2); h = 1 (L already holds p) requires p = 1."""
    pc = consensus_prior(params)
    p_true = truth_rate(params)
    prior = np.zeros((2, n_consensus(params), 2))
    prior[0, :, 0] = pc * (1.0 - p_true)
    held = hearer_rate(params)
    prior[1, :, 0] = pc * p_true * (1.0 - held)
    prior[1, :, 1] = pc * p_true * held
    return prior


def joint_prior(params: Params, relation: str) -> np.ndarray:
    """P(p, c, h, b, k, tau), shape SHAPE."""
    _check(relation)
    theory = theory_of(params)
    acc, eps = _accuracy(params), params.eps
    p_b = belief_given_truth(params)  # (p, b)
    if relation == "stranger" and not theory.shared_cg:
        p_k = np.array([[1.0, 0, 0], [1.0, 0, 0]])  # (h, k)
    else:
        p_k = np.array([[0, acc, 1 - acc], [0, 1 - acc, acc]])
    p_sincere = params.prior_sincere if theory.speaker_types else 1.0
    p_tau = np.array([p_sincere, 1 - p_sincere])
    return (
        world_prior(params)[:, :, :, None, None, None]
        * p_b[:, None, None, :, None, None]
        * p_k[None, None, :, None, :, None]
        * p_tau[None, None, None, None, None, :]
    )


def content_truth(params: Params) -> dict[str, np.ndarray]:
    """Graded truth of each content over worlds (p, c, h).

    "consensus" (bek, many) is public acceptance; "p_established" (weak ja) is local consensus.
    """
    p, ci, h = np.meshgrid(np.arange(2), np.arange(n_consensus(params)), np.arange(2), indexing="ij")
    loc, pub = local_grid(params)[ci], public_grid(params)[ci]
    h = h.astype(float)
    return {
        "p": p.astype(float),
        "hearer_holds_p": h,
        "consensus": pub,
        "p_established": loc,
        "held_or_established": h + (1 - h) * loc,
        "p_hedged": p.astype(float),
    }


def commitment_likelihood(params: Params, utterance: int) -> np.ndarray:
    """Default evidence that u's commitments give for each world (p, c, h)."""
    truth, rho = content_truth(params), params.default_trust
    lik = np.ones((2, n_consensus(params), 2))
    for content in commitments(params, utterance):
        r = params.rho_hedge if content == "p_hedged" else rho
        lik = lik * (r * truth[content] + (1 - r) * (1 - truth[content]))
    return lik


def literal_listener(params: Params) -> np.ndarray:
    """L0(p, c, h | u), shape (U, 2, C, 2): commitments as default evidence for their contents."""
    out = np.empty((len(UTTERANCES), 2, n_consensus(params), 2))
    for u in COMMITMENTS:
        post = world_prior(params) * commitment_likelihood(params, u)
        out[u] = post / post.sum()
    return out


def speaker_credences(params: Params) -> np.ndarray:
    """S's credence in each content, shape (contents, C, b, k)."""
    acc, eps = _accuracy(params), params.eps
    q = belief_credence(params)  # credence in p by belief state b
    nc, loc, pub = n_consensus(params), local_grid(params), public_grid(params)
    m = np.stack([hearer_rate(params), np.full(nc, 1 - acc), np.full(nc, acc)], axis=1)  # (C, k)
    cred = np.empty((len(CONTENTS), nc, N_B, 3))
    cred[0] = q[None, :, None]
    cred[1] = m[:, None, :]
    cred[2] = pub[:, None, None]
    cred[3] = loc[:, None, None]
    cred[4] = (m + (1 - m) * loc[:, None])[:, None, :]
    cred[5] = (q >= 0.5).astype(float)[None, :, None]  # S knows what it believes
    return cred


def liability(params: Params) -> np.ndarray:
    """Expected detected falsity of each utterance's commitments, shape (U, C, b, k)."""
    cred = speaker_credences(params)
    world = params.detect_world if theory_of(params).accountability else 1.0
    detect = {c: world for c in CONTENTS}
    detect["hearer_holds_p"] = 1.0  # checked by introspection
    out = np.zeros((len(UTTERANCES), n_consensus(params), N_B, 3))
    for u in COMMITMENTS:
        for content in commitments(params, u):
            out[u] += (1 - cred[CONTENTS.index(content)]) * detect[content]
    return out


def speaker(params: Params) -> np.ndarray:
    """S1(u | c, b, k, tau), shape (U, C, b, k, tau)."""
    l0 = literal_listener(params).sum(axis=2)  # L0(p, h | u), shape (U, 2, 2)
    l0_p = l0[:, 1].sum(axis=1)  # L0(p | u)
    cred = speaker_credences(params)
    q, m = cred[0], np.minimum(cred[1], cred[0])  # (C, b, k); L holds p only if p
    # Informativity about S's belief over the cells (not p), (p, L lacks p), (p, L holds p):
    # common ground management means conveying whether p is already shared, not only p.
    cells = ((1 - q, l0[:, 0, 0]), (q - m, l0[:, 1, 0]), (m, l0[:, 1, 1]))
    with np.errstate(divide="ignore", invalid="ignore"):
        inform = sum(np.where(w[None] > 0, w[None] * np.log(lp)[:, None, None, None], 0.0) for w, lp in cells)
    costs = np.array([0.0, params.cost_bare, params.cost_ja, params.cost_bek, params.cost_many, params.cost_sviw])[:, None, None, None]
    beta = np.array([params.goal_sincere, params.goal_strategic])
    lam = np.array([params.liability_sincere, params.liability_strategic])
    goal = beta * np.log(l0_p)[:, None, None, None, None]
    util = (inform - costs)[..., None] + goal - lam * liability(params)[..., None]
    available = np.isin(np.arange(len(UTTERANCES)), params.alternatives)
    util = np.where(available[:, None, None, None, None], util, -np.inf)
    scores = np.exp(params.alpha * (util - util.max(axis=0, keepdims=True)))
    return scores / scores.sum(axis=0, keepdims=True)


def pragmatic_listener(
    params: Params, relation: str, utterance: int, hearer_held: int, s1_all: np.ndarray | None = None
) -> np.ndarray:
    """L1(p, c, h, b, k, tau | u, own h), shape SHAPE.

    Without speaker inference (normative view) the listener updates on the commitments at face
    value: the posterior is the L0 world update times the prior over the speaker's state.
    """
    joint = joint_prior(params, relation)
    if theory_of(params).infer_speaker:
        s1 = (speaker(params) if s1_all is None else s1_all)[utterance]  # (C, b, k, tau)
        joint = joint * s1[None, :, None, :, :, :]
    else:
        joint = joint * commitment_likelihood(params, utterance)[:, :, :, None, None, None]
    joint = joint * (np.arange(2) == hearer_held)[None, None, :, None, None, None]
    total = joint.sum()
    if total <= 0:
        raise ValueError("utterance impossible for this hearer")
    return joint / total


def summarize(post: np.ndarray, params: Params) -> dict[str, float]:
    m = speaker_credences(params)[1]  # (C, b, k)
    return {
        "P(p)": float(post[1].sum()),
        "E[c]": float((post.sum(axis=(0, 2, 3, 4, 5)) * local_grid(params)).sum()),
        "E[c_public]": float((post.sum(axis=(0, 2, 3, 4, 5)) * public_grid(params)).sum()),
        "P(sincere)": float(post[..., 0].sum()),
        "P(S believes p)": float(post[:, :, :, B_WEAK:].sum()),
        "E[m_S]": float((post.sum(axis=(0, 2, 5)) * m).sum()),
    }


def response_policy(params: Params, relation: str, utterance: int, hearer_held: int) -> np.ndarray:
    """P(response | u, own h): the hearer applies the same liability principle to its own moves.

    accept        L commits to every content: liability sum of (1 - credence)
    reject_p      "Nein": L commits to not-p: liability credence(p), plus the rejection cost
    reject_extra  "Woher soll ich das wissen?" / "Nein, nicht alle": L accepts p and denies the
                  extra content: (1 - credence(p)) + credence(extra), plus the rejection cost
    """
    s = summarize(pragmatic_listener(params, relation, utterance, hearer_held), params)
    cred = {
        "p": s["P(p)"],
        "hearer_holds_p": float(hearer_held),
        "consensus": s["E[c_public]"],
        "p_established": s["E[c]"],
        "held_or_established": hearer_held + (1 - hearer_held) * s["E[c]"],
        "p_hedged": s["P(S believes p)"],
    }
    contents = commitments(params, utterance)
    extra = [c for c in contents if c != "p"]
    keep_p = (1 - cred["p"]) if "p" in contents else 0.0
    liab = {
        "accept": sum(1 - cred[c] for c in contents),
        "reject_p": cred["p"] + params.rejection_cost if "p" in contents else np.inf,
        "reject_extra": keep_p + sum(cred[c] for c in extra) + params.rejection_cost if extra else np.inf,
    }
    util = -np.array([liab[r] for r in RESPONSES])
    scores = np.exp(params.alpha * (util - util[np.isfinite(util)].max()))
    return scores / scores.sum()


def speaker_update(params: Params, relation: str, utterance: int, c_index: int) -> dict[str, float]:
    """A stranger's credence that L held p after each response (second-order update).

    Only theories with speaker-side mind reading and a perspective gap learn anything: in the
    box view the speaker already knows, in the normative view nobody infers mental states.
    """
    if relation != "stranger":
        raise ValueError("speaker_update is defined for the stranger case")
    prior_h = hearer_rate(params)[c_index] * truth_rate(params)[c_index]
    prior = np.array([1 - prior_h, prior_h])
    theory = theory_of(params)
    if theory.shared_cg or not theory.infer_speaker:
        return {"prior": float(prior[1]), **{r: float(prior[1]) for r in RESPONSES}}
    lik = np.stack([response_policy(params, relation, utterance, h) for h in (0, 1)])  # (h, r)
    post = prior[:, None] * lik
    post = post / post.sum(axis=0, keepdims=True)
    return {"prior": float(prior[1]), **{r: float(post[1, i]) for i, r in enumerate(RESPONSES)}}


def blame_after_falsification(params: Params, relation: str, utterance: int, hearer_held: int = 0) -> float:
    """How much L holds S responsible once p turns out false (Mazzarella et al. 2018).

    With accountability, S answers for what it committed to: 1 if p was among the
    commitments, else 0. Without it, blame can only track how strongly S appeared to
    believe p, i.e. the inferred P(b = 1 | u).
    """
    if theory_of(params).accountability:
        return float("p" in commitments(params, utterance))
    post = pragmatic_listener(params, relation, utterance, hearer_held)
    return float(post[:, :, :, B_WEAK:].sum())
