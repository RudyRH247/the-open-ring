# Sanity test of the Wilson-route n! mod p and Jacobi code used in check1, against brute force on small primes.
import math, importlib.util, sys, random
src=open('check1_bsd_brocard_gal_elf.py').read()
ns={}
exec(src.split('# ---- Brocard')[1].split('L=10**15')[0].replace("W=json.load(open(B+'open_equations/witnesses.json'))",'W=[]').replace("out['broc_rows']=len(W)",''), {'json':__import__('json'),'B':''}, ns)
mr, jac = ns['mr'], ns['jac']
bad=0
for p in [p for p in range(3,3000) if all(p%q for q in range(2,int(p**.5)+1))]:
    assert mr(p)
    prod=1;k=p-1;res={}
    for n in range(p-2,0,-1):
        while k>n: prod=prod*k%p; k-=1
        res[n]=(-pow(prod,-1,p))%p
    for n in random.sample(range(1,p-1),min(20,p-2)):
        if res[n]!=math.factorial(n)%p: bad+=1
    for a in range(1,min(p,60)):
        e=pow(a,(p-1)//2,p); e=-1 if e==p-1 else e
        if jac(a,p)!=e: bad+=1
assert not mr(1000000000010019*3) 
print('sanity failures', bad)
