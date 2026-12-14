"""Exp 1 v2 analysis -- implementer A. PREREG s4-s8, SPEC s7. Run once after results.csv exists."""
import csv, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
THR = 0.02
rng = np.random.default_rng(20261213)


def f(x, typ=float):
    return None if x == "" else typ(x)


rows = []
with open(HERE / "results.csv") as fh:
    for r in csv.DictReader(fh):
        rows.append({"set": r["set"], "seed": int(r["seed"]), "T": int(r["T"]), "condition": r["condition"],
                     "delta": f(r["delta"]), "R_last10": f(r["R_last10"]), "final_R": f(r["final_R"]),
                     "time_to_09": f(r["time_to_09"], int), "lcf": f(r["largest_component_frac"]),
                     "pass_rate": f(r["pass_rate"]), "ap": f(r["mean_absdiff_pass"]), "af": f(r["mean_absdiff_fail"])})
IDX = {(r["set"], r["seed"], r["condition"], r["delta"]): r for r in rows}
CONF = list(range(100, 164)); SEL = list(range(32)); LONG = list(range(100, 132))


def vec(st, seeds, cond, dl, key="R_last10"):
    return np.array([IDX[(st, s, cond, dl)][key] for s in seeds], dtype=float)


def boot(diffs):
    n = len(diffs)
    idx = rng.integers(0, n, size=(10000, n))
    boots = diffs[idx].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(lo), float(hi)


def verdict(D, lo, hi):
    if D >= THR and lo > 0:
        return "SUPPORTED"
    if hi < THR:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def test(a, b):
    x = a - b
    lo, hi = boot(x)
    D = float(x.mean())
    return {"D": D, "ci_lo": lo, "ci_hi": hi, "verdict": verdict(D, lo, hi), "n": int(len(x))}


ds = json.loads((HERE / "delta_star.json").read_text())
sel_means = {V: {str(dl): float(vec("SEL", SEL, V, dl).mean()) for dl in DELTAS} for V in ("B", "B_fixed", "C")}
# recheck selection from results.csv
for V in ("B", "B_fixed", "C"):
    m = [vec("SEL", SEL, V, dl).mean() for dl in DELTAS]
    best = DELTAS[int(np.argmax(m))]  # argmax returns first max -> smaller delta on exact tie
    assert best == ds[V], (V, best, ds[V])

ctl = vec("CONF", CONF, "control", None); opn = vec("CONF", CONF, "open", None)
Bv = vec("CONF", CONF, "B", ds["B"]); Bf = vec("CONF", CONF, "B_fixed", ds["B_fixed"]); Cv = vec("CONF", CONF, "C", ds["C"])
tests = {}
tests["H1"] = test(Bv, ctl)
tests["H2"] = test(Bv, opn)
tests["H3"] = test(Cv, opn)
tests["D4"] = test(Cv, ctl)
tests["D5"] = test(Bf, ctl)
tests["D6"] = test(Bf, opn)
tests["D7"] = test(opn, ctl)

curve = {}
def cell(cond, dl):
    r = [IDX[("CONF", s, cond, dl)] for s in CONF]
    v = np.array([x["R_last10"] for x in r])
    lo, hi = boot(v)
    out = {"mean_R_last10": float(v.mean()), "ci_lo": lo, "ci_hi": hi}
    if cond != "control":
        out["diff_control"] = test(v, ctl)
    if cond != "open":
        out["diff_open"] = test(v, opn)
    t09 = [x["time_to_09"] for x in r if x["time_to_09"] is not None]
    out["frac_R_last10_ge_0.9"] = float(np.mean(v >= 0.9))
    out["n_reach_09"] = len(t09)
    out["median_time_to_09"] = float(np.median(t09)) if t09 else None
    out["mean_largest_component_frac"] = float(np.mean([x["lcf"] for x in r]))
    pr = [x["pass_rate"] for x in r if x["pass_rate"] is not None]
    out["mean_pass_rate"] = float(np.mean(pr)) if pr else None
    out["mean_final_R"] = float(np.mean([x["final_R"] for x in r]))
    return out

