
import json, math, numpy as np, csv
th=math.log(1.5)
r2=json.load(open('design_runs2.json')); D={(r['seed'],r['condition'],r['delta']):r for r in r2}; seeds=list(range(900,964))
def ts(r,c): v=r['tau_'+c]; return 300000 if v is None else max(1,v)
def lr(x,y,c): return np.array([math.log(ts(D[(s,)+y],c))-math.log(ts(D[(s,)+x],c)) for s in seeds])
rows4=list(csv.DictReader(open('../REF/v4_conf_rows.csv')))
rows4+= [r for r in csv.DictReader(open('/workspace/open-ring/cycle7/exp1v4/A/results.csv')) if r['set']=='CURVE']
V4={(int(r['seed']),r['condition'],r['delta']):r for r in rows4}
def t4(r): return 300000 if r['cens_099']=='1' else max(1,int(r['tau_099']))
nn={'B':'N_B','B_fixed':'N_Bf'}; op=('open',None)
bands={'B':[2.2,2.4,2.6],'B_fixed':[1.8,2.0,2.2,2.4]}
T={}
for V,ds in bands.items():
    for d in ds:
        c64=np.array([math.log(t4(V4[(s,'open','')]))-math.log(t4(V4[(s,V,repr(d))])) for s in range(4000,4064)]).mean()
        sh=c64-lr((V,d),op,'099').mean()
        ni=np.array([D[(s,V,d)]['R_last10']-D[(s,'open',None)]['R_last10'] for s in seeds])
        T[(V,d)]=dict(sh=sh,ni=ni,**{f'{a}{c}':lr((V,d),op if a=='o' else (nn[V],d),c) for a in 'on' for c in ('099','0995')})
rng=np.random.default_rng(2026)
def joint(V,scen,R=4000):
    ok=0; fails={}
    for _ in range(R):
        idx=rng.integers(0,64,256); allp=True
        for d in bands[V]:
            t=T[(V,d)]
            for key in ('o099','o0995','n099','n0995'):
                x=t[key][idx].copy()
                if scen!='raw design':
                    x=x+t['sh']
                    if key[0]=='n':
                        c=key[1:]; base=t['o'+c].mean()+t['sh']
                        off={'calib, null-open as design':t[key].mean()-t['o'+c].mean(),'calib, null=open':0.0,'calib, null-open = v4 (+0.085/+0.090)':0.0849 if V=='B' else 0.0902}[scen]
                        x=t[key][idx]-t[key].mean()+base+off
                lo=x.mean()-1.96*x.std(ddof=1)/16
                if not lo>th: allp=False; fails[(d,key)]=fails.get((d,key),0)+1
            x=t['ni'][idx]
            if not x.mean()-1.96*x.std(ddof=1)/16>-0.01: allp=False; fails[(d,'ni')]=fails.get((d,'ni'),0)+1
        ok+=allp
    return ok/R,{k:round(v/R,3) for k,v in sorted(fails.items(),key=lambda kv:-kv[1])[:4]}
for scen in ['raw design','calib, null-open as design','calib, null=open','calib, null-open = v4 (+0.085/+0.090)']:
    for V in bands: print(scen,'|',V,joint(V,scen))
