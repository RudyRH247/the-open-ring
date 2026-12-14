#!/usr/bin/env python3
"""Checker A: smallest Simpson reversal, all 8 cells >=1. Own enumeration by nested loops with Fractions."""
from fractions import Fraction as Fr
from itertools import product
def comps(n, k):
    if k == 1:
        yield (n,); return
    for f in range(1, n - k + 2):
        for r in comps(n - f, k - 1): yield (f,) + r
res = {}
examined = 0
for n in range(8, 20):
    hits = set()
    for v in comps(n, 8):
        examined += 1
        a,b,c,d,e,f,g,h = v
        if Fr(a,a+b) > Fr(c,c+d) and Fr(e,e+f) > Fr(g,g+h) and Fr(a+e,a+b+e+f) < Fr(c+g,c+d+g+h):
            hits.add(min(v[:4]+v[4:], v[4:]+v[:4]))
    res[n] = sorted(hits)
    print(n, len(hits), sorted(hits) if hits else "")
print("examined", examined)
