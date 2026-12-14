
import json, math, numpy as np, csv
th = math.log(1.5)
rows = json.load(open('/workspace/open-ring/cycle8/exp1v5/design/design_runs.json'))
D = {}
for r in rows: D[(r['seed'], r['condition'], r['delta'])] = r
seeds = list(range(900,964))
def ts(r, c='099'):
    v = r['tau_'+c]; return 300000 if v is None else max(1, v)
def lr(x, y, c='099'): return np.array([math.log(ts(D[(s,)+y],c)) - math.log(ts(D[(s,)+x],c)) for s in seeds])
op=('open',None); ct=('control',None)
print('censoring@0.99 (of 64):')
for k in sorted(set((r['condition'], r['delta']) for r in rows), key=str):
    print('  ',k, sum(D[(s,)+k]['tau_099'] is None for s in seeds), ' median tau99', np.median([ts(D[(s,)+k]) for s in seeds]), ' median tau90', np.median([ts(D[(s,)+k],'090') for s in seeds]), ' cens@0.9', sum(D[(s,)+k]['tau_090'] is None for s in seeds))
bands={'B':[2.0,2.2,2.4,2.6],'B_fixed':[1.8,2.0,2.2,2.4,2.6]}
nullname={'B':'N_B','B_fixed':'N_Bf'}
tests={}
for V,ds in bands.items():
    for d in ds:
        g=(V,d); nl=(nullname[V],d)
        xo=lr(g,op); xn=lr(g,nl)
        ni=np.array([D[(s,)+g]['R_last10']-D[(s,)+op]['R_last10'] for s in seeds])
        v1=np.array([(D[(s,)+g]['mean_absdiff_fail']-D[(s,)+g]['mean_absdiff_pass'])-(D[(s,)+nl]['mean_absdiff_fail']-D[(s,)+nl]['mean_absdiff_pass']) for s in seeds if D[(s,)+g]['n_fail'] and D[(s,)+nl]['n_fail'] and D[(s,)+g]['n_pass'] and D[(s,)+nl]['n_pass']])
        x90c=lr(g,ct,'090'); x90o=lr(g,op,'090')
        tests[(V,d)]=dict(open=xo,null=xn,ni=ni,v1=v1)
        def pw(x,bar):
            se=x.std(ddof=1)/16; return 0.5*(1+math.erf(((x.mean()-bar)/se-1.96)/math.sqrt(2)))
        print(f"{V}({d}): vs open D {xo.mean():+.3f} sd {xo.std(ddof=1):.3f} P {pw(xo,th):.3f} | vs null D {xn.mean():+.3f} sd {xn.std(ddof=1):.3f} P {pw(xn,th):.3f} | NI mean {ni.mean():+.5f} min {ni.min():+.4f} sd {ni.std(ddof=1):.4f} P {pw(ni,-0.01):.3f} | V1 n {len(v1)} D {v1.mean():.3f} sd {v1.std(ddof=1):.3f} | tau0.9 vs ctrl {x90c.mean():+.3f} vs open {x90o.mean():+.3f}")
x5=lr(('N_B',2.2),op); print('throttle N_B(2.2) vs open', round(x5.mean(),3))
# joint IUT power by paired resampling of design seeds to n=256 (normal-approx lower bound)
rng=np.random.default_rng(12345)
prim={'B':[2.2,2.4,2.6],'B_fixed':[1.8,2.0,2.2,2.4]}
for V,ds in prim.items():
    for scen,shr in [('as-is',1.0),('effects -25% toward 0 (speed only)',0.75)]:
        ok=0; R=4000
        for _ in range(R):
            idx=rng.integers(0,64,256); allp=True
            for d in ds:
                t=tests[(V,d)]
                for nm,bar in [('open',th),('null',th)]:
                    x=t[nm][idx]*shr; lo=x.mean()-1.96*x.std(ddof=1)/16
                    allp &= lo>bar
                x=t['ni'][idx]; allp &= (x.mean()-1.96*x.std(ddof=1)/16)>-0.01
                x=t['v1']; # V1 large margin
                allp &= (x.mean()-1.96*x.std(ddof=1)/16)>0.5
            ok+=allp
        print('JOINT IUT power',V,ds,scen, ok/R)
# user's proposed band, exploratory
for V in bands:
    ok=0;R=4000
    for _ in range(R):
        idx=rng.integers(0,64,256); allp=True
        for d in [2.0,2.2,2.4,2.6]:
            t=tests[(V,d)]
            for nm in ['open','null']:
                x=t[nm][idx]; allp&=(x.mean()-1.96*x.std(ddof=1)/16)>th
            x=t['ni'][idx]; allp&=(x.mean()-1.96*x.std(ddof=1)/16)>-0.01
        ok+=allp
    print('JOINT power on proposed band {2.0..2.6}',V,ok/R)
