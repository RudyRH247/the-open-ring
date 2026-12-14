
import csv, io, hashlib, urllib.request, itertools
U='https://raw.githubusercontent.com/g-leech/argmin-gravitas/22a4d6a28c645aee619434d65ca17e6d9c172e2b/img/ranked_philosophers.csv'
raw = urllib.request.urlopen(U).read(); open('data/ranked_philosophers.csv','wb').write(raw)
print('sha256', hashlib.sha256(raw).hexdigest())
rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8'))))
print('columns', list(rows[0].keys()), 'n', len(rows))
rk = [k for k in rows[0] if k.strip().lower()=='rank'][0]; bk=[k for k in rows[0] if 'broad' in k.lower()][0]
rows.sort(key=lambda r: float(r[rk]))
ranks = [float(r[rk]) for r in rows]; br=[r[bk] for r in rows]
print('ranks 1..n?', ranks==list(range(1,len(rows)+1)), 'broadness values', sorted(set(br)))
digits = ''.join(str(int(round(2*float(b)))) for b in br)
claimed='222020012212210022200020000210210001000122000000000011000020000000120211120000012002100'
print('digits match claim', digits==claimed)
z=[int(c) for c in digits]; R=list(range(1,len(z)+1))
def l1(vals):
    if not vals: return 0
    v=sorted(vals); m=v[len(v)//2]; return sum(abs(x-m) for x in v)
def total(g): return sum(l1([R[i] for i in range(len(g)) if g[i]==j]) for j in range(3))
base=l1(R); print('const', base, 'unedited', total(z))
for k in (1,2):
    L=[]
    for idx in itertools.combinations(range(len(z)),k):
        for news in itertools.product(*[[d for d in (0,1,2) if d!=z[i]] for i in idx]):
            g=z[:]
            for i,d in zip(idx,news): g[i]=d
            L.append(total(g))
    print(k, len(L), min(L), sum(1 for x in L if 10*x<=9*base))

