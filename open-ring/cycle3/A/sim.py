#!/usr/bin/env python3
"""Q-04 Observer Engine re-simulation (Producer A). Choices fixed in choices.md."""
import math, sys, json, time
import numpy as np
from multiprocessing import Pool
TWO_PI = 2*math.pi
PI = math.pi
N = 200

def wrap(x):
    return (x + PI) % TWO_PI - PI

def make_graph(rng):
    while True:
        stubs = np.repeat(np.arange(N), 4)
        rng.shuffle(stubs)
        pairs = stubs.reshape(-1, 2)
        ok = True
        seen = set()
        for a, b in pairs:
            a, b = int(a), int(b)
            if a == b: ok = False; break
            k = (min(a,b), max(a,b))
            if k in seen: ok = False; break
            seen.add(k)
        if not ok: continue
        edges = sorted(seen)
        adj = [[] for _ in range(N)]
        for a, b in edges:
            adj[a].append(b); adj[b].append(a)
        # connected?
        vis = {0}; st = [0]
        while st:
            u = st.pop()
            for w in adj[u]:
                if w not in vis: vis.add(w); st.append(w)
        if len(vis) == N:
            return edges, adj

def R_of(th):
    c = sum(math.cos(t) for t in th); s = sum(math.sin(t) for t in th)
    return math.hypot(c, s)/len(th)

def exact_component(th, edges, tol=1e-6):
    par = list(range(N))
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in edges:
        if abs(wrap(th[a]-th[b])) < tol:
            par[f(a)] = f(b)
    cnt = {}
    for i in range(N):
        r = f(i); cnt[r] = cnt.get(r, 0) + 1
    return max(cnt.values())/N

def run_seed(args):
    seed, T, sigma, deltas, kappa, q, gate_noisy_reconcile = args
    init = np.random.default_rng([seed, 1])
    edges, adj = make_graph(init)
    th0 = init.uniform(0, TWO_PI, N).tolist()
    m0 = {(i, j): float(init.uniform(0, TWO_PI)) for i in range(N) for j in adj[i]}
    dyn = np.random.default_rng([seed, 2])
    E = len(edges)
    eidx = dyn.integers(0, E, T).tolist()
    orient = dyn.integers(0, 2, T).tolist()
    eps = (dyn.normal(0, sigma, (T, 2))).tolist()
    seq = []
    for t in range(T):
        a, b = edges[eidx[t]]
        if orient[t]: a, b = b, a
        seq.append((a, b, eps[t][0], eps[t][1]))
    out = {"seed": seed}
    # control
    th = th0[:]
    for (i, j, e1, e2) in seq:
        oj = th[j] + e1; oi = th[i] + e2
        ti = th[i]; tj = th[j]
        th[i] = ti + kappa*wrap(oj - ti)
        th[j] = tj + kappa*wrap(oi - tj)
    out["control"] = {"R": R_of(th), "comp": exact_component(th, edges)}
    s2 = sigma*sigma
    for d in deltas:
        th = th0[:]
        m = dict(m0); v = {k: PI*PI for k in m0}
        npass = 0
        for (i, j, e1, e2) in seq:
            key = (i, j)
            vv = v[key] + q
            p = m[key]
            if abs(wrap(p - th[j])) <= d:
                v[key] = vv
                npass += 1
                if gate_noisy_reconcile:
                    oj = th[j] + e1; oi = th[i] + e2
                    ti = th[i]; tj = th[j]
                    th[i] = ti + kappa*wrap(oj - ti)
                    th[j] = tj + kappa*wrap(oi - tj)
                else:
                    dd = wrap(th[j] - th[i])
                    th[i] += kappa*dd
                    th[j] -= kappa*dd
            else:
                K = vv/(vv + s2)
                c = th[j] + e1
                m[key] = p + K*wrap(c - p)
                v[key] = (1-K)*vv
        out[str(d)] = {"R": R_of(th), "comp": exact_component(th, edges), "pass_frac": npass/T}
    return out

def main(tag, T, sigma, nseeds, deltas, kappa=0.5, q=0.01, noisy=False, outdir="."):
    t0 = time.time()
    with Pool(8) as p:
        res = p.map(run_seed, [(s, T, sigma, deltas, kappa, q, noisy) for s in range(nseeds)])
    cR = [r["control"]["R"] for r in res]
    summ = {"tag": tag, "T": T, "sigma": sigma, "nseeds": nseeds, "gate_noisy_reconcile": noisy,
            "control": {"meanR": float(np.mean(cR)), "sdR": float(np.std(cR, ddof=1)), "meanComp": float(np.mean([r["control"]["comp"] for r in res])),
                        "n_R>=0.9": int(sum(x >= 0.9 for x in cR))}}
    best = None
    for d in deltas:
        rr = [r[str(d)]["R"] for r in res]
        e = {"meanR": float(np.mean(rr)), "sdR": float(np.std(rr, ddof=1)),
             "meanComp": float(np.mean([r[str(d)]["comp"] for r in res])),
             "n_R>=0.9": int(sum(x >= 0.9 for x in rr)),
             "meanPassFrac": float(np.mean([r[str(d)]["pass_frac"] for r in res])),
             "paired_diff_control_minus_gate_mean": float(np.mean([a-b for a, b in zip(cR, rr)]))}
        summ["delta_"+str(d)] = e
        if best is None or e["meanR"] > best[1]: best = (d, e["meanR"])
    summ["best_delta"] = best[0]; summ["best_gate_meanR"] = best[1]
    summ["margin_control_minus_bestgate"] = summ["control"]["meanR"] - best[1]
    summ["verdict"] = "REPRODUCES" if summ["margin_control_minus_bestgate"] > 0.02 else "DOES NOT REPRODUCE"
    summ["elapsed_s"] = time.time() - t0
    json.dump({"summary": summ, "per_seed": res}, open(f"{outdir}/result_{tag}.json", "w"), indent=1)
    return summ

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="main"); ap.add_argument("--T", type=int, default=30000)
    ap.add_argument("--sigma", type=float, default=0.3); ap.add_argument("--seeds", type=int, default=24)
    ap.add_argument("--noisy", action="store_true"); ap.add_argument("--outdir", default=".")
    a = ap.parse_args()
    s = main(a.tag, a.T, a.sigma, a.seeds, [0.05, 0.2, 0.4, 0.8, 1.6], noisy=a.noisy, outdir=a.outdir)
    print(json.dumps(s, indent=1))
