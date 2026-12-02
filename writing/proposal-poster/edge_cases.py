"""Edge cases (6a-6c): spokesperson B, whose private belief and public commitment can come apart.
Four definitions of common ground for accommodation of 'ja p':
  mentalist  P(acc) = b                      (b = speaker's estimate that L believes p)
  normative  P(acc) = 1 unless L said not-p  (a commitment to p licenses; to not-p blocks)
  both       P(acc) = b * [L did not say not-p]            (belief and commitments must both allow p)
  either     P(acc) = 1 if L said p, else b                (a commitment to p suffices; otherwise belief)
Listener-side prediction: P(Woher) = 1 - P(acc). Speaker side: P(ja) from the bet in ja_cg_model.
"""
import numpy as np
from ja_prototype import listener_posterior
from ja_bet_model import GRID

P = dict(k=1.0, c=3.0, lam=3.0, kappa=6.0, hedge=0.3, cost=0.2, g=0.5)


def belief(pi, e, m):
    return float((listener_posterior(pi, 20.0, P["kappa"], 0.8, e, m) * GRID).sum())


def p_acc(view, b, said):
    if view == "mentalist":
        return b
    if view == "normative":
        return 0.0 if said == "not-p" else 1.0
    if view == "both":
        return b * (0.0 if said == "not-p" else 1.0)
    if view == "either":
        return 1.0 if said == "p" else b
    raise ValueError(view)


def p_ja(acc):
    U = np.array([-P["k"], P["g"] - P["c"] * (1 - acc) - P["cost"], -P["k"] + P["hedge"] - P["cost"]])
    z = P["lam"] * U; p = np.exp(z - z.max()); return (p / p.sum())[1]


CASES = [("6a said p, doubts", "p", 0.25), ("6b said nothing, doubts", "none", 0.25), ("6c said not-p, believes", "not-p", 0.85), ("6d said nothing, believes", "none", 0.85)]
if __name__ == "__main__":
    for pi in (0.8, 0.4):
        print(f"\npublic acceptance pi = {pi}")
        print(f"{'case':26s}" + "".join(f"{v:>22s}" for v in ["mentalist", "normative", "both", "either"]))
        for name, said, e in CASES:
            b = belief(pi, e, 6)
            cells = [f"Woher {1-p_acc(v,b,said):.2f} / ja {p_ja(p_acc(v,b,said)):.2f}" for v in ["mentalist", "normative", "both", "either"]]
            print(f"{name:26s}" + "".join(f"{c:>22s}" for c in cells) + f"   (b={b:.2f})")
