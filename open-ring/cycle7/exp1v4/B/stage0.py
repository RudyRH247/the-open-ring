"""Stage 0 -- sanity (SPEC s5). Writes stage0_rows.json, sanity.json, sanity_log.md (appends), results_sanity_compare.csv, timing.json."""
import csv, json, math, sys, time, datetime
from pathlib import Path
import sim

HERE = Path(__file__).resolve().parent
ORIG_RAW = Path("/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_raw.json")
REF = HERE.parent / "REF" / "v3_reference.csv"
PREV = list(range(0, 32)) + list(range(100, 164)) + list(range(1000, 1064)) + list(range(2000, 2256)) + [9001] + list(range(9100, 9164))


def s_disj():
    T, C = set(sim.TUNE), set(sim.CONF)
    P = set(PREV)
    ok1 = not (T & C) and not (T & P) and not (C & P)
    vals = []
    for s in sorted(T | C | P):
        vals.append(7919 * s + 13)
        for ci in (range(7) if s <= 23 else [0]):
            vals.append(1000003 * s + 101 * ci + 7)
        vals.append(9000011 * s + 17)
    ndup = len(vals) - len(set(vals))
    return {"pass": ok1 and ndup == 0, "max_diffs": {"set_overlap": not ok1, "n_seed_values": len(vals), "n_duplicates": ndup}}