curve["control"] = {"none": cell("control", None)}
curve["open"] = {"none": cell("open", None)}
for V in ("B", "B_fixed", "C"):
    curve[V] = {str(dl): cell(V, dl) for dl in DELTAS}

have_long = ("LONG", 100, "control", None) in IDX
if have_long:
    lc = vec("LONG", LONG, "control", None); lo_ = vec("LONG", LONG, "open", None)
    lb = vec("LONG", LONG, "B", ds["B"]); lC = vec("LONG", LONG, "C", ds["C"])
    tests["D8"] = test(lb, lc)
    tests["D9"] = test(lb, lo_)
    tests["D10"] = test(lC, lo_)
    long_means = {"control": float(lc.mean()), "open": float(lo_.mean()), "B": float(lb.mean()), "C": float(lC.mean())}
else:
    long_means = None
    for k in ("D8", "D9", "D10"):
        tests[k] = {"D": None, "ci_lo": None, "ci_hi": None, "verdict": "SKIPPED", "n": 0}

# V1
rB = [IDX[("CONF", s, "B", ds["B"])] for s in CONF]
ap = [x["ap"] for x in rB if x["ap"] is not None]; af = [x["af"] for x in rB if x["af"] is not None]
mp, mf = float(np.mean(ap)), float(np.mean(af))
V1 = {"mean_absdiff_pass": mp, "mean_absdiff_fail": mf, "diff": mf - mp, "pass": (mf - mp) >= 0.05,
      "n_runs_pass_col": len(ap), "n_runs_fail_col": len(af)}

# S-7 CONF-best delta
s7 = {}
for V in ("B", "B_fixed", "C"):
    m = [curve[V][str(dl)]["mean_R_last10"] for dl in DELTAS]
    s7[V] = {"delta_star_SEL": ds[V], "conf_best_delta": DELTAS[int(np.argmax(m))]}

# S-8
s8 = {"B_below_control_by_0.1": int(np.sum(Bv - ctl < -0.1)), "open_below_control_by_0.1": int(np.sum(opn - ctl < -0.1)),
      "control_below_control": 0, "control_R_last10_lt_0.9": int(np.sum(ctl < 0.9)),
      "B_R_last10_lt_0.9": int(np.sum(Bv < 0.9)), "open_R_last10_lt_0.9": int(np.sum(opn < 0.9))}

san = json.loads((HERE / "sanity.json").read_text()); s4 = json.loads((HERE / "s4.json").read_text())
counts = {}
for r in rows:
    counts[r["set"]] = counts.get(r["set"], 0) + 1

# adoption (this implementation only; S5 is the reconciler's)
san_ok = san["S0"] and san["S1"] and san["S2"]
h1, h2 = tests["H1"]["verdict"], tests["H2"]["verdict"]
if not V1["pass"]:
    adopt = "VOID (V1 failed: gate not agreement-dependent)"
elif san_ok and h1 == "SUPPORTED" and h2 == "SUPPORTED":
    adopt = "ADOPT-ELIGIBLE pending S5 agreement with B and ledger scoring"
elif h2 == "SUPPORTED":
    adopt = "PARTIAL (not adopted)"
else:
    adopt = "NOT ADOPTED"

out = {"sanity": {"S0": san["S0"], "S1": san["S1"], "S2": san["S2"], "S3": san["S3"], "S4": s4["S4"],
                  "max_per_run_diff": san["max_per_run_diff"]},
       "delta_star": ds, "sel_means": sel_means, "tests": tests, "V1": V1, "curve": curve,
       "S7": s7, "S8": s8, "long_means": long_means, "counts": {"n_runs_by_set": counts}, "adoption_A": adopt}
(HERE / "analysis.json").write_text(json.dumps(out, indent=1))
print("written analysis.json")
