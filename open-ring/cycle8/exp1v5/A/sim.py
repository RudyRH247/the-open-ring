"""Exp1 v5 implementer A: model (SPEC s1-s3). Helpers circ_diff / random_regular_graph copied verbatim from ORIG:23-47."""
import math, time
import numpy as np

N = 200
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
TWO_PI = 2.0 * math.pi
C_LIST = [0.5, 0.8, 0.9, 0.95, 0.99, 0.995]
TAU_NAMES = ["tau_050", "tau_080", "tau_090", "tau_095", "tau_099", "tau_0995"]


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


def graph_and_phi0(seed):
    grng = np.random.default_rng(7919 * seed + 13)
    edges = random_regular_graph(N, 4, grng)
    phi0 = [float(x) for x in grng.uniform(0, TWO_PI, size=N)]
    return edges, phi0


def dyn_arrays(seed, L, E):
    rng = np.random.default_rng(1000003 * seed + 7)
    edge_idx = rng.integers(0, E, size=L)
    flip = rng.integers(0, 2, size=L)
    z = rng.standard_normal(size=(L, 2))
    return edge_idx.tolist(), flip.tolist(), z[:, 0].tolist(), z[:, 1].tolist()


def null_u(seed, L):
    return np.random.default_rng(9000011 * seed + 17).random(size=L).tolist()


# modes
CONTROL, OPEN, GATE_B, GATE_BF, NULL = 0, 1, 2, 3, 4


