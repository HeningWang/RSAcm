"""Step 1-2 of the design analysis: parameter space partitioning and cell ranking.

For every model, cell and prior draw, compute P(utterance). Then
  (a) signatures: for each qualitative contrast, the share of prior draws in which a model
      predicts it (> +EPS), predicts the reverse (< -EPS) or predicts no contrast;
  (b) cell ranking: generalised Jensen-Shannon divergence between the models' prior-predictive
      mean distributions in each cell, overall and for focal model pairs.
Writes results/psp_signatures.csv, results/cell_ranking.csv, results/pair_ranking.csv.
"""
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

from competitors import MODELS, UTTERANCES, cells, choice_probs, sample_params

N, SEED, EPS = 2000, 11, 0.01
OUT = Path(__file__).parent / "results"
JA, BEK = UTTERANCES.index("ja"), UTTERANCES.index("bek")


def predict():
    rng = np.random.default_rng(SEED)
    prm = sample_params(N, rng)
    cell_list = list(cells())
    cache, pred = {}, {}
    for m in MODELS:
        pred[m] = {tuple(sorted(c.items())): choice_probs(m, c, prm, cache) for c in cell_list}
    return cell_list, pred


def mean_over(pred_m, utt, **fixed):
    """Mean P(utt) per prior draw over all cells matching `fixed`."""
    rows = [p[:, utt] for key, p in pred_m.items() if all(dict(key)[f] == v for f, v in fixed.items())]
    return np.mean(rows, axis=0)


def signatures(pred_m):
    j = lambda **f: mean_over(pred_m, JA, **{"heard": "news", **f})  # noqa: E731
    b = lambda **f: mean_over(pred_m, BEK, **{"heard": "news", **f})  # noqa: E731
    cert = lambda li, utt=j: utt(bs="bs_high", listener=li, last="none") - utt(bs="bs_low", listener=li, last="none")  # noqa: E731
    ally = lambda ng: (j(bs="bs_high", ng=ng, listener="in_stranger", last="none")  # noqa: E731
                       - j(bs="bs_high", ng=ng, listener="out_stranger", last="none"))
    return {
        "S1 more ja when community accepts p": j(pi="pi_high", listener="in_stranger", last="none")
        - j(pi="pi_mid", listener="in_stranger", last="none"),
        "S2 own certainty raises ja to in-group stranger": cert("in_stranger"),
        "S3 certainty effect larger for in-group than out-group stranger": cert("in_stranger") - cert("out_stranger"),
        "S4 certainty effect smaller for known listener": cert("in_stranger") - cert("known_agree"),
        "S5 ally effect larger when groups divided": ally("divided") - ally("agree"),
        "S6 less ja after a question than after no move": j(last="none") - j(last="asked"),
        "S7 less ja after not-p than after a question": j(last="asked") - j(last="notp"),
        "S8 certainty moves ja more than bek": cert("in_stranger") - cert("in_stranger", utt=b),
        "S9 more ja when L has heard p": j(heard="heard", listener="in_stranger", last="none")
        - j(heard="news", listener="in_stranger", last="none"),
        "S10 heard effect larger on controversial p": (
            j(heard="heard", ng="divided", pi="pi_mid", last="none") - j(heard="news", ng="divided", pi="pi_mid", last="none"))
        - (j(heard="heard", ng="agree", pi="pi_high", last="none") - j(heard="news", ng="agree", pi="pi_high", last="none")),
    }


def js(dists):
    """Generalised Jensen-Shannon divergence (bits) of equally weighted distributions."""
    d = np.clip(np.asarray(dists), 1e-12, 1)
    ent = lambda p: -(p * np.log2(p)).sum(-1)  # noqa: E731
    return ent(d.mean(0)) - ent(d).mean()


def main():
    OUT.mkdir(exist_ok=True)
    cell_list, pred = predict()

    rows = []
    for m in MODELS:
        for name, val in signatures(pred[m]).items():
            rows.append(dict(model=m, signature=name, pos=(val > EPS).mean(), neg=(val < -EPS).mean(),
                             median=np.median(val)))
    sig = pd.DataFrame(rows)
    sig.to_csv(OUT / "psp_signatures.csv", index=False)

    means = {m: {k: p.mean(0) for k, p in pred[m].items()} for m in MODELS}
    pairs = [("ours", "no_selfsampling"), ("ours", "fixed_mixture"), ("ours", "no_membership"),
             ("ours", "cg_known"), ("ours", "ours_discourse"), ("ours", "history_only"), ("ours", "cg_salience")]
    crow, prow = [], []
    for c in cell_list:
        key = tuple(sorted(c.items()))
        crow.append(dict(**c, js_all=js([means[m][key] for m in MODELS]),
                         **{f"pja_{m}": means[m][key][JA] for m in MODELS}))
        for a, b in pairs:
            prow.append(dict(**c, pair=f"{a} vs {b}", js=js([means[a][key], means[b][key]])))
    pd.DataFrame(crow).sort_values("js_all", ascending=False).to_csv(OUT / "cell_ranking.csv", index=False)
    pd.DataFrame(prow).sort_values(["pair", "js"], ascending=[True, False]).to_csv(OUT / "pair_ranking.csv", index=False)

    tab = sig.pivot(index="model", columns="signature", values="pos").reindex(list(MODELS))
    tab.columns = [c.split(" ")[0] for c in tab.columns]
    print("Share of prior draws producing each signature (pos > %.2f)" % EPS)
    print((100 * tab).round(0).astype(int).to_string())
    neg = sig.pivot(index="model", columns="signature", values="neg").reindex(list(MODELS))
    neg.columns = [c.split(" ")[0] for c in neg.columns]
    print("\nShare producing the reverse (neg < -%.2f)" % EPS)
    print((100 * neg).round(0).astype(int).to_string())


if __name__ == "__main__":
    main()
