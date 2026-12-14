"""Stages 1-3 (SPEC s5). Usage: python3 stages.py 1|2|3. Prints counts and timings only (SPEC s0.6)."""
import hashlib, json, math, sys
from pathlib import Path
import sim

HERE = Path(__file__).resolve().parent
EST = {1: 59.8e6, 2: 460.8e6, 3: 57e6}


def check_prereq(stage):
    s = json.loads((HERE / "sanity.json").read_text())
    assert s["ALL_PASS"], "Stage 0 not passed: STOP"
    for f in ["code.sha256", "env.txt", "ambiguities.md"]:
        assert (HERE / f).exists(), f + " missing: freeze first"
    if stage >= 2:
        h = hashlib.sha256((HERE / "delta_star.json").read_bytes()).hexdigest()
        assert (HERE / "delta_star.sha256").read_text().split()[0] == h, "delta_star hash mismatch"
    if stage == 3:
        assert (HERE / "stage2_rows.json").exists()


def budget(stage, cpu, steps, wall):
    t = json.loads((HERE / "timing.json").read_text())
    t[f"stage{stage}"] = {"cpu_s": cpu, "wall_s": wall, "steps": steps, "us_per_step": 1e6 * cpu / steps}
    done_cpu = sum(v["cpu_s"] for k, v in t.items() if k.startswith("stage"))
    done_steps = sum(v["steps"] for k, v in t.items() if k.startswith("stage"))
    usps = done_cpu / done_steps
    rem = sum(EST[k] for k in EST if k > stage)
    proj = done_cpu + usps * rem
    t[f"stage{stage}"]["projected_total_single_core_s"] = proj
    t[f"stage{stage}"]["budget_ok"] = proj <= 5400
    (HERE / "timing.json").write_text(json.dumps(t, indent=1))
    print(f"stage {stage}: cpu {cpu:.1f}s wall {wall:.1f}s; projected single-core total {proj:.0f}s; budget_ok={proj <= 5400}")
    if proj > 5400:
        print("BUDGET STOP: projection exceeds 1.5 h. Ask the designer.")
        sys.exit(2)


def stage1():
    jobs = [dict(set="TUNE", seed=s, L=sim.T_CAP, kind="single", condition=v, delta=d, early_stop=True)
            for v in ("B", "B_fixed") for d in sim.G4 for s in sim.TUNE]
    out, wall = sim.run_pool(jobs, 4)
    rows = [r for o in out for r in o["rows"]]
    assert len(rows) == 1152
    (HERE / "stage1_rows.json").write_text(json.dumps(rows))
    tune_J = {}
    ds = {}
    for v in ("B", "B_fixed"):
        J = {}
        cens = {}
        for d in sim.G4:
            rr = sorted([r for r in rows if r["condition"] == v and r["delta"] == repr(d)], key=lambda r: r["seed"])
            assert [r["seed"] for r in rr] == sim.TUNE
            taus = [300000 if r["tau_099"] is None else max(1, r["tau_099"]) for r in rr]
            J[d] = math.fsum(math.log(x) for x in taus) / 64
            cens[d] = sum(r["cens_099"] for r in rr)
        m = min(J.values())
        tie = [d for d in sim.G4 if J[d] - m <= 1e-9]
        ds[v] = min(tie)
        tune_J[v] = {"J": {repr(d): J[d] for d in sim.G4}, "m": m, "tie_set": [repr(d) for d in tie],
                     "n_censored": {repr(d): cens[d] for d in sim.G4}, "delta_star": ds[v]}
    dstar = {"B": ds["B"], "B_fixed": ds["B_fixed"],
             "edge": {"B": ds["B"] in (1.4, 3.0), "B_fixed": ds["B_fixed"] in (1.4, 3.0)}}
    (HERE / "tune_J.json").write_text(json.dumps(tune_J, indent=1))
    b = json.dumps(dstar).encode()
    (HERE / "delta_star.json").write_bytes(b)
    (HERE / "delta_star.sha256").write_text(hashlib.sha256(b).hexdigest() + "  delta_star.json\n")
    print("delta_star.json written:", dstar)
    return out, wall


def stage2():
    dstar = json.loads((HERE / "delta_star.json").read_text())
    jobs = []
    for s in sim.CONF:
        jobs.append(dict(set="CONF", seed=s, L=sim.T_CAP, kind="pair", condition="B", delta=dstar["B"]))
        jobs.append(dict(set="CONF", seed=s, L=sim.T_CAP, kind="pair", condition="B_fixed", delta=dstar["B_fixed"]))
        jobs.append(dict(set="CONF", seed=s, L=sim.T_CAP, kind="single", condition="control", delta=None))
        jobs.append(dict(set="CONF", seed=s, L=sim.T_CAP, kind="single", condition="open", delta=None))
    out, wall = sim.run_pool(jobs, 4)
    rows = [r for o in out for r in o["rows"]]
    assert len(rows) == 1536
    (HERE / "stage2_rows.json").write_text(json.dumps(rows))
    return out, wall


def stage3():
    dstar = json.loads((HERE / "delta_star.json").read_text())
    jobs = [dict(set="CURVE", seed=s, L=sim.T_CAP, kind="single", condition=v, delta=d, early_stop=True)
            for v in ("B", "B_fixed") for d in sim.G4 if d != dstar[v] for s in sim.CONF64]
    assert len(jobs) == 1024
    out, wall = sim.run_pool(jobs, 4)
    rows = [r for o in out for r in o["rows"]]
    (HERE / "stage3_rows.json").write_text(json.dumps(rows))
    return out, wall


if __name__ == "__main__":
    st = int(sys.argv[1])
    check_prereq(st)
    out, wall = {1: stage1, 2: stage2, 3: stage3}[st]()
    print(f"rows written: {sum(len(o['rows']) for o in out)}")
    budget(st, sum(o["cpu"] for o in out), sum(o["steps"] for o in out), wall)
