"""CM5 analysis — run when Rudy sends back changemind/results/cm5/jobs/*.json.
Reads the four job files, computes split-Rhat and drift for the random chains,
Delta vs the torus chain, dimensions vs the N=1024 torus reference, and
prints the verdict per PREREGISTRATION_CM5.md.

Usage: python cm5_analyze.py [results/cm5/jobs]
"""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np

JOBS_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else (
    Path(__file__).resolve().parent / "results" / "cm5" / "jobs")

# N=1024 torus reference (CM3): d_vol 1.99, d_weyl 1.97
TORUS_REF = dict(d_vol=1.99, d_weyl=1.97)


def split_rhat(traces):
    halves = []
    for t in traces:
        h = len(t) // 2
        halves += [t[:h], t[h:]]
    halves = [np.array(h, dtype=float) for h in halves]
    m, n = len(halves), len(halves[0])
    means = np.array([h.mean() for h in halves])
    vars_ = np.array([h.var(ddof=1) for h in halves])
    B = n * means.var(ddof=1)
    W = vars_.mean()
    return float(np.sqrt((W * (n - 1) / n + B / n) / W))


def drift_z(t):
    x = np.arange(len(t))
    A = np.vstack([x, np.ones_like(x, dtype=float)]).T
    slope, inter = np.linalg.lstsq(A, t, rcond=None)[0]
    resid = t - (slope * x + inter)
    se = np.sqrt((resid ** 2).sum() / (len(t) - 2) / (x ** 2).sum())
    return float(slope / se) if se > 0 else float("inf")


def load(job_id):
    p = JOBS_DIR / f"{job_id}.json"
    if not p.exists():
        return None
    return json.loads(p.read_text())


def main():
    rand_ids = ["cm5_N1024_random_s701", "cm5_N1024_random_s702",
                "cm5_N1024_random_s703"]
    torus_id = "cm5_N1024_torus_s711"
    rands = [load(i) for i in rand_ids]
    torus = load(torus_id)
    missing = [i for i, j in zip(rand_ids, rands) if j is None]
    if missing:
        print(f"waiting on: {missing}" + ("" if torus else f" + {torus_id}"))
        return
    n_equil = rands[0]["equilibration"]["n_equil"]
    traces = [np.array(j["action_per_edge_trace"])[n_equil:] for j in rands]
    finals = [float(t[-1]) for t in traces]
    rhat = split_rhat(traces)
    drifts = [drift_z(t) for t in traces]
    eq = rhat < 1.1 and all(abs(d) < 1 for d in drifts)
    print(f"random finals S/E: {[round(f, 4) for f in finals]} mean={np.mean(finals):.4f}")
    print(f"split-Rhat={rhat:.2f} (need < 1.1)  drifts={[round(d, 1) for d in drifts]} (need |d|<1)")
    print(f"EQUILIBRATED: {eq}")
    for j in rands:
        f = j["final"]
        print(f"  {j['job']['id']}: d_vol={f.get('giant_d_vol_extrap'):.2f} "
              f"d_weyl={f.get('giant_d_weyl'):.2f} flat={f['kappa_flat_fraction']:.3f} "
              f"giant={f['giant_fraction']:.3f}")
    if torus:
        tf = torus["final"]
        print(f"torus: final S/E={torus['action_per_edge_trace'][-1]:.4f} "
              f"acc_mean={np.mean(torus['acceptance']):.6f} "
              f"d_vol={tf.get('giant_d_vol_extrap'):.2f} d_weyl={tf.get('giant_d_weyl'):.2f}")
        print(f"Delta = {np.mean(finals) - torus['action_per_edge_trace'][-1]:.4f}")
    dvols = [j["final"].get("giant_d_vol_extrap") for j in rands]
    dweyls = [j["final"].get("giant_d_weyl") for j in rands]
    giants = [j["final"]["giant_fraction"] for j in rands]
    geom = (all(1.5 <= d <= 2.5 for d in dvols + dweyls)
            and max(abs(a - b) for a in dvols for b in dweyls) <= 0.5
            and min(giants) >= 0.99)
    mean_se = float(np.mean(finals))
    print(f"dimensions in [1.5,2.5] and agreeing within 0.5, giant>=0.99: {geom}")
    if eq and mean_se < 0.01 and geom:
        print("VERDICT: TIME — geometry reachable at N=1024. MIND-CHANGE SIGNAL.")
    elif mean_se >= 0.04 or (eq and not geom):
        print("VERDICT: SEPARATION — disordered basin is its own phase. Mind unchanged.")
    else:
        print("VERDICT: AMBIGUOUS — does not match either preregistered reading; report as such.")


if __name__ == "__main__":
    main()
