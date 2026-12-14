"""Assemble results.csv (SPEC s6) from stage row files. Implementer A."""
import csv
import sys

import common

COLS = ["set", "seed", "L", "condition", "delta", "ci", "early_stop", "steps_run", "tau_090", "tau_099",
        "cens_099", "final_R", "R_last10", "R_prev10", "R_w30k", "n_pass", "n_fail", "pass_rate",
        "mean_absdiff_pass", "mean_absdiff_fail"]
SET_ORDER = {"SANITY": 0, "REF": 1, "TUNE": 2, "CONF": 3, "CURVE": 4}
FLOATS = {"delta", "final_R", "R_last10", "R_prev10", "R_w30k", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"}


def fmt(c, v):
    if v is None:
        return ""
    if c in FLOATS:
        return repr(float(v))
    return str(int(v)) if not isinstance(v, str) else v


def main(files=("rows_stage0.json", "rows_stage1.json", "rows_stage2.json", "rows_stage3.json"), out="results.csv"):
    rows = []
    for f in files:
        rows.extend(common.load_rows(f))
    keys = set()
    for r in rows:
        k = (r["seed"], r["L"], r["condition"], r["delta"], r["early_stop"])
        if k in keys:
            sys.exit(f"duplicate key {k}")
        keys.add(k)
    rows.sort(key=lambda r: (SET_ORDER[r["set"]], r["seed"], r["condition"],
                             -1.0 if r["delta"] is None else r["delta"], r["early_stop"]))
    with open(common.path(out), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLS)
        for r in rows:
            w.writerow([fmt(c, r[c]) for c in COLS])
    counts = {}
    for r in rows:
        counts[r["set"]] = counts.get(r["set"], 0) + 1
    print("rows:", len(rows), counts)


if __name__ == "__main__":
    main()
