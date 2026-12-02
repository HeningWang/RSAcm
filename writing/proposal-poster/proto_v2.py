"""Prototype v2: accommodation from CG(p), no switch.
CG(p) = P(p | community prior pi, public history h). A listener statement of not-p is public evidence
(likelihood ratio LR) that lowers CG(p), and also evidence about the listener's belief.
P(acc | ja) = CG(p) + (1 - CG(p)) * E_S[b_L];  P(acc | bek) = CG(p).
Choice among bare / ja / bek / sviw as in ja_cg_model (bet with gain g, stake c).
Edge cases are 2x2 designs whose interaction follows from the structure, not from a fitted term.
"""
import numpy as np
from ja_prototype import listener_posterior
from ja_bet_model import GRID

P = dict(k=1.0, c=3.0, lam=3.0, kappa=6.0, hedge=0.3, cost=0.2, g=0.5, n0=20.0, LR=0.1)


def choice(pi, b_s, e, m, said_not_p=False, self_sampling=True, public=True):
    pi_ = pi if public else 0.5
    cg = pi_ * P["LR"] / (pi_ * P["LR"] + 1 - pi_) if said_not_p else pi_
    post = listener_posterior(pi_, P["n0"], P["kappa"], b_s if self_sampling else None, e, m)
    ebl = float((post * GRID).sum())
    acc_ja = cg + (1 - cg) * ebl
    U = np.array([-P["k"], P["g"] - P["c"] * (1 - acc_ja) - P["cost"], P["g"] - P["c"] * (1 - cg) - P["cost"], -P["k"] + P["hedge"] - P["cost"]])
    z = P["lam"] * U; p = np.exp(z - z.max()); p /= p.sum()
    return dict(zip(["bare", "ja", "bek", "sviw"], p))


def show(title, rows, cols, f):
    print(f"\n{title}")
    print(" " * 22 + "".join(f"{c:>16s}" for c in cols))
    for r in rows:
        print(f"{r:22s}" + "".join(f"{f(r, c):16.2f}" for c in cols))


if __name__ == "__main__":
    STRANGER = dict(e=0.5, m=0.0); FRIEND = dict(e=0.5, m=25.0)   # friend: L's (neutral) view is well known
    for ss in (True, False):
        show(f"E1 own belief x familiarity: P(ja)   [self-sampling={ss}]", ["stranger", "friend"], ["own belief .6", "own belief .95"],
             lambda r, c: choice(0.6, float(c.split()[-1]), **(STRANGER if r == "stranger" else FRIEND), self_sampling=ss)["ja"])
    for pub in (True, False):
        show(f"E2 community acceptance x familiarity: P(ja)   [public state={pub}]", ["stranger", "friend"], ["pi .5", "pi .85"],
             lambda r, c: choice(float(c.split()[-1]), 0.8, **(STRANGER if r == "stranger" else FRIEND), public=pub)["ja"])
    show("E3 listener's last move: P(ja)", ["listener asked", "listener said not-p"], ["pi .5", "pi .85"],
         lambda r, c: choice(float(c.split()[-1]), 0.8, e=0.3 if "said" in r else 0.5, m=4 if "said" in r else 0, said_not_p="said" in r)["ja"])
