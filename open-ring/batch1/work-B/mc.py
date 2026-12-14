
import sys, math, time
from math import lcm
from ortools.sat.python import cp_model
import ortools
mods=[int(x) for x in sys.argv[1].split(',')]
tl=float(sys.argv[2]); workers=int(sys.argv[3])
L=1
for m in mods: L=lcm(L,m)
print("mods",mods,"L",L,"ortools",ortools.__version__,flush=True)
M=cp_model.CpModel()
x={m:[M.NewBoolVar(f"x{m}_{a}") for a in range(m)] for m in mods}
for m in mods: M.AddExactlyOne(x[m])
big=max(mods)
M.Add(x[big][0]==1)  # translation symmetry: shift so residue of largest modulus is 0
y=[M.NewBoolVar(f"y{i}") for i in range(L)]
for i in range(L):
    # y[i] <= OR of covering literals
    M.AddBoolOr([x[m][i%m] for m in mods]).OnlyEnforceIf(y[i])
M.Maximize(sum(y))
S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=tl; S.parameters.num_workers=workers
t=time.time()
st=S.Solve(M)
print("status",S.StatusName(st),"obj",S.ObjectiveValue(),"bound",S.BestObjectiveBound(),"L",L,"time",round(time.time()-t,1),flush=True)
sol={m:[a for a in range(m) if S.Value(x[m][a])] for m in mods} if st in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None
print(sol)
