"""Exp 1 v3 -- implementer B -- analysis (SPEC s7). Run once after results.csv is complete."""
import csv, json, math, os, statistics
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
G3 = [0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, math.pi]
T_P, T_30, T_600 = 300000, 30000, 600000
THETA = 0.01
CONF = list(range(2000, 2256))
CONF64 = list(range(2000, 2064))


def fl(x):
    return float(x) if x != "" else None


rows = list(csv.DictReader(open(os.path.join(HERE, "results.csv"))))
DB = {}
dup = 0
nset = {}
for r in rows:
    k = (int(r["seed"]), int(r["T"]), r["condition"], fl(r["delta"]))
    if k in DB:
        dup += 1
    DB[k] = r
    nset[r["set"]] = nset.get(r["set"], 0) + 1
ds = json.load(open(os.path.join(HERE, "delta_star.json")))
dB, dBf = ds["B"], ds["B_fixed"]
tm = json.load(open(os.path.join(HERE, "tune_means.json")))
sanity = json.load(open(os.path.join(HERE, "sanity.json")))


def get(seed, T, cond, delta, col):
    return fl(DB[(seed, T, cond, delta)][col])


def vec(seeds, T, cond, delta, col="R_last10"):
    return np.array([get(s, T, cond, delta, col) for s in seeds])


rng = np.random.default_rng(20261214)


def verdict(D, lo, hi):
    if D is None:
        return "NOT EVALUABLE"
    if D >= THETA and lo > 0:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def boot(diffs):
    diffs = np.asarray(diffs, dtype=float)
    n = len(diffs)
    if n == 0:
        return None, None, None, 0
    idx = rng.integers(0, n, size=(10000, n))
    boots = diffs[idx].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(diffs.mean()), float(lo), float(hi), n


tests = {}


def test(name, diffs, exploratory=False, label=True):
    D, lo, hi, n = boot(diffs)
    t = {"D": D, "ci_lo": lo, "ci_hi": hi, "n": n}
    if label:
        t["verdict"] = verdict(D, lo, hi) if n else "NOT EVALUABLE"
    if exploratory:
        t["exploratory"] = True
    tests[name] = t
    return t


def paired(seeds, T, a, b, col="R_last10"):
    return vec(seeds, T, *a, col=col) - vec(seeds, T, *b, col=col)


CTRL = ("control", None); OPEN = ("open", None)
BS = ("B", dB); BFS = ("B_fixed", dBf)
# 1-4
test("H1", paired(CONF, T_P, BS, CTRL))
test("H2", paired(CONF, T_P, BS, OPEN))
test("H3", paired(CONF, T_P, BFS, CTRL))
test("H4", paired(CONF, T_P, BFS, OPEN))


# 5-6 V1
def gvals(seeds, cond, delta):
    out = {}
    for s in seeds:
        p = get(s, T_P, cond, delta, "mean_absdiff_pass"); f = get(s, T_P, cond, delta, "mean_absdiff_fail")
        out[s] = (f - p) if (p is not None and f is not None) else None
    return out


V1desc = {}
for name, gc, nc, d in (("V1_B", "B", "N_B", dB), ("V1_Bf", "B_fixed", "N_Bf", dBf)):
    gg = gvals(CONF, gc, d); gn = gvals(CONF, nc, d)
    dg = [gg[s] - gn[s] for s in CONF if gg[s] is not None and gn[s] is not None]
    t = test(name, dg, label=False)
    ev = t["n"] >= 205
    t["evaluable"] = ev
    t["verdict"] = ("PASS" if t["ci_lo"] > 0.5 else "FAIL") if ev else "NOT EVALUABLE"
    t["mean_g_gate"] = float(np.mean([v for v in gg.values() if v is not None])) if any(v is not None for v in gg.values()) else None
    t["n_g_gate"] = sum(v is not None for v in gg.values())
    t["mean_g_null"] = float(np.mean([v for v in gn.values() if v is not None])) if any(v is not None for v in gn.values()) else None
    t["n_g_null"] = sum(v is not None for v in gn.values())
    t["mean_pass_rate_gate"] = float(np.mean(vec(CONF, T_P, gc, d, "pass_rate")))
    t["mean_pass_rate_null"] = float(np.mean(vec(CONF, T_P, nc, d, "pass_rate")))
    if gc == "B":
        gng = gvals(CONF, "noise_gate", dB)
        vals = [v for v in gng.values() if v is not None]
        t["mean_g_noise_gate_descriptive"] = float(np.mean(vals)) if vals else None
        t["n_g_noise_gate"] = len(vals)
        t["mean_pass_rate_noise_gate"] = float(np.mean(vec(CONF, T_P, "noise_gate", dB, "pass_rate")))
