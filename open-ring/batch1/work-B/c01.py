
import sympy, time, math
from sympy import isprime, nextprime
t=time.time()
def wilson_fact_mod(n,p):
    k=p-1-n
    f=1
    for i in range(2,k+1): f=f*i%p
    if k%2: f=-f
    f%=p
    return (-pow(f,-1,p))%p
# validation 1
bad=0; cnt=0
for n in range(10,301):
    p=n
    for _ in range(6):
        p=nextprime(p)
        bf=math.factorial(n)%p
        cnt+=1
        if bf!=wilson_fact_mod(n,p): bad+=1
print("val1 comparisons",cnt,"mismatches",bad)
# validation 2 negative control
nonres=0
for n in (4,5,7):
    assert math.factorial(n)+1 in (25,121,5041)
    for p in sympy.primerange(n+1,1001):
        a=(wilson_fact_mod(n,p)+1)%p
        if a!=0 and pow(a,(p-1)//2,p)==p-1: nonres+=1
print("val2 negative-control non-residues found",nonres)
# also check against actual math.sqrt for squares small n
# main
N0=10**15
primes=[]
p=N0
while p<N0+10000+ 400*40:
    p=nextprime(p); primes.append(p)
print("primes",len(primes),primes[0],primes[-1],time.time()-t)
import bisect
fails=[];slice_ok=[0]*10; maxtried=0; maxk=0; tried_hist={}
for n in range(N0+1,N0+10001):
    i=bisect.bisect_right(primes,n)
    found=False
    for j in range(i,min(i+200,len(primes))):
        p=primes[j]
        a=(wilson_fact_mod(n,p)+1)%p
        if a!=0 and pow(a,(p-1)//2,p)==p-1:
            found=True; tried=j-i+1; maxtried=max(maxtried,tried); maxk=max(maxk,p-1-n); tried_hist[tried]=tried_hist.get(tried,0)+1
            break
    if found: slice_ok[(n-N0-1)//1000]+=1
    else: fails.append(n)
print("slice witness counts",slice_ok)
print("fails",len(fails),fails[:10])
print("max primes tried",maxtried,"max k",maxk, sorted(tried_hist.items())[:10])
print("time",time.time()-t, "sympy", sympy.__version__)
# independent re-verification of 20 random witnesses with brute-force-free check: recompute with pow via different route? 
