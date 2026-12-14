"""Exp 1 v2 — implementer B. Implements SPEC.md section 3 (run loop written fresh).
Usage: python3 sim.py sanity | main
"""
import sys, json, math, time, csv, os
from pathlib import Path
from multiprocessing import Pool
import numpy as np

HERE = Path(__file__).resolve().parent
ORIGDIR = Path("/workspace/open-ring/sources/upload1/evidence_bundle/observer")
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
TWO_PI = 2.0 * math.pi
N = 200
T_STD = 30000
T_LONG = 150000
SANITY_SEEDS = list(range(24))
SEL_SEEDS = list(range(32))
CONF_SEEDS = list(range(100, 164))
LONG_SEEDS = list(range(100, 132))
COND_ORDER = ["control", "open", "noise_gate", "B", "B_fixed", "C"]


# ---- verbatim from ORIG:23-26, 29-47, 50-72 (allowed by SPEC 0.3) ----
def circ_diff(a, b):
    """a - b wrapped to [-pi, pi]."""
    d = (a - b) % TWO_PI
    return d - TWO_PI if d > math.pi else d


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
# ---- end verbatim ----

_GRAPH_CACHE = {}


def make_graph(seed):
    if seed not in _GRAPH_CACHE:
        grng = np.random.default_rng(7919 * seed + 13)
        edges = random_regular_graph(N, 4, grng)
        phi0 = list(grng.uniform(0, TWO_PI, size=N))
        _GRAPH_CACHE[seed] = (edges, phi0)
    return _GRAPH_CACHE[seed]


def simulate(seed, condition, delta, ci, T):
    """Written from SPEC section 3. Returns a results row dict."""
    edges, phi0 = make_graph(seed)
    n = len(phi0)
    phi = list(phi0)
    st = [sum(math.cos(p) for p in phi), sum(math.sin(p) for p in phi)]

    def set_phi(k, new):
        st[0] += math.cos(new) - math.cos(phi[k])
        st[1] += math.sin(new) - math.sin(phi[k])
        phi[k] = new % TWO_PI

    E = len(edges)
    rng = np.random.default_rng(1000003 * seed + 101 * ci + 7)
    edge_idx = rng.integers(0, E, size=T).tolist()
    flip = rng.integers(0, 2, size=T).tolist()
    z = rng.standard_normal(size=(T, 2)).tolist()
    sigma = [SIGMA0] * (2 * E)

    rec_from = T - T // 10
    recorded = []
    passes = 0
    sum_pass = 0.0; n_pass = 0
    sum_fail = 0.0; n_fail = 0
    R0 = math.hypot(st[0], st[1]) / n
    time_to_09 = 0 if R0 >= 0.9 else None
    track = condition != "control"

    for t in range(T):
        e = edge_idx[t]
        u, v = edges[e]
        if flip[t]:
            i, j = v, u
        else:
            i, j = u, v
        d = 2 * e + (1 if flip[t] else 0)
        pi_, pj = phi[i], phi[j]
        if track:
            ad = abs(circ_diff(pi_, pj))
        if condition == "control":
            obs_j = pj + z[t][0] * SIGMA0
            obs_i = pi_ + z[t][1] * SIGMA0
            new_i = pi_ + ALPHA * circ_diff(obs_j, pi_)
            new_j = pj + ALPHA * circ_diff(obs_i, pj)
            set_phi(i, new_i)
            set_phi(j, new_j)
            ok = None
        else:
            if condition == "open":
                ok = True
            elif condition == "noise_gate":
                err = circ_diff(z[t][0] * sigma[d], 0.0)
                ok = abs(err) <= delta
            elif condition == "B":
                rep = pj + sigma[d] * z[t][0]
                err = circ_diff(rep, pi_)
                ok = abs(err) <= delta
            elif condition == "B_fixed":
                rep = pj + SIGMA0 * z[t][0]
                err = circ_diff(rep, pi_)
                ok = abs(err) <= delta
            elif condition == "C":
                err = circ_diff(pj, pi_)
                ok = abs(err) < delta
            else:
                raise ValueError(condition)
            if ok:
                passes += 1
                sum_pass += ad; n_pass += 1
                mean = math.atan2(math.sin(pi_) + math.sin(pj),
                                  math.cos(pi_) + math.cos(pj))
                new_i = pi_ + ALPHA * circ_diff(mean, pi_)
                new_j = pj + ALPHA * circ_diff(mean, pj)
                set_phi(i, new_i)
                set_phi(j, new_j)
                if condition in ("noise_gate", "B"):
                    sigma[d] = max(SIGMA_MIN, 0.9 * sigma[d])
            else:
                sum_fail += ad; n_fail += 1
                if condition in ("noise_gate", "B"):
                    sigma[d] = max(SIGMA_MIN, 0.92 * sigma[d])
        R = math.hypot(st[0], st[1]) / n
        if t >= rec_from:
            recorded.append(R)
        if time_to_09 is None and R >= 0.9:
            time_to_09 = t + 1
    final_R = math.hypot(st[0], st[1]) / n
    return {
        "seed": seed, "T": T, "condition": condition,
        "delta": delta, "ci": ci,
        "final_R": final_R,
        "R_last10": float(np.mean(recorded)),
        "time_to_09": time_to_09,
        "largest_component_frac": largest_component_frac(phi, edges),
        "pass_rate": None if condition == "control" else passes / T,
        "mean_absdiff_pass": (sum_pass / n_pass) if (track and n_pass) else None,
        "mean_absdiff_fail": (sum_fail / n_fail) if (track and n_fail) else None,
    }


