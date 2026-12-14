
from itertools import combinations
from collections import Counter
import math
n=10
eid = {}
for i,(a,b) in enumerate(combinations(range(n),2)): eid[(a,b)] = 1<<i
cuts = [sum(eid[e] for e in combinations(S,2)) for S in combinations(range(n),4)]
def run(n0):
    hist = Counter(); deg=[3]*n
    for v in n0: deg[v]-=1
    deg[0]=0
    start = sum(eid[(0,v)] for v in n0)
    def rec(g):
        i = next((v for v in range(n) if deg[v]), None)
        if i is None:
            hist[max(bin(g & c).count('1') for c in cuts)] += 1; return
        cand = [v for v in range(i+1,n) if deg[v] and not (g & eid[(i,v)])]
        k = deg[i]
        for grp in combinations(cand, k):
            deg[i]=0
            for v in grp: deg[v]-=1
            rec(g | sum(eid[(i,v)] for v in grp))
            for v in grp: deg[v]+=1
            deg[i]=k
    rec(start); return hist
h1 = run((1,2,3)); h2 = run((7,8,9))
print('N0=123', sorted(h1.items()), sum(h1.values()))
print('N0=789', sorted(h2.items()), sum(h2.values()))
print('scaled', sorted((k,84*v) for k,v in h1.items()), 84*sum(h1.values()))
print('Petersen labeled copies 10!/120 =', math.factorial(10)//120)

