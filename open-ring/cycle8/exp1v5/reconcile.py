#!/usr/bin/env python3
"""Exp 1 v5 reconciler (SPEC s10 S5). Compares A/ and B/ outputs. Writes reconcile_out.json and prints a summary."""
import csv, json, math, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
INT_COLS = ["steps_run","tau_050","tau_080","tau_090","tau_095","tau_099","tau_0995","cens_099","cens_0995","n_pass","n_fail"]
FLT_COLS = ["final_R","R_last10","R_prev10","R_w30k","pass_rate","mean_absdiff_pass","mean_absdiff_fail"]
def load(w):
    rows = list(csv.DictReader(open(w + "/results.csv")))
    d = {}
    for r in rows:
        key = (r["set"], int(r["seed"]), r["condition"], r["delta"])
        if key in d: print("DUP KEY", w, key)
        d[key] = r
    return rows, d
ra, A = load("A"); rb, B = load("B")
out = {"rows": {"A": len(ra), "B": len(rb)}}
out["rows_by_set"] = {w: {s: sum(1 for r in rows if r["set"] == s) for s in ("SANITY","REF","CONF")} for w, rows in (("A", ra), ("B", rb))}
ka, kb = set(A), set(B)
out["keys_only_A"] = sorted(map(str, ka - kb))[:20]; out["keys_only_B"] = sorted(map(str, kb - ka))[:20]
out["n_common_keys"] = len(ka & kb)
out["column_order_equal"] = list(ra[0].keys()) == list(rb[0].keys())
out["row_order_equal"] = [(r["set"], r["seed"], r["condition"], r["delta"]) for r in ra] == [(r["set"], r["seed"], r["condition"], r["delta"]) for r in rb]
common = sorted(ka & kb)
colstat = {}
for c in INT_COLS + FLT_COLS + ["L"]:
    mism = []; maxd = 0.0; n_gt = 0; n_blank_mis = 0
    for k in common:
        x, y = A[k][c], B[k][c]
        if x == y: continue
        if c in INT_COLS or c == "L":
            mism.append((k, x, y))
        else:
            if x == "" or y == "": mism.append((k, x, y)); n_blank_mis += 1; continue
            d = abs(float(x) - float(y)); maxd = max(maxd, d)
            if d > 1e-9: n_gt += 1; mism.append((k, x, y))
            else: mism.append(("<1e-9", k, x, y)) if False else None
    nz = sum(1 for k in common if A[k][c] != B[k][c])
    colstat[c] = {"n_mismatch_gt_tol_or_int": len([m for m in mism if m[0] != "<1e-9"]), "n_textually_different": nz, "max_abs_diff": maxd, "examples": [list(map(str, m)) for m in mism[:5]]}
out["columns"] = colstat
# tests by k
ta = json.load(open("A/analysis.json")); tb = json.load(open("B/analysis.json"))
def byk(t): return {v["k"]: (name, v) for name, v in t["tests"].items()}
Ak, Bk = byk(ta), byk(tb)
out["tests_n"] = {"A": len(Ak), "B": len(Bk)}
out["tests_k_only_A"] = sorted(set(Ak) - set(Bk)); out["tests_k_only_B"] = sorted(set(Bk) - set(Ak))
tmis = []; maxD = {"1-42": 0.0, "exploratory": 0.0}; maxlo = 0.0; maxhi = 0.0
rows = []
for k in sorted(set(Ak) & set(Bk)):
    na, a = Ak[k]; nb, b = Bk[k]
    rec = {"k": k, "nameA": na, "nameB": nb}
    for f in ("D","ci_lo","ci_hi"):
        va, vb = a.get(f), b.get(f)
        if va is None or vb is None:
            if va != vb: tmis.append((k, f, va, vb))
            continue
        d = abs(va - vb); rec[f] = d
    for f in ("n","verdict","exploratory","threshold","n_gate_cens","n_comp_cens","n_both_cens","guard"):
        if a.get(f) != b.get(f): tmis.append((k, f, a.get(f), b.get(f)))
    dd = max(rec.get("D", 0), rec.get("ci_lo", 0), rec.get("ci_hi", 0))
    (maxD.__setitem__("1-42", max(maxD["1-42"], dd)) if k <= 42 else maxD.__setitem__("exploratory", max(maxD["exploratory"], dd)))
    rows.append(rec)
out["test_numeric_max_abs_diff"] = maxD
out["test_mismatches"] = [list(map(str, m)) for m in tmis]
out["test_verdict_equal_all"] = all(Ak[k][1]["verdict"] == Bk[k][1]["verdict"] for k in set(Ak) & set(Bk))
out["primary_tests_1_42_verdict_equal"] = all(Ak[k][1]["verdict"] == Bk[k][1]["verdict"] for k in range(1, 43))
out["verdict_counts_A"] = {}; out["verdict_counts_B"] = {}
for w, K in (("A", Ak), ("B", Bk)):
    c = {}
    for k, (n, v) in K.items():
        key = ("primary" if k <= 42 else "exploratory") + ":" + str(v["verdict"]); c[key] = c.get(key, 0) + 1
    out["verdict_counts_" + w] = c
