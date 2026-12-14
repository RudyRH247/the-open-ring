
import sys,json
sys.argv=['x','none']
exec(open('/workspace/open-ring/cycle5/B/cover.py').read().split("job=sys.argv[1]")[0])
solve([3,5,7,9,15,21,25,27,35,45],[],1200,'E1core_nosym')
solve([3,5,7,11,13,15,21,33,35,39],[],1200,'E2_full_nosym')
M=[3,5,7,9,11,15,21,25,27,35,45]; res={3:0,5:0,7:0,9:8,15:7,21:10,25:3,27:23,35:1,45:2,11:0}
cov=sum(any(n%m==res[m] for m in M) for n in range(51975)); print('E3 direct enumeration covered',cov,'uncovered',51975-cov)
# Witness verification
w=json.load(open('/workspace/open-ring/sources/upload1/evidence_bundle/open_equations/witnesses.json'))
lo=10**15+1; hi=10**15+10000
from collections import defaultdict
byp=defaultdict(set)
for n,p in w: byp[p].add(n)
bad=0
from sympy import isprime
for p,ns in byp.items():
    assert isprime(p) and p>hi
    prod=1
    for j in range(lo+1,p): prod=prod*j%p
    fact=(-pow(prod,-1,p))%p  # lo!
    for n in range(lo,hi+1):
        if n!=lo: fact=fact*n%p
        if n in ns and pow((fact+1)%p,(p-1)//2,p)!=p-1: bad+=1
print('witness rows',len(w),'distinct n',len({n for n,_ in w}),'range ok',min(n for n,_ in w)==lo and max(n for n,_ in w)==hi,'distinct primes',len(byp),'bad',bad)
