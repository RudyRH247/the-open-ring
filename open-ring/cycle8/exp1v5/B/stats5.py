"""Exp1 v5 implementer B: statistics helpers (SPEC s7)."""
import math
import numpy as np

THETA = math.log(1.5)
CAP = 300000
CCOL = {0.5: "tau_050", 0.8: "tau_080", 0.9: "tau_090", 0.95: "tau_095", 0.99: "tau_099",
        0.995: "tau_0995"}


def bootstrap(x, k, base):
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    if n == 0:
        return None, None, None, 0
    rng = np.random.default_rng(base + k)
    idx = rng.integers(0, n, size=(10000, n))
    boots = x[idx].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(np.mean(x)), float(lo), float(hi), n


def tau_star(row, col):
    v = row[col]
    if v == "" or v is None:
        return CAP
    return max(1, int(v))


def is_cens(row, col):
    return row[col] == "" or row[col] is None


def h_verdict_v5(lo, hi):
    if lo is None:
        return "NOT EVALUABLE"
    if lo > THETA:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def h_verdict_v4(D, lo, hi):
    if lo is None:
        return "NOT EVALUABLE"
    if D >= THETA and lo > 0:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def ni_verdict(lo):
    if lo is None:
        return "FAIL"
    return "PASS" if lo > -0.01 else "FAIL"


def fl(v):
    return float(v)


def v1_compute(gate_rows, null_rows, seeds, k, base):
    """gate_rows/null_rows: dict seed -> row. Returns dict."""
    a = sum(1 for s in seeds if int(gate_rows[s]["n_fail"]) == 0)
    E = [s for s in seeds
         if int(gate_rows[s]["n_pass"]) > 0 and int(gate_rows[s]["n_fail"]) > 0
         and int(null_rows[s]["n_pass"]) > 0 and int(null_rows[s]["n_fail"]) > 0]
    gX = [fl(gate_rows[s]["mean_absdiff_fail"]) - fl(gate_rows[s]["mean_absdiff_pass"]) for s in E]
    gN = [fl(null_rows[s]["mean_absdiff_fail"]) - fl(null_rows[s]["mean_absdiff_pass"]) for s in E]
    x = [gx - gn for gx, gn in zip(gX, gN)]
    D, lo, hi, n = bootstrap(x, k, base)
    if a > 51:
        verdict = "GATE-INACTIVE"
    elif n < 205:
        verdict = "NOT EVALUABLE"
    else:
        verdict = "PASS" if lo > 0.5 else "FAIL"
    return {"a": a, "n_eval": n, "D": D, "ci_lo": lo, "ci_hi": hi,
            "mean_g_gate": float(np.mean(gX)) if E else None,
            "mean_g_null": float(np.mean(gN)) if E else None, "verdict": verdict}


def read_csv(path):
    with open(path) as f:
        lines = f.read().splitlines()
    hdr = lines[0].split(",")
    out = []
    for ln in lines[1:]:
        if not ln:
            continue
        vals = ln.split(",")
        assert len(vals) == len(hdr), ln
        out.append(dict(zip(hdr, vals)))
    return out
