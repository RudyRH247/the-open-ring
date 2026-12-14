"""Analysis (SPEC s7, s8). Run once after results.csv is complete. Writes analysis.json, REPORT.md, timing.json."""
import csv, json, math, os, time
import numpy as np
import stats
from stats import THETA, boot, verdict_v5, ni_verdict, v1_compute, tstar

HERE = os.environ.get("A_DIR") or os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
BASE = 505000
CS = {"0.5": "tau_050", "0.8": "tau_080", "0.9": "tau_090", "0.95": "tau_095", "0.99": "tau_099", "0.995": "tau_0995"}
INTC = ["seed", "L", "steps_run", "tau_050", "tau_080", "tau_090", "tau_095", "tau_099", "tau_0995", "cens_099", "cens_0995", "n_pass", "n_fail"]
FLC = ["final_R", "R_last10", "R_prev10", "R_w30k", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"]

rows = list(csv.DictReader(open(os.path.join(HERE, "results.csv"))))
counts = {}
cell = {}
for r in rows:
    counts[r["set"]] = counts.get(r["set"], 0) + 1
    if r["set"] != "CONF":
        continue
    d = {}
    for c in INTC:
        d[c] = None if r[c] == "" else int(r[c])
    for c in FLC:
        d[c] = None if r[c] == "" else float(r[c])
    key = (r["condition"], None if r["delta"] == "" else float(r["delta"]))
    cell.setdefault(key, {})[d["seed"]] = d
SEEDS = list(range(5000, 5256))
for k, v in cell.items():
    assert sorted(v.keys()) == SEEDS, k
assert len(cell) == 20


def nullof(var):
    return "N_B" if var == "B" else "N_Bf"


def lr_vals(X, Y, col, seeds=SEEDS):
    return [math.log(tstar(Y[s][col])) - math.log(tstar(X[s][col])) for s in seeds]


tests = {}
v1 = {}


def htest(k, name, var, delta, X, Y, col, guards, exploratory, label_var=None):
    D, lo, hi, n = boot(lr_vals(X, Y, col), BASE, k)
    gc = sum(1 for s in SEEDS if X[s][col] is None)
    cc = sum(1 for s in SEEDS if Y[s][col] is None)
    bc = sum(1 for s in SEEDS if X[s][col] is None and Y[s][col] is None)
    vd = verdict_v5(D, lo, hi)
    g = []
    if guards:
        if vd == "FALSIFIED" and cc > 25:
            vd = "INCONCLUSIVE-CENSORED"; g.append("G-CENS")
        if vd == "SUPPORTED" and gc > 25:
            vd = "INCONCLUSIVE-CENSORED"; g.append("G-GATE")
    guard = "none" if not g else ("both" if len(g) == 2 else g[0])
    thr = [c for c, t in CS.items() if t == col][0]
    key = "%d_%s_%s_%s" % (k, name, label_var or var, repr(delta))
    tests[key] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": vd, "exploratory": exploratory,
                  "threshold": float(thr), "n_gate_cens": gc, "n_comp_cens": cc, "n_both_cens": bc, "guard": guard,
                  "mechanical": not guards, "gcens_condition": cc > 25, "ggate_condition": gc > 25}
    return key


def nitest(k, var, delta, X, exploratory):
    x = [X[s]["R_last10"] - cell[("open", None)][s]["R_last10"] for s in SEEDS]
    D, lo, hi, n = boot(x, BASE, k)
    key = "%d_NI_%s_%s" % (k, var, repr(delta))
    tests[key] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": ni_verdict(lo), "exploratory": exploratory,
                  "threshold": "level", "n_gate_cens": None, "n_comp_cens": None, "n_both_cens": None, "guard": "none",
                  "min_x": min(x), "n_below_margin": sum(1 for q in x if q < -0.01)}
    return key


