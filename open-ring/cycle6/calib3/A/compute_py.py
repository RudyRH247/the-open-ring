
import json, csv, hashlib, zipfile, ast, statistics, sys, re, glob, math, importlib.util
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
out={}
# galaxies
rows=list(csv.DictReader(open(B+'open_equations/galaxies.csv')))
out['n_gal']=len(rows)
out['D01']=sum(1 for r in rows if int(r['radii'])>=20 and float(r['gain_dex'])>0.5)
# also variants
out['D01_variants']={'radii>20':sum(1 for r in rows if int(r['radii'])>20 and float(r['gain_dex'])>0.5),'gain>=0.5':sum(1 for r in rows if int(r['radii'])>=20 and float(r['gain_dex'])>=0.5)}
x=[float(r['baryons_abs_dex']) for r in rows]; y=[float(r['rar_abs_dex']) for r in rows]
n=len(x); mx=sum(x)/n; my=sum(y)/n
sxy=sum((a-mx)*(b-my) for a,b in zip(x,y)); sxx=sum((a-mx)**2 for a in x); syy=sum((b-my)**2 for b in y)
out['D02']=sxy/math.sqrt(sxx*syy)
out['D02_statistics']=statistics.correlation(x,y)
# witnesses
w=json.load(open(B+'open_equations/witnesses.json'))
out['n_w']=len(w)
out['D03']=sum(b-a for a,b in w)
spec=importlib.util.spec_from_file_location('ring',B+'ring.py'); ring=importlib.util.module_from_spec(spec); spec.loader.exec_module(ring)
out['D04']=ring.sha256_of(w[:25])
out['D04_manual']=hashlib.sha256(json.dumps(w[:25],sort_keys=True).encode()).hexdigest()
# bsd
bs=[json.loads(l) for l in open(B+'bsd/bsd_v2_N1001_2000.json.jsonl')]
out['n_bsd']=len(bs)
out['D05']=sum(1 for r in bs if r.get('rank_an_pari')==2 and r.get('tam_pari') is not None and r['tam_pari']>=8)
out['D05_none']=sum(1 for r in bs if r.get('rank_an_pari')==2 and r.get('tam_pari') is None)
out['D06']=sum(r['sha_lmfdb'] for r in bs if r.get('sha_lmfdb') is not None)
out['D06_none']=sum(1 for r in bs if r.get('sha_lmfdb') is None)
om=[(r['omega_pari'],r['label']) for r in bs if r.get('omega_pari') is not None]
om.sort(reverse=True)
out['D07']=[om[0],om[1],om[2]]
# elf
def progs(f):
    return [json.loads(r['program']) for r in csv.DictReader(open(f))]
p13=progs(B+'elf/submission_v13.csv')
out['n13']=len(p13)
out['D08']=sum(1 for p in p13 for i in p if i[0]=='/')
out['D09']=sum(1 for p in p13 for i in p if i[0]=='*' and i[1]==i[2] and isinstance(i[1],int))
out['D09_noint']=sum(1 for p in p13 for i in p if i[0]=='*' and i[1]==i[2])
out['D10']=hashlib.sha256(open(B+'elf/submission_v13.csv','rb').read()).hexdigest()
T=json.load(open(B+'elf/theory_log.json'))
out['D11']=ring.score_prediction(predicted=T[1]['predicted'],actual=T[2]['actual'])
L=json.load(open(B+'ledger_ab/results.json'))
out['D12']=sum(r['duration_s'] for r in L['rows'] if r['arm']=='B' and r['family'] in ('sat','opt'))
O=json.load(open(B+'observer/exp2b_raw.json'))
out['D13']=sum(r['stats']['revisions'] for r in O['runs'] if r['condition']=='revision_minority')
out['D13_n']=sum(1 for r in O['runs'] if r['condition']=='revision_minority')
rr=[r for r in O['runs'] if r['condition']=='repair' and r['seed']==0]
out['D14_nruns']=len(rr)
c=0; keys=set()
for comp in rr[0]['final_components']:
    keys|=set(comp.keys())
    for a,b in comp['relations']:
        if a>b: c+=1
out['D14']=c; out['D14_keys']=sorted(keys); out['D14_ncomp']=len(rr[0]['final_components'])
# changemind
def rd(f): return [l.rstrip() for l in open(B+'changemind/'+f, encoding='utf-8', newline=None).read().split('\n')]
d=rd('PREREGISTRATION_CM2_DRAFT.md'); f=rd('PREREGISTRATION_CM2.md')
fs=set(f)
out['D15']=sum(1 for l in d if l not in fs)
raw=open(B+'changemind/PREREGISTRATION_CM2_DRAFT.md','rb').read(); out['D15_crlf']=raw.count(b'\r')
# variant: splitlines
d2=open(B+'changemind/PREREGISTRATION_CM2_DRAFT.md',encoding='utf-8').read().splitlines(); f2=set(l.rstrip() for l in open(B+'changemind/PREREGISTRATION_CM2.md',encoding='utf-8').read().splitlines())
out['D15_splitlines']=sum(1 for l in d2 if l.rstrip() not in f2)
mds=sorted(glob.glob(B+'changemind/*.md')); out['n_md']=len(mds)
out['D16']=sum(open(m,encoding='utf-8').read().lower().count('preregist') for m in mds)
out['D16_per']={m.split('/')[-1]:open(m,encoding='utf-8').read().lower().count('preregist') for m in mds}
out['D17']=len(open(B+'collective/CONSTITUTION.md',encoding='utf-8').read().split())
out['D17_bytes']=len(open(B+'collective/CONSTITUTION.md','rb').read().split())
z=zipfile.ZipFile(B+'open_equations/Open_Equations__Reproducible_Evidence_Package.zip')
bo=[i for i in z.infolist() if i.filename.startswith('bridge-os/')]
out['D18']=sum(i.file_size for i in bo); out['D18_n']=len(bo); out['D18_total_entries']=len(z.infolist())
t=ast.parse(open(B+'observer/exp2b_revision.py').read())
out['D19']=sum(1 for nd in ast.walk(t) if isinstance(nd,(ast.FunctionDef,ast.AsyncFunctionDef)))
out['D19_lambda']=sum(1 for nd in ast.walk(t) if isinstance(nd,ast.Lambda))
p14=progs(B+'elf/submission_v14.csv'); out['n14']=len(p14)
lens=sorted(len(p) for p in p14)
m1=(lens[499]+lens[500])/2
rad=sorted(int(r['radii']) for r in rows)
k=len(rad); m2=(rad[k//2-1]+rad[k//2])/2 if k%2==0 else rad[k//2]
out['D20']=dict(m1=m1,m2=m2,ratio=m1/m2,k=k,min=lens[0],max=lens[-1])
print(json.dumps(out,indent=1,default=str))
