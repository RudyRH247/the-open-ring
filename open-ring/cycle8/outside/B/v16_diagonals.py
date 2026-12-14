
from itertools import permutations
from collections import Counter
def sig(p):
    a = Counter(p[i]-i for i in range(len(p))); b = Counter(p[i]+i for i in range(len(p)))
    return (frozenset(a.items()), frozenset(b.items()))
for n in range(1,9):
    c = Counter(sig(p) for p in permutations(range(n)))
    print(n, len(c), sum(k*(k-1)//2 for k in c.values()), max(c.values()))
c8 = {}
for p in permutations(range(8)): c8.setdefault(sig(p), []).append(''.join(map(str,p)))
big = [v for v in c8.values() if len(v) == 6]
print('groups of 6:', len(big)); print('group containing 12763054:', next(v for v in c8.values() if '12763054' in v))

