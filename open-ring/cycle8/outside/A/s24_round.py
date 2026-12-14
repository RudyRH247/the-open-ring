#!/usr/bin/env python3
"""Checker A: rounding-mode identification panels. Own implementation: compute mode outputs with explicit integer math
(not Decimal.to_integral_value), cross-check against Decimal, then count panels by brute force for sizes 11 and 12."""
from decimal import Decimal
import decimal, math
from itertools import combinations
inputs = [s + str(k) + "." + r for k in range(4) for r in "456" for s in ("", "-")]
modes = "ROUND_05UP ROUND_CEILING ROUND_DOWN ROUND_FLOOR ROUND_HALF_DOWN ROUND_HALF_EVEN ROUND_HALF_UP ROUND_UP".split()
def mine(s, m):
    neg = s.startswith("-"); a = s.lstrip("-"); k, r = int(a.split(".")[0]), int(a.split(".")[1])  # |x| = k + r/10
    tr = k  # toward zero magnitude
    aw = k + 1
    if m == "ROUND_DOWN": mag = tr
    elif m == "ROUND_UP": mag = aw
    elif m == "ROUND_CEILING": mag = tr if neg else aw
    elif m == "ROUND_FLOOR": mag = aw if neg else tr
    elif m == "ROUND_HALF_UP": mag = aw if r >= 5 else tr
    elif m == "ROUND_HALF_DOWN": mag = aw if r > 5 else tr
    elif m == "ROUND_HALF_EVEN": mag = aw if (r > 5 or (r == 5 and k % 2 == 1)) else tr
    elif m == "ROUND_05UP": mag = aw if tr % 10 in (0, 5) else tr  # away from zero only if last digit after truncation is 0 or 5
    return -mag if neg else mag
rows = {m: [mine(s, m) for s in inputs] for m in modes}
dec = {m: [int(Decimal(s).to_integral_value(rounding=getattr(decimal, m))) for s in inputs] for m in modes}
print("integer impl agrees with Decimal:", rows == dec)
rows = dec
diffs = [sum(1 << i for i in range(24) if rows[a][i] != rows[b][i]) for a, b in combinations(modes, 2)]
print("min pairwise distance on all 24:", min(bin(d).count("1") for d in diffs))
diffs.sort(key=lambda d: bin(d).count("1"))
def count(k):
    c = 0
    for comb in combinations(range(24), k):
        m = 0
        for i in comb: m |= 1 << i
        if all((m & d).bit_count() >= 3 for d in diffs): c += 1
    return c
print("size 11 correcting panels:", count(11))
print("size 12 correcting panels:", count(12))
ex = "0.4 -0.4 0.5 -0.5 0.6 -0.6 1.4 1.5 -1.5 1.6 2.5 3.5".split()
em = sum(1 << inputs.index(s) for s in ex)
print("example min distance:", min((em & d).bit_count() for d in diffs))
