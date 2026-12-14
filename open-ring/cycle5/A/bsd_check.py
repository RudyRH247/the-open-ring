
import json, random
B='/workspace/open-ring/sources/upload1/evidence_bundle/bsd/bsd_v2_N1001_2000.json.jsonl'
rows=[json.loads(l) for l in open(B) if l.strip()]
from collections import Counter
print('rows',len(rows),'distinct labels',len({r['label'] for r in rows}),'status',Counter(r.get('status') for r in rows),'verdict',Counter(r.get('verdict') for r in rows))
conds=[int(r['label'].split('.')[0]) for r in rows]; print('cond range',min(conds),max(conds),'rank dist',Counter(r.get('rank_an_pari') for r in rows))
C='/workspace/open-ring/cycle5/A/cremona/'
l2c={}
for line in open(C+'curvedata.00000-09999'):
    f=line.split(); 
    if 1001<=int(f[7])<=2000 if f[7].isdigit() else False: pass
    l2c[f[3]]=f[0]
bsd={}
for line in open(C+'allbsd.00000-09999'):
    f=line.split()
    N=int(f[0])
    if N<1001 or N>2000: continue
    bsd[f[0]+f[1]+f[2]]=dict(N=N,r=int(f[4]),T=int(f[5]),cp=int(f[6]),om=float(f[7]),sha=round(float(f[10])))
print('cremona curves N1001-2000',len(bsd))
# coverage: labels in file vs all LMFDB curves in range
lm_in_range={k for k,v in l2c.items() if 1001<=int(k.split('.')[0])<=2000}
print('lmfdb curves in range',len(lm_in_range),'file labels missing from cremona',len({r['label'] for r in rows}-lm_in_range),'cremona not in file',len(lm_in_range-{r['label'] for r in rows}))
ok_rows=[r for r in rows if r.get('status')=='ok']
rng=random.Random(20261213); samp=rng.sample(rows,200)
res=[];bad=[]
for r in samp:
    c=bsd[l2c[r['label']]]
    chk=dict(cond=r.get('cond_pari')==c['N'],rank=r.get('rank_an_pari')==c['r'],tors=r.get('tors_pari')==c['T'],
      sha=r.get('sha_lmfdb')==c['sha'],tam=r.get('tam_lmfdb')==c['cp'],
      om=(r.get('omega_lmfdb') is not None and abs(r['omega_lmfdb']-c['om'])/c['om']<1e-12))
    # omega diff magnitude
    d=abs(r['omega_lmfdb']-c['om'])/c['om'] if r.get('omega_lmfdb') else None
    res.append((r['label'],chk,d))
    if not all(chk.values()): bad.append((r['label'],l2c[r['label']],chk,{k:r.get(k) for k in ('cond_pari','rank_an_pari','tors_pari','sha_lmfdb','tam_lmfdb','omega_lmfdb','status')},c))
print('sample all-pass',sum(all(x[1].values()) for x in res),'/200; max omega relerr',max(x[2] for x in res if x[2] is not None))
for k in ['cond','rank','tors','sha','tam','om']: print(k,sum(x[1][k] for x in res))
for b in bad[:10]: print(b)
json.dump([dict(label=a,cremona=l2c[a],checks=b,omega_relerr=d) for a,b,d in res],open('/workspace/open-ring/cycle5/A/bsd_sample200.json','w'),indent=0)
