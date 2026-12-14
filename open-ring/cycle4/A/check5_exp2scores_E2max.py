
import json, sys, statistics, math, importlib.util, io, contextlib, itertools
import numpy as np
spec=importlib.util.spec_from_file_location('ring','/workspace/open-ring/sources/upload1/evidence_bundle/ring.py')
ring=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(ring)
sp=ring.score_prediction
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
res={}
for name in ['exp2','exp2b']:
    S=json.load(open(B+'observer/%s_summary.json'%name))['_scoring']; ks=list(S['predicted_largest_consistent_frac'])
    res[name]=sp([S['predicted_largest_consistent_frac'][k] for k in ks],[S['actual_mean_largest_consistent_frac'][k] for k in ks])
T=json.load(open(B+'elf/theory_log.json'))
e=T[8]; res['tl8']={k:(str(v)[:300]) for k,v in e.items() if k in ('predicted','actual','verdict','notes','predicted_by_id','actual_by_id')}
# E2 exact max coverage
# WLOG prime classes at 0 (coordinatewise residue permutations preserve class structure)
pts=[(a,b,c) for a in (1,2) for b in range(1,5) for c in range(1,7)]  # coords mod 3,5,7 nonzero; 11,13 coords factor out
w=10*12  # each (a,b,c) point stands for 10*12 points in 11,13 coords
best=0; arg=None
# classes: 15 -> (a15,b15) ; 21 -> (a21,c21); 35 -> (b35,c35); 33 -> (a33, d) covers fraction 1/10 of 11-coord; 39 -> (a39,e) 1/12 of 13-coord
# union size computed exactly over full coord space 2*4*6*10*12
A=np.array(pts)
for a15 in (1,2):
  for b15 in range(1,5):
    for a21 in (1,2):
      for c21 in range(1,7):
        for b35 in range(1,5):
          for c35 in range(1,7):
            base=((A[:,0]==a15)&(A[:,1]==b15))|((A[:,0]==a21)&(A[:,2]==c21))|((A[:,1]==b35)&(A[:,2]==c35))
            for a33 in (1,2):
              for a39 in (1,2):
                # per point: covered fully if base; else covered by 33 on 1/10 of 11-coords if a==a33, by 39 on 1/12 of 13 if a==a39
                notb=~base
                s33=(A[:,0]==a33)&notb; s39=(A[:,0]==a39)&notb
                # count over 11x13 grid: |X33 u X39| = 12 + 10 - 1 if both, 12 if only 33 (1 of 10 coords x 12), 10 if only 39
                cnt=base.sum()*120 + ((s33&s39).sum())*21 + ((s33&~s39).sum())*12 + ((~s33&s39).sum())*10
                if cnt>best: best=int(cnt); arg=(a15,b15,a21,c21,b35,c35,a33,a39)
res['E2']=dict(uncov_by_primes=5760, max_composite_union=best, max_total=15015-5760+best, arg=arg)
json.dump(res,open('/workspace/open-ring/cycle4/A/out5.json','w'),indent=1,default=str)
print(json.dumps(res,default=str)[:5000])
