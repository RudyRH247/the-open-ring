"""Exp1 v5 implementer B: simulator (SPEC s1-s3). Own code; circ_diff, random_regular_graph
and graph/phi0 construction copied verbatim from ORIG (allowed by SPEC s0.3)."""
import math
import time
import numpy as np

N = 200
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
TWO_PI = 2.0 * math.pi
PI = math.pi
C = [0.5, 0.8, 0.9, 0.95, 0.99, 0.995]
CNAMES = ["tau_050", "tau_080", "tau_090", "tau_095", "tau_099", "tau_0995"]
COLUMNS = ["set", "seed", "L", "condition", "delta", "steps_run", "tau_050", "tau_080", "tau_090",
           "tau_095", "tau_099", "tau_0995", "cens_099", "cens_0995", "final_R", "R_last10",
           "R_prev10", "R_w30k", "n_pass", "n_fail", "pass_rate", "mean_absdiff_pass",
           "mean_absdiff_fail"]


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


def dynamics(seed, L, edges):
    E = len(edges)
    rng = np.random.default_rng(1000003 * seed + 7)
    edge_idx = rng.integers(0, E, size=L)
    flip = rng.integers(0, 2, size=L)
    z = rng.standard_normal(size=(L, 2))
    ea = np.array(edges, dtype=np.int64)
    u = ea[edge_idx, 0]
    v = ea[edge_idx, 1]
    fl = flip != 0
    I = np.where(fl, v, u).tolist()
    J = np.where(fl, u, v).tolist()
    D = (2 * edge_idx + np.where(fl, 1, 0)).tolist()
    return I, J, D, z[:, 0].tolist(), z[:, 1].tolist()


def _init(phi0):
    sx = sum(math.cos(x) for x in phi0)
    sy = sum(math.sin(x) for x in phi0)
    phi = list(phi0)
    cphi = [math.cos(x) for x in phi]
    sphi = [math.sin(x) for x in phi]
    return phi, cphi, sphi, sx, sy


def run_control(phi0, dyn, L):
    I, J, D, z0, z1 = dyn
    phi, cphi, sphi, sx, sy = _init(phi0)
    R_init = math.hypot(sx, sy) / N
    R = [0.0] * L
    cos = math.cos; sin = math.sin; hypot = math.hypot
    TP = TWO_PI; P = PI
    for t in range(L):
        i = I[t]; j = J[t]
        pi_ = phi[i]; pj = phi[j]
        obs_j = pj + 0.6 * z0[t]
        obs_i = pi_ + 0.6 * z1[t]
        d1 = (obs_j - pi_) % TP
        if d1 > P:
            d1 = d1 - TP
        d2 = (obs_i - pj) % TP
        if d2 > P:
            d2 = d2 - TP
        ni = pi_ + 0.3 * d1
        nj = pj + 0.3 * d2
        c = cos(ni); s = sin(ni)
        sx += c - cphi[i]; sy += s - sphi[i]
        w = ni % TP
        if w != ni:
            c = cos(w); s = sin(w)
        phi[i] = w; cphi[i] = c; sphi[i] = s
        c = cos(nj); s = sin(nj)
        sx += c - cphi[j]; sy += s - sphi[j]
        w = nj % TP
        if w != nj:
            c = cos(w); s = sin(w)
        phi[j] = w; cphi[j] = c; sphi[j] = s
        R[t] = hypot(sx, sy) / N
    return R_init, R, None


