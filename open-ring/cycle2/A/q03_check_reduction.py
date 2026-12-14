# (1) random-assignment test of the CRT reduction formulas  (2) exhaustive enumeration for S6 reduced (no solver)
import math, random, itertools
import numpy as np
from q03_verify import SETS, coverage
random.seed(1)
# (1)
bad=0
for trial in range(200):
    # S5
    res={m:random.randrange(m) for m in SETS['S5']}
    c,L=coverage(SETS['S5'],res)
    xs=np.arange(4725); cov=np.zeros(4725,bool)
    for m in SETS['S5']:
        if m!=33: cov|=(xs%m==res[m])
    U=int((~cov).sum()); Ua=int(((~cov)&(xs%3==res[33]%3)).sum())
    if L-c!=11*U-Ua: bad+=1
    # S6 (delta33!=delta11, eps39!=eps13 enforced)
    res={m:random.randrange(m) for m in SETS['S6']}
    while res[33]%11==res[11]: res[33]=random.randrange(33)
    while res[39]%13==res[13]: res[39]=random.randrange(39)
    c,L=coverage(SETS['S6'],res)
    xs=np.arange(315); cov=np.zeros(315,bool)
    for m in (3,5,7,9,15,21,35): cov|=(xs%m==res[m])
    t=xs%3; w=(10-(t==res[33]%3))*(12-(t==res[39]%3))
    if L-c!=int(w[~cov].sum()): bad+=1
print('reduction formula mismatches in 400 random assignments:',bad)
# (2) exhaustive S6 on Z_315: r3=r5=r7=0 fixed; enumerate r9,r15,r21,r35 and 9 alpha combos
xs=np.arange(315); t=xs%3
cov0=(xs%3==0)|(xs%5==0)|(xs%7==0)
best=None; n=0
masks9=[xs%9==r for r in range(9)]; masks15=[xs%15==r for r in range(15)]; masks21=[xs%21==r for r in range(21)]; masks35=[xs%35==r for r in range(35)]
W=[((10-(t==a))*(12-(t==b))) for a in range(3) for b in range(3)]
for r9 in range(9):
  c9=cov0|masks9[r9]
  for r15 in range(15):
    c15=c9|masks15[r15]
    for r21 in range(21):
      c21=c15|masks21[r21]
      for r35 in range(35):
        unc=~(c21|masks35[r35]); n+=1
        for w in W:
            v=int(w[unc].sum())
            if best is None or v<best[0]: best=(v,r9,r15,r21,r35)
print('S6 exhaustive over',n,'assignments x 9 alpha combos: min uncovered',best[0],'=> max covered',45045-best[0],'at',best)
