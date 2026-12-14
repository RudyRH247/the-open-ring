"""Exp 1 v4 analysis (SPEC s7), implementer A. Run once after results.csv is complete.
Usage: python3 analyze.py [base_dir]"""
import csv
import json
import math
import os
import sys
import time

import numpy as np

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
T_CAP = 300000
THETA = math.log(1.5)
G4 = [1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0]
CONF = list(range(4000, 4256))
CONF64 = list(range(4000, 4064))
TUNE = list(range(3000, 3064))
INT = {"seed", "L", "ci", "early_stop", "steps_run", "tau_090", "tau_099", "cens_099", "n_pass", "n_fail"}


def P(n):
    return os.path.join(BASE, n)


def load():
    rows = []
    with open(P("results.csv")) as f:
        for r in csv.DictReader(f):
            o = {}
            for k, v in r.items():
                if k in ("set", "condition"):
                    o[k] = v
                elif v == "":
                    o[k] = None
                elif k in INT:
                    o[k] = int(v)
                else:
                    o[k] = float(v)
            rows.append(o)
    idx = {}
    for r in rows:
        k = (r["seed"], r["L"], r["condition"], r["delta"])
        assert k not in idx, k
        idx[k] = r
    return rows, idx


def tau_star(r, c):
    t = r["tau_099"] if c == 0.99 else r["tau_090"]
    return T_CAP if t is None else max(1, t)


def boot(k, x):
    n = len(x)
    if n == 0:
        return None, None, None, 0
    x = np.asarray(x, dtype=np.float64)
    rng = np.random.default_rng(404000 + k)
    idx = rng.integers(0, n, size=(10000, n))
    boots = x[idx].mean(axis=1)
    ci = np.percentile(boots, [2.5, 97.5])
    return float(np.mean(x)), float(ci[0]), float(ci[1]), n


