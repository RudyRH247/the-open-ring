"""Stage 0 sanity gates (SPEC s5). Writes work/stage0_rows.json, results_sanity_compare.csv, work/stage0.json; appends sanity_log.md."""
import csv, json, math, os, sys, time
from multiprocessing import Pool
import numpy as np
import sim, stats

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
REF = os.path.join(EXP, "REF")


def s_disj():
    prev = set(range(0, 32)) | set(range(100, 164)) | set(range(1000, 1064)) | set(range(2000, 2256)) | {9001} \
        | set(range(9100, 9164)) | set(range(3000, 3064)) | set(range(4000, 4256)) | set(range(900, 964))
    conf = list(range(5000, 5256))
    inter = prev & set(conf)
    ints = []
    for s in sorted(prev | set(conf)):
        ints.append(7919 * s + 13)
        for ci in (range(7) if s <= 23 else [0]):
            ints.append(1000003 * s + 101 * ci + 7)
        ints.append(9000011 * s + 17)
    dup = len(ints) - len(set(ints))
    return {"pass": len(inter) == 0 and dup == 0, "details": {"conf_prev_intersection": len(inter), "n_integers": len(ints), "duplicates": dup}}


def parse(v, kind):
    if v == "":
        return None
    return int(v) if kind == "i" else float(v)


