
"""OE2 reconstruction: Exp1 code + correction step on gate failure: initiator moves beta toward target's phase.
ci preserved per delta (Exp1 indices: control 0, delta_0.1 2, delta_0.4 4). No extra RNG draws."""
import sys, json, math, statistics
sys.path.insert(0,'/workspace/open-ring/cycle4/A/observer_rerun')
import numpy as np
import exp1_gate_vs_exchange as X
def run_beta(edges, phi0, delta, steps, rng, beta):
    n=len(phi0); phi=list(phi0)
    sx=sum(math.cos(p) for p in phi); sy=sum(math.sin(p) for p in phi)
    def set_phi(i,new):
        nonlocal sx,sy
        sx+=math.cos(new)-math.cos(phi[i]); sy+=math.sin(new)-math.sin(phi[i]); phi[i]=new%X.TWO_PI
    E=len(edges); sigma=[X.SIGMA0]*(2*E)
    edge_idx=rng.integers(0,E,size=steps); flip=rng.integers(0,2,size=steps); z=rng.standard_normal(size=(steps,2))
    for t in range(steps):
        e=int(edge_idx[t]); u,v=edges[e]; i,j=(v,u) if flip[t] else (u,v)
        d=2*e+(1 if flip[t] else 0)
        err=X.circ_diff(z[t,0]*sigma[d],0.0)
        if abs(err)<=delta:
            mean=math.atan2(math.sin(phi[i])+math.sin(phi[j]),math.cos(phi[i])+math.cos(phi[j]))
            ni=phi[i]+X.ALPHA*X.circ_diff(mean,phi[i]); nj=phi[j]+X.ALPHA*X.circ_diff(mean,phi[j])
            set_phi(i,ni); set_phi(j,nj); sigma[d]=max(X.SIGMA_MIN,0.9*sigma[d])
        else:
            if beta>0: set_phi(i, phi[i]+beta*X.circ_diff(phi[j],phi[i]))
            sigma[d]=max(X.SIGMA_MIN,0.92*sigma[d])
    return math.hypot(sx,sy)/n, X.largest_component_frac(phi,edges)
raw=json.load(open('/workspace/open-ring/cycle4/A/observer_rerun/results/exp1_raw.json'))
out={}
for delta,ci in [(0.1,2),(0.4,4)]:
    for beta in [0.0,0.02,0.05,0.1]:
        Rs=[];Cs=[]
        for seed in range(24):
            g=raw['graphs'][str(seed)]; edges=[tuple(x) for x in g['edges']]; phi0=g.get('phi0') or g.get('phases0')
            rng=np.random.default_rng(1000003*seed+101*ci+7)
            R,C=run_beta(edges,phi0,delta,30000,rng,beta); Rs.append(R); Cs.append(C)
        out['d%s_b%s'%(delta,beta)]=(round(statistics.mean(Rs),4),round(statistics.mean(Cs),4))
        print(delta,beta,out['d%s_b%s'%(delta,beta)],flush=True)
json.dump(out,open('/workspace/open-ring/cycle4/A/out6_oe2.json','w'),indent=1)
