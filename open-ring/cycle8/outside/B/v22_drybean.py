
import hashlib, urllib.request, zipfile, io
from decimal import Decimal
from collections import defaultdict, Counter
U='https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip'
raw=urllib.request.urlopen(U).read(); open('data/dry_bean.zip','wb').write(raw)
print('zip sha256', hashlib.sha256(raw).hexdigest())
z=zipfile.ZipFile(io.BytesIO(raw)); print(z.namelist())
m=[k for k in z.namelist() if k.lower().endswith('.arff')][0]; a=z.read(m)
print('arff', m, 'sha256', hashlib.sha256(a).hexdigest())
lines=a.decode('utf-8','replace').splitlines()
i=[k for k,l in enumerate(lines) if l.strip().lower()=='@data'][0]
rows=[]
for l in lines[i+1:]:
    l=l.strip()
    if not l or l.startswith('%'): continue
    f=[t.strip() for t in l.split(',')]
    rows.append((tuple(Decimal(t).normalize() for t in f[:-1]), tuple(f[:-1]), f[-1]))
print('rows', len(rows), 'features', len(rows[0][0]))
G=defaultdict(list); Gs=defaultdict(list)
for k,(fv,fs,lab) in enumerate(rows): G[fv].append(k); Gs[fs].append(k)
rep=[v for v in G.values() if len(v)>1]
print('groups', len(G), 'string-groups', len(Gs), 'repeated', len(rep), 'sizes', Counter(map(len,rep)), 'adjacent', sum(1 for v in rep if len(v)==2 and v[1]==v[0]+1), 'labels', Counter(rows[k][2] for v in rep for k in v), 'mixed-label groups', sum(1 for v in G.values() if len({rows[k][2] for k in v})>1))
cls=Counter(r[2] for r in rows); print('HOROZ rows', cls['HOROZ'])
seen=Counter(); fold={}
for k,(fv,fs,lab) in enumerate(rows): fold[k]=seen[lab]%5; seen[lab]+=1
def exposed(fold):
    return sum(1 for v in G.values() for k in v if any(fold[j]!=fold[k] for j in v if j!=k))
print('round robin exposed', exposed(fold))
target=Counter((rows[k][2],f) for k,f in fold.items())
g2={}
for lab in cls:
    room=[target[(lab,f)] for f in range(5)]
    groups=sorted([v for v in G.values() if rows[v[0]][2]==lab], key=lambda v:-len(v))
    for v in groups:
        f=max(range(5), key=lambda t: room[t]); assert room[f]>=len(v); room[f]-=len(v)
        for k in v: g2[k]=f
print('grouped exposed', exposed(g2), 'same per-class fold counts', Counter((rows[k][2],f) for k,f in g2.items())==target)

