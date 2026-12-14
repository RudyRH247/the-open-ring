"""Exp1 v5 implementer B: Stage 1 CONF runs (SPEC s5). Logs job counts and timings only."""
import json, os, sys, time, datetime
from multiprocessing import Pool
import sim
import stats5 as S

HERE = os.path.dirname(os.path.abspath(__file__))
NPROC = 4


def main():
    san = json.load(open(os.path.join(HERE, "sanity.json")))
    if not all(v["pass"] for v in san.values()):
        print("Stage 0 not passed; STOP"); sys.exit(1)
    jobs = []
    for s in range(5000, 5256):
        for d in (2.0, 2.2, 2.4, 2.6):
            jobs.append(("CONF", s, 300000, "B", d))
        for d in (1.8, 2.0, 2.2, 2.4, 2.6):
            jobs.append(("CONF", s, 300000, "B_fixed", d))
    for s in range(5000, 5256):
        jobs.append(("CONF", s, 300000, "control", None))
        jobs.append(("CONF", s, 300000, "open", None))
    t0 = time.time()
    rows = []; cpu = 0.0; steps = 0; done = 0
    prog = open(os.path.join(HERE, "stage1_progress.log"), "w")
    prog.write(f"start {datetime.datetime.now().isoformat(timespec='seconds')} jobs {len(jobs)}\n"); prog.flush()
    with Pool(NPROC) as pool:
        for out_rows, c, st in pool.imap_unordered(sim.run_job, jobs, chunksize=1):
            rows += out_rows; cpu += c; steps += st; done += 1
            if done % 100 == 0 or done == len(jobs):
                prog.write(f"{done}/{len(jobs)} jobs, wall {time.time()-t0:.1f} s, cpu {cpu:.1f} s\n"); prog.flush()
    wall = time.time() - t0
    stage0 = S.read_csv(os.path.join(HERE, "stage0_rows.csv"))
    allrows = []
    for r in stage0:
        rr = dict(r)
        for c in sim.COLUMNS:
            v = rr[c]
            if c in ("seed", "L", "steps_run", "cens_099", "cens_0995", "n_pass", "n_fail") or c.startswith("tau_"):
                rr[c] = int(v) if v != "" else ""
            elif c in ("final_R", "R_last10", "R_prev10", "R_w30k", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"):
                rr[c] = float(v) if v != "" else ""
        allrows.append(rr)
    allrows += rows
    sim.write_rows(os.path.join(HERE, "results.csv"), allrows)
    tp = os.path.join(HERE, "timing.json")
    timing = json.load(open(tp))
    st0 = timing["stage0"]["cpu_total_s"]
    timing["stage1"] = {"cpu_jobs_s": cpu, "steps": steps, "us_per_step": cpu / steps * 1e6,
                        "wall_s": wall, "n_jobs": len(jobs), "n_rows": len(rows), "nproc": NPROC,
                        "projection_after_stage1_single_core_total_s": st0 + cpu,
                        "finished_local": datetime.datetime.now().isoformat(timespec="seconds")}
    json.dump(timing, open(tp, "w"), indent=1)
    prog.write(f"done wall {wall:.1f} s cpu {cpu:.1f} s rows {len(rows)} total rows {len(allrows)}\n"); prog.close()
    print("done", wall, cpu, len(rows), len(allrows))


if __name__ == "__main__":
    main()
