
from itertools import combinations
from collections import Counter
P = list(combinations(range(9),2)); T = list(combinations(range(9),3))
sts=[]
def rec(cov, chosen):
    if len(chosen)==12: sts.append(tuple(chosen)); return
    e = next(p for p in P if p not in cov)
    for c in range(9):
        if c in e: continue
        t = tuple(sorted(e+(c,)))
        ps = set(combinations(t,2))
        if ps & cov: continue
        rec(cov|ps, chosen+[t])
rec(frozenset(), [])
print('STS(9) labeled', len(sts), len(set(frozenset(s) for s in sts)))
sig = lambda v: (v+1)%7 if v<7 else v
def shift(t,i):
    for _ in range(i): t = tuple(sig(v) for v in t)
    return tuple(sorted(t))
good=[s for s in sts if len({shift(t,i) for i in range(7) for t in s})==84]
print('partitioning starts', len(good))
seed = sorted(tuple(int(ch) for ch in x) for x in "012 037 046 058 136 145 178 235 247 268 348 567".split())
print('seed works', frozenset(seed) in set(frozenset(s) for s in good), 'is lexmin', sorted(sorted(s) for s in good)[0]==seed)
def hist(blocks): return sorted(Counter(sum(1 for b in blocks if not set(w)&set(b)) for w in T).items())
print('seed miss hist', hist(seed), 'all shifts', hist([shift(t,i) for i in range(7) for t in seed]))

