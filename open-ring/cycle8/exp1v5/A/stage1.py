"""Stage 1 confirmation runs (SPEC s5), then writes results.csv (SANITY+REF from Stage 0, CONF here). Progress logs show job counts and timings only."""
import csv, json, os, sys, time
from multiprocessing import Pool
import sim

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    s0 = json.load(open(os.path.join(HERE, "work", "stage0.json")))
    if not s0["all_pass"]:
        print("Stage 0 did not pass; STOP"); sys.exit(1)
    if s0["timing"]["projection_single_core_total_s"] > 5400:
        print("Budget projection exceeded; STOP"); sys.exit(1)
    jobs = []
    for s in range(5000, 5256):
        jobs += [("CONF", s, 300000, "control", None), ("CONF", s, 300000, "open", None)]
        jobs += [("CONF", s, 300000, "B", d) for d in (2.0, 2.2, 2.4, 2.6)]
        jobs += [("CONF", s, 300000, "B_fixed", d) for d in (1.8, 2.0, 2.2, 2.4, 2.6)]
    t0 = time.time()
    rows = []
    cpu = 0.0
    steps = 0
    done = 0
    with open(os.path.join(HERE, "work", "stage1_progress.log"), "w") as lg:
        with Pool(4) as pool:
            for r, c, st in pool.imap_unordered(sim.do_job, jobs, chunksize=1):
                rows += r; cpu += c; steps += st; done += 1
                if done % 100 == 0 or done == len(jobs):
                    lg.write("%d/%d jobs, wall %.1f s, cpu %.1f s\n" % (done, len(jobs), time.time() - t0, cpu)); lg.flush()
    wall = time.time() - t0
    json.dump({"stage1_cpu_s": cpu, "stage1_steps": steps, "stage1_wall_s": wall, "jobs": len(jobs), "rows": len(rows),
               "start": time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(t0)),
               "end": time.strftime("%Y-%m-%d %H:%M:%S %Z")}, open(os.path.join(HERE, "work", "stage1_timing.json"), "w"), indent=1)
    allrows = json.load(open(os.path.join(HERE, "work", "stage0_rows.json"))) + rows
    allrows.sort(key=sim.sort_key)
    with open(os.path.join(HERE, "results.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(sim.COLS)
        for r in allrows:
            w.writerow([sim.fmt(r[c]) for c in sim.COLS])
    print("rows", len(allrows), "stage1 cpu %.1f wall %.1f" % (cpu, wall))


if __name__ == "__main__":
    main()
