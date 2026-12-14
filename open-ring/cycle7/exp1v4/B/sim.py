"""Exp 1 v4 implementer B -- model core (SPEC s1-s3). Written from SPEC; copied verbatim from ORIG only:
circ_diff (ORIG:23-26), random_regular_graph (ORIG:29-47), graph/phi0 construction (ORIG:148-150, phi0 -> Python float)."""
import math, time
import numpy as np

N = 200
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
TWO_PI = 2.0 * math.pi
T_CAP = 300000
G4 = [1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0]
ORIG_DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
TUNE = list(range(3000, 3064))
CONF = list(range(4000, 4256))
CONF64 = list(range(4000, 4064))
REF_SEEDS = list(range(2000, 2016))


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


_GCACHE = {}


def graph_phi0(seed):
    if seed not in _GCACHE:
        grng = np.random.default_rng(7919 * seed + 13)
        edges = random_regular_graph(N, 4, grng)
        phi0 = [float(x) for x in grng.uniform(0, TWO_PI, size=N)]
        if len(_GCACHE) > 64:
            _GCACHE.clear()
        _GCACHE[seed] = (edges, phi0)
    return _GCACHE[seed]


def draw_streams(seed, ci, L, E=400):
    rng = np.random.default_rng(1000003 * seed + 101 * ci + 7)
    edge_idx = rng.integers(0, E, size=L)
    flip = rng.integers(0, 2, size=L)
    z = rng.standard_normal(size=(L, 2))
    return edge_idx.tolist(), flip.tolist(), z[:, 0].tolist(), z[:, 1].tolist()


def null_u(seed, L):
    return np.random.default_rng(9000011 * seed + 17).random(size=L).tolist()


CONTROL, OPEN, BGATE, BFIXED, NOISEGATE, NULL = range(6)
MODE = {"control": CONTROL, "open": OPEN, "B": BGATE, "B_fixed": BFIXED,
        "noise_gate": NOISEGATE, "N_B": NULL, "N_Bf": NULL}


