"""Default-parameter mechanism values for the slides (framework v2, full model).

Listener who did not know p, discussion-partner reliability (phenomena.DISCUSSANT).
Run from modeling/cg_rsa_prototype/:
  PYTHONPATH=. uv run --with-requirements requirements.txt python ../../writing/slides-2026-10/mechanism_values.py
"""
from dataclasses import replace
from pathlib import Path
import csv

import landscape_model as m
import phenomena as ph

OUT = Path(__file__).resolve().parent / "figures" / "mechanism_values.csv"
params = replace(m.Params(), reliability=ph.DISCUSSANT)
rows = []
for knew in (0, 1):
    post = m.posterior(params, hearer_knew=knew)
    for name, u in (("bare", m.BARE), ("ja", m.JA), ("bekanntlich", m.BEK)):
        for quantity in ("trust", "belief_p", "goal"):
            rows.append({"hearer_knew": knew, "utterance": name, "quantity": quantity,
                         "value": round(float(post[quantity][u]), 4)})
with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(OUT.read_text())
