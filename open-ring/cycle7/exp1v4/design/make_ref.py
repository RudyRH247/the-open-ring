
import sys, csv, json, math
sys.path.insert(0,'.')
from sim_design import *
A={}; Bv={}
for fn,dst in (('/workspace/open-ring/cycle6/exp1v3/A/results.csv',A),('/workspace/open-ring/cycle6/exp1v3/B/results.csv',Bv)):
    for r in csv.DictReader(open(fn)):
        dst[(int(r['seed']),int(r['T']),r['condition'],r['delta'])]=r
SEEDS=range(2000,2016); T=300000
CELLS=[('control',''),('open',''),('B','2.4'),('N_B','2.4'),('B','1.6'),('B_fixed','2.0')]
cols=['final_R','R_last10','R_prev10','R_w30k','time_to_09','n_pass','n_fail','mean_absdiff_pass','mean_absdiff_fail']
out=[]; worstAB=0; worstD=0
for s in SEEDS:
    G=graph(s)
    sims={}
    sims[('control','')]=run(s,T,'control',G=G); sims[('open','')]=run(s,T,'open',G=G)
    g,n=run_null(s,T,'B',2.4); sims[('B','2.4')]=g; sims[('N_B','2.4')]=n
    sims[('B','1.6')]=run(s,T,'B',1.6,G=G); sims[('B_fixed','2.0')]=run(s,T,'B_fixed',2.0,G=G)
    for c,d in CELLS:
        ra=A[(s,T,c,d)]; rb=Bv[(s,T,c,d)]; o=sims[(c,d)]
        for k in ('final_R','R_last10','R_prev10','R_w30k','mean_absdiff_pass','mean_absdiff_fail'):
            if ra[k]!='': worstAB=max(worstAB,abs(float(ra[k])-float(rb[k])))
        for k in ('time_to_09','n_pass','n_fail'):
            assert (ra[k] or '0')==(rb[k] or '0'), (s,c,d,k,ra[k],rb[k])
        worstD=max(worstD,abs(o['R_last10']-float(ra['R_last10'])),abs(o['final_R']-float(ra['final_R'])))
        assert str(o['t09'] or '')==ra['time_to_09']
        row={'seed':s,'T':T,'condition':c,'delta':d,'v3_set':ra['set']}
        for k in cols: row['v3_'+k]=ra[k]
        row['designer_tau_099']=o['t099'] if o['t099'] is not None else ''
        out.append(row)
w=csv.DictWriter(open('../REF/v3_reference.csv','w',newline=''),fieldnames=list(out[0].keys()))
w.writeheader(); w.writerows(out)
print('rows',len(out),'max |A-B| v3',worstAB,'max |designer-A|',worstD)
# seed collision check
sets={'v1/orig+v2SEL':range(0,32),'v2CONF':range(100,164),'v3TUNE':range(1000,1064),'v3CONF':range(2000,2256),'timing':[9001],
      'v4TUNE':range(3000,3064),'v4CONF':range(4000,4256),'v4pilot(design)':range(9100,9164)}
fresh=['v4TUNE','v4CONF']
allused=[k for k in sets]
for f in fresh:
    for k in allused:
        if k!=f: assert not set(sets[f])&set(sets[k]),(f,k)
vals={}
coll=0
for k,ss in sets.items():
    for s in ss:
        cis=range(0,7) if s<24 else [0]
        for name,v in [('g',7919*s+13),('n',9000011*s+17)]+[('d%d'%c,1000003*s+101*c+7) for c in cis]:
            if v in vals and vals[v]!=(k,s,name): coll+=1
            vals[v]=(k,s,name)
print('rng seed value collisions',coll)
