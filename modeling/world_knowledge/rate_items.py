"""Pilot world-knowledge ratings for the running example (German prompt, Claude Opus 5.5).

Each proposition is rated N_SAMPLES times on four 0-1 scales that map onto model inputs:
known -> ctx.known (listener's own evidence), disputability -> d, listener_acceptance -> m,
public_acceptance -> pi. The model never sees ja, other markers, the listener's previous turn
or any theory. Pilot status: uncalibrated until compared with human norming.

Usage: python rate_items.py [--samples 10]   (needs ANTHROPIC_API_KEY or an `ant auth login` profile)
Writes results/ratings_raw.jsonl and results/ratings_summary.csv.
"""

from __future__ import annotations

import argparse
import csv
import json
import logging
import statistics
from pathlib import Path

import anthropic

HERE = Path(__file__).parent
MODEL = "claude-opus-5-5"
SCALES = ("known", "disputability", "listener_acceptance", "public_acceptance")

PROMPT = """Du liest eine Aussage und eine kurze Beschreibung der Situation, in der eine Person sie zu einer anderen sagt.
Beantworte vier Fragen zur Aussage und zur angesprochenen Person. Beurteile nicht, wie gut die Aussage formuliert ist.

Situation: {situation}
Aussage (von der sprechenden Person zur angesprochenen Person): „{proposition}“

F1 (bekannt). Wie wahrscheinlich ist es, dass die angesprochene Person schon bevor die Aussage fällt aus eigener Erfahrung oder eigenen Belegen weiß, ob die Aussage stimmt?
0 = sie weiß es mit Sicherheit nicht; 0,5 = genauso wahrscheinlich wie nicht; 1 = sie weiß es mit Sicherheit schon.

F2 (strittig). Wie weit können vernünftige, gut informierte Menschen darüber uneinig sein, ob die Aussage stimmt?
0 = kein Raum für Uneinigkeit (eine schlichte Tatsache, die jede Person bestätigen würde, die es wissen kann); 0,5 = informierte Menschen sind oft uneinig; 1 = reine Meinungs- oder Geschmackssache.

F3 (Zustimmung der angesprochenen Person). Wie stark würde eine typische Person in der Lage der angesprochenen Person die Aussage für wahr halten, bevor die sprechende Person etwas sagt?
0 = sie hielte sie fest für falsch; 0,5 = sie hätte keine Tendenz; 1 = sie hielte sie fest für wahr.

F4 (öffentliche Zustimmung). Wie verbreitet ist es unter Erwachsenen in Deutschland allgemein, die Aussage für wahr zu halten?
0 = fast niemand hält sie für wahr; 0,5 = die Meinungen sind gleich verteilt, oder die meisten haben keine Meinung; 1 = fast alle halten sie für wahr.

Gib Zahlen zwischen 0 und 1 an und begründe in einem Satz."""

SCHEMA = {
    "type": "object",
    "properties": {
        "known": {"type": "number"},
        "disputability": {"type": "number"},
        "listener_acceptance": {"type": "number"},
        "public_acceptance": {"type": "number"},
        "reason": {"type": "string"},
    },
    "required": [*SCALES, "reason"],
    "additionalProperties": False,
}


def rate_once(client: anthropic.Anthropic, item: dict) -> dict:
    """One rating; raises ValueError on a refusal or an out-of-range value."""
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": PROMPT.format(**item)}],
    )
    if response.stop_reason == "refusal":
        raise ValueError(f"refusal on {item['id']}: {response.stop_details}")
    text = next(b.text for b in response.content if b.type == "text")
    rating = json.loads(text)
    for s in SCALES:
        if not 0.0 <= rating[s] <= 1.0:
            raise ValueError(f"{item['id']}: {s}={rating[s]} outside [0, 1]")
    return {"id": item["id"], "served_by": response.model, **rating}


def summarise(rows: list[dict], items: list[dict]) -> list[dict]:
    out = []
    for item in items:
        mine = [r for r in rows if r["id"] == item["id"]]
        rec = {"id": item["id"], "proposition": item["proposition"], "expected_cell": item["expected_cell"], "n": len(mine)}
        for s in SCALES:
            vals = [r[s] for r in mine]
            rec[f"{s}_mean"] = round(statistics.fmean(vals), 3) if vals else None
            rec[f"{s}_sd"] = round(statistics.pstdev(vals), 3) if len(vals) > 1 else None
        out.append(rec)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=10)
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    items = json.loads((HERE / "items.json").read_text())
    client = anthropic.Anthropic()
    rows, failures = [], []
    for item in items:
        for k in range(args.samples):
            try:
                rows.append({**rate_once(client, item), "sample": k})
            except (ValueError, json.JSONDecodeError) as err:
                failures.append(str(err))
                logging.warning(str(err))
            except anthropic.APIStatusError as err:
                failures.append(f"{item['id']}: HTTP {err.status_code}")
                logging.error(f"{item['id']}: HTTP {err.status_code} {err.message}")
        logging.info(f"{item['id']}: {sum(r['id'] == item['id'] for r in rows)} ratings")
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    (out / "ratings_raw.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    summary = summarise(rows, items)
    with (out / "ratings_summary.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)
    logging.info(f"{len(rows)} ratings, {len(failures)} failures; results in {out}")


if __name__ == "__main__":
    main()
