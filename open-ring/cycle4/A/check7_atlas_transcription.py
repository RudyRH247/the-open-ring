
import re, json, glob
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
atlas=open(B+'ATLAS.md',encoding='utf-8').read()
src={'4':open(B+'elf/theory_log.json').read()+open(B+'elf/LOOP_STATE.md').read()+open(B+'elf/PHASE10_REPORT.md').read(),
     '5':''.join(open(f,encoding='utf-8').read() for f in glob.glob(B+'changemind/*')),
     '6':open(B+'millennium/STATE.md',encoding='utf-8').read(),
     '1':open(B+'ledger_ab/results.json').read()+open(B+'PUBLICATION.md',encoding='utf-8').read()+open(B+'collective/REGISTRY.md',encoding='utf-8').read()+''.join(open(f,encoding='utf-8').read() for f in glob.glob(B+'witness/**/*',recursive=True) if not f.endswith('/') and '.' in f.split('/')[-1]),
     '2':''.join(open(f,encoding='utf-8').read() for f in glob.glob(B+'observer/*.md')+glob.glob(B+'observer/*summary.json'))}
def norm(s): return s.replace(',','').replace('−','-')
srcn={k:norm(v) for k,v in src.items()}
entries=re.split(r'\n(?=###+ )',atlas)
report=[]
for e in entries:
    m=re.match(r'#+ (\d+)\.(\d+)|#+ ',e)
    hdr=e.split('\n')[0][:70]
    dm=re.match(r'#+ (\d)\.',e)
    if not dm: continue
    d=dm.group(1)
    if d not in srcn: continue
    nums=set(re.findall(r'(?<![\w.])\d[\d,]*\.?\d*',e.split('\n',1)[1] if '\n' in e else ''))
    nums={n.rstrip('.').rstrip(',') for n in nums}
    nums={n for n in nums if len(n.replace(',','').replace('.',''))>=3}
    missing=sorted(n for n in nums if norm(n) not in srcn[d] and n not in src[d])
    report.append((hdr,len(nums),missing))
for h,n,mi in report: print(h,'| nums',n,'| not found:',mi)
