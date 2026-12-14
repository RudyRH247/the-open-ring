
import json, csv, math, statistics, hashlib, zipfile, ast, re, glob, sys
sys.path.insert(0,'/workspace/open-ring/sources/upload1/evidence_bundle')
import importlib.util
spec=importlib.util.spec_from_file_location('ring_b','/workspace/open-ring/sources/upload1/evidence_bundle/ring.py'); ring=importlib.util.module_from_spec(spec); spec.loader.exec_module(ring)
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
R={}
gal=list(csv.DictReader(open(B+'open_equations/galaxies.csv')))
R['n_gal']=len(gal)
# D01
R['D01']=sum(1 for g in gal if int(g['radii'])>=20 and float(g['gain_dex'])>0.5)
R['D01_variants']={'radii>20':sum(1 for g in gal if int(g['radii'])>20 and float(g['gain_dex'])>0.5),'gain>=0.5':sum(1 for g in gal if int(g['radii'])>=20 and float(g['gain_dex'])>=0.5)}
# D02
x=[float(g['baryons_abs_dex']) for g in gal]; y=[float(g['rar_abs_dex']) for g in gal]
R['D02']=statistics.correlation(x,y)
mx=sum(x)/len(x);my=sum(y)/len(y)
R['D02_manual']=sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
# D03
w=json.load(open(B+'open_equations/witnesses.json'))
R['D03']=sum(b-a for a,b in w); R['n_w']=len(w); R['D03_bad']=sum(1 for p in w if len(p)!=2)
# D04
R['D04']=ring.sha256_of(w[:25])
R['D04_alt_json_default']=hashlib.sha256(json.dumps(w[:25]).encode()).hexdigest()
R['D04_alt_sorted_compact']=hashlib.sha256(json.dumps(w[:25],sort_keys=True,separators=(',',':')).encode()).hexdigest()
R['D04_tuples']=ring.sha256_of([tuple(p) for p in w[:25]])
# bsd
rows=[json.loads(l) for l in open(B+'bsd/bsd_v2_N1001_2000.json.jsonl') if l.strip()]
R['n_bsd']=len(rows)
R['D05']=sum(1 for r in rows if r.get('rank_an_pari')==2 and r.get('tam_pari') is not None and r['tam_pari']>=8)
R['D05_missing']=sum(1 for r in rows if r.get('rank_an_pari') is None or r.get('tam_pari') is None)
R['D06']=sum(r['sha_lmfdb'] for r in rows if r.get('sha_lmfdb') is not None)
R['D06_none']=sum(1 for r in rows if r.get('sha_lmfdb') is None)
R['D06_types']=sorted(set(type(r.get('sha_lmfdb')).__name__ for r in rows))
om=[(r['omega_pari'],r['label']) for r in rows if r.get('omega_pari') is not None]
om.sort(reverse=True)
R['D07']=[om[0],om[1],round(om[0][0],6)]
# elf
def prog(path):
    return [json.loads(r['program']) for r in csv.DictReader(open(path))]
p13=prog(B+'elf/submission_v13.csv')
R['n_v13']=len(p13)
R['D08']=sum(1 for p in p13 for i in p if i[0]=='/')
R['D09']=sum(1 for p in p13 for i in p if i[0]=='*' and i[1]==i[2])
R['D09_strict_int']=sum(1 for p in p13 for i in p if i[0]=='*' and isinstance(i[1],int) and isinstance(i[2],int) and i[1]==i[2])
R['D09_nonint_srcs']=sum(1 for p in p13 for i in p if i[0]=='*' and not (isinstance(i[1],int) and isinstance(i[2],int)))
R['D10']=hashlib.sha256(open(B+'elf/submission_v13.csv','rb').read()).hexdigest()
T=json.load(open(B+'elf/theory_log.json'))
s=ring.score_prediction(predicted=T[1]['predicted'],actual=T[2]['actual'])
R['D11']=s
# D12
L=json.load(open(B+'ledger_ab/results.json'))['rows']
R['D12']=sum(r['duration_s'] for r in L if r['arm']=='B' and r['family'] in ('sat','opt'))
R['D12_fams']=sorted(set(r['family'] for r in L))
R['D12_by']={f:sum(r['duration_s'] for r in L if r['arm']=='B' and r['family']==f) for f in set(r['family'] for r in L)}
# D13
E=json.load(open(B+'observer/exp2b_raw.json'))['runs']
rm=[r for r in E if r['condition']=='revision_minority']
R['D13']=sum(r['stats']['revisions'] for r in rm); R['D13_n']=len(rm); R['conds']=sorted(set(r['condition'] for r in E))
# D14
rp=[r for r in E if r['condition']=='repair' and r['seed']==0]
R['D14_nruns']=len(rp)
R['D14']=sum(1 for r in rp for c in r['final_components'] for a,b in c['relations'] if a>b)
R['D14_keys']=list(rp[0]['final_components'][0].keys()); R['D14_ncomp']=len(rp[0]['final_components'])
R['D14_total_rel']=sum(len(c['relations']) for c in rp[0]['final_components'])
# D15
def lines(p): return [l.rstrip() for l in open(p,encoding='utf-8').read().split('\n')]
C=B+'changemind/'
a=lines(C+'PREREGISTRATION_CM2.md'); d=lines(C+'PREREGISTRATION_CM2_DRAFT.md')
R['D15_raw_lens']=(len(a),len(d))
R['D15']=sum(1 for l in d if l not in set(a))
# variant: splitlines
a2=[l.rstrip() for l in open(C+'PREREGISTRATION_CM2.md',encoding='utf-8').read().splitlines()]; d2=[l.rstrip() for l in open(C+'PREREGISTRATION_CM2_DRAFT.md',encoding='utf-8').read().splitlines()]
R['D15_splitlines']=sum(1 for l in d2 if l not in set(a2)); R['D15_splitlines_lens']=(len(a2),len(d2))
# D16
fs=sorted(glob.glob(C+'*.md')); R['D16_nfiles']=len(fs)
R['D16']=sum(open(f,encoding='utf-8').read().lower().count('preregist') for f in fs)
R['D16_by']={f.split('/')[-1]:open(f,encoding='utf-8').read().lower().count('preregist') for f in fs}
# D17
t=open(B+'collective/CONSTITUTION.md',encoding='utf-8').read()
R['D17']=len(t.split())
# D18
z=zipfile.ZipFile(B+'open_equations/Open_Equations__Reproducible_Evidence_Package.zip')
inf=[i for i in z.infolist() if i.filename.startswith('bridge-os/')]
R['D18']=sum(i.file_size for i in inf); R['D18_n']=len(inf); R['D18_nfiles']=sum(1 for i in inf if not i.filename.endswith('/'))
R['D18_all_total']=sum(i.file_size for i in z.infolist())
# D19
tr=ast.parse(open(B+'observer/exp2b_revision.py',encoding='utf-8').read())
R['D19']=sum(1 for n in ast.walk(tr) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)))
R['D19_lambda']=sum(1 for n in ast.walk(tr) if isinstance(n,ast.Lambda))
# D20
p14=prog(B+'elf/submission_v14.csv'); R['n_v14']=len(p14)
ln=sorted(len(p) for p in p14)
m1=(ln[499]+ln[500])/2
m2=statistics.median(int(g['radii']) for g in gal)
R['D20']=[m1,m2,m1/m2,round(m1/m2,4)]
R['D20_alt_statsmedian']=statistics.median(ln)
print(json.dumps(R,indent=1,default=str))
