"""Stage 0 sanity (SPEC s5). Implementer A."""
import csv
import json
import math
import sys
import time

import common
import sim

ORIG_RAW = "/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_raw.json"
REF_CSV = "/workspace/open-ring/cycle7/exp1v4/REF/v3_reference.csv"
PREV = list(range(0, 32)) + list(range(100, 164)) + list(range(1000, 1064)) + \
    list(range(2000, 2256)) + [9001] + list(range(9100, 9164))
TUNE = list(range(3000, 3064))
CONF = list(range(4000, 4256))


def s_disj():
    ok = True
    notes = []
    st, sc, sp = set(TUNE), set(CONF), set(PREV)
    if st & sc:
        ok = False; notes.append("TUNE∩CONF")
    if st & sp:
        ok = False; notes.append("TUNE∩PREV")
    if sc & sp:
        ok = False; notes.append("CONF∩PREV")
    vals = []
    for s in sorted(st | sc | sp):
        vals.append(("g", 7919 * s + 13))
        cis = range(0, 7) if s <= 23 else [0]
        for ci in cis:
            vals.append(("d", 1000003 * s + 101 * ci + 7))
        vals.append(("n", 9000011 * s + 17))
    ints = [v for _, v in vals]
    dup = len(ints) - len(set(ints))
    if dup:
        ok = False; notes.append(f"{dup} duplicate seed integers")
    return {"pass": ok, "max_diffs": {"duplicates": dup, "n_seed_integers": len(ints)}, "notes": notes}