# 7-10 V2
for nm, c in (("V2_control", CTRL), ("V2_open", OPEN), ("V2_B", BS), ("V2_B_fixed", BFS)):
    diffs = vec(CONF, T_P, *c, col="R_prev10") - vec(CONF, T_P, *c, col="R_last10")
    t = test(nm, diffs, label=False)
    t["verdict"] = "PASS" if abs(t["D"]) <= 0.005 else "FAIL"
# 11
test("X11_open-control_TP", paired(CONF, T_P, OPEN, CTRL), True)
# 12-15
for nm, a, b in (("X12_S600_B-control", BS, CTRL), ("X13_S600_B-open", BS, OPEN), ("X14_S600_Bf-control", BFS, CTRL), ("X15_S600_Bf-open", BFS, OPEN)):
    test(nm, paired(CONF64, T_600, a, b), True)
for nm, a, b in (("X16_S30_B-control", BS, CTRL), ("X17_S30_B-open", BS, OPEN), ("X18_S30_Bf-control", BFS, CTRL), ("X19_S30_Bf-open", BFS, OPEN)):
    test(nm, paired(CONF, T_30, a, b), True)
for nm, a, b in (("X20_w150k_B-control", BS, CTRL), ("X21_w150k_B-open", BS, OPEN), ("X22_w150k_Bf-control", BFS, CTRL), ("X23_w150k_Bf-open", BFS, OPEN)):
    test(nm, paired(CONF, T_P, a, b, col="R_w150k"), True)
test("X24_B1.6-control_TP_CONF64", paired(CONF64, T_P, ("B", 1.6), CTRL), True)
test("X25_B1.6-open_TP_CONF64", paired(CONF64, T_P, ("B", 1.6), OPEN), True)
k = 26
curve_tests = []
for v in ("B", "B_fixed"):
    for d in G3:
        for comp in (CTRL, OPEN):
            for (T, seeds, lab) in ((T_P, CONF64, "TP_CONF64"), (T_30, CONF, "T30_CONF")):
                nm = f"X{k}_curve_{v}({d:.4g})-{comp[0]}_{lab}"
                test(nm, paired(seeds, T, (v, d), comp), True)
                curve_tests.append(nm)
                k += 1


def cell(seeds, T, cond, delta):
    R = vec(seeds, T, cond, delta)
    ctrl = vec(seeds, T, "control", None)
    t09 = [get(s, T, cond, delta, "time_to_09") for s in seeds]
    reached = [x for x in t09 if x is not None]
    pr = [get(s, T, cond, delta, "pass_rate") for s in seeds]
    pr = [x for x in pr if x is not None]
    return {"mean_R_last10": float(R.mean()), "frac_ge_0.9": float(np.mean(R >= 0.9)),
            "mean_pass_rate": float(np.mean(pr)) if pr else None,
            "median_t09_reached": float(statistics.median(reached)) if reached else None,
            "n_reached": len(reached), "n": len(seeds),
            "n_below_control_minus_0.1": int(np.sum(R < ctrl - 0.1))}


