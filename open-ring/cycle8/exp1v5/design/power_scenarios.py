
import json, math, numpy as np, csv
exec(open('/workspace/open-ring/cycle8/exp1v5/design/analyze_design.py').read().split('# joint IUT power')[0].replace('print(','(lambda *a,**k: None)('))
rows4=list(csv.DictReader(open('/workspace/open-ring/cycle7/exp1v4/A/results.csv')))
V4={}
for r in rows4:
    if r['set'] in ('CONF','CURVE'): V4[(int(r['seed']),r['condition'],r['delta'])]=r
def t4(r): return 300000 if r['cens_099']=='1' else max(1,int(r['tau_099']))
c64=range(4000,4064)
shift={}
print('v4 CONF64 per-delta gate vs open (n=64) and marginal power at n=256 for lo>theta:')
for V,ds in {'B':[2.0,2.2,2.4,2.6],'B_fixed':[1.8,2.0,2.2,2.4,2.6]}.items():
    for d in ds:
        x=np.array([math.log(t4(V4[(s,'open','')]))-math.log(t4(V4[(s,V,repr(d))])) for s in c64])
        se=x.std(ddof=1)/16; p=0.5*(1+math.erf(((x.mean()-th)/se-1.96)/math.sqrt(2)))
        shift[(V,d)]=x.mean()-tests[(V,d)]['open'].mean()
        print(f'  {V}({d}) D {x.mean():+.3f} sd {x.std(ddof=1):.3f} power {p:.3f}  design D {tests[(V,d)]["open"].mean():+.3f}  shift {shift[(V,d)]:+.3f}')
# full v4 CONF null tests at delta*
for V,d,nn in [('B',2.2,'N_B'),('B_fixed',2.0,'N_Bf')]:
    x=np.array([math.log(t4(V4[(s,nn,repr(d))]))-math.log(t4(V4[(s,V,repr(d))])) for s in range(4000,4256)])
    xo=np.array([math.log(t4(V4[(s,'open','')]))-math.log(t4(V4[(s,V,repr(d))])) for s in range(4000,4256)])
    print(f'  v4 CONF n=256 {V}({d}) vs null D {x.mean():.4f} sd {x.std(ddof=1):.3f}; vs open sd {xo.std(ddof=1):.3f}')

rng=np.random.default_rng(778)
off={'v4 offset (null-open = +0.085 B / +0.090 Bf, from v4 CONF at delta*)':{'B':0.0849,'B_fixed':0.0902},'null = open (offset 0)':{'B':0.0,'B_fixed':0.0}}
for nm_s,o in off.items():
    for V,ds in {'B':[2.2,2.4,2.6],'B_fixed':[1.8,2.0,2.2,2.4]}.items():
        ok=0;R=4000;fails={}
        for _ in range(R):
            idx=rng.integers(0,64,256); allp=True
            for d in ds:
                t=tests[(V,d)]
                xo=t['open'][idx]+shift[(V,d)]
                # null per-seed values: design null residual structure, mean set to calibrated open mean + offset
                xn=t['null'][idx]-t['null'].mean()+(t['open'].mean()+shift[(V,d)]+o[V])
                for x,lab in [(xo,'open'),(xn,'null')]:
                    if not (x.mean()-1.96*x.std(ddof=1)/16)>th: allp=False; fails[(d,lab)]=fails.get((d,lab),0)+1
                x=t['ni'][idx]
                if not (x.mean()-1.96*x.std(ddof=1)/16)>-0.01: allp=False; fails[(d,'ni')]=fails.get((d,'ni'),0)+1
            ok+=allp
        print(nm_s,V,'joint',ok/R,{k:round(v/R,3) for k,v in fails.items()})
