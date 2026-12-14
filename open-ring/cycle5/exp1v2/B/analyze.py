"""Exp 1 v2 — implementer B analysis (SPEC 7 / PREREG 4-7). Run once after results.csv exists."""
import csv, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
THR = 0.02


def load():
    rows = []
    with open(HERE / "results.csv") as f:
        for r in csv.DictReader(f):
            for k in ("final_R", "R_last10", "largest_component_frac", "pass_rate",
                      "mean_absdiff_pass", "mean_absdiff_fail", "delta"):
                r[k] = float(r[k]) if r[k] != "" else None
            r["seed"] = int(r["seed"]); r["T"] = int(r["T"])
            r["time_to_09"] = int(r["time_to_09"]) if r["time_to_09"] != "" else None
            rows.append(r)
    return rows


ROWS = load()


def get(setname, cond, delta=None):
    out = {}
    for r in ROWS:
        if r["set"] == setname and r["condition"] == cond and r["delta"] == delta:
            out[r["seed"]] = r
    return out


rng = np.random.default_rng(20261213)


def boot(diffs):
    diffs = np.asarray(diffs, dtype=float)
    n = len(diffs)
    idx = rng.integers(0, n, size=(10000, n))
    boots = diffs[idx].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(diffs.mean()), float(lo), float(hi), n


def verdict(D, lo, hi):
    if D >= THR and lo > 0:
        return "SUPPORTED"
    if hi < THR:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def paired(a, b):
    seeds = sorted(a)
    assert sorted(b) == seeds
    return [a[s]["R_last10"] - b[s]["R_last10"] for s in seeds]


def test(a, b):
    D, lo, hi, n = boot(paired(a, b))
    return {"D": D, "ci_lo": lo, "ci_hi": hi, "verdict": verdict(D, lo, hi), "n": n}


ds = json.loads((HERE / "delta_star.json").read_text())
dstar = ds["delta_star"]
ctrl = get("CONF", "control"); opn = get("CONF", "open")
Bst = get("CONF", "B", dstar["B"]); Cst = get("CONF", "C", dstar["C"]); BFst = get("CONF", "B_fixed", dstar["B_fixed"])
assert len(ctrl) == 64 and len(opn) == 64 and len(Bst) == 64

tests = {}
tests["H1"] = test(Bst, ctrl)
tests["H2"] = test(Bst, opn)
tests["H3"] = test(Cst, opn)        # D3
tests["D4"] = test(Cst, ctrl)
tests["D5"] = test(BFst, ctrl)
tests["D6"] = test(BFst, opn)
tests["D7"] = test(opn, ctrl)

# V1
ps = [Bst[s]["mean_absdiff_pass"] for s in sorted(Bst) if Bst[s]["mean_absdiff_pass"] is not None]
fs = [Bst[s]["mean_absdiff_fail"] for s in sorted(Bst) if Bst[s]["mean_absdiff_fail"] is not None]
mp, mf = float(np.mean(ps)), float(np.mean(fs))
V1 = {"mean_absdiff_pass": mp, "mean_absdiff_fail": mf, "diff": mf - mp,
      "pass": (mf - mp) >= 0.05, "n_seeds_pass": len(ps), "n_seeds_fail": len(fs)}


def summ(d):
    vals = [d[s]["R_last10"] for s in sorted(d)]
    t09 = [d[s]["time_to_09"] for s in sorted(d) if d[s]["time_to_09"] is not None]
    pr = [d[s]["pass_rate"] for s in sorted(d) if d[s]["pass_rate"] is not None]
    return {"frac_R_ge_0.9": float(np.mean([v >= 0.9 for v in vals])),
            "median_time_to_09": float(np.median(t09)) if t09 else None,
            "n_reaching_09": len(t09),
            "largest_component_frac": float(np.mean([d[s]["largest_component_frac"] for s in d])),
            "pass_rate": float(np.mean(pr)) if pr else None,
            "mean_final_R": float(np.mean([d[s]["final_R"] for s in d]))}


