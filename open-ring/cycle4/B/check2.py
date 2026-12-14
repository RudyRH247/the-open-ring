
import json, sys, math, statistics, importlib.util
from fractions import Fraction
from itertools import product
import numpy as np
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
spec=importlib.util.spec_from_file_location('ring',B+'ring.py'); ring=importlib.util.module_from_spec(spec)
import io, contextlib
spec.loader.exec_module(ring)
sp=ring.score_prediction
out={}
out['calc_c1']=sp([6,0,14,7],[7,0,14,7]); out['calc_c2']=sp([5,0,9,14,7,9],[6,0,9,14,7,9]); out['calc_c3']=sp([5,0,9,14,7,1],[7,0,9,14,7,2])
out['calc_VLref']=sp([6,2,0],[5,2,0])
T=json.load(open(B+'elf/theory_log.json'))
tl=[]
for i,e in enumerate(T):
    p,a=e['predicted'],e['actual']
    try:
        if isinstance(p,list) and isinstance(a,list) and len(p)==len(a) and a:
            r=sp(p,a); tl.append((i,e['score'],e.get('baseline_score'),r['score'],r['dumb_baseline']))
        else: tl.append((i,e['score'],e.get('baseline_score'),'len %s vs %s'%(len(p) if isinstance(p,list) else p,len(a) if isinstance(a,list) else a),None))
    except Exception as ex: tl.append((i,e['score'],None,'err '+str(ex),None))
out['theory_log']=tl
# M20 table
for beta,ratio,claim in [(2.5,16.7,(5585,22340)),(2.6,6.8,(927,3705)),(2.7,2.0,(81,322))]:
    d1=20*ratio**2; d2=20*(ratio/0.5)**2
    # implied ratio from claim, and rounding interval check
    imp=(math.sqrt(claim[0]/20), math.sqrt(claim[1]/20)*0.5)
    lo,hi=ratio-0.05,ratio+0.05
    out['M20_%s'%beta]=dict(d1=round(d1,1),d2=round(d2,1),claim=claim,implied=(round(imp[0],3),round(imp[1],3)),in_interval=(20*lo**2<=claim[0]<=math.ceil(20*hi**2), 20*(lo/0.5)**2<=claim[1]<=math.ceil(20*(hi/0.5)**2)))
# JK errors -> ratios
out['M20_jk_ratio_implied_sigma']=[0.55847/16.7,0.12596/6.8,0.02383/2.0]
# Erdos
def rs(ms): return sum(Fraction(1,m) for m in ms)
E1=[3,5,7,9,15,21,25,27,35,45]; E2=[3,5,7,11,13,15,21,33,35,39]; E3=[3,5,7,9,11,15,21,25,27,35,45]; E4=[3,5,7,9,11,13,15,21,25,27,35]
for n,ms in [('E1',E1),('E2',E2),('E3',E3),('E4',E4)]:
    f=rs(ms); out[n+'_recip']=(str(f),round(float(f),6),math.lcm(*ms))
core=[3,5,7,9,15,21,25,27,35]; out['E4_core_sizes']=(sum(4725//m for m in core), sum(4725//m for m in core)-315, math.lcm(*core))
out['E1_bound']=(sum(4725//m for m in E1), sum(4725//m for m in E1)-4725, sum(4725//m for m in E1)-315)
# E2 exact max: WLOG prime residues 0 (CRT translation)
N=15015; xs=np.arange(N)
unc=np.ones(N,bool)
for m in [3,5,7,11,13]: unc &= (xs%m)!=0
out['E2_prime_uncovered']=int(unc.sum())
U=xs[unc]
comps=[15,21,33,35,39]
masks={}
for m in comps:
    masks[m]={r:((U%m)==r) for r in range(m) if ((U%m)==r).any()}
best=0
k15,k21,k33=list(masks[15].values()),list(masks[21].values()),list(masks[33].values())
inner=[]
for a in masks[35].values():
    for b in masks[39].values(): inner.append(a|b)
inner=np.array(inner)  # (576, 5760)
for a in k15:
    for b in k21:
        ab=a|b
        for c in k33:
            abc=ab|c
            v=(inner|abc).sum(axis=1).max()
            if v>best: best=int(v)
out['E2_exact_max_comp_on_uncovered']=best; out['E2_exact_max_total']=N-int(unc.sum())+best
out['E2_comp_sizes_sum']=sum(N//m for m in comps)
json.dump(out,open('/workspace/open-ring/cycle4/B/check2_out.json','w'),indent=1,default=str)
print(json.dumps(out,default=str,indent=0))
