"""Shared helpers for stages (implementer A)."""
import json
import math
import os
import time
from multiprocessing import Pool

import sim

HERE = os.path.dirname(os.path.abspath(__file__))
NPROC = 4
# PREREG s8 / SPEC s8 step estimates for projection (steps)
EST_STEPS = {"stage1": 59.8e6, "stage2": 460.8e6, "stage3": 57e6}
LIMIT_S = 1.5 * 3600


def path(name):
    return os.path.join(HERE, name)


def run_pool(tasks, label):
    rows, cpu, steps = [], 0.0, 0
    w0 = time.time()
    done = 0
    with Pool(NPROC) as pool:
        for r, c, s in pool.imap_unordered(sim.run_cells, tasks):
            rows.extend(r)
            cpu += c
            steps += s
            done += 1
            if done % max(1, len(tasks) // 10) == 0 or done == len(tasks):
                print(f"[{label}] jobs {done}/{len(tasks)}  wall {time.time()-w0:.1f}s  cpu {cpu:.1f}s", flush=True)
    return rows, cpu, steps, time.time() - w0


def load_timing():
    p = path("timing.json")
    if os.path.exists(p):
        return json.load(open(p))
    return {}


def record_timing(stage, cpu, steps, wall, remaining_stages):
    t = load_timing()
    t[stage] = {"cpu_s": cpu, "wall_s": wall, "steps": steps,
                "us_per_step": (cpu / steps * 1e6) if steps else None}
    used_cpu = sum(v["cpu_s"] for k, v in t.items() if k.startswith("stage") and isinstance(v, dict) and "cpu_s" in v)
    used_steps = sum(v["steps"] for k, v in t.items() if k.startswith("stage") and isinstance(v, dict) and "steps" in v)
    rate = used_cpu / used_steps
    rem = sum(EST_STEPS[s] for s in remaining_stages)
    proj = used_cpu + rate * rem
    t.setdefault("projections", []).append({"after": stage, "used_cpu_s": used_cpu,
                                            "rate_us_per_step": rate * 1e6,
                                            "remaining_steps_est": rem,
                                            "projected_single_core_total_s": proj,
                                            "limit_s": LIMIT_S, "stop": proj > LIMIT_S})
    json.dump(t, open(path("timing.json"), "w"), indent=1)
    print(f"[{stage}] projection single-core total {proj:.0f}s (limit {LIMIT_S:.0f}s)", flush=True)
    return proj <= LIMIT_S


def save_rows(name, rows):
    with open(path(name), "w") as f:
        json.dump(rows, f)


def load_rows(name):
    return json.load(open(path(name)))