curve = {}
for (T, seeds, lab) in ((T_P, CONF64, "TP_CONF64"), (T_30, CONF, "T30_CONF")):
    cc = {"control": cell(seeds, T, "control", None), "open": cell(seeds, T, "open", None)}
    for v in ("B", "B_fixed"):
        for d in G3:
            cc[f"{v}({d:.4g})"] = cell(seeds, T, v, d)
    curve[lab] = cc
cc = {}
for c, d in (("control", None), ("open", None), ("B", dB), ("B_fixed", dBf), ("noise_gate", dB), ("N_B", dB), ("N_Bf", dBf)):
    cc[f"{c}" + (f"({d:.4g})" if d is not None else "")] = cell(CONF, T_P, c, d)
curve["TP_CONF256_primary"] = cc
cc = {}
for c, d in (("control", None), ("open", None), ("B", dB), ("B_fixed", dBf)):
    cc[f"{c}" + (f"({d:.4g})" if d is not None else "")] = cell(CONF64, T_600, c, d)
curve["T600_CONF64"] = cc
# S-7
s7 = {}
for v, dstar in (("B", dB), ("B_fixed", dBf)):
    m = [curve["TP_CONF64"][f"{v}({d:.4g})"]["mean_R_last10"] for d in G3]
    bi = int(np.argmax(m))
    s7[v] = {"delta_star": dstar, "tune": tm[v], "conf64_means": m, "conf64_best": G3[bi], "conf64_best_equals_delta_star": G3[bi] == dstar}
headroom = 1 - float(vec(CONF, T_P, "open", None).mean())


def claim(hc, ho, v1, v2names):
    vc, vo = tests[hc]["verdict"], tests[ho]["verdict"]
    v1v = tests[v1]["verdict"]
    v2ok = all(tests[n]["verdict"] == "PASS" for n in v2names)
    if v1v == "FAIL":
        return "VOID", []
    if not v2ok:
        return "HORIZON-LIMITED", []
    if vc == "SUPPORTED" and vo == "SUPPORTED" and v1v == "PASS":
        return "ADOPTED (implementer-level; also needs S5 reconciliation and same outcome in A)", []
    if vo == "SUPPORTED" and vc != "SUPPORTED" and v1v == "PASS":
        return "PARTIAL", []
    reasons = []
    if vc == "SUPPORTED" and vo != "SUPPORTED":
        reasons.append("ATTRIBUTION FAILURE")
    if vc == "FALSIFIED" or vo == "FALSIFIED":
        reasons.append("FALSIFIED")
    if vc not in ("SUPPORTED", "FALSIFIED") and vo not in ("SUPPORTED", "FALSIFIED"):
        reasons.append("INCONCLUSIVE")
    if v1v == "NOT EVALUABLE":
        reasons.append("VALIDITY NOT ESTABLISHED")
    return "NOT ADOPTED", reasons


cB = claim("H1", "H2", "V1_B", ["V2_control", "V2_open", "V2_B"])
cBf = claim("H3", "H4", "V1_Bf", ["V2_control", "V2_open", "V2_B_fixed"])
interior = {"B": dB not in (0.8, math.pi), "B_fixed": dBf not in (0.8, math.pi)}
out = {"sanity": sanity, "delta_star": {"B": dB, "B_fixed": dBf, "interior": interior},
       "tests": tests, "test_order": list(tests.keys()),
       "claims": {"B": {"outcome": cB[0], "reason": cB[1]}, "B_fixed": {"outcome": cBf[0], "reason": cBf[1]}},
       "ceiling_headroom": headroom, "ceiling_below_theta": headroom < THETA,
       "curve": curve, "selection_robustness": s7,
       "counts": {"n_runs_by_set": nset, "n_rows": len(rows), "duplicate_keys": dup}}
json.dump(out, open(os.path.join(HERE, "analysis.json"), "w"), indent=1)
print("analysis written;", len(tests), "tests; duplicate keys", dup)
