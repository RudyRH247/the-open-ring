"""Exp 1 v3 -- implementer B. Single implementation file (SPEC s0.5).
Written from SPEC.md / PREREG.md. Verbatim copies from ORIG (allowed by SPEC s0.3):
circ_diff, random_regular_graph, largest_component_frac, graph/phi0 construction.
Run loops written from SPEC s3.
"""
import csv, json, math, os, sys, time, hashlib
from functools import lru_cache
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGDIR = "/workspace/open-ring/sources/upload1/evidence_bundle/observer"
REFCSV = "/workspace/open-ring/cycle6/exp1v3/REF/v2_reference.csv"
N = 200
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
TWO_PI = 2.0 * math.pi
PI = math.pi
T_P, T_30, T_600 = 300000, 30000, 600000
G3 = [0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, math.pi]
ORIG_DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
NPROC = 4
COLS = ["set", "seed", "T", "condition", "delta", "ci", "final_R", "R_last10", "R_prev10",
        "R_w30k", "R_w150k", "time_to_09", "largest_component_frac", "n_pass", "n_fail",
        "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"]


# ---- verbatim from ORIG:23-26 ----
def circ_diff(a, b):
    """a - b wrapped to [-pi, pi]."""
    d = (a - b) % TWO_PI
    return d - TWO_PI if d > math.pi else d


# ---- verbatim from ORIG:29-47 ----
def random_regular_graph(n, deg, rng):
    """Configuration model with whole-matching rejection (simple graph)."""
    while True:
        stubs = np.repeat(np.arange(n), deg)
        rng.shuffle(stubs)
        edges = set()
        ok = True
        for k in range(0, len(stubs), 2):
            u, v = int(stubs[k]), int(stubs[k + 1])
            if u == v:
                ok = False
                break
            e = (u, v) if u < v else (v, u)
            if e in edges:
                ok = False
                break
            edges.add(e)
        if ok:
            return sorted(edges)


# ---- verbatim from ORIG:50-72 ----
def largest_component_frac(phi, edges, tol=0.1):
    n = len(phi)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if abs(circ_diff(phi[u], phi[v])) <= tol:
            adj[u].append(v)
            adj[v].append(u)
    seen = [False] * n
    best = 0
    for s in range(n):
        if seen[s]:
            continue
        stack, size = [s], 0
        seen[s] = True
        while stack:
            x = stack.pop()
            size += 1
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    stack.append(y)
        best = max(best, size)
    return best / n


# ---- ORIG:148-150 ----
@lru_cache(maxsize=8)
def graph(seed):
    grng = np.random.default_rng(7919 * seed + 13)
    edges = random_regular_graph(N, 4, grng)
    phi0 = list(grng.uniform(0, TWO_PI, size=N))
    return edges, phi0


def streams(seed, ci, T, E):
    rng = np.random.default_rng(1000003 * seed + 101 * ci + 7)
    edge_idx = rng.integers(0, E, size=T)
    flip = rng.integers(0, 2, size=T)
    z = rng.standard_normal(size=(T, 2))
    return edge_idx.tolist(), flip.tolist(), z[:, 0].tolist(), z[:, 1].tolist()


