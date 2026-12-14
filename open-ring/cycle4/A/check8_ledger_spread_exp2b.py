
import json, hashlib, re, statistics, sys, math
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
res={}
# ledger hash at dispatch: truncate before 0017
s=open(B+'collective/LEDGER.md','rb').read()
i=s.find(b'## VL-20261213-0017')
for cut in [s[:i], s[:i].rstrip()+b'\n', s[:i].rstrip(b'\n')+b'\n', s[:i].rstrip()+b'\n\n', s[:i].rstrip(), s[:i].rstrip()+b'\n\n---\n']:
    res.setdefault('ledger_hash_tries',[]).append(hashlib.sha256(cut).hexdigest()[:12])
txt=s[:i].decode()
heads=re.findall(r'## (VL-20261213-(\d{4}))',txt)
res['ledger_0001_0016']=dict(n=len(heads), ids=[int(x[1]) for x in heads]==list(range(1,17)))
blocks=re.split(r'\n## ',txt)[1:]
req=['statement','issuer','provenance','evidence','certificate_type','trust_level']
res['missing_fields']=[(b[:18],[f for f in req if '**'+f not in b]) for b in blocks if any('**'+f not in b for f in req)]
res['status_checked']=sum(1 for b in blocks if '**status:** checked' in b)
# whole ledger
allh=re.findall(r'## VL-20261213-(\d{4})',s.decode()); res['ledger_all']=(len(allh),[int(x) for x in allh]==list(range(1,25)))
# spread mismatches in bsd file
rows=[json.loads(l) for l in open(B+'bsd/bsd_v2_N1001_2000.json.jsonl')]
lab={r['label']:r for r in rows}
for L in ['1440.h1','1602.c1','1602.c2']:
    r=lab.get(L); res['row_'+L]= None if r is None else {k:r.get(k) for k in ['verdict','all_checks','tam_match','omega_relerr','c_raw_ratio_vs_lmfdb','sha_implied','sha_lmfdb','tam_pari','tam_lmfdb','omega_pari','omega_lmfdb']}
import collections
res['bsd_verdicts']=dict(collections.Counter(r.get('verdict') for r in rows))
res['bsd_rows']=len(rows)
res['bsd_not_all_checks']=[r['label'] for r in rows if not r.get('all_checks')][:20]
# rows through anchors in file order
labels=[r['label'] for r in rows]
r0=[r for r in rows if r.get('rank_an_pari')==0]; r1=[r for r in rows if r.get('rank_an_pari')==1]
res['rank0_through_1320n5']=[r['label'] for r in r0].index('1320.n5')+1 if '1320.n5' in [r['label'] for r in r0] else None
res['rank1_through_1714b1']=[r['label'] for r in r1].index('1714.b1')+1 if '1714.b1' in [r['label'] for r in r1] else None
res['sha_ne1_upto']=[ (r['label'],r['sha_implied']) for r in r0[:res['rank0_through_1320n5'] or 0] if r.get('sha_implied')!=1][-8:]
# exp2b table
S=json.load(open(B+'observer/exp2b_summary.json'))
res['exp2b_tab']={c:(round(S[c]['mean_fidelity_population'],4),round(S[c]['mean_relations']),round(S[c]['mean_revisions_total']),round(S[c]['mean_dropped_flipped_frac'],3),round(S[c]['mean_burden_mean'],1),round(S[c]['mean_burden_max'],1)) for c in S if not c.startswith('_')}
S2=json.load(open(B+'observer/exp2_summary.json')); res['exp2_repair_fid']=round(S2['repair']['mean_fidelity_population'],3)
cm=open(B+'changemind/PREREGISTRATION_WLB.md').read() if False else ''
json.dump(res,open('/workspace/open-ring/cycle4/A/out8.json','w'),indent=1,default=str)
print(json.dumps(res,default=str))
