#!/usr/bin/env python3
"""Blind implementation B (revised): Schur via domain propagation + MRV.
Domain of each i = bitmask of possible colours. Constraint: no triple
x+y=z monochromatic. If two of a triple are fixed to colour c, c is
removed from the third. Branch on smallest domain >1. Colour-permutation
symmetry: among colours unused in any fixed assignment, try only one."""
import sys, time
sys.setrecursionlimit(10000)

def solve(N, K=4, time_limit=600):
    triples = [(x, y, x + y) for x in range(1, N + 1) for y in range(x, N + 1) if x + y <= N]
    by_var = [[] for _ in range(N + 1)]
    for t in triples:
        for v in set(t): by_var[v].append(t)
    nodes = [0]; t0 = time.time()
    def propagate(dom, queue):
        while queue:
            v = queue.pop()
            if dom[v] == 0: return False
            if dom[v] & (dom[v] - 1): continue  # not fixed
            c = dom[v]
            for (x, y, z) in by_var[v]:
                for a, b, d in ((x, y, z), (x, z, y), (y, z, x)):
                    if dom[a] == c and dom[b] == c:
                        if dom[d] & c:
                            dom[d] &= ~c
                            if dom[d] == 0: return False
                            queue.append(d)
        return True
    def bt(dom):
        nodes[0] += 1
        if nodes[0] % 50000 == 0 and time.time() - t0 > time_limit:
            raise TimeoutError
        # MRV
        v, best = 0, K + 1
        used = 0
        for i in range(1, N + 1):
            d = dom[i]; pc = bin(d).count("1")
            if pc == 1: used |= d
            if 1 < pc < best: v, best = i, pc
        if v == 0:
            return [dom[i].bit_length() - 1 for i in range(1, N + 1)]
        tried_unused = False
        for c in range(K):
            if not (dom[v] >> c) & 1: continue
            if not (used >> c) & 1:
                if tried_unused: continue
                tried_unused = True
            dom2 = dom[:]; dom2[v] = 1 << c
            if propagate(dom2, [v]):
                r = bt(dom2)
                if r is not None: return r
        return None
    dom = [0] + [(1 << K) - 1] * N
    try:
        r = bt(dom)
    except TimeoutError:
        return None, nodes[0], time.time() - t0
    return (r if r is not None else False), nodes[0], time.time() - t0

if __name__ == "__main__":
    for N in (44, 45):
        r, nodes, dt = solve(N, time_limit=300)
        print(f"N={N} {'SAT ' + ''.join(map(str, r)) if r else r} nodes={nodes} time={dt:.2f}s")
