
import json,random,time,urllib.request,math,collections
rows=[json.loads(l) for l in open('/workspace/open-ring/sources/upload1/evidence_bundle/bsd/bsd_v2_N1001_2000.json.jsonl') if l.strip()]
random.seed(20261213); samp=random.sample(rows,200)
out=[]
for r in samp:
    u='https://www.lmfdb.org/api/ec_curvedata/?lmfdb_label=%s&_format=json'%r['label']
    for k in range(3):
        try:
            import subprocess; d=json.loads(subprocess.run(['curl','-s','-m','30','-A','Mozilla/5.0',u],capture_output=True,timeout=40).stdout)['data'][0]; break
        except Exception as e: d={'err':str(e)}; time.sleep(3)
    out.append((r,d)); time.sleep(0.3)
    if len(out)%25==0: print(len(out),sum('err' in x[1] for x in out),flush=True)
json.dump(out,open('/workspace/open-ring/cycle5/B/bsd_sample_lmfdb.json','w'))
mis=collections.Counter(); ex=[]
for r,d in out:
    if 'err' in d: mis['fetch_err']+=1; continue
    chk={'conductor':d['conductor']==r['cond_pari'],'rank':d['rank']==r['rank_an_pari'],'torsion':d['torsion']==r['tors_pari'],
         'sha':d['sha']==r['sha_lmfdb']==r['sha_implied'],'tam':d['tamagawa_product']==r['tam_pari'],
         'period':abs(d['real_period']-r['omega_pari'])/abs(d['real_period'])<=1e-12}
    for k,v in chk.items():
        if not v: mis[k]+=1; ex.append((r['label'],k,d.get('real_period'),r['omega_pari'],d.get('rank'),r['rank_an_pari']))
print('sampled',len(out),'mismatch counts',dict(mis)); print(ex[:10])
