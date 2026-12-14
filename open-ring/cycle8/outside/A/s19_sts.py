#!/usr/bin/env python3
"""Checker A: STS(9) on labelled points via relabelling AG(2,3) (independent of the claim's backtracking), then test 7-translate partition."""
from itertools import permutations, combinations
from collections import Counter
pts = [(x, y) for x in range(3) for y in range(3)]
lines = set()
for a, b in combinations(range(9), 2):
    (x1, y1), (x2, y2) = pts[a], pts[b]
    c = pts.index(((-x1 - x2) % 3, (-y1 - y2) % 3))
    lines.add(tuple(sorted((a, b, c))))
lines = sorted(lines); assert len(lines) == 12
stss = set()
for p in permutations(range(9)):
    stss.add(frozenset(tuple(sorted(p[v] for v in L)) for L in lines))
print("labelled STS(9):", len(stss))
T = set(combinations(range(9), 3))
def sh(t, i): return tuple(sorted((v + i) % 7 if v < 7 else v for v in t))
works = [s for s in stss if len({sh(t, i) for i in range(7) for t in s}) == 84]
print("partitioning starts:", len(works))
first = min(tuple(sorted(s)) for s in works)
print("lex-first:", ["".join(map(str, t)) for t in first])
def miss(blocks): return sorted(Counter(sum(set(w).isdisjoint(t) for t in blocks) for w in T).items())
print("miss hist seed", miss(first), "all shifts", miss([sh(t, i) for i in range(7) for t in first]))
