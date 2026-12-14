#!/usr/bin/env python3
"""Blind implementation B: W(2,4) via DPLL SAT encoding (stdlib only).
Variables x_i (True=red). For each 4-term AP, two clauses forbid all-red
and all-blue. DPLL with unit propagation; x_1 fixed red by symmetry."""
import sys, time
sys.setrecursionlimit(10000)

def clauses(N):
    cls = []
    for a in range(1, N + 1):
        for d in range(1, N + 1):
            if a + 3 * d > N: break
            ap = [a, a + d, a + 2 * d, a + 3 * d]
            cls.append(tuple(-v for v in ap))
            cls.append(tuple(ap))
    return cls

def solve(N):
    cls = clauses(N)
    nodes = [0]
    assign = {1: True}
    # occurrence lists
    occ = {v: [] for v in range(1, N + 1)}
    for ci, c in enumerate(cls):
        for lit in c: occ[abs(lit)].append(ci)
    def propagate(assign):
        # returns False on conflict; mutates assign with forced units
        changed = True
        while changed:
            changed = False
            for c in cls:
                un = []
                sat = False
                for lit in c:
                    v = abs(lit)
                    if v in assign:
                        if assign[v] == (lit > 0): sat = True; break
                    else: un.append(lit)
                if sat: continue
                if not un: return False
                if len(un) == 1:
                    lit = un[0]; assign[abs(lit)] = lit > 0; changed = True
        return True
    def dpll(assign):
        nodes[0] += 1
        assign = dict(assign)
        if not propagate(assign): return None
        if len(assign) == N: return assign
        # branch: unassigned var in most unsatisfied clauses
        best, bestscore = None, -1
        for v in range(1, N + 1):
            if v in assign: continue
            score = sum(1 for ci in occ[v]
                        if not any(abs(l) in assign and assign[abs(l)] == (l > 0) for l in cls[ci]))
            if score > bestscore: best, bestscore = v, score
        for val in (True, False):
            a2 = dict(assign); a2[best] = val
            r = dpll(a2)
            if r is not None: return r
        return None
    t = time.time()
    r = dpll(assign)
    return r, nodes[0], time.time() - t

if __name__ == "__main__":
    for N in (34, 35):
        r, nodes, dt = solve(N)
        if r:
            s = "".join("R" if r[i] else "B" for i in range(1, N + 1))
            print(f"N={N} SAT nodes={nodes} time={dt:.2f}s colouring={s}")
        else:
            print(f"N={N} UNSAT nodes={nodes} time={dt:.2f}s")