curve = {}
for v in ("B", "B_fixed", "C"):
    curve[v] = {}
    for dl in DELTAS:
        d = get("CONF", v, dl)
        m, lo, hi, n = boot([d[s]["R_last10"] for s in sorted(d)])
        tc = test(d, ctrl); to = test(d, opn)
        cell = {"mean_R_last10": m, "ci_lo": lo, "ci_hi": hi, "n": n,
                "diff_control": tc, "diff_open": to}
        cell.update(summ(d))
        curve[v][str(dl)] = cell
for name, d in (("control", ctrl), ("open", opn)):
    m, lo, hi, n = boot([d[s]["R_last10"] for s in sorted(d)])
    cell = {"mean_R_last10": m, "ci_lo": lo, "ci_hi": hi, "n": n}
    cell.update(summ(d))
    curve[name] = {"-": cell}

# S-6 LONG
lc = get("LONG", "control"); lo_ = get("LONG", "open")
lB = get("LONG", "B", dstar["B"]); lC = get("LONG", "C", dstar["C"])
long_ok = len(lc) == 32 and len(lB) == 32
if long_ok:
    tests["D8"] = test(lB, lc)
    tests["D9"] = test(lB, lo_)
    tests["D10"] = test(lC, lo_)
    long_means = {k: float(np.mean([d[s]["R_last10"] for s in d])) for k, d in
                  (("control", lc), ("open", lo_), ("B", lB), ("C", lC))}
    long_summ = {k: summ(d) for k, d in (("control", lc), ("open", lo_), ("B", lB), ("C", lC))}
else:
    long_means = None; long_summ = None

# S-7
conf_best = {}
for v in ("B", "B_fixed", "C"):
    best = max(DELTAS, key=lambda dl: (curve[v][str(dl)]["mean_R_last10"], -dl))
    conf_best[v] = best

# S-8
def below(d, ref, by=0.1):
    return sum(1 for s in d if d[s]["R_last10"] < ref[s]["R_last10"] - by)
cmed = float(np.median([ctrl[s]["R_last10"] for s in ctrl]))
S8 = {"B_at_dstar_below_control_by_0.1": below(Bst, ctrl),
      "open_below_control_by_0.1": below(opn, ctrl),
      "C_at_dstar_below_control_by_0.1": below(Cst, ctrl),
      "control_below_control": 0,
      "control_below_median_control_minus_0.1": sum(1 for s in ctrl if ctrl[s]["R_last10"] < cmed - 0.1)}

sres = json.loads((HERE / "sanity_result.json").read_text())
s4c = json.loads((HERE / "s4_conf.json").read_text())
counts = {}
for r in ROWS:
    counts[r["set"]] = counts.get(r["set"], 0) + 1

h1, h2 = tests["H1"]["verdict"], tests["H2"]["verdict"]
if h1 == "SUPPORTED" and h2 == "SUPPORTED" and V1["pass"]:
    adoption = "ELIGIBLE (pending S5 agreement with A and ledger scoring)"
elif not V1["pass"]:
    adoption = "VOID (V1 failed: design failure)"
elif h2 == "SUPPORTED":
    adoption = "PARTIAL (H2 supported, H1 not): not adopted"
else:
    adoption = "NOT ADOPTED"

out = {"sanity": {"S0": sres["S0"], "S1": sres["S1"], "S2": sres["S2"], "S3": sres["S3"],
                  "S4": sres["S4"] and s4c["S4_conf_seed100"], "max_per_run_diff": sres["max_per_run_diff"]},
       "delta_star": dstar, "sel_means": ds["sel_means"], "tests": tests, "V1": V1,
       "curve": curve, "conf_best_delta": conf_best, "S8": S8,
       "long_means": long_means, "long_summary": long_summ, "long_run": long_ok,
       "counts": {"n_runs_by_set": counts}, "adoption_B_only": adoption}
(HERE / "analysis.json").write_text(json.dumps(out, indent=1))
print(json.dumps({"delta_star": dstar, "tests": tests, "V1": V1, "adoption": adoption,
                  "conf_best": conf_best, "S8": S8, "long_means": long_means, "counts": counts}, indent=1))
