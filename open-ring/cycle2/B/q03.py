#!/usr/bin/env python3
"""Q-03: maximize coverage of Z_L by one residue class per odd modulus. CP-SAT + brute-force verification.
usage: q03.py NAME WORKERS TIMELIMIT_S"""
import sys, math, json, time
from math import gcd
from functools import reduce
import numpy as np
from ortools.sat.python import cp_model
SETS={'S5':[3,5,7,9,15,21,25,27,33,35,45],'S6':[3,5,7,9,11,13,15,21,33,35,39]}
name=sys.argv[1]; workers=int(sys.argv[2]); tl=float(sys.argv[3]); nofix=(len(sys.argv)>4 and sys.argv[4]=='nofix')
mods=SETS[name]
L=reduce(lambda a,b:a*b//gcd(a,b),mods)
print(name,mods,'L=',L,flush=True)
def brute(res):
    x=np.arange(L); cov=np.zeros(L,bool)
    for m,a in zip(mods,res): cov|=(x%m==a)
    return int(cov.sum())
# Symmetry breaking (translation x->x+t is a bijection of Z_L, maps residue a_m -> a_m+t mod m):
# fix one modulus per prime-power top (27 or 9 -> use largest power of each prime) to residue 0.
pp={}
for m in mods:
    for p in (3,5,7,11,13):
        if m%p==0:
            e=0;mm=m
            while mm%p==0: mm//=p;e+=1
            if p not in pp or pp[p][0]<e: pp[p]=(e,m)
fixed={}
for p,(e,m) in ([] if nofix else pp.items()):
    # fix residue of m modulo p^e; if m is exactly p^e fix a_m=0 directly, else fix (a_m mod p^e)=0
    fixed[m]=fixed.get(m,[])+[p**e]
print('symmetry fix (modulus -> prime powers whose residue fixed to 0):',fixed,flush=True)
model=cp_model.CpModel()
r={m:[model.NewBoolVar(f'r{m}_{a}') for a in range(m)] for m in mods}
for m in mods:
    model.AddExactlyOne(r[m])
    for q in fixed.get(m,[]):
        # a mod q == 0
        for a in range(m):
            if a%q!=0: model.Add(r[m][a]==0)
cov=[model.NewBoolVar(f'c{x}') for x in range(L)]
for x in range(L):
    model.AddBoolOr([r[m][x%m] for m in mods]+[cov[x].Not()])
model.Maximize(sum(cov))
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers
s.parameters.log_search_progress=True
t0=time.time()
st=s.Solve(model)
print('status',s.StatusName(st),'time',round(time.time()-t0,1),flush=True)
out={'set':name,'mods':mods,'L':L,'status':s.StatusName(st)}
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    res=[next(a for a in range(m) if s.Value(r[m][a])) for m in mods]
    out.update(residues=res,cp_obj=int(s.ObjectiveValue()),upper=int(s.BestObjectiveBound()),brute=brute(res))
    out['full_covering']=(out['brute']==L)
print(json.dumps(out),flush=True)
json.dump(out,open(f'q03_{name}'+('_nofix' if nofix else '')+'.json','w'))
