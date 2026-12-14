"""Analysis (SPEC s7, s8). Run once after results.csv is complete. Writes analysis.json and REPORT.md."""
import csv, json, math, statistics
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
THETA = math.log(1.5)
CAP = 300000
G4 = [1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0]
CONF = list(range(4000, 4256))
CONF64 = list(range(4000, 4064))
TUNE = list(range(3000, 3064))


def num(v, f=float):
    return None if v == "" else f(v)


rows = list(csv.DictReader(open(HERE / "results.csv")))
IDX = {}
for r in rows:
    k = (int(r["seed"]), int(r["L"]), r["condition"], r["delta"])
    assert k not in IDX
    IDX[k] = r
sanity = json.loads((HERE / "sanity.json").read_text())
dstar = json.loads((HERE / "delta_star.json").read_text())
tuneJ = json.loads((HERE / "tune_J.json").read_text())
timing = json.loads((HERE / "timing.json").read_text())
dB, dBf = dstar["B"], dstar["B_fixed"]


def get(seed, cond, delta=None):
    return IDX[(seed, CAP, cond, "" if delta is None else repr(float(delta)))]


def taustar(r, col="tau_099"):
    t = num(r[col], int)
    return CAP if t is None else max(1, t)


def boot(x, k):
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    if n == 0:
        return None, None, None, 0
    rng = np.random.default_rng(404000 + k)
    idx = rng.integers(0, n, size=(10000, n))
    boots = x[idx].mean(axis=1)
    ci = np.percentile(boots, [2.5, 97.5])
    return float(np.mean(x)), float(ci[0]), float(ci[1]), n


def hverdict(D, lo, hi):
    if D >= THETA and lo > 0:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def logratio(seeds, X, Y, col="tau_099"):
    return [math.log(taustar(get(s, *Y), col)) - math.log(taustar(get(s, *X), col)) for s in seeds]


def ncens(seeds, C):
    return sum(int(get(s, *C)["cens_099"]) for s in seeds)


tests = {}


def htest(k, name, X, Y, seeds=CONF, col="tau_099", gcens=False, expl=False):
    D, lo, hi, n = boot(logratio(seeds, X, Y, col), k)
    v = hverdict(D, lo, hi)
    gc = None
    if gcens:
        nc = ncens(seeds, Y)
        gc = {"comparator_censored": nc, "triggered": nc > 25}
        if v == "FALSIFIED" and nc > 25:
            v = "INCONCLUSIVE-CENSORED"
    tests[f"{k}_{name}"] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": v, "exploratory": expl,
                            "speedup_factor": math.exp(D), "g_cens": gc}
    return v


def leveltest(k, name, X, Y, ni=False, expl=False):
    x = [float(get(s, *X)["R_last10"]) - float(get(s, *Y)["R_last10"]) for s in CONF]
    D, lo, hi, n = boot(x, k)
    v = ("PASS" if lo > -0.01 else "FAIL") if ni else None
    tests[f"{k}_{name}"] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": v, "exploratory": expl,
                            "min": min(x), "n_below_minus_0.01": sum(1 for v_ in x if v_ < -0.01)}
    return v


v1 = {}


def v1test(k, name, X, Nn, label):
    a = sum(1 for s in CONF if int(get(s, *X)["n_fail"]) == 0)
    E = []
    for s in CONF:
        rx, rn = get(s, *X), get(s, *Nn)
        if int(rx["n_pass"]) > 0 and int(rx["n_fail"]) > 0 and int(rn["n_pass"]) > 0 and int(rn["n_fail"]) > 0:
            E.append(s)
    gx = [float(get(s, *X)["mean_absdiff_fail"]) - float(get(s, *X)["mean_absdiff_pass"]) for s in E]
    gn = [float(get(s, *Nn)["mean_absdiff_fail"]) - float(get(s, *Nn)["mean_absdiff_pass"]) for s in E]
    x = [p - q for p, q in zip(gx, gn)]
    D, lo, hi, n = boot(x, k)
    if a > 51:
        verdict = "GATE-INACTIVE"
    elif len(E) < 205:
        verdict = "NOT EVALUABLE"
    else:
        verdict = "PASS" if lo > 0.5 else "FAIL"
    tests[f"{k}_{name}"] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict": verdict, "exploratory": False}
    v1[label] = {"a": a, "n_eval": len(E), "mean_g_gate": float(np.mean(gx)) if gx else None,
                 "mean_g_null": float(np.mean(gn)) if gn else None, "D": D, "ci_lo": lo, "ci_hi": hi, "verdict": verdict}
    return verdict


