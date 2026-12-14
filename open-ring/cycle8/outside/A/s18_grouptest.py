#!/usr/bin/env python3
"""Checker A: 8 records, <=1 bad, <=1 flipped verdict, tests of size<=3.
Lower bound by counting (each record in >=3 tests -> >=24 slots -> >=8 tests). Then enumerate ALL unordered multisets of 8 tests of size<=3
with every record in exactly 3 tests (forced at 8 tests), and check min Hamming distance >= 3 among the 9 noiseless codewords."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
R = 8
# With 8 tests of capacity 3 and >=24 slots needed, every test must be a triple. Still, enumerate all sizes <=3 to verify by search
# that no test of size <3 can appear: each record needs >=3 occurrences, total occurrences <= 24.
tests = [t for k in (1,2,3) for t in combinations(range(R), k)]
found = []
deg = [0]*R
def rec(start, chosen, slots_left):
    if len(chosen) == 8:
        if all(d >= 3 for d in deg): found.append(tuple(chosen))
        return
    need = sum(max(0, 3 - d) for d in deg)
    if need > 3 * (8 - len(chosen)): return
    for i in range(start, len(tests)):
        t = tests[i]
        for r in t: deg[r] += 1
        chosen.append(t); rec(i, chosen, 0); chosen.pop()
        for r in t: deg[r] -= 1
rec(0, [], 0)
print("panels with every record in >=3 tests:", len(found))
def ok(p):
    words = [tuple(0 for _ in p)] + [tuple(int(r in t) for t in p) for r in range(R)]
    return min(sum(a != b for a, b in zip(u, v)) for u, v in combinations(words, 2)) >= 3
good = [p for p in found if ok(p)]
print("decodable panels:", len(good), "all triples:", all(len(t) == 3 for p in good for t in p))
# 7 tests impossible: need 24 slots > 21. Also check by search quickly for 7 tests none have each record >=3 times (trivial by slots).
by_match = Counter()
for p in good:
    co = Counter(pr for t in p for pr in combinations(t, 2))
    assert max(co.values()) == 1
    missing = frozenset(pr for pr in combinations(range(R), 2) if pr not in co)
    assert len(missing) == 4 and len({x for pr in missing for x in pr}) == 8
    by_match[missing] += 1
print("distinct missing matchings", len(by_match), "panels per matching", Counter(by_match.values()))
ex = tuple(sorted(tuple(sorted((j, (j+1) % 8, (j+3) % 8))) for j in range(8)))
print("cyclic example decodable", ok(ex), "in set", ex in set(good))