def main():
    log = []
    t_wall = time.time()
    res = {}
    res["S_DISJ"] = s_disj()
    # jobs
    jobs = []
    for s in (4000, 4001, 4002, 4003, 4026, 4175):
        jobs += [("REF", s, 300000, "control", None), ("REF", s, 300000, "open", None),
                 ("REF", s, 300000, "B", 2.2), ("REF", s, 300000, "B_fixed", 2.0)]
    for s in range(4):
        jobs += [("SANITY", s, 30000, "open", None), ("SANITY", s, 30000, "B_only", math.pi),
                 ("SANITY", s, 30000, "B_fixed_only", math.pi), ("SANITY", s, 30000, "N_B_pi", math.pi)]
    jobs += [("DET", 2000, 30000, "control", None), ("DET", 2000, 30000, "control", None)]
    with Pool(4) as pool:
        out = pool.map(sim.do_job, jobs, chunksize=1)
    cpu = sum(o[1] for o in out)
    steps = sum(o[2] for o in out)
    ref_cpu = sum(o[1] for o, j in zip(out, jobs) if j[0] == "REF")
    ref_steps = sum(o[2] for o, j in zip(out, jobs) if j[0] == "REF")
    rows = [r for o, j in zip(out, jobs) if j[0] != "DET" for r in o[0]]
    det = [o[0][0] for o, j in zip(out, jobs) if j[0] == "DET"]

    # S-REF
    refrows = list(csv.DictReader(open(os.path.join(REF, "v4_ref_rows.csv"))))
    mine = {(r["seed"], r["condition"], "" if r["delta"] is None else repr(r["delta"])): r for r in rows if r["set"] == "REF"}
    fcols = ["final_R", "R_last10", "R_prev10", "R_w30k", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"]
    icols = [("steps_run", "steps_run"), ("tau_090", "tau_090"), ("tau_099", "tau_099"), ("cens_099", "cens_099"),
             ("n_pass", "n_pass"), ("n_fail", "n_fail"), ("tau_050", "designer_tau_050"), ("tau_080", "designer_tau_080"),
             ("tau_095", "designer_tau_095"), ("tau_0995", "designer_tau_0995")]
    cmp_rows = []
    maxd = {c: 0.0 for c in fcols}
    mism = {c: 0 for c in fcols}
    mism.update({c: 0 for c, _ in icols})
    matched = 0
    for rr in refrows:
        key = (int(rr["seed"]), rr["condition"], rr["delta"])
        m = mine.get(key)
        if m is None:
            mism.setdefault("missing_key", 0)
            mism["missing_key"] += 1
            continue
        matched += 1
        for c in fcols:
            a = m[c]; b = parse(rr[c], "f")
            if a is None or b is None:
                ok = (a is None and b is None); ad = "" if ok else "blank-mismatch"
            else:
                ad = abs(a - b); ok = ad <= 1e-9; maxd[c] = max(maxd[c], ad)
            if not ok:
                mism[c] += 1
            cmp_rows.append([key[0], key[1], key[2], c, sim.fmt(a), rr[c], ad if ad != "" else "", ""])
        for c, rc in icols:
            a = m[c]; b = parse(rr[rc], "i")
            eq = (a == b)
            if not eq:
                mism[c] += 1
            cmp_rows.append([key[0], key[1], key[2], c, sim.fmt(a), rr[rc], "", eq])
    pub_ok = all(mism[c] == 0 for c in fcols) and all(mism[c] == 0 for c, rc in icols if not rc.startswith("designer")) and mism.get("missing_key", 0) == 0
    des_ok = all(mism[c] == 0 for c, rc in icols if rc.startswith("designer"))
    res["S_REF"] = {"pass": pub_ok and des_ok and matched == 36 and len(mine) == 36,
                    "details": {"rows_ref": len(refrows), "rows_mine": len(mine), "matched": matched,
                                "max_abs_diff": maxd, "mismatch_counts": mism,
                                "published_columns_pass": pub_ok, "designer_columns_pass": des_ok}}
    with open(os.path.join(HERE, "results_sanity_compare.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seed", "condition", "delta", "column", "yours", "reference", "abs_diff", "equal"])
        w.writerows(cmp_rows)

    # S-ORPH
    o1 = mine.get((4026, "B", "2.2")); o2 = mine.get((4175, "open", ""))
    c1 = o1 is not None and o1["tau_099"] == 34153 and o1["tau_0995"] is None and 0.985 <= o1["R_last10"] < 0.995
    c2 = o2 is not None and o2["cens_099"] == 1
    res["S_ORPH"] = {"pass": bool(c1 and c2), "details": {"4026_B_2.2": {"tau_099": o1["tau_099"], "tau_0995": o1["tau_0995"], "R_last10": o1["R_last10"]},
                                                     "4175_open_cens_099": o2["cens_099"]}}

    # S-STAT
    v4 = list(csv.DictReader(open(os.path.join(REF, "v4_conf_rows.csv"))))
    cell = {}
    for r in v4:
        d = {"tau_090": parse(r["tau_090"], "i"), "tau_099": parse(r["tau_099"], "i"), "R_last10": float(r["R_last10"]),
             "n_pass": parse(r["n_pass"], "i"), "n_fail": parse(r["n_fail"], "i"),
             "mean_absdiff_pass": parse(r["mean_absdiff_pass"], "f"), "mean_absdiff_fail": parse(r["mean_absdiff_fail"], "f")}
        cell.setdefault((r["condition"], r["delta"]), {})[int(r["seed"])] = d
    seeds = sorted(cell[("control", "")].keys())
    exp = json.load(open(os.path.join(REF, "v4_expected_tests.json")))["tests"]
    expk = {v["k"]: v for v in exp.values()}
    cB, cNB, cBf, cNBf = cell[("B", "2.2")], cell[("N_B", "2.2")], cell[("B_fixed", "2.0")], cell[("N_Bf", "2.0")]
    ctl, opn = cell[("control", "")], cell[("open", "")]

    def lr(X, Y, col):
        return [math.log(stats.tstar(Y[s][col])) - math.log(stats.tstar(X[s][col])) for s in seeds]

    def ni(X):
        return [X[s]["R_last10"] - opn[s]["R_last10"] for s in seeds]

    got = {}
    for k, X, Y, col, kind in [(1, cB, ctl, "tau_099", "H"), (2, cB, opn, "tau_099", "H"), (3, cB, cNB, "tau_099", "H"),
                               (6, cBf, ctl, "tau_099", "H"), (7, cBf, opn, "tau_099", "H"), (8, cBf, cNBf, "tau_099", "H"),
                               (11, cB, ctl, "tau_090", "H"), (15, cNB, opn, "tau_099", "H")]:
        D, lo, hi, n = stats.boot(lr(X, Y, col), 404000, k)
        vd = stats.verdict_v4(D, lo, hi)
        if k in (2, 3, 7, 8) and vd == "FALSIFIED" and sum(1 for s in seeds if Y[s][col] is None) > 25:
            vd = "INCONCLUSIVE-CENSORED"
        got[k] = {"D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict_v4": vd, "verdict_v5": stats.verdict_v5(D, lo, hi)}
    for k, X in [(4, cB), (9, cBf)]:
        D, lo, hi, n = stats.boot(ni(X), 404000, k)
        got[k] = {"D": D, "ci_lo": lo, "ci_hi": hi, "n": n, "verdict_v4": stats.ni_verdict(lo)}
    for k, X, Nn in [(5, cB, cNB), (10, cBf, cNBf)]:
        v = stats.v1_compute(seeds, X, Nn, 404000, k)
        got[k] = {"D": v["D"], "ci_lo": v["ci_lo"], "ci_hi": v["ci_hi"], "n": v["n_eval"], "verdict_v4": v["verdict"]}
    sdet = {}
    ok = True
    for k, g in got.items():
        e = expk[k]
        dd = max(abs(g["D"] - e["D"]), abs(g["ci_lo"] - e["ci_lo"]), abs(g["ci_hi"] - e["ci_hi"]))
        good = dd <= 1e-12 and g["n"] == e["n"] and g["verdict_v4"] == e["verdict_v4"]
        ok = ok and good
        sdet[str(k)] = {"max_abs_diff": dd, "n": g["n"], "verdict_v4": g["verdict_v4"], "expected_verdict_v4": e["verdict_v4"], "ok": good}
    v5ok = all(got[k]["verdict_v5"] == "SUPPORTED" for k in (2, 3, 7, 8))
    sdet["v5_verdicts_2_3_7_8"] = {str(k): got[k]["verdict_v5"] for k in (2, 3, 7, 8)}
    res["S_STAT"] = {"pass": ok and v5ok and len(got) == 12, "details": sdet}

    # S-PI
    san = {}
    for r in rows:
        if r["set"] == "SANITY":
            san[(r["seed"], r["condition"])] = r
    pdet = {"max_final_R": 0.0, "max_R_last10": 0.0, "tau_mismatches": 0, "B_pi_n_fail": []}
    pok = len(san) == 16
    for s in range(4):
        o = san[(s, "open")]
        for c in ("B", "B_fixed", "N_B"):
            x = san[(s, c)]
            a = abs(x["final_R"] - o["final_R"]); b = abs(x["R_last10"] - o["R_last10"])
            pdet["max_final_R"] = max(pdet["max_final_R"], a); pdet["max_R_last10"] = max(pdet["max_R_last10"], b)
            tm = sum(1 for nm in sim.TAU_NAMES if x[nm] != o[nm])
            pdet["tau_mismatches"] += tm
            if a > 1e-12 or b > 1e-12 or tm:
                pok = False
        pdet["B_pi_n_fail"].append(san[(s, "B")]["n_fail"])
        if san[(s, "B")]["n_fail"] != 0:
            pok = False
    res["S_PI"] = {"pass": pok, "details": pdet}

    # S-DET
    a, b = det
    dok = a["final_R"] == b["final_R"] and a["R_last10"] == b["R_last10"] and all(a[n] == b[n] for n in sim.TAU_NAMES)
    res["S_DET"] = {"pass": dok, "details": {"final_R": [a["final_R"], b["final_R"]], "R_last10": [a["R_last10"], b["R_last10"]]}}

    allpass = all(v["pass"] for v in res.values())
    us = ref_cpu / ref_steps * 1e6
    proj = cpu + us * 1536000000 / 1e6
    timing = {"stage0_cpu_s": cpu, "stage0_steps": steps, "stage0_wall_s": time.time() - t_wall,
              "us_per_step_REF": us, "projection_single_core_total_s": proj, "projection_limit_s": 5400}
    json.dump({"sanity": res, "all_pass": allpass, "timing": timing}, open(os.path.join(HERE, "work", "stage0.json"), "w"), indent=1)
    json.dump(rows, open(os.path.join(HERE, "work", "stage0_rows.json"), "w"))
    with open(os.path.join(HERE, "sanity_log.md"), "a") as f:
        f.write("\n## Stage 0 attempt at %s\n\n" % time.strftime("%Y-%m-%d %H:%M:%S %Z"))
        for k, v in res.items():
            f.write("- %s: pass=%s details=%s\n" % (k, v["pass"], json.dumps(v["details"])))
        f.write("- ALL PASS: %s\n- timing: %s\n" % (allpass, json.dumps(timing)))
    print(json.dumps({k: v["pass"] for k, v in res.items()}), "ALL", allpass)
    print(json.dumps(timing))


if __name__ == "__main__":
    main()