def run_mask(phi0, dyn, L, mask):
    """open (mask None: always pass) or null (pass iff mask[t])."""
    I, J, D, z0, z1 = dyn
    phi, cphi, sphi, sx, sy = _init(phi0)
    R_init = math.hypot(sx, sy) / N
    R = [0.0] * L
    cos = math.cos; sin = math.sin; hypot = math.hypot; atan2 = math.atan2
    TP = TWO_PI; P = PI
    n_pass = 0; n_fail = 0; ap = 0.0; af = 0.0
    r = hypot(sx, sy) / N
    for t in range(L):
        i = I[t]; j = J[t]
        pi_ = phi[i]; pj = phi[j]
        dd = (pi_ - pj) % TP
        if dd > P:
            dd = dd - TP
        if mask is None or mask[t]:
            n_pass += 1
            ap += abs(dd)
            si = sphi[i]; sj = sphi[j]
            m = atan2(si + sj, cphi[i] + cphi[j])
            d1 = (m - pi_) % TP
            if d1 > P:
                d1 = d1 - TP
            d2 = (m - pj) % TP
            if d2 > P:
                d2 = d2 - TP
            ni = pi_ + 0.3 * d1
            nj = pj + 0.3 * d2
            c = cos(ni); s = sin(ni)
            sx += c - cphi[i]; sy += s - sphi[i]
            w = ni % TP
            if w != ni:
                c = cos(w); s = sin(w)
            phi[i] = w; cphi[i] = c; sphi[i] = s
            c = cos(nj); s = sin(nj)
            sx += c - cphi[j]; sy += s - sphi[j]
            w = nj % TP
            if w != nj:
                c = cos(w); s = sin(w)
            phi[j] = w; cphi[j] = c; sphi[j] = s
            r = hypot(sx, sy) / N
        else:
            n_fail += 1
            af += abs(dd)
        R[t] = r
    return R_init, R, (n_pass, n_fail, ap, af, None)


