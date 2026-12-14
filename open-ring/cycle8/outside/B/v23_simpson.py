
from fractions import Fraction as F
def comps(n,k):
    if k==1:
        if n>=1: yield (n,)
        return
    for a in range(1,n-k+2):
        for r in comps(n-a,k-1): yield (a,)+r
tot=0; res={}
for n in range(8,20):
    hits=[]
    for v in comps(n,8):
        tot+=1
        a,b,c,d,e,f,g,h=v
        if F(a,a+b)>F(c,c+d) and F(e,e+f)>F(g,g+h) and F(a+e,a+b+e+f)<F(c+g,c+d+g+h): hits.append(v)
    orbits={min(v,v[4:]+v[:4]) for v in hits}
    res[n]=(len(hits), sorted(orbits))
print('tables', tot)
for n,(h,o) in res.items(): print(n, h, len(o), o)

