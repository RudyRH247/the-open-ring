"""Observer Engine Exp 1 — gate vs exchange. See PREREGISTRATION.md.

Substrate: random 4-regular graph, N=200. POV: phase phi_i.
Gate: initiator predicts neighbour's phase (noise sigma_ij, init 0.6);
pass iff |error| <= delta; pass -> both move alpha=0.3 to circular mean,
sigma *= 0.9; fail -> no move, correction, sigma *= 0.92 (floor 0.02).
Control: both move alpha toward noisy observation (sigma=0.6 fixed).
30,000 steps, 24 paired seeds, 7 conditions.
"""
import argparse, json, math, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
TWO_PI = 2.0 * math.pi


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


def run_one(edges, phi0, delta, steps, rng):
    """delta=None -> control. Returns dict of metrics + final phases."""
    n = len(phi0)
    phi = list(phi0)
    sx = sum(math.cos(p) for p in phi)
    sy = sum(math.sin(p) for p in phi)

    def set_phi(i, new):
        nonlocal sx, sy
        sx += math.cos(new) - math.cos(phi[i])
        sy += math.sin(new) - math.sin(phi[i])
        phi[i] = new % TWO_PI

    def order_R():
        return math.hypot(sx, sy) / n

    E = len(edges)
    sigma = [SIGMA0] * (2 * E)  # directed: index 2*e + dir (dir 0: u->v, 1: v->u)
    edge_idx = rng.integers(0, E, size=steps)
    flip = rng.integers(0, 2, size=steps)
    z = rng.standard_normal(size=(steps, 2))

    passes = 0
    time_to_09 = 0 if order_R() >= 0.9 else None
    for t in range(steps):
        e = int(edge_idx[t])
        u, v = edges[e]
        i, j = (v, u) if flip[t] else (u, v)  # initiator i, target j
        if delta is None:  # control: noisy exchange, both move
            obs_j = phi[j] + z[t, 0] * SIGMA0
            obs_i = phi[i] + z[t, 1] * SIGMA0
            new_i = phi[i] + ALPHA * circ_diff(obs_j, phi[i])
            new_j = phi[j] + ALPHA * circ_diff(obs_i, phi[j])
            set_phi(i, new_i)
            set_phi(j, new_j)
        else:  # gate
            d = 2 * e + (1 if flip[t] else 0)
            err = circ_diff(z[t, 0] * sigma[d], 0.0)
            if abs(err) <= delta:
                passes += 1
                mean = math.atan2(math.sin(phi[i]) + math.sin(phi[j]),
                                  math.cos(phi[i]) + math.cos(phi[j]))
                new_i = phi[i] + ALPHA * circ_diff(mean, phi[i])
                new_j = phi[j] + ALPHA * circ_diff(mean, phi[j])
                set_phi(i, new_i)
                set_phi(j, new_j)
                sigma[d] = max(SIGMA_MIN, 0.9 * sigma[d])
            else:
                sigma[d] = max(SIGMA_MIN, 0.92 * sigma[d])
        if time_to_09 is None and order_R() >= 0.9:
            time_to_09 = t + 1
    return {
        "final_R": order_R(),
        "time_to_09": time_to_09,
        "largest_component_frac": largest_component_frac(phi, edges),
        "pass_rate": (passes / steps) if delta is not None else None,
        "final_phases": [round(p, 6) for p in phi],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    n, steps, seeds = (20, 200, [0]) if args.smoke else (200, 30000, list(range(24)))
    conditions = [("control", None)] + [(f"delta_{d}", d) for d in DELTAS]

    t0 = time.time()
    raw = {"design": {"N": n, "steps": steps, "seeds": seeds,
                      "conditions": [c for c, _ in conditions],
                      "alpha": ALPHA, "sigma0": SIGMA0},
           "graphs": {}, "runs": []}
    for seed in seeds:
        grng = np.random.default_rng(7919 * seed + 13)
        edges = random_regular_graph(n, 4, grng)
        phi0 = list(grng.uniform(0, TWO_PI, size=n))
        raw["graphs"][str(seed)] = {"edges": edges,
                                    "phi0": [round(float(p), 6) for p in phi0]}
        for ci, (cname, delta) in enumerate(conditions):
            rng = np.random.default_rng(1000003 * seed + 101 * ci + 7)
            res = run_one(edges, phi0, delta, steps, rng)
            res.update({"condition": cname, "seed": seed})
            raw["runs"].append(res)
            print(f"seed {seed:2d} {cname:10s} R={res['final_R']:.4f} "
                  f"t09={res['time_to_09']} comp={res['largest_component_frac']:.3f} "
                  f"pass={res['pass_rate']}", flush=True)

    out = HERE / "results" / ("exp1_smoke.json" if args.smoke else "exp1_raw.json")
    out.write_text(json.dumps(raw))
    print(f"wrote {out} in {time.time() - t0:.1f}s")

    if args.smoke:
        for r in raw["runs"]:
            assert 0.0 <= r["final_R"] <= 1.0
            assert 0.0 < r["largest_component_frac"] <= 1.0
        print("SMOKE OK")


if __name__ == "__main__":
    main()
