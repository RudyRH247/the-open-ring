"""CM5 driver — long chains at N=1024 for Rudy's bigger machine.
Time-vs-separation test: 30,000 sweeps at fixed beta=10.
Same checkpoint/resume pattern as the CM1 driver (Chain.save/load .npz).
Nothing is written into the package; outputs go to changemind/results/cm5/.

On Rudy's machine (from the HEART_PHYSICS_NEXT folder, with the venv active):
    python changemind/cm5_driver.py --only cm5_N1024_random_s701
    python changemind/cm5_driver.py            # all four jobs, sequential
Run the four jobs in parallel in separate shells to use all 4 workers.
Smoke test: python changemind/cm5_driver.py --sweeps 200 --only cm5_N1024_random_s701
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent / "HEART_PHYSICS_NEXT"
sys.path.insert(0, str(PKG))

from models import ollivier_action as O
from experiments.gen11_ollivier import measure_graph

OUT = HERE / "results" / "cm5"
JOBS = OUT / "jobs"
CK = OUT / "ckpt"
CHUNK = 250
BETA = 10.0
N_SWEEPS = 30000
N_EQUIL = 15000

JOBS_DEF = [
    dict(id="cm5_N1024_random_s701", N=1024, seed=701, start="random"),
    dict(id="cm5_N1024_random_s702", N=1024, seed=702, start="random"),
    dict(id="cm5_N1024_random_s703", N=1024, seed=703, start="random"),
    dict(id="cm5_N1024_torus_s711", N=1024, seed=711, start="torus"),
]


def run_job(j, n_sweeps=N_SWEEPS):
    path = JOBS / f"{j['id']}.json"
    if path.exists():
        print(f"skip {j['id']} (done)")
        return
    JOBS.mkdir(parents=True, exist_ok=True)
    CK.mkdir(parents=True, exist_ok=True)
    betas = np.full(n_sweeps, BETA)
    ck = CK / f"{j['id']}.npz"
    t0 = time.time()
    if ck.exists():
        c = O.Chain.load(ck)
        print(f"resume {j['id']} at sweep {len(c.acc)}", flush=True)
    else:
        c = O.make_chain("bipartite", j["N"], 4, seed=j["seed"], start=j["start"])
        c.save(ck)
    while len(c.acc) < len(betas):
        k = len(c.acc)
        c.run(betas[k:k + CHUNK])
        c.save(ck)
        if len(c.acc) % 5000 == 0:
            E = int(c.deg.sum() // 2)
            print(f"{j['id']} sweep {len(c.acc)}/{len(betas)} "
                  f"S/E={c.trace[-1] / E:.4f} elapsed={time.time() - t0:.0f}s",
                  flush=True)
    E = int(c.deg.sum() // 2)
    tr = np.array(c.trace) / E
    meas = tr[N_EQUIL:] if n_sweeps > N_EQUIL else tr[len(tr) // 2:]
    res = dict(job=j, E=E, n_sweeps=n_sweeps,
               bookkeeping_error=c.bookkeeping_error(),
               action_per_edge_trace=tr.tolist(), acceptance=c.acc,
               runtime_s=time.time() - t0)
    res["final"] = measure_graph(c.nbr, c.deg, seed=j["seed"])
    res["equilibration"] = dict(
        n_equil=N_EQUIL if n_sweeps > N_EQUIL else len(tr) // 2,
        n_meas=len(meas), mean_S_per_E=float(meas.mean()),
        drift_per_sweep=float(np.polyfit(np.arange(len(meas)), meas, 1)[0]),
    )
    path.write_text(json.dumps(res))
    print(f"done {j['id']} in {time.time() - t0:.0f}s S/E={tr[-1]:.4f} "
          f"acc_mean={np.mean(c.acc):.4f} giant={res['final']['giant_fraction']:.3f}",
          flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--sweeps", type=int, default=N_SWEEPS)
    a = ap.parse_args()
    for j in JOBS_DEF:
        if a.only and j["id"] != a.only:
            continue
        run_job(j, n_sweeps=a.sweeps)


if __name__ == "__main__":
    main()
