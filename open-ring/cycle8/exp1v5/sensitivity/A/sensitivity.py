"""EXPLORATORY, POST-HOC censoring sensitivity check, analyst A (blind).
Input: ../A/results.csv CONF rows (sha256 checked)."""
import csv, json, math, hashlib, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "A", "results.csv")
ANA = os.path.join(HERE, "..", "..", "A", "analysis.json")
THETA = math.log(1.5)
L = 300000
WC = 3000000
CELLS = [("B", "2.0"), ("B", "2.2"), ("B", "2.4"), ("B", "2.6"),
         ("B_fixed", "1.8"), ("B_fixed", "2.0"), ("B_fixed", "2.2"), ("B_fixed", "2.4"), ("B_fixed", "2.6")]
THR = [("0.99", "tau_099", "HO99"), ("0.995", "tau_0995", "HO995")]
# primary test number k (SPEC s7)
K = {("B","2.2"):1, ("B","2.4"):7, ("B","2.6"):13, ("B_fixed","1.8"):19, ("B_fixed","2.0"):25,
     ("B_fixed","2.2"):31, ("B_fixed","2.4"):37, ("B","2.0"):101, ("B_fixed","2.6"):107}
KOFF = {"HO99": 0, "HO995": 2}

src_hash = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
rows = [r for r in csv.DictReader(open(SRC)) if r["set"] == "CONF"]
data = {}
for r in rows:
    data.setdefault((r["condition"], r["delta"]), {})[int(r["seed"])] = r
seeds = sorted(data[("open", "")])
assert seeds == list(range(5000, 5256)) and len(seeds) == 256
N = 256

def tau(r, col):
    v = r[col]
    return None if v == "" else int(v)

ana = json.load(open(ANA))
tests = ana["tests"]
def primary(cell, name):
    for key, v in tests.items():
        parts = key.split("_")
        if parts[1] == name and "_".join(parts[2:]) == f"{cell[0]}_{cell[1]}":
            return key, v
    raise KeyError((cell, name))

def ci_pct(b):
    lo, hi = np.percentile(b, [2.5, 97.5])
    return float(lo), float(hi)

out = []
checks = {"src_sha256": src_hash, "primary_recompute_max_abs_diff": 0.0}
for cell in CELLS:
    for tname, col, hname in THR:
        g = [tau(data[cell][s], col) for s in seeds]
        o = [tau(data[("open", "")][s], col) for s in seeds]
        assert all(x is not None for x in o)
        gcens = sum(x is None for x in g)
        ocens = sum(x is None for x in o)
        # 1. W
        w = []
        for gs, os_ in zip(g, o):
            if gs is None:
                w.append(0.0)
            elif gs < os_:
                w.append(1.0)
            elif gs == os_:
                w.append(0.5)
            else:
                w.append(0.0)
        w = np.array(w)
        W = float(w.mean())
        rng = np.random.default_rng(20261214)
        idx = rng.integers(0, N, size=(10000, N))
        Wlo, Whi = ci_pct(w[idx].mean(axis=1))
        # 2. M
        gi = np.array([np.inf if x is None else float(x) for x in g])
        oa = np.array([float(x) for x in o])
        M = math.log(float(np.median(oa))) - math.log(float(np.median(gi)))
        rng = np.random.default_rng(20261214)
        idx = rng.integers(0, N, size=(10000, N))
        mg = np.median(gi[idx], axis=1)
        mo = np.median(oa[idx], axis=1)
        with np.errstate(divide="ignore"):
            Mb = np.log(mo) - np.log(mg)
        n_inf_M = int(np.isinf(mg).sum())
        Mlo, Mhi = ci_pct(Mb)
        # 3. worst-case D
        lw = np.array([math.log(os_) - math.log(WC if gs is None else max(1, gs)) for gs, os_ in zip(g, o)])
        k = K[cell] + KOFF[hname]
        rng = np.random.default_rng(505000 + k)
        idx = rng.integers(0, N, size=(10000, N))
        Dw = float(lw.mean())
        Dwlo, Dwhi = ci_pct(lw[idx].mean(axis=1))
        # primary recompute (censored gate = 300000)
        lp = np.array([math.log(os_) - math.log(L if gs is None else max(1, gs)) for gs, os_ in zip(g, o)])
        rng = np.random.default_rng(505000 + k)
        idx = rng.integers(0, N, size=(10000, N))
        Dp = float(lp.mean()); Dplo, Dphi = ci_pct(lp[idx].mean(axis=1))
        pkey, pv = primary(cell, hname)
        assert pv["k"] == k, (pkey, pv["k"], k)
        checks["primary_recompute_max_abs_diff"] = max(checks["primary_recompute_max_abs_diff"],
            abs(Dp - pv["D"]), abs(Dplo - pv["ci_lo"]), abs(Dphi - pv["ci_hi"]))
        m_ok = Mlo > THETA
        d_ok = Dwlo > THETA
        verdict = "ROBUST" if (m_ok and d_ok) else ("NOT ROBUST" if (not m_ok and not d_ok) else "MIXED")
        out.append(dict(cell=f"{cell[0]}({cell[1]})", threshold=tname, n=N, gate_cens=gcens, open_cens=ocens,
            W=W, W_lo=Wlo, W_hi=Whi, M=M, M_lo=Mlo, M_hi=Mhi, M_resamples_inf=n_inf_M,
            D_worst=Dw, D_worst_lo=Dwlo, D_worst_hi=Dwhi, k=k,
            primary_key=pkey, primary_D=pv["D"], primary_lo=pv["ci_lo"], primary_hi=pv["ci_hi"],
            primary_verdict=pv["verdict"], verdict=verdict))

cols = list(out[0].keys())
with open(os.path.join(HERE, "results_sensitivity.csv"), "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=cols)
    wr.writeheader()
    for r in out:
        wr.writerow({c: (repr(v) if isinstance(v, float) else v) for c, v in r.items()})
json.dump({"label": "EXPLORATORY POST-HOC", "theta": THETA, "checks": checks, "rows": out},
          open(os.path.join(HERE, "sensitivity.json"), "w"), indent=1)
print("checks", checks)
for r in out:
    f6 = lambda v: f"{v:.6f}"
    print(f"{r['cell']:14s} {r['threshold']} cens {r['gate_cens']:2d}/{r['open_cens']} "
          f"W {f6(r['W'])} [{f6(r['W_lo'])}, {f6(r['W_hi'])}] "
          f"M {f6(r['M'])} [{f6(r['M_lo'])}, {f6(r['M_hi'])}] inf{r['M_resamples_inf']} "
          f"Dw {f6(r['D_worst'])} [{f6(r['D_worst_lo'])}, {f6(r['D_worst_hi'])}] "
          f"Dp {f6(r['primary_D'])} [{f6(r['primary_lo'])}, {f6(r['primary_hi'])}] {r['primary_verdict']} k={r['k']} -> {r['verdict']}")
