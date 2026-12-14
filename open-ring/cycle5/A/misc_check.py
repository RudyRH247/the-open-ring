
from math import comb,gcd,isqrt
from sympy import prime, primepi, totient
from fractions import Fraction as F
truth={1:sum(range(1,101))==5050,2:comb(10,3)==120,3:123456789%9==0,4:gcd(1071,462)==21,5:12*18//gcd(12,18)==36,
6:sum(1 for x in range(15) if x%3==0 or x%5==0)==7,7:round(2**.5,4)==1.4142,8:primepi(49)==15,9:36==72,10:comb(10,3)==210,
11:prime(100)==541,12:pow(3,5,7)==3,13:gcd(1071,462)==42,14:primepi(49)==16,15:totient(36)==12,16:2**10==1024,17:5040==5040,
18:min(x for x in range(1,100) if not(x%3==0 or x%5==1))==2,19:totient(36)==18,20:2**10==1025,21:prime(100)==547,
22:round(float(F(1,3)+F(1,5)+F(1,7)+F(1,9)+F(1,11)),4)==0.9718,23:55==55,24:pow(3,5,7)==5}
false=[k for k,v in truth.items() if not v]; print('false ids',false, 'recip sum',float(F(1,3)+F(1,5)+F(1,7)+F(1,9)+F(1,11)))
# E3 sanity: hill-climb on the full 51975 system; must reach but never exceed 41575
import random
N=51975; M=[3,5,7,9,11,15,21,25,27,35,45]
masks={m:[sum(1<<x for x in range(r,N,m)) for r in range(m)] for m in M}
best=0;rng=random.Random(5)
for rest in range(6):
    ch={m:rng.randrange(m) for m in M}
    improved=True
    while improved:
        improved=False
        for m in M:
            others=0
            for k in M:
                if k!=m: others|=masks[k][ch[k]]
            vals=[(others|masks[m][r]).bit_count() for r in range(m)]
            r=max(range(m),key=lambda i:vals[i])
            if vals[r]>vals[ch[m]]: ch[m]=r; improved=True
    v=0
    for k in M: v|=masks[k][ch[k]]
    best=max(best,v.bit_count())
print('E3 hill-climb best',best)
