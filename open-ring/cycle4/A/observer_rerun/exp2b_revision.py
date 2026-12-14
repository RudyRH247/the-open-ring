"""Observer Engine Exp 2b — the revision gate. See EXP2B_PREREGISTRATION.md.

Exp 2 design unchanged (N=200 random 4-regular substrate; POV = k=8
asserted relations over M=60 events, flip q=0.08 vs latent order, own
POV acyclic by rejection; 20,000 steps; 24 paired seeds; graph+POVs
default_rng(7919*seed+13) as Exp 2; dynamics
default_rng(1000003*seed+101*ci+7), ci = index in CONDITIONS).

New: every relation carries its asserters (observers who originally
asserted it, unioned on merge). Revision conditions: gate confirmation
(holder confirms missed fraction <= delta, eps init 0.30 floor 0.02,
shrink x0.92 unconfirmed / x0.90 confirmed), then holders pool actual
relation sets and, while the union is cyclic, drop one cycle relation
selected by rule (random / minority-yields / provenance fewest-asserters)
executed by its asserters as a verified correction; merge revised union.
Revision merges never leak (actual union checked acyclic).
Baselines: repair (blind random cycle dropping, verified fraction 0),
gate_0.05 (Exp 2 gate, distributional replication).
"""
import argparse, json, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CONDITIONS = ["repair", "gate_0.05", "revision_random",
              "revision_minority", "revision_provenance",
              "revision_provenance_exact"]
DELTAS = {"gate_0.05": 0.05, "revision_random": 0.05,
          "revision_minority": 0.05, "revision_provenance": 0.05,
          "revision_provenance_exact": 0.0}
RULES = {"revision_random": "random", "revision_minority": "minority",
         "revision_provenance": "provenance",
         "revision_provenance_exact": "provenance"}
EPS0, EPS_MIN = 0.30, 0.02


def random_regular_graph(n, deg, rng):
    """Configuration model with whole-matching rejection (as Exp 1/2)."""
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
    """Each observer: k relations, latent-oriented w.p. 1-q, own POV acyclic.
    Identical algorithm and RNG consumption to Exp 2 (paired seeds)."""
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
            reach = closure(adj, m)
            if (reach[rel[1]] >> rel[0]) & 1:
                continue
            rels.add(rel)
            adj[rel[0]] |= 1 << rel[1]
        povs.append(frozenset(rels))
    return povs


class Component:
    __slots__ = ("uid", "members", "asserters", "adj", "acyclic")
    _next_uid = 0

    def __init__(self, members, asserters, m):
        # asserters: dict relation -> set of observer ids
        self.uid = Component._next_uid
        Component._next_uid += 1
        self.members = members
        self.asserters = asserters
        self.adj = adj_masks(asserters.keys(), m)
        self.acyclic, _ = is_acyclic_adj(self.adj, m)

    @property
    def relations(self):
        return self.asserters.keys()


def union_asserters(ca, cb):
    out = {rel: set(s) for rel, s in ca.asserters.items()}
    for rel, s in cb.asserters.items():
        if rel in out:
            out[rel] |= s
        else:
            out[rel] = set(s)
    return out


def cycle_relations(asserters, m):
    adj = adj_masks(asserters.keys(), m)
    reach = closure(adj, m)
    return [rel for rel in asserters if (reach[rel[1]] >> rel[0]) & 1]


def select_drop(cycle_rels, asserters, ca, cb, rule, rng):
    """Choose one cycle relation to drop under the revision rule."""
    if rule == "random":
        return cycle_rels[int(rng.integers(len(cycle_rels)))]
    if rule == "minority":
        if len(ca.members) == len(cb.members):
            pool = cycle_rels
        else:
            small, large = (ca, cb) if len(ca.members) < len(cb.members) \
                else (cb, ca)
            small_excl = [r for r in cycle_rels
                          if r in small.asserters
                          and r not in large.asserters]
            shared = [r for r in cycle_rels
                      if r in small.asserters and r in large.asserters]
            large_excl = [r for r in cycle_rels
                          if r in large.asserters
                          and r not in small.asserters]
            pool = small_excl or shared or large_excl
        return pool[int(rng.integers(len(pool)))]
    if rule == "provenance":
        def key(rel):
            opp = asserters.get((rel[1], rel[0]), ())
            return (len(asserters[rel]), -len(opp))
        best = min(key(r) for r in cycle_rels)
        pool = [r for r in cycle_rels if key(r) == best]
        return pool[int(rng.integers(len(pool)))]
    raise ValueError(rule)


def revise(asserters, ca, cb, rule, m, rng, stats, burden):
    """Drop cycle relations per rule until acyclic. Mutates asserters dict.
    rule='blind' is blind repair (unverified drops)."""
    while True:
        cyc = cycle_relations(asserters, m)
        if not cyc:
            return asserters
        if rule == "blind":
            rel = cyc[int(rng.integers(len(cyc)))]
        else:
            rel = select_drop(cyc, asserters, ca, cb, rule, rng)
            stats["verified_drops"] += 1
        stats["revisions"] += 1
        if rel[0] > rel[1]:
            stats["dropped_flipped"] += 1
        for obs in asserters[rel]:
            burden[obs] += 1
        del asserters[rel]