def v1test(k, var, delta, X, Nn, exploratory):
    r = v1_compute(SEEDS, X, Nn, BASE, k)
    v1["%s_%s" % (var, repr(delta))] = r
    key = "%d_V1_%s_%s" % (k, var, repr(delta))
    tests[key] = {"k": k, "D": r["D"], "ci_lo": r["ci_lo"], "ci_hi": r["ci_hi"], "n": r["n_eval"], "verdict": r["verdict"],
                  "exploratory": exploratory, "threshold": None, "n_gate_cens": None, "n_comp_cens": None, "n_both_cens": None,
                  "guard": "none", "a": r["a"]}
    return key


def cell_tests(kbase, var, delta, exploratory):
    X = cell[(var, delta)]; Nn = cell[(nullof(var), delta)]; O = cell[("open", None)]
    ks = {}
    ks["HO99"] = htest(kbase + 1, "HO99", var, delta, X, O, "tau_099", True, exploratory)
    ks["HN99"] = htest(kbase + 2, "HN99", var, delta, X, Nn, "tau_099", True, exploratory)
    ks["HO995"] = htest(kbase + 3, "HO995", var, delta, X, O, "tau_0995", True, exploratory)
    ks["HN995"] = htest(kbase + 4, "HN995", var, delta, X, Nn, "tau_0995", True, exploratory)
    ks["NI"] = nitest(kbase + 5, var, delta, X, exploratory)
    ks["V1"] = v1test(kbase + 6, var, delta, X, Nn, exploratory)
    return ks


PRIMARY = [("B", 2.2), ("B", 2.4), ("B", 2.6), ("B_fixed", 1.8), ("B_fixed", 2.0), ("B_fixed", 2.2), ("B_fixed", 2.4)]
XPROP = [("B", 2.0, 100), ("B_fixed", 2.6, 106)]
GATES = [("B", 2.0), ("B", 2.2), ("B", 2.4), ("B", 2.6), ("B_fixed", 1.8), ("B_fixed", 2.0), ("B_fixed", 2.2), ("B_fixed", 2.4), ("B_fixed", 2.6)]
CT = {}
for p, (var, d) in enumerate(PRIMARY):
    CT[(var, d)] = cell_tests(6 * p, var, d, False)
for var, d, kb in XPROP:
    CT[(var, d)] = cell_tests(kb, var, d, True)

# exploratory gate-cell tests
C_ = cell[("control", None)]; O_ = cell[("open", None)]
for g, (var, d) in enumerate(GATES):
    X = cell[(var, d)]; Nn = cell[(nullof(var), d)]
    htest(121 + g, "XC99", var, d, X, C_, "tau_099", False, True)
    htest(131 + g, "XC995", var, d, X, C_, "tau_0995", False, True)
    htest(141 + g, "XC09", var, d, X, C_, "tau_090", False, True)
    htest(151 + g, "XO09", var, d, X, O_, "tau_090", False, True)
    htest(161 + g, "XTHROT", var, d, Nn, O_, "tau_099", False, True, label_var=nullof(var))
    x = [X[s]["R_last10"] - C_[s]["R_last10"] for s in SEEDS]
    D, lo, hi, n = boot(x, BASE, 171 + g)
    tests["%d_XLEVEL_%s_%s" % (171 + g, var, repr(d))] = {"k": 171 + g, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": None,
        "exploratory": True, "threshold": "level", "n_gate_cens": None, "n_comp_cens": None, "n_both_cens": None, "guard": "none"}
    ss = [s for s in SEEDS if X[s]["tau_099"] is not None and O_[s]["tau_099"] is not None]
    D, lo, hi, n = boot(lr_vals(X, O_, "tau_099", ss), BASE, 181 + g)
    tests["%d_XSENS_%s_%s" % (181 + g, var, repr(d))] = {"k": 181 + g, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n,
        "verdict": verdict_v5(D, lo, hi) if n > 0 else "NOT EVALUABLE", "exploratory": True, "threshold": 0.99,
        "n_gate_cens": 0, "n_comp_cens": 0, "n_both_cens": 0, "guard": "none", "mechanical": True,
        "n_excluded": 256 - n}


