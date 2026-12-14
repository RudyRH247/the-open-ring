#!/usr/bin/env python3
"""Q-03 S5 via CRT reduction.
Z_51975 = Z_27 x Z_25 x Z_7 x Z_11 (x -> (u,v,w,z)). Only modulus 33 involves the prime 11, via (u mod 3, z).
Covered set = C0 x Z_11  union  {u%3==s, z==c}, where C0 in Z_4725 is covered by the other 10 moduli.
|covered| = 11*|C0| + #{(u,v,w) not in C0 : u%3==s}.  (c is free.)
Maximize over 10 residues + s with CP-SAT on 4725 points. Then rebuild a full residue vector for all 11 moduli
and brute-force its coverage on all 51975 integers (independent check of the reduction).
Also: reduction formula is cross-checked against brute force on random assignments."""
import sys, json, time, random
from math import gcd
import numpy as np
from ortools.sat.python import cp_model
tl=float(sys.argv[1]); workers=int(sys.argv[2])
mods=[3,5,7,9,15,21,25,27,33,35,45]; L=51975
M0=[m for m in mods if m!=33]
N=27*25*7
def uvw(x): return (x%27, x%25, x%7)   # same as residues of integer x mod 27,25,7 (x in Z_4725)
def brute(res):
    x=np.arange(L); cov=np.zeros(L,bool)
    for m,a in zip(mods,res): cov|=(x%m==a)
    return int(cov.sum())
def reduced_value(res10,s):
    x=np.arange(N); cov=np.zeros(N,bool)
    for m,a in zip(M0,res10): cov|=(x%m==a)
    return int(11*cov.sum()+((~cov)&(x%3==s)).sum())
# cross-check on random assignments
random.seed(1)
for _ in range(20):
    res=[random.randrange(m) for m in mods]
    res10=[a for m,a in zip(mods,res) if m!=33]; a33=res[mods.index(33)]
    assert brute(res)==reduced_value(res10,a33%3),'REDUCTION MISMATCH'
print('reduction formula matches brute force on 20 random assignments',flush=True)
model=cp_model.CpModel()
r={m:[model.NewBoolVar(f'r{m}_{a}') for a in range(m)] for m in M0}
for m in M0: model.AddExactlyOne(r[m])
S=[model.NewBoolVar(f's{i}') for i in range(3)]; model.AddExactlyOne(S)
# symmetry: translations of (u,v,w) (u mod 27 shift, v mod 25, w mod 7) -> fix a27=0,a25=0,a7=0
for m,q in ((27,27),(25,25),(7,7)):
    for a in range(m):
        if a%q!=0: model.Add(r[m][a]==0)
e=[model.NewBoolVar(f'e{x}') for x in range(N)]
d=[model.NewBoolVar(f'd{x}') for x in range(N)]
for x in range(N):
    model.AddBoolOr([r[m][x%m] for m in M0]+[e[x].Not()])
    model.AddImplication(d[x],S[x%3])
    model.Add(d[x]+e[x]<=1)
model.Maximize(11*sum(e)+sum(d))
sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=workers
sv.parameters.log_search_progress=True
t0=time.time(); st=sv.Solve(model)
print('status',sv.StatusName(st),'time',round(time.time()-t0,1),flush=True)
out={'set':'S5','mods':mods,'L':L,'status':sv.StatusName(st)}
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    res10=[next(a for a in range(m) if sv.Value(r[m][a])) for m in M0]
    s=next(i for i in range(3) if sv.Value(S[i]))
    # full vector: a33 with a33%3==s, a33%11==0 -> CRT
    a33=next(a for a in range(33) if a%3==s and a%11==0)
    res=[]
    for m in mods: res.append(a33 if m==33 else res10[M0.index(m)])
    out.update(residues=res,cp_obj=int(sv.ObjectiveValue()),upper=int(sv.BestObjectiveBound()),brute=brute(res),reduced_value=reduced_value(res10,s))
    out['full_covering']=(out['brute']==L)
print(json.dumps(out),flush=True)
json.dump(out,open('q03_S5_reduced.json','w'))
