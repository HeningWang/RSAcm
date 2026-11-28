"""Pilot: can an LLM estimate public acceptance (mu_p) of the norming claims?

Asks the norming question to an LLM n times per claim (temperature 1) and correlates the
mean with the human norming means. Usage: python elicit_acceptance.py [--n 20] [--model gpt-4.1-mini]
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent / "results"
QUESTION = ("Wie sehr gilt diese Aussage in der deutschen Gesellschaft als allgemein anerkannt? "
            "Antworte nur mit einer Zahl von 0 (gar nicht) bis 100 (völlig).\n\nAussage: {claim}")


def ask_openai(model: str, prompt: str) -> str:
    body = json.dumps({"model": model, "temperature": 1.0,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=body, headers={
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def ask_ollama(model: str, prompt: str) -> str:
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 1.0}}).encode()
    req = urllib.request.Request("http://localhost:11434/api/generate", data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["response"]


def parse(text: str) -> float | None:
    m = re.search(r"\d{1,3}", text)
    return float(m.group()) if m and 0 <= float(m.group()) <= 100 else None


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--model", default="gpt-4.1-mini")
    ap.add_argument("--backend", choices=("openai", "ollama"), default="openai")
    args = ap.parse_args()
    ask = ask_openai if args.backend == "openai" else ask_ollama
    norm = pd.read_csv(ROOT / "analysis" / "norming_exp" / "data" / "norming_summary.csv")
    rows = []
    for _, item in norm.iterrows():
        for i in range(args.n):
            try:
                val = parse(ask(args.model, QUESTION.format(claim=item.claim)))
            except Exception as err:  # noqa: BLE001 - log and continue with the next sample
                logging.warning("%s sample %d failed: %s", item.topic, i, err)
                val = None
            rows.append({"topic": item.topic, "sample": i, "llm": val})
    OUT.mkdir(exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / f"acceptance_{args.model.replace(':', '_')}.csv", index=False)
    summ = df.groupby("topic").llm.agg(["mean", "std", "count"]).join(
        norm.set_index("topic")[["mean_pc_prop_rating", "sd_pc_prop_rating"]])
    logging.info("%s\nPearson r = %.2f, Spearman rho = %.2f", summ.round(1),
                 summ["mean"].corr(summ.mean_pc_prop_rating),
                 summ["mean"].corr(summ.mean_pc_prop_rating, method="spearman"))


if __name__ == "__main__":
    main()
