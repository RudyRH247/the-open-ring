
import json,random,collections
rows=[json.loads(l) for l in open('/workspace/open-ring/sources/upload1/evidence_bundle/bsd/bsd_v2_N1001_2000.json.jsonl') if l.strip()]
random.seed(20261213); samp=random.sample(rows,200)
l2c={}
for l in open('/tmp/sparcB/alllabels0'):
    f=l.split()
    if len(f)==6: l2c['%s.%s%s'%(f[3],f[4],f[5])]=(int(f[0]),f[1],int(f[2]))
bsd={}
for l in open('/tmp/sparcB/allbsd0'):
    f=l.split()
    if len(f)==11: bsd[(int(f[0]),f[1],int(f[2]))]=dict(N=int(f[0]),r=int(f[4]),T=int(f[5]),cp=int(f[6]),Om=float(f[7]),L=float(f[8]),Reg=float(f[9]),Sha=round(float(f[10])))
print('allbsd curves',len(bsd),'labels',len(l2c))
inrange=[k for k in bsd if 1001<=k[0]<=2000]; print('Cremona curves with 1001<=N<=2000:',len(inrange),' 1001<=N<=1998:',sum(1<=k[0]-1000<=998 for k in bsd))
lm_in=set(k for k,v in l2c.items() if 1001<=v[0]<=2000); filelabels={r['label'] for r in rows}
print('file labels not in Cremona range',len(filelabels-lm_in),'Cremona-range labels missing from file',len(lm_in-filelabels), sorted(lm_in-filelabels)[:10])
mis=collections.Counter(); ex=[]; maxrel=0
for r in samp:
    c=bsd[l2c[r['label']]]
    rel=abs(c['Om']-r['omega_pari'])/c['Om']; maxrel=max(maxrel,rel)
    chk=dict(conductor=c['N']==r['cond_pari'],rank=c['r']==r['rank_an_pari'],torsion=c['T']==r['tors_pari'],sha=c['Sha']==r['sha_implied']==r['sha_lmfdb'],tam=c['cp']==r['tam_pari'],period=rel<=1e-12)
    for k,v in chk.items():
        if not v: mis[k]+=1; ex.append((r['label'],k,c,{x:r[x] for x in ('omega_pari','rank_an_pari','tors_pari','sha_implied','tam_pari')}))
print('sample 200 mismatches',dict(mis),'max period relerr %.3e'%maxrel); print(ex[:6])
print('sample first labels',[r['label'] for r in samp[:5]])
