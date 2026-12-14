
import sympy, time
from sympy import isprime, nextprime
def wil(n,p):
    k=p-1-n
    f=1
    for i in range(2,k+1): f=f*i%p
    s=-1 if k%2 else 1
    return (-pow(s*f%p,-1,p))%p
# validation 1
import math
ok=True
for n in range(10,301):
    p=n
    for _ in range(4):
        p=nextprime(p)
        if wil(n,p)!=math.factorial(n)%p: ok=False
print("val1",ok)
bad=False
for n in (4,5,7):
    for p in sympy.primerange(n+1,1000):
        a=(wil(n,p)+1)%p
        if a!=0 and pow(a,(p-1)//2,p)==p-1: bad=True
print("val2 neg control found nonresidue:",bad)
t=time.time()
base=10**15
maxprimes=0; fails=[]; dist={}
slice_ok=[0]*10
for n in range(base+1, base+10001):
    p=n; found=False
    for c in range(1,201):
        p=nextprime(p)
        k=p-1-n
        f=1
        for i in range(2,k+1): f=f*i%p
        if k%2: f=-f%p
        nf=(-pow(f,-1,p))%p
        a=(nf+1)%p
        if a!=0 and pow(a,(p-1)//2,p)==p-1:
            found=True; maxprimes=max(maxprimes,c); dist[c]=dist.get(c,0)+1; break
    if found: slice_ok[(n-base-1)//1000]+=1
    else: fails.append(n)
print("slices ok",slice_ok,"fails",len(fails),fails[:10],"maxcand",maxprimes,"dist",sorted(dist.items())[:8],"time",time.time()-t)
