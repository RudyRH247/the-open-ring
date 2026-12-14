"""Observer Engine Exp 2 — partial orders. See EXP2_PREREGISTRATION.md.

Substrate: random 4-regular graph, N=200. POV: sparse partial order over
M=60 events (k=8 asserted relations, flip prob q=0.08 vs latent order,
own POV kept acyclic by rejection). Reconciliation = symmetric adoption
of union relation set; observers sharing a relation set form a component.
Conditions: merge_anyway, repair (blind cycle-edge dropping), oracle
(merge iff actual union acyclic), gate delta in {0, 0.05, 0.15}
(reconstruct target's relations, each missed w.p. eps_ij init 0.30
floor 0.02; holder confirms iff missed fraction <= delta; merge actual
union iff reconstructed union acyclic; leak if actual union cyclic).
eps shrinks x0.92 on unconfirmed failure, x0.90 on confirmed pass.
20,000 steps, 24 paired seeds. Seed streams: graph+POVs
default_rng(7919*seed+13); dynamics default_rng(1000003*seed+101*ci+7),
ci = condition index in CONDITIONS order.
"""
import argparse, json, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CONDITIONS = ["merge_anyway", "repair", "oracle",
              "gate_0", "gate_0.05", "gate_0.15"]
DELTAS = {"gate_0": 0.0, "gate_0.05": 0.05, "gate_0.15": 0.15}
EPS0, EPS_MIN = 0.30, 0.02


def random_regular_graph(n, deg, rng):
    """Configuration model with whole-matching rejection (as Exp 1)."""
    while True:
        stubs = np.repeat(np.arange(n), deg)
        rng.shuffle(stubs)
        edges, ok = set(), True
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


def adj_masks(relations, m):
    adj = [0] * m
    for a, b in relations:
        adj[a] |= 1 << b
    return adj


def closure(adj, m):
    reach = list(adj)
    for k in range(m):
        rk, bit = reach[k], 1 << k
        for i in range(m):
            if reach[i] & bit:
                reach[i] |= rk
    return reach


def is_acyclic_adj(adj, m):
    reach = closure(adj, m)
    return all(not (reach[i] >> i) & 1 for i in range(m)), reach


def initial_povs(n, m, k, q, rng):
    """Each observer: k relations, latent-oriented w.p. 1-q, own POV acyclic."""
    povs = []
    for _ in range(n):
        rels, adj = set(), [0] * m
        attempts = 0
        while len(rels) < k and attempts < 500:
            attempts += 1
            a, b = int(rng.integers(m)), int(rng.integers(m))
            if a == b:
                continue
            lo, hi = (a, b) if a < b else (b, a)
            rel = (hi, lo) if rng.random() < q else (lo, hi)
            if rel in rels or (lo, hi) in rels and rel == (hi, lo) or \
               (hi, lo) in rels and rel == (lo, hi):
                continue
            # adding rel=(x,y) creates cycle iff y already reaches x
            reach = closure(adj, m)
            if (reach[rel[1]] >> rel[0]) & 1:
                continue
            rels.add(rel)
            adj[rel[0]] |= 1 << rel[1]
        povs.append(frozenset(rels))
    return povs


class Component:
    __slots__ = ("uid", "members", "relations", "adj", "acyclic")
    _next_uid = 0

    def __init__(self, members, relations, m):
        self.uid = Component._next_uid
        Component._next_uid += 1
        self.members = members            # list of observer ids
        self.relations = relations        # frozenset[(a,b)]
        self.adj = adj_masks(relations, m)
        self.acyclic, _ = is_acyclic_adj(self.adj, m)


def union_acyclic(ca, cb, m):
    adj = [ca.adj[i] | cb.adj[i] for i in range(m)]
    ok, _ = is_acyclic_adj(adj, m)
    return ok


def repair_relations(relations, m, rng):
    rels = set(relations)
    while True:
        adj = adj_masks(rels, m)
        reach = closure(adj, m)
        cycle_rels = [(a, b) for (a, b) in rels if (reach[b] >> a) & 1]
        if not cycle_rels:
            return frozenset(rels)
        rels.remove(cycle_rels[int(rng.integers(len(cycle_rels)))])