def main():
    log = []
    w_all = time.time()
    disj = s_disj()
    log.append(f"S-DISJ: pass={disj['pass']} {disj['max_diffs']} {disj['notes']}")
    print(log[-1], flush=True)

    tasks = []
    for s in range(24):
        cells = [("control", None, 0)] + [("noise_gate", d, ci + 1) for ci, d in enumerate(sim.ORIG_DELTAS)]
        tasks.append(("SANITY", s, 30000, False, cells))
    for s in range(2000, 2016):
        cells = [("control", None, 0), ("open", None, 0), ("Bjob", 2.4, 0), ("B", 1.6, 0), ("B_fixed", 2.0, 0)]
        tasks.append(("REF", s, sim.T_CAP, False, cells))
    for s in range(4):
        cells = [("open", None, 0), ("B", math.pi, 0), ("B_fixed", math.pi, 0), ("N_B_pi", math.pi, 0)]
        tasks.append(("SANITY", s, 30000, False, cells))
    for s in range(2000, 2004):
        tasks.append(("STOP", s, sim.T_CAP, True, [("B", 2.4, 0), ("open", None, 0)]))
    tasks.append(("DET", 2000, 30000, False, [("control", None, 0)]))
    tasks.append(("DET", 2000, 30000, False, [("control", None, 0)]))
    # longest first for balance
    tasks.sort(key=lambda t: -(t[2] * len(t[4])))
    rows, cpu, steps, wall = common.run_pool(tasks, "stage0")

    compare = []  # seed, condition, delta, column, yours, reference, abs_diff_or_equal
    # ---- S-ORIG
    raw = json.load(open(ORIG_RAW))
    orig_ok = True
    graph_bad = 0
    for s in range(24):
        edges, phi0 = sim.graph_and_phi0(s)
        g = raw["graphs"][str(s)]
        e_ok = [list(e) for e in edges] == [list(e) for e in g["edges"]]
        p_ok = [round(p, 6) for p in phi0] == g["phi0"]
        compare.append((s, "graph", "", "edges", "", "", e_ok))
        compare.append((s, "graph", "", "phi0_6dp", "", "", p_ok))
        if not (e_ok and p_ok):
            orig_ok = False; graph_bad += 1
    rawruns = {(r["seed"], r["condition"]): r for r in raw["runs"]}
    max_orig = 0.0
    n_orig = 0
    for r in rows:
        if r["set"] == "SANITY" and r["condition"] in ("control", "noise_gate"):
            name = "control" if r["condition"] == "control" else f"delta_{r['delta']}"
            ref = rawruns[(r["seed"], name)]
            diff = abs(r["final_R"] - ref["final_R"])
            max_orig = max(max_orig, diff)
            n_orig += 1
            compare.append((r["seed"], r["condition"], "" if r["delta"] is None else repr(r["delta"]),
                            "final_R", repr(r["final_R"]), repr(ref["final_R"]), repr(diff)))
    if n_orig != 168 or max_orig > 1e-12:
        orig_ok = False
    orig = {"pass": orig_ok, "max_diffs": {"final_R": max_orig, "runs_compared": n_orig, "graph_mismatch_seeds": graph_bad}}
    log.append(f"S-ORIG: pass={orig_ok} {orig['max_diffs']}")
    print(log[-1], flush=True)

    # ---- S-REF
    def key(r):
        return (r["seed"], r["condition"], "" if r["delta"] is None else repr(float(r["delta"])))
    mine = {key(r): r for r in rows if r["set"] == "REF"}
    fcols = [("final_R", "v3_final_R"), ("R_last10", "v3_R_last10"), ("R_prev10", "v3_R_prev10"),
             ("R_w30k", "v3_R_w30k"), ("mean_absdiff_pass", "v3_mean_absdiff_pass"),
             ("mean_absdiff_fail", "v3_mean_absdiff_fail")]
    icols = [("tau_090", "v3_time_to_09"), ("n_pass", "v3_n_pass"), ("n_fail", "v3_n_fail"),
             ("tau_099", "designer_tau_099")]
    maxd = {c: 0.0 for c, _ in fcols}
    mism = {c: 0 for c, _ in fcols + icols}
    nref = 0
    v3_ok = True
    tau99_ok = True
    for rr in csv.DictReader(open(REF_CSV)):
        k = (int(rr["seed"]), rr["condition"], "" if rr["delta"] == "" else repr(float(rr["delta"])))
        nref += 1
        m = mine.get(k)
        if m is None:
            v3_ok = False; mism["final_R"] += 1
            compare.append((k[0], k[1], k[2], "MISSING", "", "", False))
            continue
        for c, rc in fcols:
            y, ref = m[c], rr[rc]
            if ref == "" or y is None:
                eq = (ref == "" and y is None)
                if not eq:
                    mism[c] += 1; v3_ok = False
                compare.append((k[0], k[1], k[2], c, "" if y is None else repr(y), ref, eq))
            else:
                diff = abs(y - float(ref))
                maxd[c] = max(maxd[c], diff)
                if diff > 1e-9:
                    mism[c] += 1; v3_ok = False
                compare.append((k[0], k[1], k[2], c, repr(y), ref, repr(diff)))
        for c, rc in icols:
            y, ref = m[c], rr[rc]
            eq = (ref == "" and y is None) or (ref != "" and y is not None and int(ref) == y)
            if not eq:
                mism[c] += 1
                if c == "tau_099":
                    tau99_ok = False
                else:
                    v3_ok = False
            compare.append((k[0], k[1], k[2], c, "" if y is None else str(y), ref, eq))
    ref_ok = v3_ok and tau99_ok and nref == 96
    sref = {"pass": ref_ok, "max_diffs": {**{c: maxd[c] for c in maxd}, "mismatch_counts": mism, "rows": nref,
                                          "v3_columns_pass": v3_ok, "tau_099_pass": tau99_ok}}
    log.append(f"S-REF: pass={ref_ok} {sref['max_diffs']}")
    print(log[-1], flush=True)

    # ---- S-PI
    pi_ok = True
    pimax = {"final_R": 0.0, "R_last10": 0.0}
    pi_notes = []
    sp = {(r["seed"], r["condition"]): r for r in rows if r["set"] == "SANITY" and r["seed"] < 4 and
          r["condition"] in ("open", "B", "B_fixed", "N_B")}
    for s in range(4):
        o = sp[(s, "open")]
        for c in ("B", "B_fixed", "N_B"):
            x = sp[(s, c)]
            for col in ("final_R", "R_last10"):
                dd = abs(x[col] - o[col]); pimax[col] = max(pimax[col], dd)
                if dd > 1e-12:
                    pi_ok = False; pi_notes.append(f"{s} {c} {col} {dd}")
            for col in ("tau_090", "tau_099"):
                if x[col] != o[col]:
                    pi_ok = False; pi_notes.append(f"{s} {c} {col} {x[col]} vs {o[col]}")
        if sp[(s, "B")]["n_fail"] != 0:
            pi_ok = False; pi_notes.append(f"{s} B(pi) n_fail={sp[(s,'B')]['n_fail']}")
    spi = {"pass": pi_ok, "max_diffs": pimax, "notes": pi_notes}
    log.append(f"S-PI: pass={pi_ok} {pimax} {pi_notes}")
    print(log[-1], flush=True)

    # ---- S-STOP
    stop_ok = True
    stop_notes = []
    for r in rows:
        if r["set"] != "STOP":
            continue
        m = mine[key(r)]
        if r["tau_090"] != m["tau_090"] or r["tau_099"] != m["tau_099"] or r["steps_run"] != r["tau_099"]:
            stop_ok = False
        stop_notes.append(f"{r['seed']} {r['condition']} {r['delta']}: early tau90={r['tau_090']} tau99={r['tau_099']} steps_run={r['steps_run']} | full tau90={m['tau_090']} tau99={m['tau_099']}")
    sstop = {"pass": stop_ok, "max_diffs": {"tau_mismatches": 0 if stop_ok else 1}, "notes": stop_notes}
    log.append(f"S-STOP: pass={stop_ok}\n  " + "\n  ".join(stop_notes))
    print(log[-1], flush=True)

    # ---- S-DET
    det = [r for r in rows if r["set"] == "DET"]
    det_ok = len(det) == 2 and det[0]["final_R"] == det[1]["final_R"] and det[0]["R_last10"] == det[1]["R_last10"]
    sdet = {"pass": det_ok, "max_diffs": {"final_R": abs(det[0]["final_R"] - det[1]["final_R"]),
                                          "R_last10": abs(det[0]["R_last10"] - det[1]["R_last10"])}}
    log.append(f"S-DET: pass={det_ok} {sdet['max_diffs']}")
    print(log[-1], flush=True)

    allok = all(x["pass"] for x in (disj, orig, sref, spi, sstop, sdet))
    sanity = {"S_DISJ": disj, "S_ORIG": orig, "S_REF": sref, "S_PI": spi, "S_STOP": sstop, "S_DET": sdet,
              "all_pass": allok}
    json.dump(sanity, open(common.path("sanity.json"), "w"), indent=1)
    with open(common.path("results_sanity_compare.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seed", "condition", "delta", "column", "yours", "reference", "abs_diff_or_equal"])
        for c in compare:
            w.writerow(c)
    common.save_rows("rows_stage0.json", [r for r in rows if r["set"] in ("SANITY", "REF")])
    with open(common.path("sanity_log.md"), "a") as f:
        f.write(f"\n## Stage 0 attempt at {time.strftime('%Y-%m-%d %H:%M:%S %Z')}\n\n")
        for l in log:
            f.write(f"- {l}\n")
        f.write(f"- ALL PASS: {allok}; cpu {cpu:.1f}s, wall {wall:.1f}s, steps {steps}\n")
    ok_budget = common.record_timing("stage0", cpu, steps, wall, ["stage1", "stage2", "stage3"])
    print("ALL PASS" if allok else "SANITY FAILURE -> STOP", "| budget ok" if ok_budget else "| BUDGET STOP", flush=True)
    sys.exit(0 if (allok and ok_budget) else 1)


if __name__ == "__main__":
    main()