def run(edges, phi0, streams, condition, delta, L, early_stop=False, p_blocks=None, u=None):
    """One run. Returns dict of metrics (SPEC s2/s3) plus 'fails' (step indices of failed attempts)."""
    mode = MODE[condition]
    eidx, flip, z0, z1 = streams
    cos = math.cos; sin = math.sin; atan2 = math.atan2; hypot = math.hypot
    n = len(phi0)
    E = len(edges)
    phi = list(phi0)
    sx = sum(cos(x) for x in phi0)
    sy = sum(sin(x) for x in phi0)
    R_init = hypot(sx, sy) / n
    tau09 = 0 if R_init >= 0.9 else None
    tau099 = 0 if R_init >= 0.99 else None
    sigma = [SIGMA0] * (2 * E)
    Rs = []
    app = Rs.append
    n_pass = 0
    n_fail = 0
    s_pass = 0.0
    s_fail = 0.0
    fails = []
    steps_run = L
    if early_stop and tau099 == 0:
        steps_run = 0
        L_loop = 0
    else:
        L_loop = L
    for t in range(L_loop):
        e = eidx[t]
        uu, vv = edges[e]
        f = flip[t]
        if f:
            i = vv; j = uu
        else:
            i = uu; j = vv
        d = 2 * e + (1 if f else 0)
        pi_ = phi[i]
        pj = phi[j]
        if mode == CONTROL:
            obs_j = pj + 0.6 * z0[t]
            obs_i = pi_ + 0.6 * z1[t]
            ni = pi_ + ALPHA * circ_diff(obs_j, pi_)
            nj = pj + ALPHA * circ_diff(obs_i, pj)
            move = True
        else:
            ad = abs(circ_diff(pi_, pj))
            if mode == OPEN:
                ok = True
            elif mode == BGATE:
                rep = pj + sigma[d] * z0[t]
                ok = abs(circ_diff(rep, pi_)) <= delta
                if ok:
                    sigma[d] = max(SIGMA_MIN, 0.9 * sigma[d])
                else:
                    sigma[d] = max(SIGMA_MIN, 0.92 * sigma[d])
            elif mode == BFIXED:
                rep = pj + 0.6 * z0[t]
                ok = abs(circ_diff(rep, pi_)) <= delta
            elif mode == NOISEGATE:
                err = circ_diff(z0[t] * sigma[d], 0.0)
                ok = abs(err) <= delta
                if ok:
                    sigma[d] = max(SIGMA_MIN, 0.9 * sigma[d])
                else:
                    sigma[d] = max(SIGMA_MIN, 0.92 * sigma[d])
            else:  # NULL
                ok = u[t] < p_blocks[t // 1000]
            if ok:
                n_pass += 1
                s_pass += ad
                m = atan2(sin(pi_) + sin(pj), cos(pi_) + cos(pj))
                ni = pi_ + ALPHA * circ_diff(m, pi_)
                nj = pj + ALPHA * circ_diff(m, pj)
                move = True
            else:
                n_fail += 1
                s_fail += ad
                fails.append(t)
                move = False
        if move:
            sx += cos(ni) - cos(pi_)
            sy += sin(ni) - sin(pi_)
            phi[i] = ni % TWO_PI
            sx += cos(nj) - cos(pj)
            sy += sin(nj) - sin(pj)
            phi[j] = nj % TWO_PI
        R = hypot(sx, sy) / n
        app(R)
        if tau09 is None and R >= 0.9:
            tau09 = t + 1
        if tau099 is None and R >= 0.99:
            tau099 = t + 1
            if early_stop:
                steps_run = t + 1
                break
    full = (steps_run == L)
    res = {"steps_run": steps_run, "tau_090": tau09, "tau_099": tau099,
           "cens_099": 1 if tau099 is None else 0, "R_init": R_init}
    if full:
        w = L // 10
        res["final_R"] = Rs[L - 1]
        res["R_last10"] = math.fsum(Rs[L - w:L]) / w
        res["R_prev10"] = math.fsum(Rs[L - 2 * w:L - w]) / w
        res["R_w30k"] = math.fsum(Rs[27000:30000]) / 3000
    else:
        res["final_R"] = res["R_last10"] = res["R_prev10"] = res["R_w30k"] = None
    if mode == CONTROL:
        res.update(n_pass=None, n_fail=None, pass_rate=None, mean_absdiff_pass=None, mean_absdiff_fail=None)
    else:
        res.update(n_pass=n_pass, n_fail=n_fail,
                   pass_rate=(n_pass / steps_run) if steps_run > 0 else None,
                   mean_absdiff_pass=(s_pass / n_pass) if n_pass > 0 else None,
                   mean_absdiff_fail=(s_fail / n_fail) if n_fail > 0 else None)
    res["fails"] = fails
    return res


def blocks_from_fails(fails, L):
    cnt = [0] * (L // 1000)
    for t in fails:
        cnt[t // 1000] += 1
    return [(1000 - c) / 1000 for c in cnt]


def make_row(setname, seed, L, condition, delta, ci, early_stop, res):
    row = {"set": setname, "seed": seed, "L": L, "condition": condition,
           "delta": "" if delta is None else repr(float(delta)), "ci": ci,
           "early_stop": 1 if early_stop else 0}
    for k in ["steps_run", "tau_090", "tau_099", "cens_099", "final_R", "R_last10", "R_prev10", "R_w30k",
              "n_pass", "n_fail", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"]:
        row[k] = res[k]
    return row


def run_job(job):
    """job: dict(set, seed, L, kind in {single, pair, pinull}, condition, delta, ci, early_stop, write).
    pair: gate (condition) full length, then null N_B / N_Bf with p from the gate run. pinull: N_B with p=1.0."""
    c0 = time.process_time()
    seed, L = job["seed"], job["L"]
    edges, phi0 = graph_phi0(seed)
    streams = draw_streams(seed, job.get("ci", 0), L, len(edges))
    rows = []
    steps = 0
    kind = job["kind"]
    cond, delta, es = job["condition"], job["delta"], job.get("early_stop", False)
    if kind == "single":
        r = run(edges, phi0, streams, cond, delta, L, early_stop=es)
        rows.append(make_row(job["set"], seed, L, cond, delta, job.get("ci", 0), es, r))
        steps += r["steps_run"]
    elif kind == "pair":
        r = run(edges, phi0, streams, cond, delta, L, early_stop=False)
        rows.append(make_row(job["set"], seed, L, cond, delta, 0, False, r))
        steps += r["steps_run"]
        p = blocks_from_fails(r["fails"], L)
        u = null_u(seed, L)
        ncond = "N_B" if cond == "B" else "N_Bf"
        r2 = run(edges, phi0, streams, ncond, delta, L, early_stop=False, p_blocks=p, u=u)
        rows.append(make_row(job["set"], seed, L, ncond, delta, 0, False, r2))
        steps += r2["steps_run"]
    elif kind == "pinull":
        p = [1.0] * (L // 1000)
        u = null_u(seed, L)
        r = run(edges, phi0, streams, "N_B", delta, L, early_stop=False, p_blocks=p, u=u)
        rows.append(make_row(job["set"], seed, L, "N_B", delta, 0, False, r))
        steps += r["steps_run"]
    else:
        raise ValueError(kind)
    return {"job": job, "rows": rows, "cpu": time.process_time() - c0, "steps": steps}


def run_pool(jobs, nproc=4):
    import multiprocessing as mp
    t0 = time.time()
    out = []
    with mp.get_context("fork").Pool(nproc) as pool:
        for k, r in enumerate(pool.imap_unordered(run_job, jobs, chunksize=1)):
            out.append(r)
            if (k + 1) % 100 == 0 or k + 1 == len(jobs):
                print(f"  jobs done {k + 1}/{len(jobs)}  wall {time.time() - t0:.0f}s", flush=True)
    return out, time.time() - t0
