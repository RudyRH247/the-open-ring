
import json, math, numpy as np, csv, sys
sys.path.insert(0,'.')
res=json.load(open('pilot_runs.json')); T=300000
from collections import defaultdict
by=defaultdict(dict)
for o in res: by[(o['cond'],o['delta'])][o['seed']]=o
seeds=sorted(by[('open',None)])
GRID=[1.4,1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0]
tot=0
for v in ('B','B_fixed'):
    for dl in GRID:
        tot+=sum((by[(v,dl)][s]['t099'] or T) for s in seeds)
print('pilot early-stop steps per seed (18 cells):', tot/len(seeds))
# selection on pilot (as v4 rule)
for v in ('B','B_fixed'):
    J={dl: math.fsum(math.log(by[(v,dl)][s]['t099'] or T) for s in seeds)/len(seeds) for dl in GRID}
    m=min(J.values()); star=min(d for d in GRID if J[d]-m<=1e-9)
    print(v,'J',{k:round(x,4) for k,x in J.items()},'star',star)
# bootstrap-based selection stability: resample 64 pilot seeds 2000 times, see delta* distribution
rng=np.random.default_rng(1)
for v in ('B','B_fixed'):
    M=np.array([[math.log(by[(v,dl)][s]['t099'] or T) for s in seeds] for dl in GRID])
    cnt=defaultdict(int)
    for _ in range(2000):
        idx=rng.integers(0,64,64); J=M[:,idx].mean(1); cnt[GRID[int(np.argmin(J))]]+=1
    print(v,'delta* stability',dict(sorted(cnt.items())))
# power: normal approx and bootstrap-sim for n=256 at theta=ln1.25
th=math.log(1.25)
from statistics import NormalDist
Z=NormalDist()
def psup(mu,sd,n): se=sd/math.sqrt(n); return 1-Z.cdf((th-mu)/se) if False else min(1-Z.cdf((th-mu)/se), 1-Z.cdf((0-mu)/se+1.96))
for name,mu,sd in (('B2.4 vs open',0.725,0.462),('B2.2 vs open',0.650,0.511),('B2.0 vs open',0.507,0.642),('B2.4 vs null',0.714,0.447),('B2.0 vs null',0.575,0.711),('Bf2.0 vs open',0.700,0.509),('Bf2.0 vs null',0.767,0.462),('worst-case half effect',0.36,0.71)):
    for n in (128,256):
        se=sd/math.sqrt(n)
        p=Z.cdf((mu-th)/se)  # P(Dhat>=theta) approx; CI lo>0 implied when theta>1.96 se
        print(name,'n',n,'SE %.4f'%se,'P(D>=theta) %.4f'%p, 'minimal detectable mu (80%%) %.3f'%(th+0.8416*se), 'P(FALSIFIED) %.2e'%Z.cdf((th-1.96*se-mu)/se))
