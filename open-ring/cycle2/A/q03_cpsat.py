import sys, math, time, json
import numpy as np
from ortools.sat.python import cp_model
SETS={'S5':[3,5,7,9,15,21,25,27,33,35,45],'S6':[3,5,7,9,11,13,15,21,33,35,39]}
name=sys.argv[1]; tl=float(sys.argv[2]); mods=SETS[name]
L=math.lcm(*mods); print(name,mods,'L=',L,flush=True)
m=cp_model.CpModel()
y={mm:[m.NewBoolVar(f'y{mm}_{r}') for r in range(mm)] for mm in mods}
for mm in mods: m.AddExactlyOne(y[mm])
# symmetry: translation x->x+t (t any mod L) shifts every residue; 3,5,7 pairwise coprime so fix r3=r5=r7=0
for mm in (3,5,7): m.Add(y[mm][0]==1)
c=[]
xs=np.arange(L)
for x in range(L):
    lits=[y[mm][x%mm] for mm in mods]
    cv=m.NewBoolVar(f'c{x}')
    m.AddBoolOr(lits).OnlyEnforceIf(cv)   # c_x -> some modulus covers x
    c.append(cv)
m.Maximize(sum(c))
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=8; s.parameters.log_search_progress=True
t=time.time(); st=s.Solve(m)
print('STATUS',s.StatusName(st),'obj',s.ObjectiveValue(),'bound',s.BestObjectiveBound(),'time',time.time()-t)
res={mm:[r for r in range(mm) if s.Value(y[mm][r])][0] for mm in mods}
print('RES',res)
cov=np.zeros(L,bool)
for mm,r in res.items(): cov|=(xs%mm==r)
print('BRUTE coverage',int(cov.sum()),'/',L,'full' if cov.all() else 'not full')
json.dump(dict(set=name,mods=mods,L=L,status=s.StatusName(st),obj=s.ObjectiveValue(),bound=s.BestObjectiveBound(),residues=res,brute=int(cov.sum())),open(f'q03_{name}_cpsat.json','w'))
