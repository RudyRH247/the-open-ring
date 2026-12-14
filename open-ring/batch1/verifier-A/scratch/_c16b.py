
from fractions import Fraction as F
import json,re
rows=json.load(open('_lmfdb_rows.json'))
x=F(179,4); y=F(-179,8)
for r in rows:
    e=r['eq'].replace('\\(','').replace('\\)','').replace(' ','')
    l,rr=e.split('=')
    a3=1 if l.endswith('+y') else 0
    m=re.match(r'x\^3-x\^2(?:([+-]\d+)x)?(?:([+-]\d+))?$',rr)
    # handle forms: ...-8708x+314867 ; ...+76 ; ...-5589x
    a4=a6=0
    mm=re.match(r'x\^3-x\^2(.*)$',rr); rest=mm.group(1)
    t=re.findall(r'([+-]\d+)(x?)',rest)
    for c,xx in t:
        if xx=='x': a4=int(c)
        else: a6=int(c)
    lhs=y*y+x*y+a3*y; rhs=x**3-x**2+a4*x+a6
    if lhs==rhs: print("ON",r['label'],r['rank'],r['tors'],a3,a4,a6)
print("done",len(rows))
