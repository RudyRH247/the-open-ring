
import csv, io, hashlib, urllib.request, itertools, bisect
U='https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv'
raw=urllib.request.urlopen(U).read(); open('data/iris_seaborn.csv','wb').write(raw)
print('sha256', hashlib.sha256(raw).hexdigest())
r=list(csv.DictReader(io.StringIO(raw.decode())))
x=[round(float(a['sepal_length'])*10) for a in r]; y=[round(float(a['sepal_width'])*10) for a in r]; n=len(x)
def S(yy): return n*sum(a*b for a,b in zip(x,yy))-sum(x)*sum(yy)
base=S(y); print('n',n,'base',base)
def perm(mapping):
    yy=y[:]
    for i,j in mapping.items(): yy[i]=y[j]
    return S(yy)
g = {(i,j): n*(x[i]-x[j])*(y[j]-y[i]) for i,j in itertools.combinations(range(n),2)}
for (i,j) in list(g)[:200]: assert perm({i:j,j:i})==base+g[(i,j)]
print('max swap', base+max(g.values()))
m3=max(base+n*(x[i]*(y[j]-y[i])+x[j]*(y[k]-y[j])+x[k]*(y[i]-y[k])) for i,j,k in itertools.permutations(range(n),3))
print('max 3-cycle', m3)
items=sorted(g.items(), key=lambda t:t[1]); vals=[v for _,v in items]
need=-base; cnt=0; best=None
for a,((i,j),v) in enumerate(items):
    lo=bisect.bisect_right(vals, need-v)
    for b in range(max(lo,a+1), len(items)):
        (p,q),w=items[b]
        if len({i,j,p,q})==4:
            cnt+=1; s=base+v+w
            if best is None or s>best[0]: best=(s,(i+1,j+1),(p+1,q+1))
print('positive double swaps', cnt, 'best', best)
print('check example (33,119),(16,123)', perm({32:118,118:32,15:122,122:15}))

