"""Parameter recovery: correlation between generating and fitted parameters when the generating
model is also the fitted model. Reads results/recovery_<n>.csv. Usage: python param_recovery.py N"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from recovery import param_names



def _nums(cell):
    """Numbers from a stored list such as '[np.float64(1.2), -0.3]'."""
    return [float(v) for v in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", cell.replace("float64", ""))]


df = pd.read_csv(Path(__file__).parent / "results" / f"recovery_{sys.argv[1]}.csv")
own = df[df.gen == df.fit]
rows = []
for m, g in own.groupby("gen", sort=False):
    tr = np.array([_nums(t) for t in g["true"]])
    es = np.array([_nums(e) for e in g["est"]])
    for j, n in enumerate(param_names(m)):
        rows.append(dict(model=m, param=n, r=np.corrcoef(tr[:, j], es[:, j])[0, 1]))
tab = pd.DataFrame(rows).pivot(index="model", columns="param", values="r")
print(tab.round(2).to_string())
