
import sys, time, math
from ortools.sat.python import cp_model
def solve(S, tl, fixmod=None):
    L=1
    for m in S: L=L*m//math.gcd(L,m)
    md=cp_model.CpModel()
    sel={m:[md.NewBoolVar(f"s{m}_{r}") for r in range(m)] for m in S}
    for m in S: md.AddExactlyOne(sel[m])
    big=max(S) if fixmod is None else fixmod
    md.Add(sel[big][0]==1)
    u=[]
    for x in range(L):
        v=md.NewBoolVar(f"u{x}")
        md.AddBoolOr([sel[m][x%m] for m in S]+[v])  # v true if uncovered (forced)
        u.append(v)
    md.Minimize(sum(u))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=8
    t=time.time(); st=s.Solve(md)
    print(S,"L",L,"status",s.StatusName(st),"min uncovered",s.ObjectiveValue(),"bound",s.BestObjectiveBound(),"=> M",L-s.ObjectiveValue(),"UB M",L-s.BestObjectiveBound(),"time",round(time.time()-t,1),flush=True)
    return [ (m,[r for r in range(m) if s.Value(sel[m][r])][0]) for m in S]
if __name__=="__main__":
    S=eval(sys.argv[1]); tl=float(sys.argv[2])
    print(solve(S,tl))
