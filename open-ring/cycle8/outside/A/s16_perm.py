#!/usr/bin/env python3
"""Checker A: permutations grouped by (multiset of p(i)-i, multiset of p(i)+i)."""
from itertools import permutations
from collections import Counter, defaultdict
rows = []
for n in range(1, 9):
    g = defaultdict(list)
    for p in permutations(range(n)):
        k = (tuple(sorted(Counter(p[i]-i for i in range(n)).items())), tuple(sorted(Counter(p[i]+i for i in range(n)).items())))
        g[k].append(p)
    sizes = [len(v) for v in g.values()]
    rows.append([n, len(g), sum(s*(s-1)//2 for s in sizes), max(sizes)])
    print(rows[-1])
    if n == 8:
        big = [v for v in g.values() if len(v) == 6]
        print("groups of size 6:", len(big))
        target = (1,2,7,6,3,0,5,4)
        grp = next(v for v in g.values() if target in v)
        print("group of 12763054:", sorted("".join(map(str, p)) for p in grp))
        print("diff ms", sorted(target[i]-i for i in range(8)), "sum ms", sorted(target[i]+i for i in range(8)))