def main():
    log = []
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    log.append(f"\n## Stage 0 attempt {stamp}\n")
    sanity = {}
    sanity["S_DISJ"] = s_disj()
    log.append(f"- S-DISJ: {sanity['S_DISJ']}")

    raw = json.loads(ORIG_RAW.read_text())
    ref_rows = list(csv.DictReader(open(REF)))
    jobs = []
    for s in range(24):
        jobs.append(dict(set="SANITY", seed=s, L=30000, kind="single", condition="control", delta=None, ci=0, tag="ORIG"))
        for ci, d in enumerate(sim.ORIG_DELTAS, start=1):
            jobs.append(dict(set="SANITY", seed=s, L=30000, kind="single", condition="noise_gate", delta=d, ci=ci, tag="ORIG"))
    for s in sim.REF_SEEDS:
        L = sim.T_CAP
        jobs.append(dict(set="REF", seed=s, L=L, kind="single", condition="control", delta=None, tag="REF"))
        jobs.append(dict(set="REF", seed=s, L=L, kind="single", condition="open", delta=None, tag="REF"))
        jobs.append(dict(set="REF", seed=s, L=L, kind="pair", condition="B", delta=2.4, tag="REF"))
        jobs.append(dict(set="REF", seed=s, L=L, kind="single", condition="B", delta=1.6, tag="REF"))
        jobs.append(dict(set="REF", seed=s, L=L, kind="single", condition="B_fixed", delta=2.0, tag="REF"))
    for s in range(4):
        jobs.append(dict(set="SANITY", seed=s, L=30000, kind="single", condition="open", delta=None, tag="PI"))
        jobs.append(dict(set="SANITY", seed=s, L=30000, kind="single", condition="B", delta=math.pi, tag="PI"))
        jobs.append(dict(set="SANITY", seed=s, L=30000, kind="single", condition="B_fixed", delta=math.pi, tag="PI"))
        jobs.append(dict(set="SANITY", seed=s, L=30000, kind="pinull", condition="N_B", delta=math.pi, tag="PI"))
    for s in range(2000, 2004):
        jobs.append(dict(set="STOP", seed=s, L=sim.T_CAP, kind="single", condition="B", delta=2.4, early_stop=True, tag="STOP"))
        jobs.append(dict(set="STOP", seed=s, L=sim.T_CAP, kind="single", condition="open", delta=None, early_stop=True, tag="STOP"))
    for rep in range(2):
        jobs.append(dict(set="DET", seed=2000, L=30000, kind="single", condition="control", delta=None, tag=f"DET{rep}"))

    # sort longest first for load balance
    jobs.sort(key=lambda j: -j["L"])
    out, wall = sim.run_pool(jobs, 4)
    cpu = sum(o["cpu"] for o in out)
    steps = sum(o["steps"] for o in out)
    by = {}
    for o in out:
        for r in o["rows"]:
            by[(o["job"]["tag"], r["seed"], r["condition"], r["delta"])] = r

    cmp_rows = []

    # S-ORIG
    max_fr = 0.0; graph_ok = True; t09_eq = 0; t09_n = 0
    orig_runs = {(r["seed"], r["condition"]): r for r in raw["runs"]}
    for s in range(24):
        edges, phi0 = sim.graph_phi0(s)
        g = raw["graphs"][str(s)]
        e_ok = [list(e) for e in edges] == g["edges"]
        p_ok = [round(p, 6) for p in phi0] == g["phi0"]
        graph_ok &= e_ok and p_ok
        cmp_rows.append([s, "graph", "", "edges", "", "", "", e_ok])
        cmp_rows.append([s, "graph", "", "phi0_6dp", "", "", "", p_ok])
        for cname, cond, d in [("control", "control", None)] + [(f"delta_{d}", "noise_gate", d) for d in sim.ORIG_DELTAS]:
            mine = by[("ORIG", s, cond, "" if d is None else repr(float(d)))]
            o = orig_runs[(s, cname)]
            diff = abs(mine["final_R"] - o["final_R"])
            max_fr = max(max_fr, diff)
            cmp_rows.append([s, cond, "" if d is None else repr(d), "final_R", repr(mine["final_R"]), repr(o["final_R"]), repr(diff), ""])
            t09_n += 1
            eq = mine["tau_090"] == o["time_to_09"]
            t09_eq += eq
            cmp_rows.append([s, cond, "" if d is None else repr(d), "tau_090(info)", mine["tau_090"], o["time_to_09"], "", eq])
    sanity["S_ORIG"] = {"pass": graph_ok and max_fr <= 1e-12,
                        "max_diffs": {"graphs_phi0_equal": graph_ok, "final_R_max_abs": max_fr,
                                      "info_tau090_equal": f"{t09_eq}/{t09_n}"}}
    log.append(f"- S-ORIG: {sanity['S_ORIG']}")

    # S-REF
    fcols = [("final_R", "v3_final_R"), ("R_last10", "v3_R_last10"), ("R_prev10", "v3_R_prev10"), ("R_w30k", "v3_R_w30k"),
             ("mean_absdiff_pass", "v3_mean_absdiff_pass"), ("mean_absdiff_fail", "v3_mean_absdiff_fail")]
    icols = [("tau_090", "v3_time_to_09"), ("n_pass", "v3_n_pass"), ("n_fail", "v3_n_fail"), ("tau_099", "designer_tau_099")]
    maxd = {c: 0.0 for c, _ in fcols}
    mism = {c: 0 for c, _ in fcols + icols}
    blank_mism = 0
    for rr in ref_rows:
        s = int(rr["seed"]); cond = rr["condition"]
        dkey = "" if rr["delta"] == "" else repr(float(rr["delta"]))
        mine = by[("REF", s, cond, dkey)]
        for c, rc in fcols:
            mv, rv = mine[c], rr[rc]
            if rv == "" or mv is None:
                eq = (rv == "") and (mv is None)
                if not eq:
                    mism[c] += 1; blank_mism += 1
                cmp_rows.append([s, cond, dkey, c, "" if mv is None else repr(mv), rv, "", eq])
            else:
                dd = abs(mv - float(rv))
                maxd[c] = max(maxd[c], dd)
                if not dd <= 1e-9:
                    mism[c] += 1
                cmp_rows.append([s, cond, dkey, c, repr(mv), rv, repr(dd), ""])
        for c, rc in icols:
            mv, rv = mine[c], rr[rc]
            rvi = None if rv == "" else int(rv)
            eq = (mv == rvi)
            if not eq:
                mism[c] += 1
            cmp_rows.append([s, cond, dkey, c, "" if mv is None else mv, rv, "", eq])
    v3_ok = all(mism[c] == 0 for c, _ in fcols) and all(mism[c] == 0 for c, _ in icols[:3])
    tau_ok = mism["tau_099"] == 0
    sanity["S_REF"] = {"pass": v3_ok and tau_ok and len(ref_rows) == 96,
                       "max_diffs": {**{c + "_max_abs": maxd[c] for c in maxd}, "mismatch_counts": mism, "n_rows": len(ref_rows)}}
    log.append(f"- S-REF: {sanity['S_REF']}")

    # S-PI
    pi_ok = True; pi_max = 0.0; pi_notes = []
    for s in range(4):
        o = by[("PI", s, "open", "")]
        for cond in ["B", "B_fixed", "N_B"]:
            m = by[("PI", s, cond, repr(math.pi))]
            d1 = abs(m["final_R"] - o["final_R"]); d2 = abs(m["R_last10"] - o["R_last10"])
            pi_max = max(pi_max, d1, d2)
            ok = d1 <= 1e-12 and d2 <= 1e-12 and m["tau_090"] == o["tau_090"] and m["tau_099"] == o["tau_099"]
            if cond == "B" and m["n_fail"] != 0:
                ok = False; pi_notes.append(f"seed {s} B(pi) n_fail={m['n_fail']}")
            if not ok:
                pi_notes.append(f"seed {s} {cond} mismatch")
            pi_ok &= ok
    sanity["S_PI"] = {"pass": pi_ok, "max_diffs": {"max_abs_R": pi_max, "notes": pi_notes}}
    log.append(f"- S-PI: {sanity['S_PI']}")

    # S-STOP
    st_ok = True; st_notes = []
    for s in range(2000, 2004):
        for cond, dk in [("B", repr(2.4)), ("open", "")]:
            e = by[("STOP", s, cond, dk)]; f = by[("REF", s, cond, dk)]
            ok = e["tau_090"] == f["tau_090"] and e["tau_099"] == f["tau_099"] and e["steps_run"] == e["tau_099"]
            st_notes.append(f"seed {s} {cond}: early tau09={e['tau_090']} tau099={e['tau_099']} steps={e['steps_run']} | full tau09={f['tau_090']} tau099={f['tau_099']} -> {ok}")
            st_ok &= ok
    sanity["S_STOP"] = {"pass": st_ok, "max_diffs": {"rows": st_notes}}
    log.append(f"- S-STOP: pass={st_ok}"); log += ["  - " + x for x in st_notes]

    # S-DET
    a = by[("DET0", 2000, "control", "")]; b = by[("DET1", 2000, "control", "")]
    det_ok = a["final_R"] == b["final_R"] and a["R_last10"] == b["R_last10"]
    sanity["S_DET"] = {"pass": det_ok, "max_diffs": {"final_R": [a["final_R"], b["final_R"]], "R_last10": [a["R_last10"], b["R_last10"]]}}
    log.append(f"- S-DET: {sanity['S_DET']}")

    allpass = all(v["pass"] for v in sanity.values())
    sanity["ALL_PASS"] = allpass
    log.append(f"- cpu single-core {cpu:.1f}s, wall {wall:.1f}s, steps {steps}, us/step {1e6 * cpu / steps:.3f}")
    log.append(f"- **Stage 0 overall: {'PASS' if allpass else 'FAIL -- STOP'}**")
    with open(HERE / "sanity_log.md", "a") as fh:
        fh.write("\n".join(log) + "\n")
    (HERE / "sanity.json").write_text(json.dumps(sanity, indent=1))
    with open(HERE / "results_sanity_compare.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["seed", "condition", "delta", "column", "yours", "reference", "abs_diff", "equal"])
        w.writerows(cmp_rows)
    written = [r for o in out if o["job"]["set"] in ("SANITY", "REF") for r in o["rows"]]
    (HERE / "stage0_rows.json").write_text(json.dumps(written))
    usps = cpu / steps
    remaining_est = 59.8e6 + 460.8e6 + 57e6
    remaining_max = 1152 * 3e5 + 460.8e6 + 1024 * 3e5
    proj = cpu + usps * remaining_est
    timing = {"stage0": {"cpu_s": cpu, "wall_s": wall, "steps": steps, "us_per_step": 1e6 * usps,
                         "projected_total_single_core_s": proj,
                         "projected_total_worst_case_s": cpu + usps * remaining_max,
                         "budget_ok": proj <= 5400}}
    (HERE / "timing.json").write_text(json.dumps(timing, indent=1))
    print("\n".join(log))
    print("projection", timing["stage0"])
    sys.exit(0 if allpass else 1)


if __name__ == "__main__":
    main()
