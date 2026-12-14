"""Exp1 v5 implementer B: analysis (SPEC s7, s8) and REPORT.md. Run once after results.csv is complete.
Usage: python3 analysis.py [results.csv] [outdir]"""
import json, math, os, sys, time, datetime
import numpy as np
import stats5 as S

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = 505000
THETA = S.THETA
SEEDS = list(range(5000, 5256))
NULL = {"B": "N_B", "B_fixed": "N_Bf"}
PRIMARY = [("B", 2.2), ("B", 2.4), ("B", 2.6), ("B_fixed", 1.8), ("B_fixed", 2.0), ("B_fixed", 2.2),
           ("B_fixed", 2.4)]
XPROP = [("B", 2.0, 100), ("B_fixed", 2.6, 106)]
GATES = [("B", 2.0), ("B", 2.2), ("B", 2.4), ("B", 2.6), ("B_fixed", 1.8), ("B_fixed", 2.0),
         ("B_fixed", 2.2), ("B_fixed", 2.4), ("B_fixed", 2.6)]
JN = {1: "HO99", 2: "HN99", 3: "HO995", 4: "HN995", 5: "NI", 6: "V1"}
CLAIMS = {"B5": [("B", 2.2), ("B", 2.4), ("B", 2.6)],
          "Bf5": [("B_fixed", 1.8), ("B_fixed", 2.0), ("B_fixed", 2.2), ("B_fixed", 2.4)]}
PBAND = {"B": [("B", 2.0), ("B", 2.2), ("B", 2.4), ("B", 2.6)],
         "B_fixed": [("B_fixed", 2.0), ("B_fixed", 2.2), ("B_fixed", 2.4), ("B_fixed", 2.6)]}
REASON_ORDER = ["GATE INACTIVE", "VALIDITY NOT ESTABLISHED", "NO SPEED GAIN OVER OPEN",
                "THROTTLING NOT EXCLUDED", "ORPHAN/THRESHOLD SENSITIVE", "FALSIFIED", "INCONCLUSIVE",
                "LEVEL COST"]
CS = [0.5, 0.8, 0.9, 0.95, 0.99, 0.995]


def ck(v, d):
    return f"{v}_{d!r}"