def run(mode, edges, phi0, arrays, L, delta=None, pblocks=None, u=None):
    """Return dict with R list derived metrics, pass stats, and per-block pass counts (gates)."""
    ei, fl, z0, z1 = arrays
    E = len(edges)
    eu = [a for a, b in edges]
    ev = [b for a, b in edges]
    phi = list(phi0)
    sx = sum(math.cos(x) for x in phi0)
    sy = sum(math.sin(x) for x in phi0)
    cos = math.cos; sin = math.sin; atan2 = math.atan2; hypot = math.hypot
    PI = math.pi; TP = TWO_PI
    Nf = N
    R_init = hypot(sx, sy) / Nf
    taus = [None] * 6
    ci = 0
    while ci < 6 and R_init >= C_LIST[ci]:
        taus[ci] = 0
        ci += 1
    cnext = C_LIST[ci] if ci < 6 else 9.0
    Rs = [0.0] * L
    sigma = [SIGMA0] * (2 * E)
    n_pass = 0
    n_fail = 0
    sum_p = 0.0
    sum_f = 0.0
    nblocks = L // 1000
    pc = [0] * nblocks
    if mode == NULL:
        pexp = []
        for b in range(nblocks):
            pexp.extend([pblocks[b]] * 1000)
    for t in range(L):
        e = ei[t]
        if fl[t]:
            i = ev[e]; j = eu[e]; d = 2 * e + 1
        else:
            i = eu[e]; j = ev[e]; d = 2 * e
        pi_ = phi[i]
        pj = phi[j]
        if mode == CONTROL:
            obs_j = pj + 0.6 * z0[t]
            obs_i = pi_ + 0.6 * z1[t]
            dd = (obs_j - pi_) % TP
            if dd > PI:
                dd = dd - TP
            ni = pi_ + 0.3 * dd
            dd = (obs_i - pj) % TP
            if dd > PI:
                dd = dd - TP
            nj = pj + 0.3 * dd
            sx += cos(ni) - cos(pi_)
            sy += sin(ni) - sin(pi_)
            phi[i] = ni % TP
            sx += cos(nj) - cos(pj)
            sy += sin(nj) - sin(pj)
            phi[j] = nj % TP
        else:
            if mode == OPEN:
                ok = True
            elif mode == GATE_B:
                rep = pj + sigma[d] * z0[t]
                err = (rep - pi_) % TP
                if err > PI:
                    err = err - TP
                ok = abs(err) <= delta
            elif mode == GATE_BF:
                rep = pj + 0.6 * z0[t]
                err = (rep - pi_) % TP
                if err > PI:
                    err = err - TP
                ok = abs(err) <= delta
            else:
                ok = u[t] < pexp[t]
            ad = (pi_ - pj) % TP
            if ad > PI:
                ad = ad - TP
            ad = abs(ad)
            if ok:
                n_pass += 1
                sum_p += ad
                pc[t // 1000] += 1
                m = atan2(sin(pi_) + sin(pj), cos(pi_) + cos(pj))
                dd = (m - pi_) % TP
                if dd > PI:
                    dd = dd - TP
                ni = pi_ + 0.3 * dd
                dd = (m - pj) % TP
                if dd > PI:
                    dd = dd - TP
                nj = pj + 0.3 * dd
                sx += cos(ni) - cos(pi_)
                sy += sin(ni) - sin(pi_)
                phi[i] = ni % TP
                sx += cos(nj) - cos(pj)
                sy += sin(nj) - sin(pj)
                phi[j] = nj % TP
                if mode == GATE_B:
                    s = 0.9 * sigma[d]
                    sigma[d] = s if s > SIGMA_MIN else SIGMA_MIN
            else:
                n_fail += 1
                sum_f += ad
                if mode == GATE_B:
                    s = 0.92 * sigma[d]
                    sigma[d] = s if s > SIGMA_MIN else SIGMA_MIN
        R = hypot(sx, sy) / Nf
        Rs[t] = R
        if R >= cnext:
            while ci < 6 and R >= C_LIST[ci]:
                taus[ci] = t + 1
                ci += 1
            cnext = C_LIST[ci] if ci < 6 else 9.0
    w = L // 10
    out = {
        "taus": taus,
        "final_R": Rs[L - 1],
        "R_last10": math.fsum(Rs[L - w:L]) / w,
        "R_prev10": math.fsum(Rs[L - 2 * w:L - w]) / w,
        "R_w30k": math.fsum(Rs[27000:30000]) / 3000,
    }
    if mode == CONTROL:
        out.update(n_pass=None, n_fail=None, pass_rate=None, map=None, maf=None)
    else:
        out.update(n_pass=n_pass, n_fail=n_fail, pass_rate=n_pass / L,
                   map=(sum_p / n_pass) if n_pass > 0 else None,
                   maf=(sum_f / n_fail) if n_fail > 0 else None)
        if mode == OPEN:
            out["maf"] = None
    out["pc"] = pc
    return out


def make_row(set_, seed, L, cond, delta, r):
    row = {"set": set_, "seed": seed, "L": L, "condition": cond,
           "delta": delta, "steps_run": L}
    for nm, tv in zip(TAU_NAMES, r["taus"]):
        row[nm] = tv
    row["cens_099"] = 1 if r["taus"][4] is None else 0
    row["cens_0995"] = 1 if r["taus"][5] is None else 0
    for k in ("final_R", "R_last10", "R_prev10", "R_w30k", "n_pass", "n_fail", "pass_rate"):
        row[k] = r[k]
    row["mean_absdiff_pass"] = r["map"]
    row["mean_absdiff_fail"] = r["maf"]
    return row


def do_job(job):
    """job = (set, seed, L, kind, delta). kind in control, open, B, B_fixed, N_B_pi.
    B / B_fixed jobs also run the matched null. Returns (rows, cpu_seconds, steps)."""
    set_, seed, L, kind, delta = job
    t0 = time.process_time()
    edges, phi0 = graph_and_phi0(seed)
    arrays = dyn_arrays(seed, L, len(edges))
    rows = []
    steps = 0
    if kind == "control":
        rows.append(make_row(set_, seed, L, "control", None, run(CONTROL, edges, phi0, arrays, L))); steps += L
    elif kind == "open":
        rows.append(make_row(set_, seed, L, "open", None, run(OPEN, edges, phi0, arrays, L))); steps += L
    elif kind == "N_B_pi":
        u = null_u(seed, L)
        r = run(NULL, edges, phi0, arrays, L, pblocks=[1.0] * (L // 1000), u=u)
        rows.append(make_row(set_, seed, L, "N_B", delta, r)); steps += L
    elif kind in ("B", "B_fixed", "B_only", "B_fixed_only"):
        base = kind.replace("_only", "")
        mode = GATE_B if base == "B" else GATE_BF
        g = run(mode, edges, phi0, arrays, L, delta=delta)
        rows.append(make_row(set_, seed, L, base, delta, g)); steps += L
        if not kind.endswith("_only"):
            p = [c / 1000 for c in g["pc"]]
            u = null_u(seed, L)
            nr = run(NULL, edges, phi0, arrays, L, pblocks=p, u=u)
            rows.append(make_row(set_, seed, L, "N_B" if base == "B" else "N_Bf", delta, nr)); steps += L
    else:
        raise ValueError(kind)
    return rows, time.process_time() - t0, steps


COLS = ["set", "seed", "L", "condition", "delta", "steps_run", "tau_050", "tau_080", "tau_090",
        "tau_095", "tau_099", "tau_0995", "cens_099", "cens_0995", "final_R", "R_last10", "R_prev10",
        "R_w30k", "n_pass", "n_fail", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"]


def fmt(v):
    if v is None:
        return ""
    if isinstance(v, float):
        return repr(v)
    return str(v)


def sort_key(row):
    so = {"SANITY": 0, "REF": 1, "CONF": 2}[row["set"]]
    dk = (0, 0.0) if row["delta"] is None else (1, row["delta"])
    return (so, row["seed"], row["condition"], dk)
