"""v5 DESIGNER copy of v4 implementer A's sim.py (cycle7/exp1v4/A/sim.py), extended to record tau at THRESH. Designer scratch only."""
import math
import time

import numpy as np

N = 200
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
TWO_PI = 2.0 * math.pi
T_CAP = 300000
G4 = [1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0]
ORIG_DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]


# --- copied verbatim from ORIG:23-26 ---
def circ_diff(a, b):
    """a - b wrapped to [-pi, pi]."""
    d = (a - b) % TWO_PI
    return d - TWO_PI if d > math.pi else d


# --- copied verbatim from ORIG:29-47 ---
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
    # ORIG:148-150, phi0 converted to Python float (SPEC s1)
    grng = np.random.default_rng(7919 * seed + 13)
    edges = random_regular_graph(N, 4, grng)
    phi0 = [float(x) for x in grng.uniform(0, TWO_PI, size=N)]
    return edges, phi0


KIND = {"control": 0, "open": 1, "B": 2, "B_fixed": 3, "noise_gate": 4, "null": 5}


def simulate(edges, phi0, kind, delta, L, dyn_seed, early_stop=False,
             null_p=None, null_seed=None, record_blocks=False):
    """One run. kind in KIND. Returns dict with raw metrics.
    record_blocks: count passes per 1000-step block (for building a null's p)."""
    k = KIND[kind]
    E = len(edges)
    rng = np.random.default_rng(dyn_seed)
    edge_idx = rng.integers(0, E, size=L).tolist()
    flip = rng.integers(0, 2, size=L).tolist()
    z = rng.standard_normal(size=(L, 2))
    z0 = z[:, 0].tolist()
    z1 = z[:, 1].tolist()
    u = None
    if k == 5:
        u = np.random.default_rng(null_seed).random(size=L).tolist()
    phi = list(phi0)
    sx = sum(math.cos(x) for x in phi0)
    sy = sum(math.sin(x) for x in phi0)
    cos = math.cos
    sin = math.sin
    atan2 = math.atan2
    hypot = math.hypot
    sigma = [SIGMA0] * (2 * E)
    R_init = hypot(sx, sy) / N
    tau90 = 0 if R_init >= 0.9 else None
    tau99 = 0 if R_init >= 0.99 else None
    TH = [0.5, 0.8, 0.95, 0.995]
    tauX = [0 if R_init >= c else None for c in TH]
    Rs = []
    n_pass = 0
    n_fail = 0
    sum_pass = 0.0
    sum_fail = 0.0
    blocks = [0] * (L // 1000) if record_blocks else None
    stop_now = early_stop and tau99 is not None  # R_init >= 0.99: zero steps
    t = -1
    if not stop_now:
        for t in range(L):
            e = edge_idx[t]
            uu, vv = edges[e]
            ft = flip[t]
            if ft:
                i, j = vv, uu
            else:
                i, j = uu, vv
            d = 2 * e + (1 if ft else 0)
            pi_ = phi[i]
            pj_ = phi[j]
            if k == 0:  # control
                obs_j = pj_ + 0.6 * z0[t]
                obs_i = pi_ + 0.6 * z1[t]
                new_i = pi_ + 0.3 * circ_diff(obs_j, pi_)
                new_j = pj_ + 0.3 * circ_diff(obs_i, pj_)
                sx += cos(new_i) - cos(phi[i])
                sy += sin(new_i) - sin(phi[i])
                phi[i] = new_i % TWO_PI
                sx += cos(new_j) - cos(phi[j])
                sy += sin(new_j) - sin(phi[j])
                phi[j] = new_j % TWO_PI
            else:
                if k == 1:
                    passed = True
                elif k == 2:
                    rep = pj_ + sigma[d] * z0[t]
                    err = circ_diff(rep, pi_)
                    passed = abs(err) <= delta
                elif k == 3:
                    rep = pj_ + 0.6 * z0[t]
                    err = circ_diff(rep, pi_)
                    passed = abs(err) <= delta
                elif k == 4:
                    err = circ_diff(z0[t] * sigma[d], 0.0)
                    passed = abs(err) <= delta
                else:
                    passed = u[t] < null_p[t // 1000]
                ad = abs(circ_diff(pi_, pj_))
                if passed:
                    n_pass += 1
                    sum_pass += ad
                    if blocks is not None:
                        blocks[t // 1000] += 1
                    m = atan2(sin(pi_) + sin(pj_), cos(pi_) + cos(pj_))
                    new_i = pi_ + 0.3 * circ_diff(m, pi_)
                    new_j = pj_ + 0.3 * circ_diff(m, pj_)
                    sx += cos(new_i) - cos(phi[i])
                    sy += sin(new_i) - sin(phi[i])
                    phi[i] = new_i % TWO_PI
                    sx += cos(new_j) - cos(phi[j])
                    sy += sin(new_j) - sin(phi[j])
                    phi[j] = new_j % TWO_PI
                    if k == 2 or k == 4:
                        sigma[d] = max(SIGMA_MIN, 0.9 * sigma[d])
                else:
                    n_fail += 1
                    sum_fail += ad
                    if k == 2 or k == 4:
                        sigma[d] = max(SIGMA_MIN, 0.92 * sigma[d])
            R = hypot(sx, sy) / N
            Rs.append(R)
            for q in range(4):
                if tauX[q] is None and R >= TH[q]:
                    tauX[q] = t + 1
            if tau90 is None and R >= 0.9:
                tau90 = t + 1
            if tau99 is None and R >= 0.99:
                tau99 = t + 1
                if early_stop:
                    break
    steps_run = len(Rs)
    full = steps_run == L
    out = {"L": L, "early_stop": 1 if early_stop else 0, "steps_run": steps_run,
           "tau_090": tau90, "tau_099": tau99, "cens_099": 1 if tau99 is None else 0,
           "R_init": R_init, "tau_050": tauX[0], "tau_080": tauX[1], "tau_095": tauX[2], "tau_0995": tauX[3]}
    if full:
        w = L // 10
        out["final_R"] = Rs[L - 1]
        out["R_last10"] = math.fsum(Rs[L - w:L]) / w
        out["R_prev10"] = math.fsum(Rs[L - 2 * w:L - w]) / w
        out["R_w30k"] = math.fsum(Rs[27000:30000]) / 3000
    else:
        out["final_R"] = out["R_last10"] = out["R_prev10"] = out["R_w30k"] = None
    if k == 0:
        out.update(n_pass=None, n_fail=None, pass_rate=None,
                   mean_absdiff_pass=None, mean_absdiff_fail=None)
    else:
        out.update(n_pass=n_pass, n_fail=n_fail,
                   pass_rate=(n_pass / steps_run) if steps_run > 0 else None,
                   mean_absdiff_pass=(sum_pass / n_pass) if n_pass > 0 else None,
                   mean_absdiff_fail=(sum_fail / n_fail) if n_fail > 0 else None)
    if record_blocks:
        out["_blocks"] = blocks
    return out


def dyn_seed(s, ci=0):
    return 1000003 * s + 101 * ci + 7


def null_seed(s):
    return 9000011 * s + 17


def run_cells(task):
    """task = (set, seed, L, early_stop, cells). cells: list of (cond, delta, ci).
    cond 'Bjob'/'Bfjob' -> gate run then matched null (two rows).
    cond 'N_B_pi' -> S-PI null with p = 1.0 everywhere.
    Returns (rows, cpu_seconds, steps)."""
    setname, seed, L, early_stop, cells = task
    t0 = time.process_time()
    edges, phi0 = graph_and_phi0(seed)
    rows = []
    steps = 0

    def mk(cond, delta, ci, res):
        r = {"set": setname, "seed": seed, "condition": cond,
             "delta": None if delta is None else delta, "ci": ci}
        r.update(res)
        r.pop("_blocks", None)
        return r

    for cond, delta, ci in cells:
        if cond in ("Bjob", "Bfjob"):
            gk = "B" if cond == "Bjob" else "B_fixed"
            nk = "N_B" if cond == "Bjob" else "N_Bf"
            g = simulate(edges, phi0, gk, delta, L, dyn_seed(seed, 0), False, record_blocks=True)
            p = [b / 1000 for b in g["_blocks"]]
            rows.append(mk(gk, delta, 0, g))
            nres = simulate(edges, phi0, "null", delta, L, dyn_seed(seed, 0), False,
                            null_p=p, null_seed=null_seed(seed))
            rows.append(mk(nk, delta, 0, nres))
            steps += g["steps_run"] + nres["steps_run"]
        elif cond == "N_B_pi":
            p = [1.0] * (L // 1000)
            nres = simulate(edges, phi0, "null", math.pi, L, dyn_seed(seed, 0), False,
                            null_p=p, null_seed=null_seed(seed))
            rows.append(mk("N_B", math.pi, 0, nres))
            steps += nres["steps_run"]
        else:
            res = simulate(edges, phi0, cond, delta, L, dyn_seed(seed, ci), early_stop)
            rows.append(mk(cond, delta, ci, res))
            steps += res["steps_run"]
    return rows, time.process_time() - t0, steps
