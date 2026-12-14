
import json, statistics, importlib.util, math
B='/workspace/open-ring/sources/upload1/evidence_bundle/observer/'
H='/workspace/open-ring/cycle4/B/observer/results/'
spec=importlib.util.spec_from_file_location('ring','/workspace/open-ring/sources/upload1/evidence_bundle/ring.py'); ring=importlib.util.module_from_spec(spec); spec.loader.exec_module(ring)
out={}
def cmp(name, metric_get):
    a=json.load(open(B+name)); b=json.load(open(H+name))
    ra,rb=a['runs'],b['runs']
    mx=0; n=0; diffkeys=set()
    for x,y in zip(ra,rb):
        assert x['seed']==y['seed'] and x['condition']==y['condition']
        for k,v in metric_get(x).items():
            w=metric_get(y)[k]
            if isinstance(v,(int,float)) and v is not None and w is not None:
                d=abs(v-w); mx=max(mx,d)
            elif v!=w: diffkeys.add(k)
            n+=1
    return dict(nruns=(len(ra),len(rb)),max_abs_diff=mx,nonnum_diff=sorted(diffkeys),design_equal=a['design']==b['design'],design=b['design'])
out['exp1']=cmp('exp1_raw.json', lambda r:{k:r[k] for k in ('final_R','largest_component_frac','pass_rate','time_to_09')})
b=json.load(open(H+'exp1_raw.json'))
S={}
for c in b['design']['conditions']:
    rs=[r for r in b['runs'] if r['condition']==c]
    R=[r['final_R'] for r in rs]
    S[c]=dict(mean=round(statistics.mean(R),4),sd=round(statistics.stdev(R),4),comp=round(statistics.mean(r['largest_component_frac'] for r in rs),4),reach=sum(r['time_to_09'] is not None for r in rs))
out['exp1_summary_rerun']=S
gates={c:S[c]['mean'] for c in S if c!='control'}
inband={c:v for c,v in gates.items() if c in ('delta_0.05','delta_0.1','delta_0.2','delta_0.4','delta_0.8')}
best=max(inband,key=inband.get); out['exp1_best_in_band']=(best,inband[best],round(inband[best]-S['control']['mean'],4))
pred=[0.93,0.92,0.95,0.97,0.98,0.99,0.99]; act=[statistics.mean([r['final_R'] for r in b['runs'] if r['condition']==c]) for c in b['design']['conditions']]
out['exp1_calc_ringpy']=ring.score_prediction(pred,act)
mre=statistics.mean(abs(p-a)/a for p,a in zip(pred,act)); out['exp1_calc_relerr']=(round(100*(1-mre),2), round(mre,4))
base=statistics.mean(act); out['exp1_baseline_relerr']=round(100*(1-statistics.mean(abs(base-a)/a for a in act)),2)
def m2(r): return {k:v for k,v in r['metrics'].items() if isinstance(v,(int,float,type(None)))}
out['exp2']=cmp('exp2_raw.json', m2)
out['exp2b']=cmp('exp2b_raw.json', m2)
b2=json.load(open(H+'exp2b_raw.json'))
for c in b2['design']['conditions']:
    rs=[r['metrics'] for r in b2['runs'] if r['condition']==c]
    out.setdefault('exp2b_fid',{})[c]=(round(statistics.mean(x['fidelity_population'] for x in rs),4), round(statistics.mean(x.get('largest_consistent_frac',0) for x in rs),4))
b3=json.load(open(H+'exp2_raw.json'))
for c in b3['design']['conditions']:
    rs=[r['metrics'] for r in b3['runs'] if r['condition']==c]
    out.setdefault('exp2_fid',{})[c]=(round(statistics.mean(x['fidelity_population'] for x in rs),4), round(statistics.mean(x.get('largest_consistent_frac',0) for x in rs),4))
print(json.dumps(out,default=str))
json.dump(out,open('/workspace/open-ring/cycle4/B/check4_out.json','w'),indent=1,default=str)
