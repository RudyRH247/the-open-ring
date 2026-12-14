"""Shared statistics (SPEC s7; v4 rules for S-STAT)."""
import math
import numpy as np

THETA = math.log(1.5)
CAP = 300000


def tstar(tau):
    return CAP if tau is None else max(1, tau)


def boot(x, base, k):
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    if n == 0:
        return None, None, None, 0
    rng = np.random.default_rng(base + k)
    idx = rng.integers(0, n, size=(10000, n))
    boots = x[idx].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(np.mean(x)), float(lo), float(hi), n


def verdict_v5(D, lo, hi):
    if lo is None:
        return "NOT EVALUABLE"
    if lo > THETA:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def verdict_v4(D, lo, hi):
    if D >= THETA and lo > 0:
        return "SUPPORTED"
    if hi < THETA:
        return "FALSIFIED"
    return "INCONCLUSIVE"


def ni_verdict(lo):
    return "PASS" if lo > -0.01 else "FAIL"


def v1_compute(seeds, X, Nn, base, k):
    """X, Nn: dict seed -> row (with n_pass, n_fail, mean_absdiff_pass/fail as numbers or None)."""
    a = sum(1 for s in seeds if X[s]["n_fail"] == 0)
    Es = [s for s in seeds if X[s]["n_pass"] > 0 and X[s]["n_fail"] > 0 and Nn[s]["n_pass"] > 0 and Nn[s]["n_fail"] > 0]
    gX = [X[s]["mean_absdiff_fail"] - X[s]["mean_absdiff_pass"] for s in Es]
    gN = [Nn[s]["mean_absdiff_fail"] - Nn[s]["mean_absdiff_pass"] for s in Es]
    x = [gX[q] - gN[q] for q in range(len(Es))]
    D, lo, hi, n = boot(x, base, k)
    if a > 51:
        verdict = "GATE-INACTIVE"
    elif n < 205:
        verdict = "NOT EVALUABLE"
    else:
        verdict = "PASS" if lo > 0.5 else "FAIL"
    mg = (sum(gX) / len(gX)) if gX else None
    mn = (sum(gN) / len(gN)) if gN else None
    return {"a": a, "n_eval": n, "D": D, "ci_lo": lo, "ci_hi": hi, "mean_g_gate": mg, "mean_g_null": mn, "verdict": verdict}
