"""Exp1 v5 implementer B: Stage 0 sanity gates (SPEC s5)."""
import json, math, os, sys, time, datetime
from multiprocessing import Pool
import numpy as np
import sim
import stats5 as S

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "REF")
NPROC = 4


def s_disj():
    used = (list(range(0, 32)) + list(range(100, 164)) + list(range(1000, 1064)) +
            list(range(2000, 2256)) + [9001] + list(range(9100, 9164)) + list(range(3000, 3064)) +
            list(range(4000, 4256)) + list(range(900, 964)))
    conf = list(range(5000, 5256))
    inter = sorted(set(conf) & set(used))
    ints = []
    for s in used + conf:
        ints.append(7919 * s + 13)
        for ci in (range(7) if s <= 23 else [0]):
            ints.append(1000003 * s + 101 * ci + 7)
        ints.append(9000011 * s + 17)
    dup = len(ints) - len(set(ints))
    ok = (not inter) and dup == 0 and len(set(used)) == len(used)
    return ok, {"conf_used_intersection": inter, "n_integers": len(ints), "n_duplicates": dup,
                "n_used_seeds": len(used), "n_conf_seeds": len(conf)}


FLOATS = ["final_R", "R_last10", "R_prev10", "R_w30k", "pass_rate", "mean_absdiff_pass",
          "mean_absdiff_fail"]
INTS = ["steps_run", "tau_090", "tau_099", "cens_099", "n_pass", "n_fail"]
DES = [("tau_050", "designer_tau_050"), ("tau_080", "designer_tau_080"),
       ("tau_095", "designer_tau_095"), ("tau_0995", "designer_tau_0995")]


def s_ref(rows):
    ref = S.read_csv(os.path.join(REF, "v4_ref_rows.csv"))
    mine = {(int(r["seed"]), r["condition"], r["delta"]): r for r in rows if r["set"] == "REF"}
    comp = []
    maxd = {c: 0.0 for c in FLOATS}
    mism = {c: 0 for c in INTS + [d for _, d in DES]}
    pub_ok = True; des_ok = True
    missing = []
    for rr in ref:
        key = (int(rr["seed"]), rr["condition"], rr["delta"])
        if key not in mine:
            missing.append(key); pub_ok = False; continue
        m = mine[key]
        for c in FLOATS:
            y = sim.fmt(m[c]); r = rr[c]
            if y == "" or r == "":
                eq = (y == r)
                comp.append((key, c, y, r, "" if eq else "BLANK_MISMATCH", eq))
                if not eq:
                    pub_ok = False; maxd[c] = float("inf")
            else:
                d = abs(float(y) - float(r))
                maxd[c] = max(maxd[c], d)
                comp.append((key, c, y, r, repr(d), d <= 1e-9))
                if d > 1e-9:
                    pub_ok = False
        for c in INTS:
            y = sim.fmt(m[c]); r = rr[c]
            eq = (y == r)
            comp.append((key, c, y, r, "", eq))
            if not eq:
                pub_ok = False; mism[c] += 1
        for c, dc in DES:
            y = sim.fmt(m[c]); r = rr[dc]
            eq = (y == r)
            comp.append((key, c, y, r, "", eq))
            if not eq:
                des_ok = False; mism[dc] += 1
    with open(os.path.join(HERE, "results_sanity_compare.csv"), "w") as f:
        f.write("seed,condition,delta,column,yours,reference,abs_diff,equal\n")
        for key, c, y, r, d, eq in comp:
            f.write(f"{key[0]},{key[1]},{key[2]},{c},{y},{r},{d},{eq}\n")
    ok = pub_ok and des_ok and not missing and len(ref) == 36
    return ok, {"n_ref_rows": len(ref), "n_comparisons": len(comp), "missing": missing,
                "published_columns_pass": pub_ok, "designer_columns_pass": des_ok,
                "max_abs_diff": {c: (v if v != float("inf") else "inf") for c, v in maxd.items()},
                "integer_mismatches": mism}


def s_orph(rows):
    m = {(int(r["seed"]), r["condition"], r["delta"]): r for r in rows if r["set"] == "REF"}
    a = m[(4026, "B", "2.2")]; b = m[(4175, "open", "")]
    c1 = a["tau_099"] == 34153
    c2 = a["tau_0995"] == ""
    c3 = 0.985 <= a["R_last10"] < 0.995
    c4 = b["cens_099"] == 1
    return (c1 and c2 and c3 and c4), {"4026_B2.2_tau_099": a["tau_099"],
                                       "4026_B2.2_tau_0995": a["tau_0995"],
                                       "4026_B2.2_R_last10": a["R_last10"],
                                       "4175_open_cens_099": b["cens_099"],
                                       "checks": [c1, c2, c3, c4]}


