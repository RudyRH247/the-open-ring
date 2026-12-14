"""Exp 1 v3 DESIGNER timing runs. Uses v2 implementation A's code (copied, unmodified) only to time steps.
Seed 9001 is in no v3 set (TUNE/CONF/SANITY/REF). Outputs of the simulations are DISCARDED, never printed or stored; only wall times are printed."""
import time, numpy as np, json
import v2code_for_timing as m
t0=time.time(); edges,phi0=m.make_graph(9001); tg=time.time()-t0
print('graph build s',round(tg,3))
out={}
for T in (30000,150000,300000):
    for cond,dl in (('open',None),('B',1.6),('B',2.4),('B_fixed',2.0),('control',None)):
        rng=np.random.default_rng(1000003*9001+7)
        t0=time.time(); m.simulate(edges,phi0,cond,dl,T,rng); dt=time.time()-t0
        out[f'{cond}_{dl}_T{T}']=round(dt,3)
        print(cond,dl,T,round(dt,3),'s', round(dt/T*1e6,2),'us/step',flush=True)
json.dump(out,open('timing_results.json','w'),indent=1)