out["name_differences"] = [[r["k"], r["nameA"], r["nameB"]] for r in rows if r["nameA"] != r["nameB"]]
# v1
v1m = []; v1max = 0.0
for key in ta["v1"]:
    a, b = ta["v1"][key], tb["v1"].get(key)
    if b is None: v1m.append((key, "missing in B")); continue
    for f in a:
        if isinstance(a[f], float) or isinstance(b[f], float):
            if a[f] is None or b[f] is None:
                if a[f] != b[f]: v1m.append((key, f, a[f], b[f]))
            else: v1max = max(v1max, abs(a[f] - b[f]))
        elif a[f] != b[f]: v1m.append((key, f, a[f], b[f]))
out["v1_cells"] = len(ta["v1"]); out["v1_mismatches"] = [list(map(str, m)) for m in v1m]; out["v1_max_abs_diff"] = v1max
out["v1_keys_equal"] = set(ta["v1"]) == set(tb["v1"])
# cells, claims, band
out["cells_equal"] = {k: (ta["cells"][k]["passes"], tb["cells"][k]["passes"]) for k in ta["cells"]}
out["cells_pass_flags_equal"] = all(ta["cells"][k]["passes"] == tb["cells"][k]["passes"] for k in ta["cells"]) and set(ta["cells"]) == set(tb["cells"])
out["cells_failed_tests"] = {k: [ta["cells"][k]["failed_tests"], tb["cells"][k]["failed_tests"]] for k in ta["cells"] if ta["cells"][k]["failed_tests"] != tb["cells"][k]["failed_tests"]}
out["claims"] = {k: [ta["claims"][k], tb["claims"][k]] for k in ta["claims"]}
out["claims_equal"] = all(ta["claims"][k]["outcome"] == tb["claims"][k]["outcome"] and ta["claims"][k]["passing_cells"] == tb["claims"][k]["passing_cells"] and ta["claims"][k]["reasons"] == tb["claims"][k]["reasons"] for k in ta["claims"])
out["band"] = {k: [ta["proposed_band"][k], tb["proposed_band"][k]] for k in ta["proposed_band"]}
out["band_equal"] = all(ta["proposed_band"][k]["outcome"] == tb["proposed_band"][k]["outcome"] and ta["proposed_band"][k]["reasons"] == tb["proposed_band"][k]["reasons"] and ta["proposed_band"][k]["passing_cells"] == tb["proposed_band"][k]["passing_cells"] for k in ta["proposed_band"])
out["counts_equal"] = ta["counts"] == tb["counts"]; out["theta"] = [ta["theta"], tb["theta"]]
# descriptives
da, db = ta["descriptives"], tb["descriptives"]
dm = []; dmax = 0.0
for cell in da["per_cell"]:
    for c in da["per_cell"][cell]:
        a = da["per_cell"][cell][c]; b = db["per_cell"].get(cell, {}).get(c)
        if b is None: dm.append((cell, c, "missing")); continue
        nc_a = a.get("n_cens"); nc_b = b.get("n_censored", b.get("n_cens"))
        if nc_a != nc_b: dm.append((cell, c, "n_cens", nc_a, nc_b))
        for f in ("median_tau_star", "mean_ln_tau_star"):
            d = abs(a[f] - b[f]); dmax = max(dmax, d)
            if d > 1e-9: dm.append((cell, c, f, a[f], b[f]))
out["desc_per_cell_cells"] = [len(da["per_cell"]), len(db["per_cell"])]
out["desc_mismatches"] = [list(map(str, m)) for m in dm]; out["desc_max_abs_diff"] = dmax
cf_a, cf_b = da["control_faster_frac"], db["control_faster_fraction"]
cfm = [(g, c, cf_a[g][c], cf_b[g].get(c)) for g in cf_a for c in cf_a[g] if cf_a[g][c] != cf_b[g].get(c)]
out["control_faster_mismatches"] = [list(map(str, m)) for m in cfm]
out["orphans_equal"] = da["orphans"] == db["orphan_signature_count"]
out["orphans"] = da["orphans"]
out["argmin_A"] = da["argmin"]
out["argmin_B"] = {k: v["argmin_delta"] for k, v in db["argmin"].items()}
# sanity
sa, sb = ta["sanity"], tb["sanity"]
out["sanity_pass"] = {"A": {k: v["pass"] for k, v in sa.items()}, "B": {k: v["pass"] for k, v in sb.items()}}
# S5 level
integer_ok = all(colstat[c]["n_textually_different"] == 0 for c in INT_COLS + ["L"])
float_ok_frac = {c: 1 - sum(1 for k in common if A[k][c] != B[k][c] and (A[k][c] == "" or B[k][c] == "" or abs(float(A[k][c]) - float(B[k][c])) > 1e-9)) / len(common) for c in FLT_COLS}
out["float_frac_within_1e-9"] = float_ok_frac
strong = (len(ra) == 5172 and len(rb) == 5172 and ka == kb and integer_ok and all(v >= 0.99 for v in float_ok_frac.values())
          and maxD["1-42"] <= 1e-9 and out["test_verdict_equal_all"] and out["cells_pass_flags_equal"] and out["claims_equal"] and out["band_equal"])
out["S5_STRONG"] = strong
json.dump(out, open("reconcile_out.json", "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k not in ("columns", "claims", "band", "cells_equal", "argmin_A", "argmin_B", "orphans")}, indent=1, default=str)[:6000])
print("columns:", json.dumps({c: (v["n_textually_different"], v["max_abs_diff"]) for c, v in colstat.items()}))
