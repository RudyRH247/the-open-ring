
import json,csv,sys,math
csv.field_size_limit(10**9)
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
Z=list(csv.DictReader(open('/workspace/uploads/z2/puzzles.csv')))
print(len(Z), Z[0].keys(), Z[0]['value_limit'], Z[0]['registers'])
PZ={z['id']:dict(s=json.loads(z['starting_values']),t=json.loads(z['targets']),lim=int(z['value_limit']),R=int(z['registers'])) for z in Z}
import collections
print(collections.Counter(len(v['s']) for v in PZ.values()), collections.Counter(v['R'] for v in PZ.values()))
def sim(pid,prog,mode):
    z=PZ[pid]; R=z['R']; regs=list(z['s'])+[0]*(R-len(z['s']))
    tg=set(z['t']); cov=set(v for v in regs if v in tg)
    for op,a,b,d in prog:
        if not (0<=a<R and 0<=b<R and 0<=d<R): return 'reg'
        x,y=regs[a],regs[b]
        if op=='+': v=x+y
        elif op=='-': v=x-y
        elif op=='*': v=x*y
        else:
            if y==0: return 'div0'
            if mode=='exact':
                if x%y: return 'inexact'
                v=x//y
            elif mode=='floor': v=x//y
            else: v=int(x/y)
        if abs(v)>z['lim']: return 'lim'
        regs[d]=v
        if v in tg: cov.add(v)
    return 'ok' if cov>=tg else 'uncov%d'%len(tg-cov)
for f in ['submission_v13.csv','submission_v14.csv']:
    rows=list(csv.DictReader(open(B+'elf/'+f)))
    for mode in ['exact','floor','trunc']:
        c=collections.Counter()
        for r in rows:
            if r['id'] not in PZ: c['missing']+=1; continue
            c[sim(r['id'],json.loads(r['program']),mode).rstrip('0123456789')]+=1
        print(f,mode,dict(c))
