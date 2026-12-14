
import sys,json,math
from ortools.sat.python import cp_model
def solve(mods,fixed,tl,tag):
    P=math.lcm(*mods)
    m=cp_model.CpModel()
    x={(i,r):m.NewBoolVar(f"x{i}_{r}") for i,mm in enumerate(mods) for r in range(mm)}
    for i,mm in enumerate(mods): m.AddExactlyOne([x[i,r] for r in range(mm)])
    for i,r in fixed: m.Add(x[i,r]==1)
    y=[m.NewBoolVar(f"y{n}") for n in range(P)]
    for n in range(P): m.AddBoolOr([x[i,n%mm] for i,mm in enumerate(mods)]+[y[n].Not()])
    m.Maximize(sum(y))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=8
    st=s.Solve(m)
    res=[next(r for r in range(mm) if s.Value(x[i,r])) for i,mm in enumerate(mods)]
    cov=sum(any(n%mm==res[i] for i,mm in enumerate(mods)) for n in range(P))
    out=dict(tag=tag,mods=mods,P=P,status=s.StatusName(st),obj=s.ObjectiveValue(),bound=s.BestObjectiveBound(),residues=res,recount=cov,time=s.WallTime())
    print(json.dumps(out),flush=True); return out
job=sys.argv[1]
if job=='E2':
    M=[3,5,7,11,13,15,21,33,35,39]
    solve(M,[(i,0) for i in range(5)],600,'E2_full_primes_fixed0')
    solve([15,21,33,35,39],[(0,0)],600,'E2_composites_only')
if job=='E1':
    M=[3,5,7,9,15,21,25,27,35,45]
    solve(M,[(0,0),(1,0),(2,0)],3000,'E1core_for_E3')
