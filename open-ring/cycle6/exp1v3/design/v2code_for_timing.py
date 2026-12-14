"""Exp 1 v2 -- implementer A. Implements SPEC.md section 3 (normative).
Usage: python3 exp1v2_A.py sanity | sel | conf_long | s4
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


# --- verbatim from ORIG:23-26, 29-47, 50-72 (allowed by SPEC s0.3) ---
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
# --- end verbatim ---


def make_graph(seed):
    grng = np.random.default_rng(7919 * seed + 13)
    edges = random_regular_graph(N, 4, grng)
    phi0 = list(grng.uniform(0, TWO_PI, size=N))
    return edges, phi0


def simulate(edges, phi0, cond, delta, T, rng):
    """Own run loop written from SPEC s3. cond in control|noise_gate|open|B|B_fixed|C."""
    n = len(phi0)
    phi = [float(p) for p in phi0]
    st = [sum(math.cos(p) for p in phi), sum(math.sin(p) for p in phi)]
    cos, sin, atan2, hypot = math.cos, math.sin, math.atan2, math.hypot

    def set_phi(k, new):
        st[0] += cos(new) - cos(phi[k])
        st[1] += sin(new) - sin(phi[k])
        phi[k] = new % TWO_PI

    E = len(edges)
    edge_idx = rng.integers(0, E, size=T).tolist()
    flip = rng.integers(0, 2, size=T).tolist()
    z = rng.standard_normal(size=(T, 2)).tolist()
    sigma = [SIGMA0] * (2 * E)

    rec_from = T - T // 10
    rsum = 0.0
    nrec = 0
    passes = 0
    sum_pass = 0.0; n_pass = 0
    sum_fail = 0.0; n_fail = 0
    time_to_09 = 0 if hypot(st[0], st[1]) / n >= 0.9 else None
    gated = cond != "control"

    for t in range(T):
        e = edge_idx[t]
        u, v = edges[e]
        if flip[t]:
            i, j = v, u
        else:
            i, j = u, v
        d = 2 * e + (1 if flip[t] else 0)
        pi_, pj = phi[i], phi[j]
        if cond == "control":
            obs_j = pj + z[t][0] * SIGMA0
            obs_i = pi_ + z[t][1] * SIGMA0
            new_i = pi_ + ALPHA * circ_diff(obs_j, pi_)
            new_j = pj + ALPHA * circ_diff(obs_i, pj)
            set_phi(i, new_i)
            set_phi(j, new_j)
        else:
            if cond == "open":
                ok = True
            elif cond == "noise_gate":
                ok = abs(circ_diff(z[t][0] * sigma[d], 0.0)) <= delta
            elif cond == "B":
                rep = pj + sigma[d] * z[t][0]
                ok = abs(circ_diff(rep, pi_)) <= delta
            elif cond == "B_fixed":
                rep = pj + SIGMA0 * z[t][0]
                ok = abs(circ_diff(rep, pi_)) <= delta
            elif cond == "C":
                ok = abs(circ_diff(pj, pi_)) < delta
            else:
                raise ValueError(cond)
            ad = abs(circ_diff(pi_, pj))
            if ok:
                passes += 1
                sum_pass += ad; n_pass += 1
                mean = atan2(sin(pi_) + sin(pj), cos(pi_) + cos(pj))
                new_i = pi_ + ALPHA * circ_diff(mean, pi_)
                new_j = pj + ALPHA * circ_diff(mean, pj)
                set_phi(i, new_i)
                set_phi(j, new_j)
                if cond in ("noise_gate", "B"):
                    sigma[d] = max(SIGMA_MIN, 0.9 * sigma[d])
            else:
                sum_fail += ad; n_fail += 1
                if cond in ("noise_gate", "B"):
                    sigma[d] = max(SIGMA_MIN, 0.92 * sigma[d])
        R = hypot(st[0], st[1]) / n
        if t >= rec_from:
            rsum += R; nrec += 1
        if time_to_09 is None and R >= 0.9:
            time_to_09 = t + 1
    return {
        "final_R": hypot(st[0], st[1]) / n,
        "R_last10": rsum / nrec,
        "time_to_09": time_to_09,
        "largest_component_frac": largest_component_frac(phi, edges),
        "pass_rate": (passes / T) if gated else None,
        "mean_absdiff_pass": (sum_pass / n_pass) if (gated and n_pass) else None,
        "mean_absdiff_fail": (sum_fail / n_fail) if (gated and n_fail) else None,
    }


_GRAPHS = {}
def graph_for(seed):
    if seed not in _GRAPHS:
        _GRAPHS[seed] = make_graph(seed)
    return _GRAPHS[seed]


def run_job(job):
    st, seed, cond, delta, ci, T = job
    edges, phi0 = graph_for(seed)
    rng = np.random.default_rng(1000003 * seed + 101 * ci + 7)
    res = simulate(edges, phi0, cond, delta, T, rng)
    res.update({"set": st, "seed": seed, "T": T, "condition": cond,
                "delta": delta, "ci": ci})
    return res


COLS = ["set", "seed", "T", "condition", "delta", "ci", "final_R", "R_last10",
        "time_to_09", "largest_component_frac", "pass_rate",
        "mean_absdiff_pass", "mean_absdiff_fail"]


def fmt(x):
    if x is None:
        return ""
    if isinstance(x, float):
        return repr(x)
    return str(x)


def write_rows(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in rows:
            w.writerow([fmt(r[c]) for c in COLS])


def run_pool(jobs, label):
    t0 = time.time()
    out = []
    with Pool(int(os.environ.get("NPROC", "4"))) as p:
        for k, r in enumerate(p.imap_unordered(run_job, jobs, chunksize=1)):
            out.append(r)
            if (k + 1) % 50 == 0:
                print(f"{label}: {k+1}/{len(jobs)} runs, {time.time()-t0:.0f}s", flush=True)
    print(f"{label}: done {len(out)} runs in {time.time()-t0:.0f}s", flush=True)
    order = {"control": 0, "open": 1, "noise_gate": 2, "B": 3, "B_fixed": 4, "C": 5}
    out.sort(key=lambda r: (r["seed"], order[r["condition"]], r["delta"] or 0.0))
    return out


def stage_sanity():
    jobs = []
    for s in range(24):
        jobs.append(("SANITY", s, "control", None, 0, T_STD))
        for k, dl in enumerate(DELTAS):
            jobs.append(("SANITY", s, "noise_gate", dl, k + 1, T_STD))
    rows = run_pool(jobs, "sanity")
    write_rows(HERE / "sanity_runs.csv", rows)
    raw = json.loads((ORIGDIR / "exp1_raw.json").read_text())
    # S0
    s0_ok = True
    s0_fail = []
    for s in range(24):
        edges, phi0 = make_graph(s)
        g = raw["graphs"][str(s)]
        e_ok = [list(e) for e in edges] == [list(e) for e in g["edges"]]
        p_ok = [round(float(p), 6) for p in phi0] == g["phi0"]
        if not (e_ok and p_ok):
            s0_ok = False
            s0_fail.append((s, e_ok, p_ok))
    orig = {}
    for r in raw["runs"]:
        c = r["condition"]
        key = (r["seed"], "control", None) if c == "control" else (r["seed"], "noise_gate", float(c.split("_")[1]))
        orig[key] = r["final_R"]
    cmp_rows = []
    maxdiff = 0.0
    mine = {}
    for r in rows:
        key = (r["seed"], r["condition"], r["delta"])
        o = orig[key]
        dd = abs(r["final_R"] - o)
        maxdiff = max(maxdiff, dd)
        mine[key] = r
        cmp_rows.append([r["seed"], r["condition"], fmt(r["delta"]), repr(r["final_R"]), repr(o), repr(dd)])
    with open(HERE / "results_sanity_compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seed", "condition", "delta", "final_R_A", "final_R_orig", "abs_diff"])
        w.writerows(cmp_rows)
    ref = {None: 0.95270, 0.05: 0.50127, 0.1: 0.65627, 0.2: 0.74984, 0.4: 0.72547, 0.8: 0.78855, 1.6: 0.82055}
    means = {}
    omeans = {}
    for dl in [None] + DELTAS:
        cond = "control" if dl is None else "noise_gate"
        means[dl] = float(np.mean([mine[(s, cond, dl)]["final_R"] for s in range(24)]))
        omeans[dl] = float(np.mean([orig[(s, cond, dl)] for s in range(24)]))
    s1 = abs(means[None] - ref[None]) <= 0.005
    s2_each = {dl: abs(means[dl] - ref[dl]) <= 0.005 for dl in DELTAS}
    # margin sign convention: PREREG writes "control mean minus delta mean" in [-0.1691,-0.1591];
    # control - gate is +0.1641; the reference margin is gate - control = -0.1641. Evaluate as gate-control.
    g08 = means[0.8] - means[None]
    g16 = means[1.6] - means[None]
    s2 = all(s2_each.values()) and (-0.1691 <= g08 <= -0.1591) and (-0.1371 <= g16 <= -0.1271)
    s3 = {}
    for dl in DELTAS:
        ps = [mine[(s, "noise_gate", dl)]["mean_absdiff_pass"] for s in range(24)]
        fs = [mine[(s, "noise_gate", dl)]["mean_absdiff_fail"] for s in range(24)]
        ps = [x for x in ps if x is not None]; fs = [x for x in fs if x is not None]
        s3[str(dl)] = {"mean_absdiff_pass": float(np.mean(ps)) if ps else None,
                       "mean_absdiff_fail": float(np.mean(fs)) if fs else None,
                       "n_pass_runs": len(ps), "n_fail_runs": len(fs)}
    out = {"S0": s0_ok, "S0_failures": s0_fail, "S1": s1, "S2": s2, "S2_each": {str(k): v for k, v in s2_each.items()},
           "means_A": {str(k): v for k, v in means.items()}, "means_orig_recomputed": {str(k): v for k, v in omeans.items()},
           "ref": {str(k): v for k, v in ref.items()},
           "margin_gate08_minus_control": g08, "margin_gate16_minus_control": g16,
           "max_per_run_diff": maxdiff, "S3": s3}
    (HERE / "sanity.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ["S0", "S1", "S2", "max_per_run_diff", "margin_gate08_minus_control", "margin_gate16_minus_control"]}))


NEW = [("control", None), ("open", None)] + [(c, dl) for c in ("B", "B_fixed", "C") for dl in DELTAS]


def stage_sel():
    jobs = []
    for s in range(32):
        for c, dl in NEW:
            if c == "control" and s < 24:
                continue  # shared with SANITY control
            jobs.append(("SEL", s, c, dl, 0, T_STD))
    rows = run_pool(jobs, "sel")
    # add shared control rows from sanity
    with open(HERE / "sanity_runs.csv") as f:
        for r in csv.DictReader(f):
            if r["condition"] == "control":
                rows.append(parse_row(r, "SEL"))
    order = {"control": 0, "open": 1, "B": 3, "B_fixed": 4, "C": 5}
    rows.sort(key=lambda r: (r["seed"], order[r["condition"]], r["delta"] or 0.0))
    write_rows(HERE / "sel_runs.csv", rows)
    ds = {}
    for V in ("B", "B_fixed", "C"):
        best, bestd = None, None
        for dl in DELTAS:
            m = float(np.mean([r["R_last10"] for r in sorted(rows, key=lambda r: r["seed"]) if r["condition"] == V and r["delta"] == dl]))
            if best is None or m > best:
                best, bestd = m, dl
        ds[V] = bestd
    (HERE / "delta_star.json").write_text(json.dumps(ds))
    print("delta_star", ds)


def parse_row(r, newset=None):
    def f(x, typ=float):
        return None if x == "" else typ(x)
    return {"set": newset or r["set"], "seed": int(r["seed"]), "T": int(r["T"]), "condition": r["condition"],
            "delta": f(r["delta"]), "ci": int(r["ci"]), "final_R": f(r["final_R"]), "R_last10": f(r["R_last10"]),
            "time_to_09": f(r["time_to_09"], int), "largest_component_frac": f(r["largest_component_frac"]),
            "pass_rate": f(r["pass_rate"]), "mean_absdiff_pass": f(r["mean_absdiff_pass"]),
            "mean_absdiff_fail": f(r["mean_absdiff_fail"])}


def stage_conf_long():
    ds = json.loads((HERE / "delta_star.json").read_text())
    jobs = []
    for s in range(100, 164):
        for c, dl in NEW:
            jobs.append(("CONF", s, c, dl, 0, T_STD))
    if os.environ.get("SKIP_LONG") != "1":
        for s in range(100, 132):
            for c, dl in [("control", None), ("open", None), ("B", ds["B"]), ("C", ds["C"])]:
                jobs.append(("LONG", s, c, dl, 0, T_LONG))
        jobs.sort(key=lambda j: -j[5])  # long jobs first for load balance
    rows = run_pool(jobs, "conf_long")
    allrows = []
    for fn in ("sanity_runs.csv", "sel_runs.csv"):
        with open(HERE / fn) as f:
            allrows += [parse_row(r) for r in csv.DictReader(f)]
    setord = {"SANITY": 0, "SEL": 1, "CONF": 2, "LONG": 3}
    order = {"control": 0, "open": 1, "noise_gate": 2, "B": 3, "B_fixed": 4, "C": 5}
    allrows += rows
    allrows.sort(key=lambda r: (setord[r["set"]], r["seed"], order[r["condition"]], r["delta"] or 0.0))
    write_rows(HERE / "results.csv", allrows)
    print("results.csv rows:", len(allrows))


def stage_s4():
    a = run_job(("CONF", 100, "control", None, 0, T_STD))
    b = run_job(("CONF", 100, "control", None, 0, T_STD))
    ok = a["R_last10"] == b["R_last10"] and a["final_R"] == b["final_R"]
    (HERE / "s4.json").write_text(json.dumps({"S4": ok, "R_last10_1": a["R_last10"], "R_last10_2": b["R_last10"]}))
    print("S4", ok)


if __name__ == "__main__":
    {"sanity": stage_sanity, "sel": stage_sel, "conf_long": stage_conf_long, "s4": stage_s4}[sys.argv[1]]()