def main():
    t0 = time.time(); c0 = time.process_time()
    rpath = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "results.csv")
    outdir = sys.argv[2] if len(sys.argv) > 2 else HERE
    rows = S.read_csv(rpath)
    counts = {}
    for r in rows:
        counts[r["set"]] = counts.get(r["set"], 0) + 1
    conf = {}
    for r in rows:
        if r["set"] != "CONF":
            continue
        conf.setdefault((r["condition"], r["delta"]), {})[int(r["seed"])] = r
    assert len(conf) == 20, sorted(conf)
    for kk, v in conf.items():
        assert sorted(v) == SEEDS, kk
        for r in v.values():
            assert int(r["steps_run"]) == 300000

    def cell(v, d):
        return conf[(v, repr(float(d)) if d is not None else "")]
    ctl = cell("control", None); opn = cell("open", None)
    tests = {}

    def cens(X, c, s):
        return S.is_cens(X[s], S.CCOL[c])

    def lr_test(k, key, X, Y, c, exploratory, guards, mechanical, seeds=SEEDS):
        col = S.CCOL[c]
        x = [math.log(S.tau_star(Y[s], col)) - math.log(S.tau_star(X[s], col)) for s in seeds]
        D, lo, hi, n = S.bootstrap(x, k, BASE)
        ng = sum(1 for s in SEEDS if cens(X, c, s)); nc = sum(1 for s in SEEDS if cens(Y, c, s))
        nb = sum(1 for s in SEEDS if cens(X, c, s) and cens(Y, c, s))
        v = S.h_verdict_v5(lo, hi)
        guard = "none"
        if guards:
            gc = nc > 25; gg = ng > 25
            if gc and v == "FALSIFIED":
                v = "INCONCLUSIVE-CENSORED"
            if gg and v == "SUPPORTED":
                v = "INCONCLUSIVE-CENSORED"
            guard = "both" if (gc and gg) else ("G-CENS" if gc else ("G-GATE" if gg else "none"))
        tests[key] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": v,
                      "exploratory": exploratory, "threshold": c, "n_gate_cens": ng,
                      "n_comp_cens": nc, "n_both_cens": nb, "guard": guard,
                      "mechanical": mechanical, "exp_D": math.exp(D) if D is not None else None}

    def ni_test(k, key, X, exploratory):
        x = [float(X[s]["R_last10"]) - float(opn[s]["R_last10"]) for s in SEEDS]
        D, lo, hi, n = S.bootstrap(x, k, BASE)
        tests[key] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": S.ni_verdict(lo),
                      "exploratory": exploratory, "threshold": "level", "n_gate_cens": None,
                      "n_comp_cens": None, "n_both_cens": None, "guard": "none",
                      "min_x": min(x), "n_below_margin": sum(1 for v in x if v < -0.01)}

    v1 = {}

    def v1_test(k, key, X, N, exploratory, ckey):
        r = S.v1_compute(X, N, SEEDS, k, BASE)
        v1[ckey] = r
        tests[key] = {"k": k, "D": r["D"], "ci_lo": r["ci_lo"], "ci_hi": r["ci_hi"], "n": r["n_eval"],
                      "verdict": r["verdict"], "exploratory": exploratory, "threshold": "level",
                      "n_gate_cens": None, "n_comp_cens": None, "n_both_cens": None, "guard": "none",
                      "a": r["a"]}

    cellkeys = {}

    def run_cell(v, d, kbase, exploratory):
        X = cell(v, d); N = cell(NULL[v], d); c = ck(v, d)
        keys = {}
        for j in range(1, 7):
            k = kbase + j
            key = f"{k}_{JN[j]}_{v}_{d!r}"
            keys[JN[j]] = key
            if j == 1:
                lr_test(k, key, X, opn, 0.99, exploratory, True, False)
            elif j == 2:
                lr_test(k, key, X, N, 0.99, exploratory, True, False)
            elif j == 3:
                lr_test(k, key, X, opn, 0.995, exploratory, True, False)
            elif j == 4:
                lr_test(k, key, X, N, 0.995, exploratory, True, False)
            elif j == 5:
                ni_test(k, key, X, exploratory)
            else:
                v1_test(k, key, X, N, exploratory, c)
        cellkeys[c] = keys

    for p, (v, d) in enumerate(PRIMARY):
        run_cell(v, d, 6 * p, False)
    for v, d, kb in XPROP:
        run_cell(v, d, kb, True)

    for g, (v, d) in enumerate(GATES):
        X = cell(v, d); N = cell(NULL[v], d); ds = repr(d)
        lr_test(121 + g, f"{121+g}_XCTRL99_{v}_{ds}", X, ctl, 0.99, True, False, True)
        lr_test(131 + g, f"{131+g}_XCTRL995_{v}_{ds}", X, ctl, 0.995, True, False, True)
        lr_test(141 + g, f"{141+g}_XCTRL09_{v}_{ds}", X, ctl, 0.9, True, False, True)
        lr_test(151 + g, f"{151+g}_XOPEN09_{v}_{ds}", X, opn, 0.9, True, False, True)
        lr_test(161 + g, f"{161+g}_XTHROT_{NULL[v]}_{ds}", N, opn, 0.99, True, False, True)
        x = [float(X[s]["R_last10"]) - float(ctl[s]["R_last10"]) for s in SEEDS]
        D, lo, hi, n = S.bootstrap(x, 171 + g, BASE)
        tests[f"{171+g}_XLEVEL_{v}_{ds}"] = {"k": 171 + g, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n,
                                             "verdict": None, "exploratory": True, "threshold": "level",
                                             "n_gate_cens": None, "n_comp_cens": None,
                                             "n_both_cens": None, "guard": "none"}
        sub = [s for s in SEEDS if not cens(X, 0.99, s) and not cens(opn, 0.99, s)]
        key = f"{181+g}_XSENS_{v}_{ds}"
        lr_test(181 + g, key, X, opn, 0.99, True, False, True, seeds=sub)
        if tests[key]["n"] == 0:
            tests[key]["verdict"] = "NOT EVALUABLE"

    # cells
    cells = {}
    for c, keys in cellkeys.items():
        failed = []
        for nm in ("HO99", "HN99", "HO995", "HN995"):
            if tests[keys[nm]]["verdict"] != "SUPPORTED":
                failed.append(keys[nm])
        for nm in ("NI", "V1"):
            if tests[keys[nm]]["verdict"] != "PASS":
                failed.append(keys[nm])
        cells[c] = {"passes": not failed, "failed_tests": failed}

    def cell_reasons(c):
        keys = cellkeys[c]; t = {nm: tests[keys[nm]]["verdict"] for nm in keys}
        rs = []
        if t["V1"] == "GATE-INACTIVE":
            rs.append("GATE INACTIVE")
        if t["V1"] == "NOT EVALUABLE":
            rs.append("VALIDITY NOT ESTABLISHED")
        if t["HO99"] != "SUPPORTED" or t["HO995"] != "SUPPORTED":
            rs.append("NO SPEED GAIN OVER OPEN")
        if (t["HO99"] == "SUPPORTED" and t["HN99"] != "SUPPORTED") or \
           (t["HO995"] == "SUPPORTED" and t["HN995"] != "SUPPORTED"):
            rs.append("THROTTLING NOT EXCLUDED")
        if (t["HO99"] == "SUPPORTED" and t["HO995"] != "SUPPORTED") or \
           (t["HN99"] == "SUPPORTED" and t["HN995"] != "SUPPORTED"):
            rs.append("ORPHAN/THRESHOLD SENSITIVE")
        hs = [t[nm] for nm in ("HO99", "HN99", "HO995", "HN995")]
        if "FALSIFIED" in hs:
            rs.append("FALSIFIED")
        if "INCONCLUSIVE" in hs or "INCONCLUSIVE-CENSORED" in hs:
            rs.append("INCONCLUSIVE")
        if t["NI"] == "FAIL":
            rs.append("LEVEL COST")
        return rs

    def decide(cl):
        cks = [ck(v, d) for v, d in cl]
        void = [c for c in cks if tests[cellkeys[c]["V1"]]["verdict"] == "FAIL"]
        passing = [c for c in cks if cells[c]["passes"]]
        if void:
            out = "VOID"
        elif len(passing) == len(cks):
            out = "ADOPTED"
        elif passing:
            out = "PARTIAL"
        else:
            out = "NOT ADOPTED"
        reasons = []
        if out != "ADOPTED":
            byr = {}
            for c in cks:
                for rr in cell_reasons(c):
                    byr.setdefault(rr, []).append(c)
            reasons = [f"{rr}: {', '.join(byr[rr])}" for rr in REASON_ORDER if rr in byr]
        res = {"outcome": out, "passing_cells": passing, "reasons": reasons}
        if void:
            res["v1_fail_cells"] = void
        return res

    claims = {nm: decide(cl) for nm, cl in CLAIMS.items()}
    pband = {}
    for v, cl in PBAND.items():
        d = decide(cl)
        pband[v] = {"outcome": d["outcome"], "reasons": d["reasons"], "passing_cells": d["passing_cells"]}

    # descriptives
    allcells = [("control", None), ("open", None)] + GATES + [(NULL[v], d) for v, d in GATES]
    desc = {"per_cell": {}, "control_faster_fraction": {}, "orphan_signature_count": {}, "argmin": {}}
    for v, d in allcells:
        X = cell(v, d); name = v if d is None else ck(v, d)
        ent = {}
        for c in CS:
            col = S.CCOL[c]
            ts = [S.tau_star(X[s], col) for s in SEEDS]
            ent[repr(c)] = {"n_censored": sum(1 for s in SEEDS if S.is_cens(X[s], col)),
                            "median_tau_star": float(np.median(np.array(ts, dtype=np.float64))),
                            "mean_ln_tau_star": math.fsum(math.log(t) for t in ts) / 256}
        desc["per_cell"][name] = ent
        desc["orphan_signature_count"][name] = sum(1 for s in SEEDS
                                                   if 0.985 <= float(X[s]["R_last10"]) < 0.995)
    for v, d in GATES:
        X = cell(v, d); ent = {}
        for c in CS:
            col = S.CCOL[c]
            ent[repr(c)] = sum(1 for s in SEEDS if S.tau_star(ctl[s], col) < S.tau_star(X[s], col)) / 256
        desc["control_faster_fraction"][ck(v, d)] = ent
    for var in ("B", "B_fixed"):
        gl = [(v, d) for v, d in GATES if v == var]
        for c in (0.99, 0.995):
            vals = [(desc["per_cell"][ck(v, d)][repr(c)]["mean_ln_tau_star"], d) for v, d in gl]
            m = min(x for x, _ in vals)
            desc["argmin"][f"{var}_{c!r}"] = {"argmin_delta": [d for x, d in vals if x == m],
                                              "mean_ln_tau_star": {repr(d): x for x, d in vals}}
    sanity = json.load(open(os.path.join(HERE, "sanity.json")))
    analysis = {"sanity": sanity, "tests": tests, "v1": v1, "cells": cells, "claims": claims,
                "proposed_band": pband, "descriptives": desc, "counts": {"rows_by_set": counts},
                "theta": THETA}
    json.dump(analysis, open(os.path.join(outdir, "analysis.json"), "w"), indent=1, default=str)
    ta = {"cpu_s": time.process_time() - c0, "wall_s": time.time() - t0}
    write_report(outdir, analysis, cellkeys, ta)
    tp = os.path.join(outdir, "timing.json")
    if os.path.exists(tp):
        tim = json.load(open(tp)); tim["analysis"] = ta; json.dump(tim, open(tp, "w"), indent=1)
    print("analysis done", ta)