def cname(var, d):
    return "%s_%s" % (var, repr(d))


cells_out = {}
for (var, d), ks in CT.items():
    failed = []
    for nm in ("HO99", "HN99", "HO995", "HN995"):
        if tests[ks[nm]]["verdict"] != "SUPPORTED":
            failed.append(ks[nm])
    if tests[ks["NI"]]["verdict"] != "PASS":
        failed.append(ks["NI"])
    if tests[ks["V1"]]["verdict"] != "PASS":
        failed.append(ks["V1"])
    cells_out[cname(var, d)] = {"passes": not failed, "failed_tests": failed}


def decide(clist):
    vs = {c: {nm: tests[CT[c][nm]]["verdict"] for nm in CT[c]} for c in clist}
    passing = [cname(*c) for c in clist if cells_out[cname(*c)]["passes"]]
    reasons = {}

    def add(r, c):
        reasons.setdefault(r, []).append(cname(*c))
    for c in clist:
        v = vs[c]
        if v["V1"] == "GATE-INACTIVE": add("GATE INACTIVE", c)
        if v["V1"] == "NOT EVALUABLE": add("VALIDITY NOT ESTABLISHED", c)
        if v["HO99"] != "SUPPORTED" or v["HO995"] != "SUPPORTED": add("NO SPEED GAIN OVER OPEN", c)
        if (v["HO99"] == "SUPPORTED" and v["HN99"] != "SUPPORTED") or (v["HO995"] == "SUPPORTED" and v["HN995"] != "SUPPORTED"):
            add("THROTTLING NOT EXCLUDED", c)
        if (v["HO99"] == "SUPPORTED" and v["HO995"] != "SUPPORTED") or (v["HN99"] == "SUPPORTED" and v["HN995"] != "SUPPORTED"):
            add("ORPHAN/THRESHOLD SENSITIVE", c)
        hs = [v[n] for n in ("HO99", "HN99", "HO995", "HN995")]
        if "FALSIFIED" in hs: add("FALSIFIED", c)
        if "INCONCLUSIVE" in hs or "INCONCLUSIVE-CENSORED" in hs: add("INCONCLUSIVE", c)
        if v["NI"] == "FAIL": add("LEVEL COST", c)
    if any(vs[c]["V1"] == "FAIL" for c in clist):
        out = "VOID"
    elif len(passing) == len(clist):
        out = "ADOPTED"
    elif passing:
        out = "PARTIAL"
    else:
        out = "NOT ADOPTED"
    rl = [] if out == "ADOPTED" else ["%s: %s" % (r, ", ".join(cs)) for r, cs in reasons.items()]
    return {"outcome": out, "passing_cells": passing, "reasons": rl}


claims = {"B5": decide([("B", 2.2), ("B", 2.4), ("B", 2.6)]),
          "Bf5": decide([("B_fixed", 1.8), ("B_fixed", 2.0), ("B_fixed", 2.2), ("B_fixed", 2.4)])}
pb = {"B": decide([("B", 2.0), ("B", 2.2), ("B", 2.4), ("B", 2.6)]),
      "B_fixed": decide([("B_fixed", 2.0), ("B_fixed", 2.2), ("B_fixed", 2.4), ("B_fixed", 2.6)])}
proposed_band = {k: {"outcome": v["outcome"], "reasons": v["reasons"], "passing_cells": v["passing_cells"]} for k, v in pb.items()}

# descriptives
ALLC = [("control", None), ("open", None)] + GATES + [(nullof(v), d) for v, d in GATES]
desc = {"per_cell": {}, "control_faster_frac": {}, "orphans": {}, "argmin": {}}
for var, d in ALLC:
    nm = var if d is None else cname(var, d)
    X = cell[(var, d)]
    per = {}
    for c, col in CS.items():
        ts = [tstar(X[s][col]) for s in SEEDS]
        per[c] = {"n_cens": sum(1 for s in SEEDS if X[s][col] is None), "median_tau_star": float(np.median(ts)),
                  "mean_ln_tau_star": math.fsum(math.log(t) for t in ts) / 256}
    desc["per_cell"][nm] = per
    desc["orphans"][nm] = sum(1 for s in SEEDS if 0.985 <= X[s]["R_last10"] < 0.995)