def _job(args):
    setname, seed, cond, delta, ci, T = args
    r = simulate(seed, cond, delta, ci, T)
    r["set"] = setname
    return r


def run_jobs(jobs, label, procs=6):
    t0 = time.time()
    out = []
    with Pool(procs) as pool:
        for k, r in enumerate(pool.imap_unordered(_job, jobs, chunksize=1)):
            out.append(r)
            if (k + 1) % 50 == 0 or k + 1 == len(jobs):
                print(f"[{label}] {k+1}/{len(jobs)} runs done, {time.time()-t0:.0f}s", flush=True)
    return out


def sort_key(r):
    sets = ["SANITY", "SEL", "CONF", "LONG"]
    return (sets.index(r["set"]), r["seed"], COND_ORDER.index(r["condition"]),
            -1 if r["delta"] is None else r["delta"])


COLS = ["set", "seed", "T", "condition", "delta", "ci", "final_R", "R_last10",
        "time_to_09", "largest_component_frac", "pass_rate",
        "mean_absdiff_pass", "mean_absdiff_fail"]


def fmt(x):
    if x is None:
        return ""
    if isinstance(x, float):
        return repr(x)
    return str(x)


def write_csv(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in sorted(rows, key=sort_key):
            w.writerow([fmt(r[c]) for c in COLS])


def sanity():
    jobs = []
    for s in SANITY_SEEDS:
        jobs.append(("SANITY", s, "control", None, 0, T_STD))
        for k, dl in enumerate(DELTAS):
            jobs.append(("SANITY", s, "noise_gate", dl, k + 1, T_STD))
    rows = run_jobs(jobs, "sanity")
    raw = json.loads((ORIGDIR / "exp1_raw.json").read_text())
    log = []
    # S0
    s0_ok = True
    for s in SANITY_SEEDS:
        edges, phi0 = make_graph(s)
        g = raw["graphs"][str(s)]
        e_ok = [list(e) for e in edges] == [list(e) for e in g["edges"]]
        p_ok = [round(float(p), 6) for p in phi0] == g["phi0"]
        if not (e_ok and p_ok):
            s0_ok = False
            log.append(f"S0 MISMATCH seed {s}: edges {e_ok} phi0 {p_ok}")
    # per-run compare
    orig = {}
    for r in raw["runs"]:
        orig[(r["seed"], r["condition"])] = r["final_R"]
    cmp_rows = []
    maxdiff = 0.0
    for r in rows:
        cname = "control" if r["condition"] == "control" else f"delta_{r['delta']}"
        o = orig[(r["seed"], cname)]
        dd = abs(r["final_R"] - o)
        maxdiff = max(maxdiff, dd)
        cmp_rows.append((r["seed"], cname, r["final_R"], o, dd))
    cmp_rows.sort(key=lambda x: (x[0], (["control"] + [f"delta_{d}" for d in DELTAS]).index(x[1])))
    with open(HERE / "results_sanity_compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seed", "condition", "final_R_B", "final_R_orig", "abs_diff"])
        for c in cmp_rows:
            w.writerow([c[0], c[1], repr(c[2]), repr(c[3]), repr(c[4])])
    ref = {"control": 0.95270, 0.05: 0.50127, 0.1: 0.65627, 0.2: 0.74984,
           0.4: 0.72547, 0.8: 0.78855, 1.6: 0.82055}
    def mean_of(cond, dl):
        v = [r["final_R"] for r in rows if r["condition"] == cond and r["delta"] == dl]
        return float(np.mean(v)), len(v)
    mc, _ = mean_of("control", None)
    s1_ok = abs(mc - ref["control"]) <= 0.005
    table = [("control", mc, ref["control"])]
    s2_ok = True
    gm = {}
    for dl in DELTAS:
        m, _ = mean_of("noise_gate", dl)
        gm[dl] = m
        table.append((dl, m, ref[dl]))
        if abs(m - ref[dl]) > 0.005:
            s2_ok = False
    m08 = mc - gm[0.8]
    m16 = mc - gm[1.6]
    # margin sign convention in PREREG: "(control mean minus delta mean) lies in [-0.1691,-0.1591]" — literally
    # control minus gate is +0.164; PREREG reference text says -0.1641. Check gate-minus-control against the
    # interval (sign as the page states it) and record both.
    marg08 = gm[0.8] - mc
    marg16 = gm[1.6] - mc
    m_ok = (-0.1691 <= marg08 <= -0.1591) and (-0.1371 <= marg16 <= -0.1271)
    s2_ok = s2_ok and m_ok
    # S3
    s3 = {}
    for dl in DELTAS:
        sel = [r for r in rows if r["condition"] == "noise_gate" and r["delta"] == dl]
        ps = [r["mean_absdiff_pass"] for r in sel if r["mean_absdiff_pass"] is not None]
        fs = [r["mean_absdiff_fail"] for r in sel if r["mean_absdiff_fail"] is not None]
        s3[str(dl)] = {"mean_absdiff_pass": float(np.mean(ps)) if ps else None,
                       "mean_absdiff_fail": float(np.mean(fs)) if fs else None,
                       "n_pass_seeds": len(ps), "n_fail_seeds": len(fs)}
    # S4
    a = simulate(0, "control", None, 0, T_STD)
    b = simulate(0, "control", None, 0, T_STD)
    s4_ok = a["R_last10"] == b["R_last10"] and a["final_R"] == b["final_R"]
    res = {"S0": s0_ok, "S1": s1_ok, "S2": s2_ok, "S3": s3, "S4": s4_ok,
           "max_per_run_diff": maxdiff,
           "table": [[str(x[0]), x[1], x[2], x[1] - x[2]] for x in table],
           "margin_gate08_minus_control": marg08, "margin_gate16_minus_control": marg16,
           "log": log}
    (HERE / "sanity_rows.json").write_text(json.dumps(rows))
    (HERE / "sanity_result.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
    return res


def main_runs():
    sres = json.loads((HERE / "sanity_result.json").read_text())
    assert sres["S0"] and sres["S1"] and sres["S2"], "sanity failed; not running new conditions"
    sanity_rows = json.loads((HERE / "sanity_rows.json").read_text())
    def cond_jobs(setname, seeds, skip_control_for=()):
        jobs = []
        for s in seeds:
            if s not in skip_control_for:
                jobs.append((setname, s, "control", None, 0, T_STD))
            jobs.append((setname, s, "open", None, 0, T_STD))
            for v in ("B", "B_fixed", "C"):
                for dl in DELTAS:
                    jobs.append((setname, s, v, dl, 0, T_STD))
        return jobs
    # SEL
    sel_rows = run_jobs(cond_jobs("SEL", SEL_SEEDS, skip_control_for=set(SANITY_SEEDS)), "SEL")
    for r in sanity_rows:
        if r["condition"] == "control":
            rr = dict(r); rr["set"] = "SEL"; sel_rows.append(rr)
    (HERE / "sel_rows.json").write_text(json.dumps(sel_rows))
    # selection
    dstar = {}; selm = {}
    for v in ("B", "B_fixed", "C"):
        selm[v] = {}
        best = None
        for dl in DELTAS:
            vals = [r["R_last10"] for r in sel_rows if r["condition"] == v and r["delta"] == dl]
            assert len(vals) == 32
            m = float(np.mean(vals))
            selm[v][str(dl)] = m
            if best is None or m > best[1]:
                best = (dl, m)
        dstar[v] = best[0]
    (HERE / "delta_star.json").write_text(json.dumps({"delta_star": dstar, "sel_means": selm}, indent=1))
    print("delta*:", dstar, flush=True)
    print("SEL means:", json.dumps(selm), flush=True)
    # CONF
    conf_rows = run_jobs(cond_jobs("CONF", CONF_SEEDS), "CONF")
    (HERE / "conf_rows.json").write_text(json.dumps(conf_rows))
    # LONG
    long_rows = []
    if os.environ.get("SKIP_LONG") != "1":
        jobs = []
        for s in LONG_SEEDS:
            jobs.append(("LONG", s, "control", None, 0, T_LONG))
            jobs.append(("LONG", s, "open", None, 0, T_LONG))
            jobs.append(("LONG", s, "B", dstar["B"], 0, T_LONG))
            jobs.append(("LONG", s, "C", dstar["C"], 0, T_LONG))
        long_rows = run_jobs(jobs, "LONG")
        (HERE / "long_rows.json").write_text(json.dumps(long_rows))
    # S4 on CONF
    a = simulate(100, "control", None, 0, T_STD); b = simulate(100, "control", None, 0, T_STD)
    (HERE / "s4_conf.json").write_text(json.dumps({"S4_conf_seed100": a["R_last10"] == b["R_last10"]}))
    write_csv(sanity_rows + sel_rows + conf_rows + long_rows, HERE / "results.csv")
    print("wrote results.csv", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "sanity":
        sanity()
    elif sys.argv[1] == "main":
        main_runs()