def h_verdict(D, lo, hi):
    if D >= THETA and lo > 0:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def main():
    t0 = time.time()
    rows, idx = load()
    ds = json.load(open(P("delta_star.json")))
    dB, dBf = ds["B"], ds["B_fixed"]
    L = T_CAP

    def get(seed, cond, delta=None):
        return idx[(seed, L, cond, delta)]

    cells = {"control": ("control", None), "open": ("open", None), "B*": ("B", dB), "N_B*": ("N_B", dB),
             "Bf*": ("B_fixed", dBf), "N_Bf*": ("N_Bf", dBf)}
    cens = {}
    for name, (c, d) in cells.items():
        cens[name] = sum(1 for s in CONF if get(s, c, d)["tau_099"] is None)

    tests = {}

    def logratio_test(k, name, X, Y, seeds, c=0.99, gcens=False, exploratory=False):
        x = [math.log(tau_star(get(s, *Y), c)) - math.log(tau_star(get(s, *X), c)) for s in seeds]
        D, lo, hi, n = boot(k, x)
        v = h_verdict(D, lo, hi)
        gc = None
        if gcens:
            ncY = sum(1 for s in seeds if get(s, *Y)["tau_099"] is None)
            gc = {"comparator_censored": ncY, "triggered": ncY > 25}
            if v == "FALSIFIED" and ncY > 25:
                v = "INCONCLUSIVE-CENSORED"
        tests[f"{k}_{name}"] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": v,
                                "exploratory": exploratory, "speedup_factor": math.exp(D),
                                "threshold": c, "g_cens": gc}
        return v

    def level_test(k, name, X, Y, seeds, ni=False, exploratory=False):
        x = [get(s, *X)["R_last10"] - get(s, *Y)["R_last10"] for s in seeds]
        D, lo, hi, n = boot(k, x)
        v = ("PASS" if lo > -0.01 else "FAIL") if ni else None
        tests[f"{k}_{name}"] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": v,
                                "exploratory": exploratory, "min_diff": float(min(x))}
        return v

    v1 = {}

    def v1_test(k, name, X, Nn, key):
        a = sum(1 for s in CONF if get(s, *X)["n_fail"] == 0)
        E = [s for s in CONF if all(get(s, *c)["n_pass"] and get(s, *c)["n_fail"]
                                    for c in (X, Nn))]
        gX = [get(s, *X)["mean_absdiff_fail"] - get(s, *X)["mean_absdiff_pass"] for s in E]
        gN = [get(s, *Nn)["mean_absdiff_fail"] - get(s, *Nn)["mean_absdiff_pass"] for s in E]
        x = [p - q for p, q in zip(gX, gN)]
        D, lo, hi, n = boot(k, x)
        if a > 51:
            v = "GATE-INACTIVE"
        elif len(E) < 205:
            v = "NOT EVALUABLE"
        else:
            v = "PASS" if lo > 0.5 else "FAIL"
        v1[key] = {"a": a, "n_eval": len(E), "D": D, "ci_lo": lo, "ci_hi": hi,
                   "mean_g_gate": float(np.mean(gX)) if gX else None,
                   "mean_g_null": float(np.mean(gN)) if gN else None, "verdict": v}
        tests[f"{k}_{name}"] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": v,
                                "exploratory": False}
        return v

    C = cells
    h1 = logratio_test(1, "H1", C["B*"], C["control"], CONF)
    h2 = logratio_test(2, "H2", C["B*"], C["open"], CONF, gcens=True)
    h3 = logratio_test(3, "H3", C["B*"], C["N_B*"], CONF, gcens=True)
    nib = level_test(4, "NI_B", C["B*"], C["open"], CONF, ni=True)
    v1b = v1_test(5, "V1_B", C["B*"], C["N_B*"], "B")
    h4 = logratio_test(6, "H4", C["Bf*"], C["control"], CONF)
    h5 = logratio_test(7, "H5", C["Bf*"], C["open"], CONF, gcens=True)
    h6 = logratio_test(8, "H6", C["Bf*"], C["N_Bf*"], CONF, gcens=True)
    nibf = level_test(9, "NI_Bf", C["Bf*"], C["open"], CONF, ni=True)
    v1bf = v1_test(10, "V1_Bf", C["Bf*"], C["N_Bf*"], "B_fixed")
    # exploratory
    logratio_test(11, "X1", C["B*"], C["control"], CONF, c=0.9, exploratory=True)
    logratio_test(12, "X2", C["B*"], C["open"], CONF, c=0.9, exploratory=True)
    logratio_test(13, "X3", C["Bf*"], C["control"], CONF, c=0.9, exploratory=True)
    logratio_test(14, "X4", C["Bf*"], C["open"], CONF, c=0.9, exploratory=True)
    logratio_test(15, "X5", C["N_B*"], C["open"], CONF, exploratory=True)
    logratio_test(16, "X6", C["N_Bf*"], C["open"], CONF, exploratory=True)
    level_test(17, "X7", C["B*"], C["control"], CONF, exploratory=True)
    level_test(18, "X8", C["Bf*"], C["control"], CONF, exploratory=True)
    logratio_test(19, "X9", ("B", 2.4), C["open"], CONF64, exploratory=True)
    logratio_test(20, "X10", ("B_fixed", 2.0), C["open"], CONF64, exploratory=True)
    for vi, V in enumerate(("B", "B_fixed")):
        for di, d in enumerate(G4):
            k = 21 + 9 * vi + di
            logratio_test(k, f"curve_{V}_{d!r}", (V, d), C["open"], CONF64, exploratory=True)

    def claim(hc, ho, hn, ni, v):
        if v == "FAIL":
            return "VOID", ["V1 FAIL (gate not agreement-dependent beyond timing)"]
        if hc == ho == hn == "SUPPORTED" and ni == "PASS" and v == "PASS":
            return "ADOPTED", []
        if ho == "SUPPORTED" and hn == "SUPPORTED" and v == "PASS" and (hc != "SUPPORTED" or ni == "FAIL"):
            why = []
            if hc != "SUPPORTED":
                why.append(f"H_ctrl {hc}")
            if ni == "FAIL":
                why.append("NI FAIL")
            return "PARTIAL", why
        reasons = []
        if v == "GATE-INACTIVE":
            reasons.append("GATE INACTIVE")
        if v == "NOT EVALUABLE":
            reasons.append("VALIDITY NOT ESTABLISHED")
        if ho != "SUPPORTED":
            reasons.append("NO SPEED GAIN OVER OPEN")
        if ho == "SUPPORTED" and hn != "SUPPORTED":
            reasons.append("THROTTLING NOT EXCLUDED")
        if "FALSIFIED" in (hc, ho, hn):
            reasons.append("FALSIFIED")
        if any(x in ("INCONCLUSIVE", "INCONCLUSIVE-CENSORED") for x in (hc, ho, hn)):
            reasons.append("INCONCLUSIVE")
        if ni == "FAIL":
            reasons.append("LEVEL COST")
        return "NOT ADOPTED", reasons

    cb = claim(h1, h2, h3, nib, v1b)
    cbf = claim(h4, h5, h6, nibf, v1bf)
    claims = {"B": {"outcome": cb[0], "reasons": cb[1], "delta_star": dB, "edge_selected": ds["edge"]["B"]},
              "B_fixed": {"outcome": cbf[0], "reasons": cbf[1], "delta_star": dBf, "edge_selected": ds["edge"]["B_fixed"]}}

    # descriptives
    def desc(rowlist):
        t99 = [T_CAP if r["tau_099"] is None else r["tau_099"] for r in rowlist]
        t90 = [T_CAP if r["tau_090"] is None else r["tau_090"] for r in rowlist]
        return {"n": len(rowlist), "n_censored_099": sum(1 for r in rowlist if r["tau_099"] is None),
                "n_censored_090": sum(1 for r in rowlist if r["tau_090"] is None),
                "median_tau_099": float(np.median(t99)), "median_tau_090": float(np.median(t90)),
                "mean_ln_tau_star_099": math.fsum(math.log(tau_star(r, 0.99)) for r in rowlist) / len(rowlist)}

    descr = {"CONF": {name: desc([get(s, c, d) for s in CONF]) for name, (c, d) in C.items()},
             "TUNE": {}, "CONF64": {}}
    descr["CONF64"]["open"] = desc([get(s, "open") for s in CONF64])
    for V in ("B", "B_fixed"):
        for d in G4:
            descr["TUNE"][f"{V}({d!r})"] = desc([get(s, V, d) for s in TUNE])
            descr["CONF64"][f"{V}({d!r})"] = desc([get(s, V, d) for s in CONF64])
    robust = {}
    for V, dstar in (("B", dB), ("B_fixed", dBf)):
        J = {d: math.fsum(math.log(tau_star(get(s, V, d), 0.99)) for s in CONF64) / 64 for d in G4}
        m = min(J.values())
        ties = [d for d in G4 if J[d] - m <= 1e-9]
        robust[V] = {"delta_star": dstar, "conf64_argmin": min(ties), "conf64_tie_set": ties,
                     "agree": min(ties) == dstar, "conf64_J": {repr(d): J[d] for d in G4}}
    descr["selection_robustness"] = robust

    rows_by_set = {}
    for r in rows:
        rows_by_set[r["set"]] = rows_by_set.get(r["set"], 0) + 1
    sanity = json.load(open(P("sanity.json")))
    analysis = {"sanity": {k: {"pass": sanity[k]["pass"], "max_diffs": sanity[k]["max_diffs"]}
                           for k in ("S_DISJ", "S_ORIG", "S_REF", "S_PI", "S_STOP", "S_DET")},
                "delta_star": ds, "tests": tests, "v1": v1,
                "censoring": {f"CONF:{k}": v for k, v in cens.items()},
                "claims": claims, "descriptives": descr, "counts": {"rows_by_set": rows_by_set},
                "theta": THETA, "analysis_wall_s": time.time() - t0}
    json.dump(analysis, open(P("analysis.json"), "w"), indent=1)
    write_report(analysis, sanity)
    print("analysis done")


