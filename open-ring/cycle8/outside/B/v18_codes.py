
from itertools import combinations, product
from collections import Counter
T = list(combinations(range(8),3))
def ok_code(panel):
    words=set()
    for bad, flip in product(range(-1,8), repeat=2):
        w = tuple(((bad in t) ^ (i==flip)) for i,t in enumerate(panel))
        if w in words: return False
        words.add(w)
    return len(words)==81
found=[]
def rec(start, chosen, deg, used):
    if len(chosen)==8:
        if all(d==3 for d in deg): found.append(tuple(chosen))
        return
    for k in range(start, len(T)):
        t=T[k]
        if any(deg[v]>=3 for v in t): continue
        ps = list(combinations(t,2))
        if any(p in used for p in ps): continue
        for v in t: deg[v]+=1
        rec(k+1, chosen+[t], deg, used|set(ps))
        for v in t: deg[v]-=1
rec(0, [], [0]*8, frozenset())
good = [p for p in found if ok_code(p)]
print('candidates', len(found), 'valid codes', len(good))
miss = Counter(frozenset(e for e in combinations(range(8),2) if not any(set(e)<=set(t) for t in p)) for p in good)
print('distinct omitted-pair sets', len(miss), 'counts', Counter(miss.values()), 'each a perfect matching', all(len(m)==4 and len(set().union(*m))==8 for m in miss))
ex = tuple(sorted(tuple(sorted({j,(j+1)%8,(j+3)%8})) for j in range(8)))
print('cyclic witness valid', ok_code(ex), ex in set(tuple(sorted(p)) for p in good))
# Necessity of the restriction used in the search (pairs together <=1, degree exactly 3) is checked by a
# random/structured sanity: any panel with a repeated pair or a record in <3 tests fails ok_code.
import random
random.seed(1); bad=0
for _ in range(20000):
    p=[tuple(sorted(random.sample(range(8),random.choice([1,2,3])))) for _ in range(8)]
    if ok_code(p):
        degs=[sum(v in t for t in p) for v in range(8)]
        pr=Counter(e for t in p for e in combinations(t,2))
        if min(degs)<3 or (pr and max(pr.values())>1): bad+=1
print('random panels violating the search restriction yet valid:', bad)