def s_stat():
    rows = S.read_csv(os.path.join(REF, "v4_conf_rows.csv"))
    exp = json.load(open(os.path.join(REF, "v4_expected_tests.json")))["tests"]
    expk = {v["k"]: (name, v) for name, v in exp.items()}
    cells = {}
    for r in rows:
        cells.setdefault((r["condition"], r["delta"]), {})[int(r["seed"])] = r
    seeds = sorted(cells[("control", "")].keys())
    assert seeds == list(range(4000, 4256)), "seed set"
    for kc, v in cells.items():
        assert sorted(v.keys()) == seeds, kc
    BASE = 404000
    Bc = cells[("B", "2.2")]; NB = cells[("N_B", "2.2")]; Bf = cells[("B_fixed", "2.0")]
    NBf = cells[("N_Bf", "2.0")]; ctl = cells[("control", "")]; opn = cells[("open", "")]

    def lr(X, Y, col):
        return [math.log(S.tau_star(Y[s], col)) - math.log(S.tau_star(X[s], col)) for s in seeds]

    def ncens(Y, col):
        return sum(1 for s in seeds if S.is_cens(Y[s], col))

    def ni(X):
        return [float(X[s]["R_last10"]) - float(opn[s]["R_last10"]) for s in seeds]

    res = {}
    defs = {1: ("H", Bc, ctl, "tau_099", False), 2: ("H", Bc, opn, "tau_099", True),
            3: ("H", Bc, NB, "tau_099", True), 4: ("NI", Bc), 5: ("V1", Bc, NB),
            6: ("H", Bf, ctl, "tau_099", False), 7: ("H", Bf, opn, "tau_099", True),
            8: ("H", Bf, NBf, "tau_099", True), 9: ("NI", Bf), 10: ("V1", Bf, NBf),
            11: ("X", Bc, ctl, "tau_090", False), 15: ("X", NB, opn, "tau_099", False)}
    ok = True
    for k, dfn in defs.items():
        if dfn[0] in ("H", "X"):
            _, X, Y, col, gc = dfn
            D, lo, hi, n = S.bootstrap(lr(X, Y, col), k, BASE)
            v4 = S.h_verdict_v4(D, lo, hi)
            if gc and v4 == "FALSIFIED" and ncens(Y, col) > 25:
                v4 = "INCONCLUSIVE-CENSORED"
            v5 = S.h_verdict_v5(lo, hi)
            if dfn[0] == "H" and gc:
                if v5 == "FALSIFIED" and ncens(Y, col) > 25:
                    v5 = "INCONCLUSIVE-CENSORED"
                if v5 == "SUPPORTED" and ncens(X, col) > 25:
                    v5 = "INCONCLUSIVE-CENSORED"
        elif dfn[0] == "NI":
            D, lo, hi, n = S.bootstrap(ni(dfn[1]), k, BASE)
            v4 = S.ni_verdict(lo); v5 = v4
        else:
            vv = S.v1_compute(dfn[1], dfn[2], seeds, k, BASE)
            D, lo, hi, n = vv["D"], vv["ci_lo"], vv["ci_hi"], vv["n_eval"]
            v4 = vv["verdict"]; v5 = v4
        name, e = expk[k]
        dd = max(abs(D - e["D"]), abs(lo - e["ci_lo"]), abs(hi - e["ci_hi"]))
        good = dd <= 1e-12 and n == e["n"] and v4 == e["verdict_v4"]
        if k in (2, 3, 7, 8):
            good = good and v5 == "SUPPORTED"
        ok = ok and good
        res[name] = {"k": k, "D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict_v4": v4,
                     "expected_verdict_v4": e["verdict_v4"], "verdict_v5": v5,
                     "max_abs_diff": dd, "pass": good}
    return ok, res