Bs, Bfs = ("B", dB), ("B_fixed", dBf)
NBs, NBfs = ("N_B", dB), ("N_Bf", dBf)
CTL, OPN = ("control",), ("open",)

h1 = htest(1, "H1", Bs, CTL)
h2 = htest(2, "H2", Bs, OPN, gcens=True)
h3 = htest(3, "H3", Bs, NBs, gcens=True)
ni_b = leveltest(4, "NI_B", Bs, OPN, ni=True)
v1_b = v1test(5, "V1_B", Bs, NBs, "B")
h4 = htest(6, "H4", Bfs, CTL)
h5 = htest(7, "H5", Bfs, OPN, gcens=True)
h6 = htest(8, "H6", Bfs, NBfs, gcens=True)
ni_bf = leveltest(9, "NI_Bf", Bfs, OPN, ni=True)
v1_bf = v1test(10, "V1_Bf", Bfs, NBfs, "B_fixed")

htest(11, "X1_tau09_Bstar_vs_control", Bs, CTL, col="tau_090", expl=True)
htest(12, "X2_tau09_Bstar_vs_open", Bs, OPN, col="tau_090", expl=True)
htest(13, "X3_tau09_Bfstar_vs_control", Bfs, CTL, col="tau_090", expl=True)
htest(14, "X4_tau09_Bfstar_vs_open", Bfs, OPN, col="tau_090", expl=True)
htest(15, "X5_NBstar_vs_open", NBs, OPN, expl=True)
htest(16, "X6_NBfstar_vs_open", NBfs, OPN, expl=True)
leveltest(17, "X7_level_Bstar_minus_control", Bs, CTL, expl=True)
leveltest(18, "X8_level_Bfstar_minus_control", Bfs, CTL, expl=True)
htest(19, "X9_B2.4_vs_open_CONF64", ("B", 2.4), OPN, seeds=CONF64, expl=True)
htest(20, "X10_Bfixed2.0_vs_open_CONF64", ("B_fixed", 2.0), OPN, seeds=CONF64, expl=True)
for vi, var in enumerate(("B", "B_fixed")):
    for di, d in enumerate(G4):
        k = 21 + 9 * vi + di
        htest(k, f"curve_{var}({d})_vs_open_CONF64", (var, d), OPN, seeds=CONF64, expl=True)


def claim(hc, ho, hn, ni, vv):
    hs = [hc, ho, hn]
    if vv == "FAIL":
        return "VOID", ["V1 FAIL"]
    if all(h == "SUPPORTED" for h in hs) and ni == "PASS" and vv == "PASS":
        return "ADOPTED", []
    if ho == "SUPPORTED" and hn == "SUPPORTED" and vv == "PASS" and (hc != "SUPPORTED" or ni == "FAIL"):
        rs = []
        if hc != "SUPPORTED":
            rs.append("H_ctrl not SUPPORTED")
        if ni == "FAIL":
            rs.append("NI FAIL")
        return "PARTIAL", rs
    rs = []
    if vv == "GATE-INACTIVE":
        rs.append("GATE INACTIVE")
    if vv == "NOT EVALUABLE":
        rs.append("VALIDITY NOT ESTABLISHED")
    if ho != "SUPPORTED":
        rs.append("NO SPEED GAIN OVER OPEN")
    if ho == "SUPPORTED" and hn != "SUPPORTED":
        rs.append("THROTTLING NOT EXCLUDED")
    if any(h == "FALSIFIED" for h in hs):
        rs.append("FALSIFIED")
    if any(h in ("INCONCLUSIVE", "INCONCLUSIVE-CENSORED") for h in hs):
        rs.append("INCONCLUSIVE")
    if ni == "FAIL":
        rs.append("LEVEL COST")
    return "NOT ADOPTED", rs