def run_one(edges, povs, condition, steps, m, rng):
    n = len(povs)
    init = [Component([i], {rel: {i} for rel in povs[i]}, m)
            for i in range(n)]
    comps = {c.uid: c for c in init}
    comp_of = [c.uid for c in init]
    blocked = set()
    eps = [EPS0] * (2 * len(edges))
    edge_idx = rng.integers(0, len(edges), size=steps)
    flip = rng.integers(0, 2, size=steps)
    stats = {"attempts": 0, "confirmed": 0, "merges": 0, "leaks": 0,
             "blocked_hits": 0, "revisions": 0, "verified_drops": 0,
             "dropped_flipped": 0}
    burden = [0] * n

    def merge(ca, cb, asserters):
        new = Component(ca.members + cb.members, asserters, m)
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
        if condition == "repair":
            pooled = union_asserters(ca, cb)
            merge(ca, cb, revise(pooled, ca, cb, "blind", m, rng,
                                 stats, burden))
            continue
        # gate and revision conditions share the confirmation gate
        delta = DELTAS[condition]
        d = 2 * e + (1 if flip[t] else 0)
        key = (min(ca.uid, cb.uid), max(ca.uid, cb.uid))
        if condition == "gate_0.05" and key in blocked:
            stats["blocked_hits"] += 1
            continue
        rels_j = list(cb.asserters.keys())
        missed = int(rng.binomial(len(rels_j), eps[d])) if rels_j else 0
        if rels_j and missed / len(rels_j) > delta:
            eps[d] = max(EPS_MIN, 0.92 * eps[d])
            continue
        stats["confirmed"] += 1
        eps[d] = max(EPS_MIN, 0.90 * eps[d])
        if condition == "gate_0.05":
            if missed:
                drop = set(rng.choice(len(rels_j), size=missed,
                                       replace=False).tolist())
                recon = [r for idx, r in enumerate(rels_j)
                         if idx not in drop]
            else:
                recon = rels_j
            adj = [ca.adj[x] | adj_masks(recon, m)[x] for x in range(m)]
            recon_ok, _ = is_acyclic_adj(adj, m)
            if not recon_ok:
                blocked.add(key)
                continue
            new = merge(ca, cb, union_asserters(ca, cb))
            if not new.acyclic:
                stats["leaks"] += 1
        else:  # revision: pool actual sets, revise to acyclicity, merge
            pooled = union_asserters(ca, cb)
            revised = revise(pooled, ca, cb, RULES[condition], m, rng,
                             stats, burden)
            new = merge(ca, cb, revised)
            assert new.acyclic  # revision merges never leak

    return comps, stats, burden


def metrics(comps, n, m, stats, burden):
    comp_list = list(comps.values())
    largest = max(comp_list, key=lambda c: len(c.members))
    consistent = [c for c in comp_list if c.acyclic]
    largest_cons = max(consistent, key=lambda c: len(c.members),
                       default=None)

    def fidelity(rels):
        rels = list(rels)
        return (sum(1 for a, b in rels if a < b) / len(rels)) if rels \
            else 1.0

    counts = {}
    for c in comp_list:
        for a, b in c.asserters:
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
        "mean_relations":
            sum(len(c.asserters) * len(c.members) for c in comp_list) / n,
        "relations_largest": len(largest.asserters),
        "fidelity_largest": fidelity(largest.asserters),
        "fidelity_population":
            sum(fidelity(c.asserters) * len(c.members)
                for c in comp_list) / n,
        "pairwise_agreement": (agree / total) if total else 1.0,
        "inconsistent_observer_frac":
            sum(len(c.members) for c in comp_list if not c.acyclic) / n,
        "revisions_total": stats["revisions"],
        "verified_revision_frac":
            (stats["verified_drops"] / stats["revisions"])
            if stats["revisions"] else 1.0,
        "dropped_flipped_frac":
            (stats["dropped_flipped"] / stats["revisions"])
            if stats["revisions"] else 0.0,
        "burden_mean": sum(burden) / n,
        "burden_max": max(burden),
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
            comps, stats, burden = run_one(edges, povs, condition, steps,
                                           m, rng)
            met = metrics(comps, n, m, stats, burden)
            raw["runs"].append({
                "condition": condition, "seed": seed, "metrics": met,
                "stats": stats,
                "final_components": [
                    {"members": sorted(c.members),
                     "relations": sorted(list(r) for r in c.asserters)}
                    for c in comps.values()],
            })
            print(f"seed {seed:2d} {condition:26s} "
                  f"cons={met['largest_consistent_frac']:.3f} "
                  f"largest={met['largest_component_frac']:.3f} "
                  f"ncomp={met['n_components']:3d} "
                  f"fid={met['fidelity_population']:.3f} "
                  f"rev={stats['revisions']:4d} "
                  f"leaks={stats['leaks']}", flush=True)

    out = HERE / "results" / ("exp2b_smoke.json" if args.smoke
                              else "exp2b_raw.json")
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
            if r["condition"].startswith("revision"):
                assert r["stats"]["leaks"] == 0
                assert met["inconsistent_observer_frac"] == 0.0
                assert met["verified_revision_frac"] == 1.0
            if r["condition"] == "repair":
                assert met["verified_revision_frac"] == 0.0
        print("SMOKE OK")


if __name__ == "__main__":
    main()
