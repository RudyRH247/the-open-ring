import hashlib
import json
import math
import os
import sys

import common
import sim


def check_freeze():
    p = common.path("code.sha256")
    if not os.path.exists(p):
        sys.exit("code.sha256 missing: code not frozen; refusing to run a non-sanity stage")
    for line in open(p):
        h, name = line.split()
        if hashlib.sha256(open(common.path(name), "rb").read()).hexdigest() != h:
            sys.exit(f"code hash mismatch for {name}; refusing to run")
    s = json.load(open(common.path("sanity.json")))
    if not s.get("all_pass"):
        sys.exit("Stage 0 not passed: STOP")


def main():
    check_freeze()
    seeds = list(range(3000, 3064))
    tasks = []
    for s in seeds:
        cells = [("B", d, 0) for d in sim.G4] + [("B_fixed", d, 0) for d in sim.G4]
        tasks.append(("TUNE", s, sim.T_CAP, True, cells))
    rows, cpu, steps, wall = common.run_pool(tasks, "stage1")
    common.save_rows("rows_stage1.json", rows)
    idx = {(r["seed"], r["condition"], r["delta"]): r for r in rows}
    assert len(idx) == 64 * 18
    tune = {"m": {}, "tie_set": {}, "J": {}, "n_censored": {}, "rule": "J=fsum(ln tau*_0.99, seeds ascending)/64; tie |J-m|<=1e-9; smallest delta"}
    ds = {}
    for V in ("B", "B_fixed"):
        J = {}
        nc = {}
        for d in sim.G4:
            vals = []
            c = 0
            for s in seeds:
                r = idx[(s, V, d)]
                if r["tau_099"] is None:
                    ts = sim.T_CAP; c += 1
                else:
                    ts = max(1, r["tau_099"])
                vals.append(math.log(ts))
            J[d] = math.fsum(vals) / 64
            nc[d] = c
        m = min(J.values())
        ties = [d for d in sim.G4 if J[d] - m <= 1e-9]
        ds[V] = min(ties)
        tune["J"][V] = {repr(d): J[d] for d in sim.G4}
        tune["m"][V] = m
        tune["tie_set"][V] = [repr(d) for d in ties]
        tune["n_censored"][V] = {repr(d): nc[d] for d in sim.G4}
    out = {"B": ds["B"], "B_fixed": ds["B_fixed"],
           "edge": {"B": ds["B"] in (1.4, 3.0), "B_fixed": ds["B_fixed"] in (1.4, 3.0)}}
    json.dump(tune, open(common.path("tune_J.json"), "w"), indent=1)
    with open(common.path("delta_star.json"), "w") as f:
        json.dump(out, f)
    h = hashlib.sha256(open(common.path("delta_star.json"), "rb").read()).hexdigest()
    with open(common.path("delta_star.sha256"), "w") as f:
        f.write(f"{h}  delta_star.json\n")
    print("delta_star:", out, flush=True)
    ok = common.record_timing("stage1", cpu, steps, wall, ["stage2", "stage3"])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