stopped = not sanity.get("ALL_PASS", False) or any(not v.get("budget_ok", True) for v in timing.values())
claims = {}
for lab, args in (("B", (h1, h2, h3, ni_b, v1_b)), ("B_fixed", (h4, h5, h6, ni_bf, v1_bf))):
    if stopped:
        claims[lab] = {"outcome": "STOPPED", "reasons": ["sanity or budget"]}
    else:
        o, rs = claim(*args)
        claims[lab] = {"outcome": o, "reasons": rs, "edge_selected": dstar["edge"][lab]}


def desc(seeds, C):
    rr = [get(s, *C) for s in seeds]
    t99 = [taustar(r) for r in rr]
    t99raw = [CAP if r["tau_099"] == "" else int(r["tau_099"]) for r in rr]
    t09 = [CAP if r["tau_090"] == "" else int(r["tau_090"]) for r in rr]
    return {"n": len(rr), "n_censored_099": sum(int(r["cens_099"]) for r in rr),
            "n_censored_090": sum(1 for r in rr if r["tau_090"] == ""),
            "median_tau099": statistics.median(t99raw), "median_tau090": statistics.median(t09),
            "mean_ln_taustar099": math.fsum(math.log(x) for x in t99) / len(t99)}


descriptives = {"CONF": {}, "TUNE": {}, "CONF64": {}}
for name, C in [("control", CTL), ("open", OPN), (f"B({dB})", Bs), (f"N_B({dB})", NBs), (f"B_fixed({dBf})", Bfs), (f"N_Bf({dBf})", NBfs)]:
    descriptives["CONF"][name] = desc(CONF, C)
for var in ("B", "B_fixed"):
    for d in G4:
        descriptives["TUNE"][f"{var}({d})"] = desc(TUNE, (var, d))
        descriptives["CONF64"][f"{var}({d})"] = desc(CONF64, (var, d))
descriptives["CONF64"]["open"] = desc(CONF64, OPN)
robust = {}
for var in ("B", "B_fixed"):
    J = {d: descriptives["CONF64"][f"{var}({d})"]["mean_ln_taustar099"] for d in G4}
    m = min(J.values())
    am = min(d for d in G4 if J[d] - m <= 1e-9)
    robust[var] = {"conf64_argmin": am, "delta_star": dstar[var], "agree": am == dstar[var]}
descriptives["selection_robustness"] = robust
censoring = {f"CONF:{k}": v["n_censored_099"] for k, v in descriptives["CONF"].items()}
censoring.update({f"TUNE:{k}": v["n_censored_099"] for k, v in descriptives["TUNE"].items()})
censoring.update({f"CONF64:{k}": v["n_censored_099"] for k, v in descriptives["CONF64"].items()})
counts = {}
for r in rows:
    counts[r["set"]] = counts.get(r["set"], 0) + 1

analysis = {"sanity": {k: v for k, v in sanity.items() if k != "ALL_PASS"}, "delta_star": dstar, "tests": tests, "v1": v1,
            "censoring": censoring, "claims": claims, "descriptives": descriptives, "counts": {"rows_by_set": counts}}
(HERE / "analysis.json").write_text(json.dumps(analysis, indent=1))


# ---------------- REPORT.md ----------------
def f(x, p=4):
    return "null" if x is None else f"{x:+.{p}f}"


L = ["# Exp 1 v4 -- implementer B REPORT", "",
     "Generated mechanically by analyze.py (single run). No interpretation beyond the frozen rules.", "",
     "## 1. Sanity (Stage 0)", "", "| gate | pass | max differences |", "|---|---|---|"]
for k, v in sanity.items():
    if k == "ALL_PASS":
        continue
    L.append(f"| {k} | {v['pass']} | {json.dumps(v['max_diffs'])[:600]} |")
L += ["", f"Overall: {'PASS' if sanity['ALL_PASS'] else 'FAIL'}", "", "## 2. delta* and J tables (TUNE seeds 3000..3063)", ""]
for var in ("B", "B_fixed"):
    t = tuneJ[var]
    L.append(f"**{var}**: delta* = {dstar[var]} (edge = {dstar['edge'][var]}), m = {t['m']!r}, tie set = {t['tie_set']}")
    L += ["", "| delta | J | J - m | n censored (0.99) |", "|---|---|---|---|"]
    for d in G4:
        J = t["J"][repr(d)]
        L.append(f"| {d} | {J:.6f} | {J - t['m']:.6f} | {t['n_censored'][repr(d)]} |")
    L.append("")
