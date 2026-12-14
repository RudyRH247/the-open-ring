#!/usr/bin/env python3
"""Checker A: all labelled simple cubic graphs on 10 vertices, worst-case induced edges over 4-sets.
Own enumeration: generic edge-by-edge backtracking over ALL graphs (no neighbourhood fixing), with numpy for the 210 cuts."""
import numpy as np
from itertools import combinations
from collections import Counter
n = 10
E = list(combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}
cuts = [sum(1 << idx[e] for e in combinations(a, 2)) for a in combinations(range(n), 4)]
graphs = []
deg = [0]*n
def rec(v, start_u, mask):
    # complete vertex v to degree 3 using partners u > v; vertices processed in order
    if v == n:
        graphs.append(mask); return
    if deg[v] == 3:
        rec(v + 1, v + 2, mask); return
    for u in range(max(start_u, v + 1), n):
        if deg[u] < 3:
            deg[v] += 1; deg[u] += 1
            rec(v, u + 1, mask | (1 << idx[(v, u)]))
            deg[v] -= 1; deg[u] -= 1
rec(0, 1, 0)
print("total labelled cubic graphs", len(graphs))
G = np.array(graphs, dtype=np.uint64)
worst = np.zeros(len(G), dtype=np.int64)
for c in cuts:
    x = G & np.uint64(c)
    cnt = np.bitwise_count(x).astype(np.int64)
    np.maximum(worst, cnt, out=worst)
print("distribution worst loss -> count", sorted(Counter(worst.tolist()).items()))
pairs = [(0,1),(0,2),(0,3),(1,4),(1,7),(2,5),(2,8),(3,6),(3,9),(4,5),(5,6),(6,7),(7,8),(8,9),(4,9)]
m = sum(1 << idx[e] for e in pairs)
print("example in set", m in set(graphs), "example loss hist", sorted(Counter(bin(m & c).count("1") for c in cuts).items()))
import math
print("10!/|Aut(Petersen)|=", math.factorial(10)//120)