def run_one(edges, povs, condition, steps, m, rng):
    n = len(povs)
    init = [Component([i], povs[i], m) for i in range(n)]
    comps = {c.uid: c for c in init}
    comp_of = [c.uid for c in init]
    blocked = set()          # (uid_a, uid_b) permanently cyclic unions
    eps = [EPS0] * (2 * len(edges))
    edge_idx = rng.integers(0, len(edges), size=steps)
    flip = rng.integers(0, 2, size=steps)
    stats = {"attempts": 0, "confirmed": 0, "merges": 0, "leaks": 0,
             "blocked_hits": 0}

    def merge(ca, cb, relations):
        new = Component(ca.members + cb.members, relations, m)
        for obs in new.members:
            comp_of[obs] = new.uid
        comps[new.uid] = new
        del comps[ca.uid], comps[cb.uid]
        stats["merges"] += 1
        return new

    for t in range(steps):
        e = int(edge_idx[t])
        u, v = edges[e]
        i, j = (v, u) if flip[t] else (u, v)   # initiator i, target j
        ca, cb = comps[comp_of[i]], comps[comp_of[j]]
        if ca is cb:
            continue
        stats["attempts"] += 1
        key = (min(ca.uid, cb.uid), max(ca.uid, cb.uid))
        if condition == "merge_anyway":
            merge(ca, cb, ca.relations | cb.relations)
        elif condition == "repair":
            merge(ca, cb, repair_relations(ca.relations | cb.relations, m, rng))
        elif condition == "oracle":
            if key in blocked:
                stats["blocked_hits"] += 1
            elif union_acyclic(ca, cb, m):
                merge(ca, cb, ca.relations | cb.relations)
            else:
                blocked.add(key)
        else:  # gate
            delta = DELTAS[condition]
            d = 2 * e + (1 if flip[t] else 0)
            if key in blocked:
                stats["blocked_hits"] += 1
                continue
            rels_j = list(cb.relations)
            missed = int(rng.binomial(len(rels_j), eps[d])) if rels_j else 0
            if rels_j and missed / len(rels_j) > delta:
                eps[d] = max(EPS_MIN, 0.92 * eps[d])
                continue
            stats["confirmed"] += 1
            eps[d] = max(EPS_MIN, 0.90 * eps[d])
            if missed:
                drop = set(rng.choice(len(rels_j), size=missed,
                                       replace=False).tolist())
                recon = frozenset(r for idx, r in enumerate(rels_j)
                                  if idx not in drop)
            else:
                recon = cb.relations
            adj = [ca.adj[x] | adj_masks(recon, m)[x] for x in range(m)]
            recon_ok, _ = is_acyclic_adj(adj, m)
            if not recon_ok:
                blocked.add(key)   # recon subset of actual: actual cyclic too
                continue
            actual = ca.relations | cb.relations
            new = merge(ca, cb, actual)
            if not new.acyclic:
                stats["leaks"] += 1

    return comps, stats


def metrics(comps, n, m):
    comp_list = list(comps.values())
    largest = max(comp_list, key=lambda c: len(c.members))
    consistent = [c for c in comp_list if c.acyclic]
    largest_cons = max(consistent, key=lambda c: len(c.members), default=None)

    def fidelity(rels):
        return (sum(1 for a, b in rels if a < b) / len(rels)) if rels else 1.0

    # pairwise order agreement from assertion counts
    counts = {}
    for c in comp_list:
        for a, b in c.relations:
            key = (min(a, b), max(a, b))
            fwd, rev = counts.get(key, (0, 0))
            if a < b:
                fwd += len(c.members)
            else:
                rev += len(c.members)
            counts[key] = (fwd, rev)
    agree = total = 0
    for fwd, rev in counts.values():
        agree += fwd * (fwd - 1) // 2 + rev * (rev - 1) // 2
        tot = fwd + rev
        total += tot * (tot - 1) // 2

    return {
        "largest_consistent_frac":
            (len(largest_cons.members) / n) if largest_cons else 0.0,
        "largest_component_frac": len(largest.members) / n,
        "global_linear_extension":
            len(comp_list) == 1 and comp_list[0].acyclic,
        "n_components": len(comp_list),
        "mean_relations": sum(len(c.relations) * len(c.members)
                              for c in comp_list) / n,
        "fidelity_largest": fidelity(largest.relations),
        "fidelity_population":
            sum(fidelity(c.relations) * len(c.members)
                for c in comp_list) / n,
        "pairwise_agreement": (agree / total) if total else 1.0,
        "inconsistent_observer_frac":
            sum(len(c.members) for c in comp_list if not c.acyclic) / n,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    if args.smoke:
        n, m, k, steps, seeds = 20, 12, 4, 500, [0]
    else:
        n, m, k, steps, seeds = 200, 60, 8, 20000, list(range(24))
    q = 0.08

    t0 = time.time()
    raw = {"design": {"N": n, "M": m, "k": k, "q": q, "steps": steps,
                      "seeds": seeds, "conditions": CONDITIONS,
                      "eps0": EPS0, "eps_min": EPS_MIN},
           "runs": []}
    for seed in seeds:
        grng = np.random.default_rng(7919 * seed + 13)
        edges = random_regular_graph(n, 4, grng)
        povs = initial_povs(n, m, k, q, grng)
        for ci, condition in enumerate(CONDITIONS):
            rng = np.random.default_rng(1000003 * seed + 101 * ci + 7)
            comps, stats = run_one(edges, povs, condition, steps, m, rng)
            met = metrics(comps, n, m)
            raw["runs"].append({
                "condition": condition, "seed": seed, "metrics": met,
                "stats": stats,
                "final_components": [
                    {"members": sorted(c.members),
                     "relations": sorted(list(r) for r in c.relations)}
                    for c in comps.values()],
            })
            print(f"seed {seed:2d} {condition:12s} "
                  f"cons={met['largest_consistent_frac']:.3f} "
                  f"largest={met['largest_component_frac']:.3f} "
                  f"ncomp={met['n_components']:3d} "
                  f"fid={met['fidelity_population']:.3f} "
                  f"leaks={stats['leaks']}", flush=True)

    out = HERE / "results" / ("exp2_smoke.json" if args.smoke
                              else "exp2_raw.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(raw))
    print(f"wrote {out} in {time.time() - t0:.1f}s")
    if args.smoke:
        for r in raw["runs"]:
            met = r["metrics"]
            assert 0.0 <= met["largest_consistent_frac"] <= 1.0
            assert met["largest_consistent_frac"] <= \
                met["largest_component_frac"] + 1e-12
            assert sum(len(c["members"])
                       for c in r["final_components"]) == n
        print("SMOKE OK")


if __name__ == "__main__":
    main()