L += ["## 3. Primary tests (CONF 4000..4255, n = 256; theta = ln 1.5 = 0.405465)", "",
      "| k | test | D | 95% CI | n | speed-up exp(D) | verdict | G-CENS |", "|---|---|---|---|---|---|---|---|"]
for name, t in tests.items():
    if t["k"] > 10:
        continue
    sp = f"{t['speedup_factor']:.3f}x" if "speedup_factor" in t else "-"
    gc = json.dumps(t.get("g_cens")) if t.get("g_cens") else "-"
    L.append(f"| {t['k']} | {name} | {f(t['D'])} | [{f(t['ci_lo'])}, {f(t['ci_hi'])}] | {t['n']} | {sp} | {t['verdict']} | {gc} |")
L += ["", "## 4. V1 details", ""]
for lab, v in v1.items():
    L.append(f"- {lab}: a (seeds with n_fail = 0) = {v['a']}; |E| = {v['n_eval']}; mean g gate = {f(v['mean_g_gate'])}; mean g null = {f(v['mean_g_null'])}; D = {f(v['D'])} [{f(v['ci_lo'])}, {f(v['ci_hi'])}]; verdict {v['verdict']} (bar: CI lo > 0.5 rad)")
L += ["", "## 5. Claim outcomes", ""]
for lab, c in claims.items():
    L.append(f"- Claim_{lab}: **{c['outcome']}**; reasons: {c['reasons'] if c['reasons'] else 'none'}; edge-selected: {c.get('edge_selected')}")
L += ["", "## 6. Exploratory (EXPLORATORY, no adoption weight)", "",
      "| k | test | D | 95% CI | n | exp(D) | mechanical verdict |", "|---|---|---|---|---|---|---|"]
for name, t in tests.items():
    if t["k"] <= 10:
        continue
    sp = f"{t['speedup_factor']:.3f}x" if "speedup_factor" in t else "-"
    L.append(f"| {t['k']} | {name} | {f(t['D'])} | [{f(t['ci_lo'])}, {f(t['ci_hi'])}] | {t['n']} | {sp} | {t['verdict']} |")
x1 = tests["11_X1_tau09_Bstar_vs_control"]["D"]; x3 = tests["13_X3_tau09_Bfstar_vs_control"]["D"]
L += ["", f"X1/X3 stated with equal prominence: at threshold 0.9, D(B* vs control) = {f(x1)} and D(Bf* vs control) = {f(x3)}; "
      f"negative D means control reaches R >= 0.9 sooner. Control faster at 0.9: B* {x1 < 0}, Bf* {x3 < 0}.", "",
      f"Selection robustness (CONF64 argmin vs delta*): {json.dumps(robust)}", "",
      "## 7. Censoring and descriptives", "", "| set | cell | n | cens 0.99 | cens 0.9 | median tau0.99 (cens=300000) | median tau0.9 | mean ln tau* |", "|---|---|---|---|---|---|---|---|"]
for setn in ("CONF", "TUNE", "CONF64"):
    for k, v in descriptives[setn].items():
        L.append(f"| {setn} | {k} | {v['n']} | {v['n_censored_099']} | {v['n_censored_090']} | {v['median_tau099']} | {v['median_tau090']} | {v['mean_ln_taustar099']:.4f} |")
L += ["", "## 8. Timing (single-core CPU = sum of per-job process time; 4 workers)", "", "~~~", json.dumps(timing, indent=1), "~~~", "",
      f"Rows by set: {counts}", "", "## 9. Ambiguities and deviations", "", "See ambiguities.md and deviations.md (reproduced below).", "",
      (HERE / "ambiguities.md").read_text(), "", (HERE / "deviations.md").read_text() if (HERE / "deviations.md").exists() else "deviations.md: none"]
(HERE / "REPORT.md").write_text("\n".join(L) + "\n")
print("analysis.json and REPORT.md written")