def simulate(seed, T, cond, delta, ci, p_blocks=None):
    """Returns (metrics dict, pass_bits bytearray or None).
    cond in control, open, noise_gate, B, B_fixed, NULL (null gate using p_blocks)."""
    edges, phi0 = graph(seed)
    E = len(edges)
    eu = [u for u, v in edges]
    ev = [v for u, v in edges]
    ei, fl, z0, z1 = streams(seed, ci, T, E)
    phi = [float(x) for x in phi0]
    sx = sum(math.cos(p) for p in phi)
    sy = sum(math.sin(p) for p in phi)
    R0 = math.hypot(sx, sy) / N
    Rs = [0.0] * T
    cos, sin, atan2, hypot = math.cos, math.sin, math.atan2, math.hypot
    TP = TWO_PI
    A = ALPHA
    npass = 0
    nfail = 0
    sp = 0.0
    sf = 0.0
    bits = None
    if cond == "control":
        for t in range(T):
            e = ei[t]
            if fl[t]:
                i = ev[e]; j = eu[e]
            else:
                i = eu[e]; j = ev[e]
            pi_ = phi[i]; pj = phi[j]
            obs_j = pj + 0.6 * z0[t]
            obs_i = pi_ + 0.6 * z1[t]
            c = (obs_j - pi_) % TP
            if c > PI:
                c -= TP
            ni = pi_ + A * c
            c = (obs_i - pj) % TP
            if c > PI:
                c -= TP
            nj = pj + A * c
            sx += cos(ni) - cos(pi_)
            sy += sin(ni) - sin(pi_)
            phi[i] = ni % TP
            sx += cos(nj) - cos(pj)
            sy += sin(nj) - sin(pj)
            phi[j] = nj % TP
            Rs[t] = hypot(sx, sy) / N
    elif cond == "open":
        for t in range(T):
            e = ei[t]
            if fl[t]:
                i = ev[e]; j = eu[e]
            else:
                i = eu[e]; j = ev[e]
            pi_ = phi[i]; pj = phi[j]
            ad = (pi_ - pj) % TP
            if ad > PI:
                ad -= TP
            sp += abs(ad)
            m = atan2(sin(pi_) + sin(pj), cos(pi_) + cos(pj))
            c = (m - pi_) % TP
            if c > PI:
                c -= TP
            ni = pi_ + A * c
            c = (m - pj) % TP
            if c > PI:
                c -= TP
            nj = pj + A * c
            sx += cos(ni) - cos(pi_)
            sy += sin(ni) - sin(pi_)
            phi[i] = ni % TP
            sx += cos(nj) - cos(pj)
            sy += sin(nj) - sin(pj)
            phi[j] = nj % TP
            Rs[t] = hypot(sx, sy) / N
        npass = T
    else:
        bits = bytearray(T)
        sig = [SIGMA0] * (2 * E)
        mode = {"noise_gate": 0, "B": 1, "B_fixed": 2, "NULL": 3}[cond]
        if mode == 3:
            nrng = np.random.default_rng(9000011 * seed + 17)
            uu = nrng.random(size=T).tolist()
            pb = p_blocks
        for t in range(T):
            e = ei[t]
            if fl[t]:
                i = ev[e]; j = eu[e]; d = 2 * e + 1
            else:
                i = eu[e]; j = ev[e]; d = 2 * e
            pi_ = phi[i]; pj = phi[j]
            ad = (pi_ - pj) % TP
            if ad > PI:
                ad -= TP
            if mode == 1:
                s = sig[d]
                err = (pj + s * z0[t] - pi_) % TP
                if err > PI:
                    err -= TP
                ok = abs(err) <= delta
            elif mode == 2:
                err = (pj + 0.6 * z0[t] - pi_) % TP
                if err > PI:
                    err -= TP
                ok = abs(err) <= delta
            elif mode == 0:
                s = sig[d]
                err = (z0[t] * s - 0.0) % TP
                if err > PI:
                    err -= TP
                ok = abs(err) <= delta
            else:
                ok = uu[t] < pb[t // 1000]
            if ok:
                npass += 1
                sp += abs(ad)
                bits[t] = 1
                m = atan2(sin(pi_) + sin(pj), cos(pi_) + cos(pj))
                c = (m - pi_) % TP
                if c > PI:
                    c -= TP
                ni = pi_ + A * c
                c = (m - pj) % TP
                if c > PI:
                    c -= TP
                nj = pj + A * c
                sx += cos(ni) - cos(pi_)
                sy += sin(ni) - sin(pi_)
                phi[i] = ni % TP
                sx += cos(nj) - cos(pj)
                sy += sin(nj) - sin(pj)
                phi[j] = nj % TP
                if mode == 0 or mode == 1:
                    sig[d] = max(SIGMA_MIN, 0.9 * s)
            else:
                nfail += 1
                sf += abs(ad)
                if mode == 0 or mode == 1:
                    sig[d] = max(SIGMA_MIN, 0.92 * s)
            Rs[t] = hypot(sx, sy) / N
    w = T // 10
    def wmean(a, b):
        if T < b:
            return None
        return sum(Rs[a:b]) / (b - a)
    if R0 >= 0.9:
        t09 = 0
    else:
        t09 = None
        for t in range(T):
            if Rs[t] >= 0.9:
                t09 = t + 1
                break
    gated = cond != "control"
    res = {
        "final_R": Rs[T - 1],
        "R_last10": wmean(T - w, T),
        "R_prev10": wmean(T - 2 * w, T - w),
        "R_w30k": wmean(27000, 30000),
        "R_w150k": wmean(135000, 150000),
        "time_to_09": t09,
        "largest_component_frac": largest_component_frac(phi, edges),
        "n_pass": npass if gated else None,
        "n_fail": (nfail if cond != "open" else None) if gated else None,
        "pass_rate": (npass / T) if gated else None,
        "mean_absdiff_pass": (sp / npass if npass > 0 else None) if gated else None,
        "mean_absdiff_fail": (sf / nfail if nfail > 0 else None) if (gated and cond != "open") else None,
    }
    return res, bits


def blocks_from_bits(bits, T):
    return [sum(bits[1000 * b:1000 * b + 1000]) / 1000 for b in range(T // 1000)]


def fmt(x):
    if x is None:
        return ""
    if isinstance(x, float):
        return repr(x)
    return str(x)


def mkrow(st, seed, T, cond, delta, ci, res):
    r = {"set": st, "seed": seed, "T": T, "condition": cond,
         "delta": delta if cond not in ("control", "open") else None, "ci": ci}
    r.update(res)
    return r


# ---------- jobs ----------
# a job is (kind, args); returns list of rows plus cpu seconds and a check dict
def job(spec):
    t0 = time.process_time()
    kind = spec[0]
    rows = []
    extra = {}
    if kind == "plain":  # (plain, set, seed, T, cond, delta, ci)
        _, st, seed, T, cond, delta, ci = spec
        res, _ = simulate(seed, T, cond, delta, ci)
        rows.append(mkrow(st, seed, T, cond, delta, ci, res))
    elif kind == "gate_null":  # (gate_null, set, seed, T, gatecond, delta, write_gate)
        _, st, seed, T, gc, delta, write_gate = spec
        res, bits = simulate(seed, T, gc, delta, 0)
        if write_gate:
            rows.append(mkrow(st, seed, T, gc, delta, 0, res))
        p = blocks_from_bits(bits, T)
        nres, _ = simulate(seed, T, "NULL", delta, 0, p_blocks=p)
        rows.append(mkrow(st, seed, T, "N_B" if gc == "B" else "N_Bf", delta, 0, nres))
    elif kind == "spi":  # sanity S-PI for one seed
        _, seed = spec
        T = 30000
        o, _ = simulate(seed, T, "open", None, 0)
        b, bb = simulate(seed, T, "B", math.pi, 0)
        bf, bfb = simulate(seed, T, "B_fixed", math.pi, 0)
        ones = [1.0] * (T // 1000)
        nb, _ = simulate(seed, T, "NULL", math.pi, 0, p_blocks=ones)
        nbf, _ = simulate(seed, T, "NULL", math.pi, 0, p_blocks=ones)
        extra = {"seed": seed, "B_blocks_all_ones": blocks_from_bits(bb, T) == ones,
                 "Bf_blocks_all_ones": blocks_from_bits(bfb, T) == ones,
                 "B_pass_rate": b["pass_rate"], "Bf_pass_rate": bf["pass_rate"]}
        md = 0.0
        for name, r in (("B", b), ("B_fixed", bf), ("N_B", nb), ("N_Bf", nbf)):
            for k in ("final_R", "R_last10"):
                dd = abs(r[k] - o[k])
                extra[f"{name}_{k}_absdiff"] = dd
                md = max(md, dd)
        extra["max_absdiff"] = md
        rows.append(mkrow("SANITY", seed, T, "open", None, 0, o))
        rows.append(mkrow("SANITY", seed, T, "B", math.pi, 0, b))
        rows.append(mkrow("SANITY", seed, T, "B_fixed", math.pi, 0, bf))
        rows.append(mkrow("SANITY", seed, T, "N_B", math.pi, 0, nb))
        rows.append(mkrow("SANITY", seed, T, "N_Bf", math.pi, 0, nbf))
    return rows, time.process_time() - t0, extra


def run_jobs(jobs, label, log):
    t0 = time.time()
    out = []
    cpu = 0.0
    extras = []
    done = 0
    with Pool(NPROC) as pool:
        for rows, c, ex in pool.imap_unordered(job, jobs, chunksize=1):
            out.extend(rows)
            cpu += c
            if ex:
                extras.append(ex)
            done += 1
            if done % max(1, len(jobs) // 10) == 0 or done == len(jobs):
                msg = f"[{label}] {done}/{len(jobs)} jobs, wall {time.time()-t0:.1f}s, cpu {cpu:.1f}s"
                print(msg, flush=True)
                log.write(msg + "\n"); log.flush()
    return out, time.time() - t0, cpu, extras


def append_rows(rows, path):
    new = not os.path.exists(path)
    rows = sorted(rows, key=lambda r: (r["set"], r["seed"], r["T"], r["condition"],
                                       -1.0 if r["delta"] is None else r["delta"]))
    with open(path, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(COLS)
        for r in rows:
            w.writerow([fmt(r[c]) for c in COLS])


def load_timing():
    p = os.path.join(HERE, "timing.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def save_timing(tj):
    json.dump(tj, open(os.path.join(HERE, "timing.json"), "w"), indent=1)


def stage0():
    log = open(os.path.join(HERE, "run_log.txt"), "a")
    sl = open(os.path.join(HERE, "sanity_log.md"), "a")
    tj = load_timing()
    sl.write(f"\n## Stage 0 attempt at {time.strftime('%Y-%m-%d %H:%M:%S %Z')}\n")
    ok_all = True
    # S-DISJ
    SAN = set(range(0, 24)); REP = set(range(100, 164)); TUNE = set(range(1000, 1064))
    CONF = set(range(2000, 2256)); V2SEL = set(range(0, 32)); V2CONF = set(range(100, 164)); TIM = {9001}
    v3sets = {"SANITY": SAN, "REPV2": REP, "TUNE": TUNE, "CONF": CONF}
    disj = True
    for a in v3sets:
        for b in v3sets:
            if a < b and v3sets[a] & v3sets[b]:
                disj = False
    for inf in (TUNE, CONF):
        if inf & (V2SEL | V2CONF | TIM):
            disj = False
    # RNG seed-value collisions across all used seeds
    used = SAN | REP | TUNE | CONF | V2SEL | V2CONF | TIM
    gvals = [7919 * s + 13 for s in used]
    dvals = [1000003 * s + 101 * ci + 7 for s in used for ci in range(7)]
    nvals = [9000011 * s + 17 for s in used]
    allv = gvals + dvals + nvals
    nocoll = len(allv) == len(set(allv))
    s_disj = disj and nocoll
    sl.write(f"- S-DISJ: sets disjoint={disj}, RNG seed values collision-free={nocoll} ({len(allv)} values) -> {'PASS' if s_disj else 'FAIL'}\n")
    ok_all &= s_disj
    # S-ORIG
    raw = json.load(open(os.path.join(ORIGDIR, "exp1_raw.json")))
    gmatch = True
    for s in range(24):
        edges, phi0 = graph(s)
        g = raw["graphs"][str(s)]
        if [list(e) for e in edges] != g["edges"] or [round(float(p), 6) for p in phi0] != g["phi0"]:
            gmatch = False
    jobs = [("plain", "SANITY", s, 30000, "control", None, 0) for s in range(24)]
    jobs += [("plain", "SANITY", s, 30000, "noise_gate", d, k + 1) for s in range(24) for k, d in enumerate(ORIG_DELTAS)]
    rows, wall, cpu, _ = run_jobs(jobs, "S-ORIG", log)
    tj["S_ORIG"] = {"wall_s": wall, "cpu_s": cpu, "runs": len(rows)}
    ref = {}
    for r in raw["runs"]:
        ref[(r["seed"], r["condition"])] = r["final_R"]
    cmp_rows = []
    md = 0.0
    for r in rows:
        cname = "control" if r["condition"] == "control" else f"delta_{r['delta']}"
        rv = ref[(r["seed"], cname)]
        dd = abs(r["final_R"] - rv)
        md = max(md, dd)
        cmp_rows.append(["S-ORIG", r["seed"], r["T"], r["condition"], fmt(r["delta"]), r["ci"], "final_R", repr(r["final_R"]), repr(rv), repr(dd)])
    s_orig = gmatch and md <= 1e-12 and len(rows) == 168
    sl.write(f"- S-ORIG: graphs+phi0 exact for seeds 0..23 = {gmatch}; runs={len(rows)}; max |final_R - orig| = {md!r} (bar 1e-12) -> {'PASS' if s_orig else 'FAIL'}\n")
    ok_all &= s_orig
    append_rows(rows, os.path.join(HERE, "results.csv"))
    # S-REP
    refrows = list(csv.DictReader(open(REFCSV)))
    jobs = []
    for rr in refrows:
        d = float(rr["delta"]) if rr["delta"] else None
        jobs.append(("plain", "REPV2", int(rr["seed"]), int(rr["T"]), rr["condition"], d, 0))
    rows, wall, cpu, _ = run_jobs(jobs, "S-REP", log)
    tj["S_REP"] = {"wall_s": wall, "cpu_s": cpu, "runs": len(rows)}
    mine = {(r["seed"], r["T"], r["condition"], r["delta"]): r for r in rows}
    mdf = 0.0; mdl = 0.0
    for rr in refrows:
        d = float(rr["delta"]) if rr["delta"] else None
        r = mine[(int(rr["seed"]), int(rr["T"]), rr["condition"], d)]
        for k, acc in (("final_R", "f"), ("R_last10", "l")):
            rv = float(rr[k]); dd = abs(r[k] - rv)
            if acc == "f":
                mdf = max(mdf, dd)
            else:
                mdl = max(mdl, dd)
            cmp_rows.append(["S-REP", r["seed"], r["T"], r["condition"], fmt(r["delta"]), 0, k, repr(r[k]), repr(rv), repr(dd)])
    s_rep = len(refrows) == 352 and len(rows) == 352 and max(mdf, mdl) <= 1e-9
    sl.write(f"- S-REP: rows={len(rows)} of {len(refrows)}; max |final_R diff| = {mdf!r}; max |R_last10 diff| = {mdl!r} (bar 1e-9) -> {'PASS' if s_rep else 'FAIL'}\n")
    ok_all &= s_rep
    append_rows(rows, os.path.join(HERE, "results.csv"))
    with open(os.path.join(HERE, "results_sanity_compare.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["test", "seed", "T", "condition", "delta", "ci", "metric", "mine", "reference", "absdiff"])
        w.writerows(cmp_rows)
    # S-PI
    rows, wall, cpu, extras = run_jobs([("spi", s) for s in range(8)], "S-PI", log)
    tj["S_PI"] = {"wall_s": wall, "cpu_s": cpu, "runs": 8 * 5 + 8 * 0}
    mpi = max(e["max_absdiff"] for e in extras)
    pr1 = all(e["B_pass_rate"] == 1.0 for e in extras)
    prf = all(e["Bf_pass_rate"] == 1.0 for e in extras)
    ones = all(e["B_blocks_all_ones"] and e["Bf_blocks_all_ones"] for e in extras)
    s_pi = mpi <= 1e-12 and pr1
    sl.write(f"- S-PI: seeds 0..7, max |X - OPEN| over B(pi), B_fixed(pi), N_B(ones), N_Bf(ones) x (final_R, R_last10) = {mpi!r} (bar 1e-12); B(pi) pass_rate exactly 1 on all seeds = {pr1}; B_fixed(pi) pass_rate 1 = {prf}; B/B_fixed(pi) block p all ones = {ones} -> {'PASS' if s_pi else 'FAIL'}\n")
    ok_all &= s_pi
    append_rows(rows, os.path.join(HERE, "results.csv"))
    # S-DET
    a, _ = simulate(2000, 30000, "control", None, 0)
    b, _ = simulate(2000, 30000, "control", None, 0)
    s_det = a["R_last10"] == b["R_last10"] and a["final_R"] == b["final_R"]
    sl.write(f"- S-DET: control seed 2000 T=30000 twice: R_last10 {a['R_last10']!r} vs {b['R_last10']!r}; final_R {a['final_R']!r} vs {b['final_R']!r} -> {'PASS' if s_det else 'FAIL'}\n")
    ok_all &= s_det
    append_rows([mkrow("SANITY", 2000, 30000, "control", None, 0, a)], os.path.join(HERE, "results.csv"))
    sl.write(f"- **Stage 0 overall: {'PASS' if ok_all else 'FAIL'}**\n")
    json.dump({"S_ORIG": s_orig, "S_REP": s_rep, "S_PI": s_pi, "S_DET": s_det, "S_DISJ": s_disj,
               "max_diffs": {"S_ORIG_final_R": md, "S_REP_final_R": mdf, "S_REP_R_last10": mdl, "S_PI": mpi},
               "graphs_match": gmatch, "overall": ok_all}, open(os.path.join(HERE, "sanity.json"), "w"), indent=1)
    save_timing(tj)
    print("STAGE0", "PASS" if ok_all else "FAIL")


def check_budget(tj, remaining_steps_est, label):
    # projected single-core total = cpu spent + remaining at measured rate
    spent = sum(v.get("cpu_s", 0) for v in tj.values() if isinstance(v, dict))
    steps = sum(v.get("steps", 0) for v in tj.values() if isinstance(v, dict))
    return spent


def stage1():
    assert json.load(open(os.path.join(HERE, "sanity.json")))["overall"]
    assert os.path.exists(os.path.join(HERE, "code.sha256"))
    log = open(os.path.join(HERE, "run_log.txt"), "a")
    tj = load_timing()
    jobs = [("plain", "TUNE", s, T_P, v, d, 0) for s in range(1000, 1064) for v in ("B", "B_fixed") for d in G3]
    rows, wall, cpu, _ = run_jobs(jobs, "TUNE", log)
    tj["TUNE"] = {"wall_s": wall, "cpu_s": cpu, "runs": len(rows)}
    save_timing(tj)
    append_rows(rows, os.path.join(HERE, "results.csv"))
    ds = {}
    tm = {}
    for v in ("B", "B_fixed"):
        per = {d: np.array([r["R_last10"] for r in sorted(rows, key=lambda r: r["seed"]) if r["condition"] == v and r["delta"] == d]) for d in G3}
        m = [float(per[d].mean()) for d in G3]
        bi = int(np.argmax(m))
        se = float(np.std(per[G3[bi]], ddof=1) / math.sqrt(64))
        star = min(d for d, md in zip(G3, m) if md >= m[bi] - se)
        ds[v] = star
        tm[v] = {"deltas": G3, "m_delta": m, "best_delta": G3[bi], "m_best": m[bi], "se": se, "n_per_delta": [len(per[d]) for d in G3]}
    json.dump(ds, open(os.path.join(HERE, "delta_star.json"), "w"))
    json.dump(tm, open(os.path.join(HERE, "tune_means.json"), "w"), indent=1)
    h = hashlib.sha256(open(os.path.join(HERE, "delta_star.json"), "rb").read()).hexdigest()
    open(os.path.join(HERE, "delta_star.sha256"), "w").write(f"{h}  delta_star.json\n")
    print("delta_star written (values readable per SPEC s0.6):", ds)


def get_ds():
    h = hashlib.sha256(open(os.path.join(HERE, "delta_star.json"), "rb").read()).hexdigest()
    assert open(os.path.join(HERE, "delta_star.sha256")).read().split()[0] == h
    ds = json.load(open(os.path.join(HERE, "delta_star.json")))
    return ds["B"], ds["B_fixed"]


def stage2():
    dB, dBf = get_ds()
    log = open(os.path.join(HERE, "run_log.txt"), "a")
    tj = load_timing()
    jobs = []
    for s in range(2000, 2256):
        jobs.append(("plain", "CONF", s, T_P, "control", None, 0))
        jobs.append(("plain", "CONF", s, T_P, "open", None, 0))
        jobs.append(("plain", "CONF", s, T_P, "noise_gate", dB, 0))
        jobs.append(("gate_null", "CONF", s, T_P, "B", dB, True))
        jobs.append(("gate_null", "CONF", s, T_P, "B_fixed", dBf, True))
    rows, wall, cpu, _ = run_jobs(jobs, "CONF", log)
    tj["CONF"] = {"wall_s": wall, "cpu_s": cpu, "runs": len(rows)}
    save_timing(tj)
    append_rows(rows, os.path.join(HERE, "results.csv"))
    print("stage2 rows", len(rows))


def stage3():
    dB, dBf = get_ds()
    log = open(os.path.join(HERE, "run_log.txt"), "a")
    tj = load_timing()
    jobs = []
    for s in range(2000, 2064):
        for v, dstar in (("B", dB), ("B_fixed", dBf)):
            for d in G3:
                if d != dstar:
                    jobs.append(("plain", "CONF64", s, T_P, v, d, 0))
    for s in range(2000, 2256):
        for c in ("control", "open"):
            if not (s == 2000 and c == "control"):  # S-DET row already written (SANITY)
                jobs.append(("plain", "S30", s, T_30, c, None, 0))
        for v in ("B", "B_fixed"):
            for d in G3:
                jobs.append(("plain", "S30", s, T_30, v, d, 0))
    for s in range(2000, 2064):
        jobs.append(("plain", "S600", s, T_600, "control", None, 0))
        jobs.append(("plain", "S600", s, T_600, "open", None, 0))
        jobs.append(("plain", "S600", s, T_600, "B", dB, 0))
        jobs.append(("plain", "S600", s, T_600, "B_fixed", dBf, 0))
    # longest first for load balance
    jobs.sort(key=lambda j: -j[3])
    rows, wall, cpu, _ = run_jobs(jobs, "STAGE3", log)
    tj["STAGE3"] = {"wall_s": wall, "cpu_s": cpu, "runs": len(rows)}
    save_timing(tj)
    append_rows(rows, os.path.join(HERE, "results.csv"))
    print("stage3 rows", len(rows))


if __name__ == "__main__":
    {"stage0": stage0, "stage1": stage1, "stage2": stage2, "stage3": stage3}[sys.argv[1]]()
