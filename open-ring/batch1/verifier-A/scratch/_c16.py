
from fractions import Fraction as F
import json,re
rows=json.load(open('_lmfdb_rows.json'))
x=F(179,4); y=F(-179,8)
for r in rows:
    m=re.search(r'y\^2\+xy=x\^3-x\^2([+-]\d+)x([+-]\d+)',r['eq'].replace('\\(','').replace('\\)',''))
    m2=re.search(r'y\^2\+xy=x\^3-x\^2([+-]\d+)$',r['eq'].replace('\\(','').replace('\\)','')) 
    if m: a4,a6=int(m.group(1)),int(m.group(2))
    elif m2: a4,a6=0,int(m2.group(1))
    else: print("noparse",r['label'],r['eq']); continue
    lhs=y*y+x*y; rhs=x**3-x**2+a4*x+a6
    print(r['label'],r['rank'],r['tors'],a4,a6,"ON" if lhs==rhs else "off", float(lhs-rhs))
