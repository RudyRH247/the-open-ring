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


def load_delta_star():
    raw = open(common.path("delta_star.json"), "rb").read()
    h = open(common.path("delta_star.sha256")).read().split()[0]
    if hashlib.sha256(raw).hexdigest() != h:
        sys.exit("delta_star.json hash mismatch: STOP")
    return json.loads(raw)


def main():
    check_freeze()
    ds = load_delta_star()
    tasks = []
    for s in range(4000, 4064):
        cells = [("B", d, 0) for d in sim.G4 if d != ds["B"]] + \
                [("B_fixed", d, 0) for d in sim.G4 if d != ds["B_fixed"]]
        tasks.append(("CURVE", s, sim.T_CAP, True, cells))
    rows, cpu, steps, wall = common.run_pool(tasks, "stage3")
    assert len(rows) == 64 * 16
    common.save_rows("rows_stage3.json", rows)
    common.record_timing("stage3", cpu, steps, wall, [])
    sys.exit(0)


if __name__ == "__main__":
    main()
