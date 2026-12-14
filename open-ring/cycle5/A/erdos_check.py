
import itertools, json, time
t0=time.time()
def cls(N,m,r): 
    b=0
    for x in range(r,N,m): b|=1<<x
    return b
# ---- E2 ----
N=15015
P=[3,5,7,11,13]; Cm=[15,21,33,35,39]
prime_cov=0
for p in P: prime_cov|=cls(N,p,0)
pc=prime_cov.bit_count(); print('E2 prime-only covered',pc,'uncovered',N-pc)
good={m:[r for r in range(m) if all(r%p!=0 for p in P if m%p==0)] for m in Cm}
print('good class counts',{m:len(v) for m,v in good.items()}, 'combos',eval('*'.join(str(len(v)) for v in good.values())))
C={m:[cls(N,m,r)&~prime_cov for r in good[m]] for m in Cm}
print('per-class new coverage sizes',{m:C[m][0].bit_count() for m in Cm},'sum',sum(C[m][0].bit_count() for m in Cm))
best=0;bestc=None
for a in C[15]:
  for b in C[21]:
    ab=a|b
    for c in C[33]:
      abc=ab|c
      for d in C[35]:
        abcd=abc|d
        for e in C[39]:
          v=(abcd|e).bit_count()
          if v>best: best=v
print('E2 exact max composite extra',best,'total',pc+best,'uncovered',N-pc-best,time.time()-t0)
# composites alone (no primes), symmetry-free brute force with fixed reductions
allc={m:[cls(N,m,r) for r in range(m)] for m in Cm}
best2=0
# WLOG 15-class=0, 21 class 7-part 0, 33 11-part 0, 39 13-part 0 (independent translations per prime component)
from itertools import product
def crt(rs,ms):
    from math import prod
    M=prod(ms); x=0
    for r,m in zip(rs,ms):
        Mi=M//m; x+=r*Mi*pow(Mi,-1,m)
    return x%M
for r21_3,r33_3,r35_5,r35_7,r39_3 in product(range(3),range(3),range(5),range(7),range(3)):
    s=allc[15][0]|allc[21][crt([r21_3,0],[3,7])]|allc[33][crt([r33_3,0],[3,11])]|allc[35][crt([r35_5,r35_7],[5,7])]|allc[39][crt([r39_3,0],[3,13])]
    best2=max(best2,s.bit_count())
print('E2 composites-only (no primes) exact max coverage',best2,'of',N)
# ---- E1/E3 core: S'={3,5,7,9,15,21,25,27,35,45} on Z27xZ25 x Z7 ----
# encode point (a,b) a in Z27, b in Z25 -> index a*25+b ; 675 points
def S(pred): 
    v=0
    for a in range(27):
        for b in range(25):
            if pred(a,b): v|=1<<(a*25+b)
    return v
c3=S(lambda a,b:a%3==0); c5=S(lambda a,b:b%5==0)
base=c3|c5
o9=[S(lambda a,b,r=r:a%9==r) for r in [1]]  # WLOG 1 (symmetry: a->a+3k, a->-a)
o27=[S(lambda a,b,r=r:a==r) for r in range(27) if r%3!=0]
o25=[S(lambda a,b,r=r:b==r) for r in range(25) if r%5!=0]
o15=[S(lambda a,b,r=r:(a%3,b%5)==r) for r in itertools.product([1,2],[1,2,3,4])]
o45=[S(lambda a,b,r=r:(a%9,b%5)==r) for r in itertools.product([x for x in range(9) if x%3],[1,2,3,4])]
A=[S(lambda a,b,r=r:a%3==r) for r in range(3)]
Bc=[S(lambda a,b,r=r:b%5==r) for r in range(5)]
best3=0;arg=None
for x9 in o9:
  u1=base|x9
  for x27 in o27:
    u2=u1|x27
    for x25 in o25:
      u3=u2|x25
      for x15 in o15:
        u4=u3|x15
        for x45 in o45:
          U=u4|x45
          nu=~U
          ex=max((a&nu).bit_count() for a in A)+max((b&nu).bit_count() for b in Bc)
          v=675+6*U.bit_count()+ex
          if v>best3: best3=v
print("S' (E1 set) exact max coverage of 4725:",best3,'uncovered',4725-best3)
E3=4725+10*best3
print('E3 exact max coverage',E3,'of 51975, uncovered',51975-E3, 'time',time.time()-t0)
json.dump(dict(E2_prime_uncovered=N-pc,E2_composite_extra_max=best,E2_total_max=pc+best,E2_composites_only_max=best2,E1_max=best3,E3_max=E3),open('/workspace/open-ring/cycle5/A/erdos_results.json','w'))