def f(x, nd=4):
    if x is None:
        return "null"
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def write_report(outdir, A, cellkeys, ta):
    T = A["tests"]; L = []
    w = L.append
    w("# Exp 1 v5 — implementer B report")
    w("")
    w(f"Generated {datetime.datetime.now().isoformat(timespec='seconds')} (America/Chicago) by analysis.py. "
      "No interpretation beyond the SPEC rules. Full precision values are in analysis.json.")
    w("")
    w("## Headline (rules-only)")
    for nm, c in A["claims"].items():
        w(f"- Claim_{nm}: **{c['outcome']}**; passing cells: {c['passing_cells'] or 'none'}; reasons: {c['reasons'] or 'none'}")
    for v, c in A["proposed_band"].items():
        w(f"- EXPLORATORY proposed band {v} {{2.0, 2.2, 2.4, 2.6}}: {c['outcome']}; reasons: {c['reasons'] or 'none'}")
    w("")
    w("## 1. Stage 0")
    for k, v in A["sanity"].items():
        w(f"- {k}: {'PASS' if v['pass'] else 'FAIL'}")
    d = A["sanity"]["S_REF"]["details"]
    w(f"- S_REF max abs diff per float column: {json.dumps(d['max_abs_diff'])}")
    w(f"- S_REF integer / designer-tau mismatches: {json.dumps(d['integer_mismatches'])}")
    w(f"- S_ORPH: {json.dumps(A['sanity']['S_ORPH']['details'])}")
    w("- S_STAT (v4 rows, base 404000): " + "; ".join(
        f"{k2} D={v2['D']!r} maxdiff={v2['max_abs_diff']} v4={v2['verdict_v4']} v5={v2['verdict_v5']}"
        for k2, v2 in A["sanity"]["S_STAT"]["details"].items()))
    w(f"- S_DISJ: {json.dumps(A['sanity']['S_DISJ']['details'])}")
    w("")
    w("## 2. Primary tests k = 1..42 (theta = ln 1.5 = 0.405465)")
    w("")
    w("| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both cens | guard |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    prim = sorted([(v["k"], kk) for kk, v in T.items() if v["k"] <= 42])
    for k, kk in prim:
        t = T[kk]
        e = f(math.exp(t["D"]), 3) if (t["threshold"] != "level" and t["D"] is not None) else ""
        extra = ""
        if "_NI_" in kk:
            extra = f" (min x_s {t['min_x']:.6f}; seeds < -0.01: {t['n_below_margin']})"
        w(f"| {k} | {kk} | {f(t['D'], 6)} | [{f(t['ci_lo'], 6)}, {f(t['ci_hi'], 6)}] | {t['n']} | {e} | {t['verdict']}{extra} | "
          f"{f(t['n_gate_cens'])} | {f(t['n_comp_cens'])} | {f(t['n_both_cens'])} | {t['guard']} |")
    w("")
    w("## 3. V1 (validity)")
    w("")
    w("| cell | a | n_eval | D | 95% CI | mean g gate | mean g null | verdict |")
    w("|---|---|---|---|---|---|---|---|")
    for c, v in A["v1"].items():
        w(f"| {c} | {v['a']} | {v['n_eval']} | {f(v['D'])} | [{f(v['ci_lo'])}, {f(v['ci_hi'])}] | {f(v['mean_g_gate'])} | {f(v['mean_g_null'])} | {v['verdict']} |")
    w("")
    w("## 4. Cells and claims")
    w("")
    for c, v in A["cells"].items():
        tag = " (EXPLORATORY)" if c in ("B_2.0", "B_fixed_2.6") else ""
        w(f"- {c}{tag}: {'PASS' if v['passes'] else 'FAIL'}; failed tests: {v['failed_tests'] or 'none'}")
    for nm, c in A["claims"].items():
        w(f"- **Claim_{nm}: {c['outcome']}**; passing cells {c['passing_cells']}; reasons {c['reasons']}")
    w("")
    w("## 5. Exploratory (no adoption weight; log-ratio verdicts mechanical, no guards except X-PROP)")
    w("")
    w("X-PROP cells B(2.0) k 101-106 and B_fixed(2.6) k 107-112 (guards applied):")
    w("")
    w("| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | guard |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    for k, kk in sorted([(v["k"], kk) for kk, v in T.items() if 101 <= v["k"] <= 112]):
        t = T[kk]
        e = f(math.exp(t["D"]), 3) if (t["threshold"] != "level" and t["D"] is not None) else ""
        w(f"| {k} | {kk} | {f(t['D'], 6)} | [{f(t['ci_lo'], 6)}, {f(t['ci_hi'], 6)}] | {t['n']} | {e} | {t['verdict']} | {f(t['n_gate_cens'])} | {f(t['n_comp_cens'])} | {t['guard']} |")
    w("")
    for v, c in A["proposed_band"].items():
        w(f"- Proposed-band mechanical outcome {v}: {c['outcome']}; passing {c['passing_cells']}; reasons {c['reasons']}")
    w("")
    groups = [("X-0.9 gate vs control at c = 0.9 (negative D = control faster)", 141),
              ("X-0.9 gate vs open at c = 0.9", 151),
              ("X-CTRL gate vs control at c = 0.99 (control censoring makes D a lower bound)", 121),
              ("X-CTRL gate vs control at c = 0.995", 131),
              ("X-THROT null vs open at c = 0.99", 161),
              ("X-LEVEL R_last10 gate - control (D, CI only)", 171),
              ("X-SENS gate vs open at 0.99, seeds where neither censored", 181)]
    for title, kb in groups:
        w(f"### {title} (k {kb}-{kb+8})")
        w("")
        w("| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |")
        w("|---|---|---|---|---|---|---|---|---|---|")
        for k, kk in sorted([(v["k"], kk) for kk, v in T.items() if kb <= v["k"] <= kb + 8]):
            t = T[kk]
            e = f(math.exp(t["D"]), 3) if (t["threshold"] != "level" and t["D"] is not None) else ""
            w(f"| {k} | {kk} | {f(t['D'], 6)} | [{f(t['ci_lo'], 6)}, {f(t['ci_hi'], 6)}] | {t['n']} | {e} | {t['verdict']} | {f(t['n_gate_cens'])} | {f(t['n_comp_cens'])} | {f(t['n_both_cens'])} |")
        w("")
    w("## 6. Descriptives (CONF, n = 256 per cell)")
    w("")
    D = A["descriptives"]
    w("Censored count / median tau* / mean ln tau* per cell and threshold; orphan-signature count (0.985 <= R_last10 < 0.995).")
    w("")
    w("| cell | orphans | " + " | ".join(f"c={c}" for c in CS) + " |")
    w("|---|---|" + "---|" * len(CS))
    for name, ent in D["per_cell"].items():
        w(f"| {name} | {D['orphan_signature_count'][name]} | " + " | ".join(
            f"{ent[repr(c)]['n_censored']} / {ent[repr(c)]['median_tau_star']:.1f} / {ent[repr(c)]['mean_ln_tau_star']:.4f}" for c in CS) + " |")
    w("")
    w("Fraction of seeds where control reaches c strictly before the gate (tau* control < tau* gate):")
    w("")
    w("| gate | " + " | ".join(f"c={c}" for c in CS) + " |")
    w("|---|" + "---|" * len(CS))
    for name, ent in D["control_faster_fraction"].items():
        w(f"| {name} | " + " | ".join(f"{ent[repr(c)]:.4f}" for c in CS) + " |")
    w("")
    for kk, v in D["argmin"].items():
        w(f"- argmin over gate deltas of mean ln tau* ({kk}): {v['argmin_delta']} (descriptive only)")
    w("")
    w("## 7. Timing")
    w("")
    tp = os.path.join(outdir, "timing.json")
    if os.path.exists(tp):
        tim = json.load(open(tp))
        for st in ("stage0", "stage1"):
            if st in tim:
                w(f"- {st}: {json.dumps(tim[st])}")
    w(f"- analysis: cpu {ta['cpu_s']:.1f} s, wall {ta['wall_s']:.1f} s")
    w("")
    w("## 8. Ambiguities and deviations")
    w("")
    for fn in ("ambiguities.md", "deviations.md"):
        p = os.path.join(HERE, fn)
        w(f"### {fn}")
        w("")
        w(open(p).read() if os.path.exists(p) else "(missing)")
        w("")
    with open(os.path.join(outdir, "REPORT.md"), "w") as fo:
        fo.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