def main():
    t_wall0 = time.time(); t_cpu0 = time.process_time()
    log = []
    ok_disj, det_disj = s_disj()
    jobs = []
    for s in (4000, 4001, 4002, 4003, 4026, 4175):
        jobs += [("REF", s, 300000, "B", 2.2), ("REF", s, 300000, "B_fixed", 2.0),
                 ("REF", s, 300000, "control", None), ("REF", s, 300000, "open", None)]
    for s in range(4):
        jobs += [("SANITY", s, 30000, "open", None), ("SANITY", s, 30000, "B_only", math.pi),
                 ("SANITY", s, 30000, "B_fixed_only", math.pi), ("SANITY", s, 30000, "SPI_NB", math.pi)]
    jobs += [("DET", 2000, 30000, "control", None), ("DET", 2000, 30000, "control", None)]
    with Pool(NPROC) as pool:
        outs = pool.map(sim.run_job, jobs, chunksize=1)
    cpu_jobs = sum(o[1] for o in outs); steps = sum(o[2] for o in outs)
    rows = []; det = []
    for (job, o) in zip(jobs, outs):
        if job[0] == "DET":
            det.append(o[0][0])
        else:
            rows += o[0]
    ok_ref, det_ref = s_ref(rows)
    ok_orph, det_orph = s_orph(rows)
    ok_stat, det_stat = s_stat()
    # S-PI
    spi = {}
    ok_pi = True
    m = {(r["seed"], r["condition"]): r for r in rows if r["set"] == "SANITY"}
    for s in range(4):
        o = m[(s, "open")]
        for cond in ("B", "B_fixed", "N_B"):
            r = m[(s, cond)]
            d1 = abs(r["final_R"] - o["final_R"]); d2 = abs(r["R_last10"] - o["R_last10"])
            taus = all(r[c] == o[c] for c in sim.CNAMES)
            good = d1 <= 1e-12 and d2 <= 1e-12 and taus
            if cond == "B":
                good = good and r["n_fail"] == 0
            ok_pi = ok_pi and good
            spi[f"{s}_{cond}"] = {"d_final_R": d1, "d_R_last10": d2, "taus_equal": taus,
                                  "n_fail": r["n_fail"], "pass": good}
    a, b = det
    ok_det = (a["final_R"] == b["final_R"] and a["R_last10"] == b["R_last10"] and
              all(a[c] == b[c] for c in sim.CNAMES))
    det_det = {"run1": {c: a[c] for c in ["final_R", "R_last10"] + sim.CNAMES},
               "run2": {c: b[c] for c in ["final_R", "R_last10"] + sim.CNAMES}}
    sanity = {"S_DISJ": {"pass": ok_disj, "details": det_disj},
              "S_REF": {"pass": ok_ref, "details": det_ref},
              "S_ORPH": {"pass": ok_orph, "details": det_orph},
              "S_STAT": {"pass": ok_stat, "details": det_stat},
              "S_PI": {"pass": ok_pi, "details": spi},
              "S_DET": {"pass": ok_det, "details": det_det}}
    allok = all(v["pass"] for v in sanity.values())
    cpu_main = time.process_time() - t_cpu0
    cpu_total = cpu_jobs + cpu_main
    us_step = cpu_jobs / steps * 1e6
    proj = cpu_total + us_step * 1e-6 * 1536000000
    wall = time.time() - t_wall0
    json.dump(sanity, open(os.path.join(HERE, "sanity.json"), "w"), indent=1, default=str)
    sim.write_rows(os.path.join(HERE, "stage0_rows.csv"), rows)
    timing = {"stage0": {"cpu_jobs_s": cpu_jobs, "cpu_main_s": cpu_main, "cpu_total_s": cpu_total,
                         "steps": steps, "us_per_step": us_step, "wall_s": wall,
                         "projection_single_core_total_s": proj, "projection_limit_s": 5400,
                         "projection_ok": proj <= 5400, "nproc": NPROC,
                         "finished_local": datetime.datetime.now().isoformat(timespec="seconds")}}
    tp = os.path.join(HERE, "timing.json")
    if os.path.exists(tp):
        old = json.load(open(tp)); old.update(timing); timing = old
    json.dump(timing, open(tp, "w"), indent=1)
    with open(os.path.join(HERE, "sanity_log.md"), "a") as f:
        f.write(f"\n## Stage 0 attempt at {datetime.datetime.now().isoformat(timespec='seconds')} (America/Chicago)\n\n")
        for kk, v in sanity.items():
            f.write(f"- {kk}: {'PASS' if v['pass'] else 'FAIL'}\n")
        f.write(f"- S_REF max abs diffs: {json.dumps(det_ref['max_abs_diff'])}\n")
        f.write(f"- S_REF integer/designer mismatches: {json.dumps(det_ref['integer_mismatches'])}\n")
        f.write(f"- S_ORPH: {json.dumps(det_orph, default=str)}\n")
        f.write(f"- S_STAT max abs diff per test: " + json.dumps({k2: v2['max_abs_diff'] for k2, v2 in det_stat.items()}) + "\n")
        f.write(f"- S_STAT verdicts (v4 / expected / v5): " + json.dumps({k2: [v2['verdict_v4'], v2['expected_verdict_v4'], v2['verdict_v5']] for k2, v2 in det_stat.items()}) + "\n")
        f.write(f"- S_PI max |d final_R| {max(v['d_final_R'] for v in spi.values())}, max |d R_last10| {max(v['d_R_last10'] for v in spi.values())}\n")
        f.write(f"- S_DISJ: {json.dumps(det_disj)}\n")
        f.write(f"- CPU {cpu_total:.1f} s, {us_step:.3f} us/step, projection {proj:.0f} s (limit 5400), wall {wall:.1f} s\n")
        f.write(f"- OVERALL: {'PASS' if allok else 'FAIL'}\n")
    print("ALL PASS" if allok else "FAIL", {k: v["pass"] for k, v in sanity.items()})
    print("proj", proj, "us/step", us_step, "wall", wall)
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
