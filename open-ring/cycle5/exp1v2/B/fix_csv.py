"""Deviation fix 1: sim.py's fmt() wrote some numpy float64 values as 'np.float64(x)' (repr of numpy scalar).
Value-preserving rewrite: strip the wrapper. Original kept as results_v1_raw.csv."""
import csv, re, shutil
from pathlib import Path
H = Path(__file__).resolve().parent
shutil.copy(H/"results.csv", H/"results_v1_raw.csv")
pat = re.compile(r"^np\.float64\((.*)\)$")
rows = list(csv.reader(open(H/"results_v1_raw.csv")))
n = 0; cols = {}
for r in rows[1:]:
    for k, x in enumerate(r):
        m = pat.match(x)
        if m:
            r[k] = m.group(1); n += 1; cols[rows[0][k]] = cols.get(rows[0][k], 0) + 1
            assert float(r[k]) == float(m.group(1))
with open(H/"results.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("cells rewritten:", n, cols)
