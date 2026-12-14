"""Assemble results.csv from stage row files (SPEC s6)."""
import csv, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLS = ["set", "seed", "L", "condition", "delta", "ci", "early_stop", "steps_run", "tau_090", "tau_099", "cens_099",
        "final_R", "R_last10", "R_prev10", "R_w30k", "n_pass", "n_fail", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"]
ORDER = {"SANITY": 0, "REF": 1, "TUNE": 2, "CONF": 3, "CURVE": 4}


def fmt(v):
    if v is None:
        return ""
    if isinstance(v, float):
        return repr(v)
    return str(v)


rows = []
for f in ["stage0_rows.json", "stage1_rows.json", "stage2_rows.json", "stage3_rows.json"]:
    rows += json.loads((HERE / f).read_text())
keys = [(r["seed"], r["L"], r["condition"], r["delta"], r["early_stop"]) for r in rows]
assert len(keys) == len(set(keys)), "duplicate key"
rows.sort(key=lambda r: (ORDER[r["set"]], r["seed"], r["condition"], -1.0 if r["delta"] == "" else float(r["delta"])))
with open(HERE / "results.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(COLS)
    for r in rows:
        w.writerow([fmt(r[c]) for c in COLS])
cnt = {}
for r in rows:
    cnt[r["set"]] = cnt.get(r["set"], 0) + 1
print("results.csv rows:", len(rows), cnt)
