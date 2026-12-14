# CRT-reduced exact solvers for Q-03.  Reduction (stated & proven in results.md):
#  S5: L=51975=4725*11, coprime. Only modulus 33 involves the prime 11. Moduli other than 33 live on Z_4725.
#      min #uncovered = min over assignments of F on Z_4725 and alpha33 in {0,1,2} of  11*U - U_alpha33,
#      U = #x in Z_4725 not covered by F, U_alpha = #such x with x%3==alpha.
#  S6: L=45045=315*11*13. Moduli 11,13,33,39 involve 11/13; others live on Z_315.
#      min #uncovered = min over F on Z_315, (alpha33,alpha39) in {0,1,2}^2 of sum_{x uncovered by F} (11-dt)(13-et),
#      t=x%3, dt=1+[alpha33==t], et=1+[alpha39==t]  (delta33!=delta11, eps39!=eps13 WLOG: otherwise strictly fewer covered)
import sys, math, time, json, itertools
import numpy as np
from ortools.sat.python import cp_model
name=sys.argv[1]; tl=float(sys.argv[2]); workers=int(sys.argv[3])
def solve(mods,Lp,weight,tl):
    m=cp_model.CpModel()
    y={mm:[m.NewBoolVar(f'y{mm}_{r}') for r in range(mm)] for mm in mods}
    for mm in mods: m.AddExactlyOne(y[mm])
    for mm in (3,5,7): m.Add(y[mm][0]==1)    # translation symmetry (3,5,7 pairwise coprime => any triple of residues can be shifted to 0)
    u=[]
    for x in range(Lp):
        v=m.NewBoolVar(f'u{x}')
        m.AddBoolOr([v]+[y[mm][x%mm] for mm in mods])   # uncovered unless some modulus covers
        u.append(v)
    m.Minimize(sum(int(weight[x])*u[x] for x in range(Lp)))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers
    st=s.Solve(m)
    res={mm:[r for r in range(mm) if s.Value(y[mm][r])][0] for mm in mods} if st in(cp_model.OPTIMAL,cp_model.FEASIBLE) else None
    return s.StatusName(st),s.ObjectiveValue(),s.BestObjectiveBound(),res
out=[]
t0=time.time()
if name=='S5':
    mods=[3,5,7,9,15,21,25,27,35,45]; Lp=4725; L=51975
    xs=np.arange(Lp)
    for al in range(3):
        w=11-(xs%3==al).astype(int)
        st,obj,bd,res=solve(mods,Lp,w,tl/3)
        print('alpha33',al,st,'min objective',obj,'bound',bd,'time',round(time.time()-t0,1),flush=True)
        out.append(dict(alpha33=al,status=st,obj=obj,bound=bd,res=res))
else:
    mods=[3,5,7,9,15,21,35]; Lp=315; L=45045
    xs=np.arange(Lp)
    for a33,a39 in itertools.product(range(3),range(3)):
        t=xs%3
        w=(11-1-(t==a33))*(13-1-(t==a39))
        st,obj,bd,res=solve(mods,Lp,w,tl/9)
        print('alpha33',a33,'alpha39',a39,st,'min uncovered',obj,'bound',bd,'time',round(time.time()-t0,1),flush=True)
        out.append(dict(alpha33=a33,alpha39=a39,status=st,obj=obj,bound=bd,res=res))
json.dump(out,open(f'q03_{name}_reduced.json','w'),indent=1)
best=min(out,key=lambda o:o['obj'])
print('BEST',best)
