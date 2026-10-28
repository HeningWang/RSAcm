"""N4: does ja persuade more than a bare assertion when p is new to the hearer?

Uses the protocol's nuisance draws (same seed) and an advertiser-like speaker prior.
Writes results/protocol/n4.csv (draw x ja-reading variant).

Usage:
  uv run --with-requirements requirements.txt python run_n4.py [--n-draws 400] [--seed 2027]
"""

from __future__ import annotations

import argparse
import logging
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

import landscape_model as m
import phenomena as ph
import run_protocol as protocol

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "protocol"
VARIANTS = ("full", "ja_strong_only", "ja_weak_only") + m.READING_VARIANTS

logger = logging.getLogger("n4")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-draws", type=int, default=400)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    rng = np.random.default_rng(args.seed)
    rows = []
    for draw in range(args.n_draws):
        nuisance = protocol.sample_nuisance(rng)
        for variant in VARIANTS:
            params = replace(m.Params(variant=variant, **nuisance), reliability=ph.ADVERTISER)
            post = m.posterior(params, hearer_knew=0)
            rows.append({"draw": draw, "variant": variant,
                         "ja_minus_bare": float(post["belief_p"][m.JA] - post["belief_p"][m.BARE])})
    out = pd.DataFrame(rows)
    out.to_csv(RESULTS_DIR / "n4.csv", index=False)
    summary = out.groupby("variant")["ja_minus_bare"].agg(
        share_positive=lambda x: (x > 0).mean(), median="median")
    logger.info("%s", summary.round(4).to_string())


if __name__ == "__main__":
    main()