for var, d in GATES:
    X = cell[(var, d)]
    desc["control_faster_frac"][cname(var, d)] = {c: sum(1 for s in SEEDS if tstar(C_[s][col]) < tstar(X[s][col])) / 256 for c, col in CS.items()}
for var in ("B", "B_fixed"):
    gs = [(v, d) for v, d in GATES if v == var]
    desc["argmin"][var] = {c: repr(min(gs, key=lambda g: desc["per_cell"][cname(*g)][c]["mean_ln_tau_star"])[1]) for c in ("0.99", "0.995")}

s0 = json.load(open(os.path.join(HERE, "work", "stage0.json")))
t1 = json.load(open(os.path.join(HERE, "work", "stage1_timing.json")))
analysis = {"sanity": s0["sanity"], "tests": dict(sorted(tests.items(), key=lambda kv: kv[1]["k"])), "v1": v1, "cells": cells_out,
            "claims": claims, "proposed_band": proposed_band, "descriptives": desc, "counts": {"rows_by_set": counts}, "theta": THETA}
json.dump(analysis, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
an_wall = time.time() - T0
timing = {"stage0": s0["timing"], "stage1": t1,
          "projection_after_stage0_single_core_s": s0["timing"]["projection_single_core_total_s"],
          "single_core_total_after_stage1_s": s0["timing"]["stage0_cpu_s"] + t1["stage1_cpu_s"],
          "stage1_us_per_step": t1["stage1_cpu_s"] / t1["stage1_steps"] * 1e6,
          "analysis_wall_s": an_wall, "analysis_cpu_s": time.process_time()}
json.dump(timing, open(os.path.join(HERE, "timing.json"), "w"), indent=1)


# REPORT
def f(x, p=4):
    return "—" if x is None else ("%+.*f" % (p, x))


L = []
w = L.append
w("# Exp 1 v5 — REPORT, implementer A\n\nGenerated by analyze.py from results.csv. No interpretation beyond the frozen rules (SPEC s8). theta = ln 1.5 = %.6f.\n" % THETA)
w("## 1. Stage 0 sanity gates\n\n| gate | pass | details |\n|---|---|---|")
for k, v in s0["sanity"].items():
    w("| %s | %s | %s |" % (k, v["pass"], json.dumps(v["details"]).replace("|", "/")))
w("\n## 2. Primary tests k = 1..42 (CONF seeds 5000..5255, n = 256)\n")
w("| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both cens | guard |\n|---|---|---|---|---|---|---|---|---|---|---|")
for key, t in analysis["tests"].items():
    if t["k"] > 42: continue
    lr = t["threshold"] not in ("level", None)
    p = 4 if lr or "V1" in key else 5
    w("| %d | %s | %s | [%s, %s] | %d | %s | %s | %s | %s | %s | %s |" % (t["k"], key, f(t["D"], p), f(t["ci_lo"], p), f(t["ci_hi"], p), t["n"],
      ("%.3f" % math.exp(t["D"])) if lr else "—", t["verdict"], t["n_gate_cens"] if lr else "—", t["n_comp_cens"] if lr else "—",
      t["n_both_cens"] if lr else "—", t["guard"]))
w("\nNI detail (min per-seed x_s, seeds with x_s < -0.01):\n")
for key, t in analysis["tests"].items():
    if "_NI_" in key:
        w("- %s: min %+.7f, below margin %d" % (key, t["min_x"], t["n_below_margin"]))
w("\n## 3. V1 (validity)\n\n| cell | a | n_eval | D | 95% CI | mean g gate | mean g null | verdict |\n|---|---|---|---|---|---|---|---|")
for c, r in v1.items():
    w("| %s | %d | %d | %s | [%s, %s] | %s | %s | %s |" % (c, r["a"], r["n_eval"], f(r["D"]), f(r["ci_lo"]), f(r["ci_hi"]), f(r["mean_g_gate"]), f(r["mean_g_null"]), r["verdict"]))
w("\n## 4. Cells and claims\n\n| cell | passes | failed tests |\n|---|---|---|")
for c, r in cells_out.items():
    w("| %s | %s | %s |" % (c, r["passes"], ", ".join(r["failed_tests"]) or "—"))
for k, v in claims.items():
    w("\n**Claim_%s: %s.** Passing cells: %s. Reasons: %s" % (k, v["outcome"], ", ".join(v["passing_cells"]) or "none", "; ".join(v["reasons"]) or "none"))
w("\n## 5. Exploratory (EXPLORATORY, no adoption weight)\n\n### X-PROP cells (k 101-112; guards applied) — see table rows below and cell table above\n")
w("| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | guard |\n|---|---|---|---|---|---|---|---|---|---|")
for key, t in analysis["tests"].items():
    if t["k"] <= 42: continue
    lr = t["threshold"] not in ("level", None)
    p = 4 if lr or "V1" in key else 5
    w("| %d | %s | %s | [%s, %s] | %d | %s | %s%s | %s | %s | %s |" % (t["k"], key, f(t["D"], p), f(t["ci_lo"], p), f(t["ci_hi"], p), t["n"],
      ("%.3f" % math.exp(t["D"])) if lr and t["D"] is not None else "—", t["verdict"], " (mechanical)" if t.get("mechanical") else "",
      t["n_gate_cens"] if t["n_gate_cens"] is not None else "—", t["n_comp_cens"] if t["n_comp_cens"] is not None else "—", t["guard"]))
w("\nX-0.9 (tests 141-149: gate vs control at 0.9; negative D means control reaches 0.9 sooner) and X-CTRL (121-139: gate vs control at 0.99/0.995; control censoring makes these lower bounds) are in the table above with equal prominence.\n")
for k, v in proposed_band.items():
    w("**Proposed band {2.0, 2.2, 2.4, 2.6}, %s (mechanical, exploratory): %s.** Passing cells: %s. Reasons: %s\n" % (k, v["outcome"], ", ".join(v["passing_cells"]) or "none", "; ".join(v["reasons"]) or "none"))
w("## 6. Descriptives (CONF, n = 256; censored tau* = 300000)\n")
for c in CS:
    w("\n### c = %s\n\n| cell | censored | median tau* | mean ln tau* | frac control strictly faster |\n|---|---|---|---|---|" % c)
    for nm, per in desc["per_cell"].items():
        cf = desc["control_faster_frac"].get(nm, {}).get(c)
        w("| %s | %d | %.1f | %.6f | %s |" % (nm, per[c]["n_cens"], per[c]["median_tau_star"], per[c]["mean_ln_tau_star"], "—" if cf is None else "%.4f" % cf))
w("\n### Orphan-signature counts (0.985 <= R_last10 < 0.995)\n\n" + ", ".join("%s: %d" % kv for kv in desc["orphans"].items()))
w("\n\nArgmin of mean ln tau* (descriptive only): %s\n" % json.dumps(desc["argmin"]))
w("## 7. Timing\n\n" + "\n".join("- %s: %s" % (k, json.dumps(v)) for k, v in timing.items()))
w("\n## 8. Ambiguities and deviations\n\n### ambiguities.md\n\n" + open(os.path.join(HERE, "ambiguities.md")).read() + "\n\n### deviations.md\n\n" + open(os.path.join(HERE, "deviations.md")).read())
w("\nRows by set: %s" % json.dumps(counts))
open(os.path.join(HERE, "REPORT.md"), "w").write("\n".join(L) + "\n")
print("analysis done", json.dumps({k: v["outcome"] for k, v in claims.items()}))