def f(x, nd=4):
    if x is None:
        return "null"
    return f"{x:+.{nd}f}"


def write_report(a, sanity):
    tune = json.load(open(P("tune_J.json")))
    timing = json.load(open(P("timing.json")))
    L = []
    w = L.append
    w("# Exp 1 v4 — REPORT, implementer A")
    w("")
    w("Generated by analyze.py from results.csv. No interpretation beyond the frozen rules (SPEC s8).")
    w("")
    w("## 1. Sanity gates (Stage 0)")
    w("")
    w("| gate | pass | max differences / details |")
    w("|---|---|---|")
    for k in ("S_DISJ", "S_ORIG", "S_REF", "S_PI", "S_STOP", "S_DET"):
        w(f"| {k} | {sanity[k]['pass']} | {json.dumps(sanity[k]['max_diffs'])} |")
    w("")
    w("## 2. delta* selection (TUNE seeds 3000..3063, J = mean ln tau*_0.99)")
    w("")
    ds = a["delta_star"]
    w(f"delta*_B = {ds['B']!r} (edge {ds['edge']['B']}); delta*_Bf = {ds['B_fixed']!r} (edge {ds['edge']['B_fixed']})")
    w("")
    for V in ("B", "B_fixed"):
        m = tune["m"][V]
        w(f"### {V} (m = {m!r}; tie set {tune['tie_set'][V]})")
        w("")
        w("| delta | J | J - m | censored (of 64) | median tau_0.99 | median tau_0.9 |")
        w("|---|---|---|---|---|---|")
        for d in G4:
            J = tune["J"][V][repr(d)]
            dd = a["descriptives"]["TUNE"][f"{V}({d!r})"]
            w(f"| {d!r} | {J:.6f} | {J - m:.6f} | {tune['n_censored'][V][repr(d)]} | {dd['median_tau_099']:.1f} | {dd['median_tau_090']:.1f} |")
        srt = sorted(tune["J"][V].values())
        w("")
        w(f"Gap between best and second-best J: {srt[1] - srt[0]:.6f}")
        w("")
    w("## 3. Primary tests (CONF seeds 4000..4255, n = 256), theta = ln 1.5 = 0.405465")
    w("")
    w("| k | test | D | 95% CI | n | exp(D) | verdict | G-CENS |")
    w("|---|---|---|---|---|---|---|---|")
    for key, t in sorted(a["tests"].items(), key=lambda kv: kv[1]["k"]):
        if t["k"] > 10:
            continue
        ex = f"{t['speedup_factor']:.3f}" if "speedup_factor" in t else "—"
        gc = t.get("g_cens")
        gcs = "—" if not gc else f"comparator censored {gc['comparator_censored']}/256, triggered {gc['triggered']}"
        w(f"| {t['k']} | {key} | {f(t['D'])} | [{f(t['ci_lo'])}, {f(t['ci_hi'])}] | {t['n']} | {ex} | {t['verdict']} | {gcs} |")
    w("")
    w("NI tests: x_s = R_last10(X) - R_last10(open); PASS iff CI lower > -0.01. Min per-seed diff: " +
      ", ".join(f"{k}: {t['min_diff']:+.3g}" for k, t in a["tests"].items() if "min_diff" in t and not t["exploratory"]))
    w("")
    w("## 4. V1 validity")
    w("")
    w("| gate | a (n_fail = 0 seeds) | |E| | mean g gate | mean g null | D | 95% CI | verdict |")
    w("|---|---|---|---|---|---|---|---|")
    for V, v in a["v1"].items():
        w(f"| {V} | {v['a']} | {v['n_eval']} | {f(v['mean_g_gate'])} | {f(v['mean_g_null'])} | {f(v['D'])} | [{f(v['ci_lo'])}, {f(v['ci_hi'])}] | {v['verdict']} |")
    w("")
    w("## 5. Claim outcomes (implementer-level; S5 agreement is the reconciler's job)")
    w("")
    for V, c in a["claims"].items():
        w(f"- Claim_{'B' if V == 'B' else 'Bf'} (delta* {c['delta_star']!r}{', EDGE-SELECTED' if c['edge_selected'] else ''}): **{c['outcome']}**" +
          (f"; reasons: {', '.join(c['reasons'])}" if c['reasons'] else ""))
    w("")
    w("## 6. Exploratory (EXPLORATORY: no adoption weight)")
    w("")
    w("| k | test | thr | n | D | 95% CI | exp(D) | mechanical verdict |")
    w("|---|---|---|---|---|---|---|---|")
    for key, t in sorted(a["tests"].items(), key=lambda kv: kv[1]["k"]):
        if t["k"] <= 10:
            continue
        thr = t.get("threshold", "level")
        ex = f"{t['speedup_factor']:.3f}" if "speedup_factor" in t else "—"
        w(f"| {t['k']} | {key} | {thr} | {t['n']} | {f(t['D'])} | [{f(t['ci_lo'])}, {f(t['ci_hi'])}] | {ex} | {t['verdict'] if t['verdict'] else 'D/CI only'} |")
    w("")
    x1 = a["tests"]["11_X1"]; x3 = a["tests"]["13_X3"]
    w(f"X1/X3 (threshold 0.9, equal prominence): B* vs control D = {f(x1['D'])} ({'control FASTER' if x1['D'] < 0 else 'gate faster'}); "
      f"Bf* vs control D = {f(x3['D'])} ({'control FASTER' if x3['D'] < 0 else 'gate faster'}).")
    w("")
    w("Selection robustness (CONF64 argmin of mean ln tau*_0.99, same tie rule):")
    for V, r in a["descriptives"]["selection_robustness"].items():
        w(f"- {V}: delta* {r['delta_star']!r}, CONF64 argmin {r['conf64_argmin']!r}, agree {r['agree']}")
    w("")
    w("CONF64 descriptives per (variant, delta) (median tau_0.99 with censored=300000; mean ln tau*):")
    w("")
    w("| cell | censored | median tau_0.99 | median tau_0.9 | mean ln tau* |")
    w("|---|---|---|---|---|")
    for k, d in a["descriptives"]["CONF64"].items():
        w(f"| {k} | {d['n_censored_099']}/{d['n']} | {d['median_tau_099']:.1f} | {d['median_tau_090']:.1f} | {d['mean_ln_tau_star_099']:.4f} |")
    w("")
    w("## 7. Censoring and descriptives on CONF (n = 256)")
    w("")
    w("| condition | censored at 0.99 | censored at 0.9 | median tau_0.99 | median tau_0.9 | mean ln tau* |")
    w("|---|---|---|---|---|---|")
    for k, d in a["descriptives"]["CONF"].items():
        w(f"| {k} | {d['n_censored_099']} | {d['n_censored_090']} | {d['median_tau_099']:.1f} | {d['median_tau_090']:.1f} | {d['mean_ln_tau_star_099']:.4f} |")
    w("")
    w("## 8. Timing (single-core CPU = sum of per-job process time; NPROC = 4)")
    w("")
    w("| stage | cpu s | wall s | steps | us/step |")
    w("|---|---|---|---|---|")
    tc = tw = 0.0
    for k in ("stage0", "stage1", "stage2", "stage3"):
        if k in timing:
            t = timing[k]; tc += t["cpu_s"]; tw += t["wall_s"]
            w(f"| {k} | {t['cpu_s']:.1f} | {t['wall_s']:.1f} | {t['steps']} | {t['us_per_step']:.3f} |")
    w(f"| total | {tc:.1f} | {tw:.1f} | | |")
    w("")
    w("Budget projections: " + "; ".join(f"after {p['after']}: {p['projected_single_core_total_s']:.0f} s (stop {p['stop']})" for p in timing.get("projections", [])))
    w("")
    w(f"Rows by set: {a['counts']['rows_by_set']}")
    w("")
    w("## 9. Ambiguities and deviations")
    w("")
    for n in ("ambiguities.md", "deviations.md"):
        w(f"### {n}")
        w("")
        w(open(P(n)).read() if os.path.exists(P(n)) else "(missing)")
        w("")
    open(P("REPORT.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