def run_gate(phi0, dyn, L, delta, adaptive):
    I, J, D, z0, z1 = dyn
    phi, cphi, sphi, sx, sy = _init(phi0)
    R_init = math.hypot(sx, sy) / N
    R = [0.0] * L
    cos = math.cos; sin = math.sin; hypot = math.hypot; atan2 = math.atan2
    TP = TWO_PI; P = PI
    sigma = [0.6] * 800  # 2E entries, E = 400
    n_pass = 0; n_fail = 0; ap = 0.0; af = 0.0
    blk = [0] * (L // 1000)
    r = hypot(sx, sy) / N
    for t in range(L):
        i = I[t]; j = J[t]
        pi_ = phi[i]; pj = phi[j]
        if adaptive:
            dI = D[t]
            sg = sigma[dI]
            rep = pj + sg * z0[t]
        else:
            rep = pj + 0.6 * z0[t]
        err = (rep - pi_) % TP
        if err > P:
            err = err - TP
        dd = (pi_ - pj) % TP
        if dd > P:
            dd = dd - TP
        if abs(err) <= delta:
            n_pass += 1
            ap += abs(dd)
            blk[t // 1000] += 1
            si = sphi[i]; sj = sphi[j]
            m = atan2(si + sj, cphi[i] + cphi[j])
            d1 = (m - pi_) % TP
            if d1 > P:
                d1 = d1 - TP
            d2 = (m - pj) % TP
            if d2 > P:
                d2 = d2 - TP
            ni = pi_ + 0.3 * d1
            nj = pj + 0.3 * d2
            c = cos(ni); s = sin(ni)
            sx += c - cphi[i]; sy += s - sphi[i]
            w = ni % TP
            if w != ni:
                c = cos(w); s = sin(w)
            phi[i] = w; cphi[i] = c; sphi[i] = s
            c = cos(nj); s = sin(nj)
            sx += c - cphi[j]; sy += s - sphi[j]
            w = nj % TP
            if w != nj:
                c = cos(w); s = sin(w)
            phi[j] = w; cphi[j] = c; sphi[j] = s
            r = hypot(sx, sy) / N
            if adaptive:
                x = 0.9 * sg
                sigma[dI] = x if x > 0.02 else 0.02
        else:
            n_fail += 1
            af += abs(dd)
            if adaptive:
                x = 0.92 * sg
                sigma[dI] = x if x > 0.02 else 0.02
        R[t] = r
    return R_init, R, (n_pass, n_fail, ap, af, blk)


def summarize(setname, seed, L, cond, delta, R_init, R, ps, kind):
    Ra = np.array(R, dtype=np.float64)
    row = {"set": setname, "seed": seed, "L": L, "condition": cond,
           "delta": "" if delta is None else repr(float(delta)), "steps_run": L}
    for c, nm in zip(C, CNAMES):
        if R_init >= c:
            row[nm] = 0
        else:
            hit = Ra >= c
            if hit.any():
                row[nm] = int(np.argmax(hit)) + 1
            else:
                row[nm] = ""
    row["cens_099"] = 1 if row["tau_099"] == "" else 0
    row["cens_0995"] = 1 if row["tau_0995"] == "" else 0
    w = L // 10
    row["final_R"] = R[L - 1]
    row["R_last10"] = math.fsum(R[L - w:L]) / w
    row["R_prev10"] = math.fsum(R[L - 2 * w:L - w]) / w
    row["R_w30k"] = math.fsum(R[27000:30000]) / 3000
    if kind == "control":
        for k in ("n_pass", "n_fail", "pass_rate", "mean_absdiff_pass", "mean_absdiff_fail"):
            row[k] = ""
    else:
        n_pass, n_fail, ap, af, _ = ps
        row["n_pass"] = n_pass
        row["n_fail"] = n_fail
        row["pass_rate"] = n_pass / L
        row["mean_absdiff_pass"] = ap / n_pass if n_pass > 0 else ""
        row["mean_absdiff_fail"] = af / n_fail if n_fail > 0 else ""
    return row


def null_mask(seed, L, p_blocks):
    u = np.random.default_rng(9000011 * seed + 17).random(size=L)
    p = np.repeat(np.array(p_blocks, dtype=np.float64), 1000)
    return (u < p).tolist()


def run_job(job):
    """job = (set, seed, L, kind, delta). kind: control | open | B | B_fixed | SPI_NB.
    Returns (rows, cpu_seconds, steps)."""
    setname, seed, L, kind, delta = job
    t0 = time.process_time()
    edges, phi0 = graph_and_phi0(seed)
    assert len(edges) == 400
    dyn = dynamics(seed, L, edges)
    rows = []
    steps = 0
    if kind == "control":
        R_init, R, ps = run_control(phi0, dyn, L)
        rows.append(summarize(setname, seed, L, "control", None, R_init, R, ps, "control"))
        steps += L
    elif kind == "open":
        R_init, R, ps = run_mask(phi0, dyn, L, None)
        rows.append(summarize(setname, seed, L, "open", None, R_init, R, ps, "open"))
        steps += L
    elif kind == "SPI_NB":
        mask = null_mask(seed, L, [1.0] * (L // 1000))
        R_init, R, ps = run_mask(phi0, dyn, L, mask)
        rows.append(summarize(setname, seed, L, "N_B", delta, R_init, R, ps, "null"))
        steps += L
    elif kind in ("B", "B_fixed", "B_only", "B_fixed_only"):
        adaptive = kind in ("B", "B_only")
        gname = "B" if adaptive else "B_fixed"
        R_init, R, ps = run_gate(phi0, dyn, L, delta, adaptive)
        rows.append(summarize(setname, seed, L, gname, delta, R_init, R, ps, "gate"))
        steps += L
        if kind in ("B", "B_fixed"):
            blk = ps[4]
            p_blocks = [cnt / 1000 for cnt in blk]
            mask = null_mask(seed, L, p_blocks)
            del R
            R_init2, R2, ps2 = run_mask(phi0, dyn, L, mask)
            rows.append(summarize(setname, seed, L, "N_B" if adaptive else "N_Bf", delta,
                                  R_init2, R2, ps2, "null"))
            steps += L
    else:
        raise ValueError(kind)
    return rows, time.process_time() - t0, steps


def fmt(v):
    if v == "" or v is None:
        return ""
    if isinstance(v, float):
        return repr(v)
    return str(v)


def sort_key(row):
    so = {"SANITY": 0, "REF": 1, "CONF": 2}[row["set"]]
    d = row["delta"]
    return (so, int(row["seed"]), row["condition"], (0, 0.0) if d == "" else (1, float(d)))


def write_rows(path, rows):
    rows = sorted(rows, key=sort_key)
    with open(path, "w") as f:
        f.write(",".join(COLUMNS) + "\n")
        for r in rows:
            f.write(",".join(fmt(r[c]) for c in COLUMNS) + "\n")
