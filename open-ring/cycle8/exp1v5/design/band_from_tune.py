
import csv, math, json, numpy as np
rows=list(csv.DictReader(open('/workspace/open-ring/cycle7/exp1v4/A/results.csv')))
th=math.log(1.5)
tune={}
for r in rows:
    if r['set']=='TUNE':
        tune.setdefault((r['condition'],float(r['delta'])),{})[int(r['seed'])]=r
G4=[1.4,1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0]
def ts(r): return 300000 if r['cens_099']=='1' else max(1,int(r['tau_099']))
out={}
for V in ['B','B_fixed']:
    J={d:math.fsum(math.log(ts(tune[(V,d)][s])) for s in range(3000,3064))/64 for d in G4}
    cen={d:sum(tune[(V,d)][s]['cens_099']=='1' for s in range(3000,3064)) for d in G4}
    m=min(J.values()); dstar=min(d for d in G4 if J[d]-m<=1e-9)
    i=G4.index(dstar); ok=lambda d: cen[d]==0 and J[d]-m<=th/2
    lo=i
    while lo-1>=0 and ok(G4[lo-1]): lo-=1
    hi=i
    while hi+1<len(G4) and ok(G4[hi+1]): hi+=1
    band=G4[lo:hi+1]
    # paired sd of adjacent ln tau differences on TUNE (noise of J gaps)
    sd={d:float(np.std([math.log(ts(tune[(V,d)][s]))-math.log(ts(tune[(V,dstar)][s])) for s in range(3000,3064)],ddof=1)) for d in G4}
    out[V]=dict(J=J,cens=cen,m=m,dstar=dstar,band=band,gap=[round(J[d]-m,4) for d in G4],sd_vs_dstar={d:round(v,3) for d,v in sd.items()})
    print(V,'band',band,'gaps',out[V]['gap'],'cens',[cen[d] for d in G4])
    print('  sd of per-seed ln-tau diff vs dstar on TUNE:',out[V]['sd_vs_dstar'])
print('theta/2',th/2)
json.dump(out,open('/workspace/open-ring/cycle8/exp1v5/design/band_from_tune.json','w'),indent=1)
