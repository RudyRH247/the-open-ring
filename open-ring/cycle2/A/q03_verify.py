# Independent checks for Q-03.
import json, math, itertools, random, sys
import numpy as np
SETS={'S5':[3,5,7,9,15,21,25,27,33,35,45],'S6':[3,5,7,9,11,13,15,21,33,35,39]}
def coverage(mods,res):
    L=math.lcm(*mods); xs=np.arange(L); cov=np.zeros(L,bool)
    for m in mods: cov|=(xs%m==res[m])
    return int(cov.sum()),L
def lift(name,red):
    """turn a reduced optimum into full residues"""
    best=min(red,key=lambda o:o['obj']); r=dict(best['res'])
    if name=='S5':
        r[33]=next(v for v in range(33) if v%3==best['alpha33'] and v%11==0)       # delta33 arbitrary (0)
    else:
        # need delta11 != delta33, eps13 != eps39. choose delta11=1, eps13=1, delta33 residue d=0, eps39 e=0
        r[11]=1; r[13]=1
        r[33]=next(v for v in range(33) if v%3==best['alpha33'] and v%11==0)
        r[39]=next(v for v in range(39) if v%3==best['alpha39'] and v%13==0)
    return {int(k):int(v) for k,v in r.items()}
if __name__=='__main__':
    out={}
    for name in ('S5','S6'):
        try: red=json.load(open(f'q03_{name}_reduced.json'))
        except Exception as e: print(name,'no reduced result',e); continue
        res=lift(name,red); c,L=coverage(SETS[name],res)
        print(name,'certificate',dict(sorted(res.items())),'BRUTE-FORCE coverage',c,'/',L,'uncovered',L-c,'full covering?',c==L)
        out[name]=dict(res=dict(sorted(res.items())),covered=c,L=L)
    json.dump(out,open('q03_certificates.json','w'),indent=1)
