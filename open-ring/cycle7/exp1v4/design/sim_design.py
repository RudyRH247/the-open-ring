# DESIGNER-ONLY pilot simulator for Exp 1 v4 (implementers must not read design/).
# Written from v3 SPEC s1-s3. Used for (a) validation against published v3 rows, (b) pilot on design seeds 9100..9163.
import math, sys, json
import numpy as np
TWO_PI = 2*math.pi
N=200; ALPHA=0.3; SIGMA0=0.6; SMIN=0.02

def random_regular_graph(n, deg, rng):
    while True:
        stubs = np.repeat(np.arange(n), deg)
        rng.shuffle(stubs)
        edges=set(); ok=True
        for k in range(0, len(stubs), 2):
            a, b = int(stubs[k]), int(stubs[k+1])
            if a == b: ok=False; break
            e=(min(a,b),max(a,b))
            if e in edges: ok=False; break
            edges.add(e)
        if ok: return sorted(edges)

def graph(seed):
    grng=np.random.default_rng(7919*seed+13)
    edges=random_regular_graph(N,4,grng)
    phi0=[float(x) for x in grng.uniform(0,TWO_PI,size=N)]
    return edges, phi0

def cd(a,b):
    d=(a-b)%TWO_PI
    return d-TWO_PI if d>math.pi else d

def run(seed, T, cond, delta=None, ci=0, stop_at=None, p_blocks=None, record_pass=False, G=None):
    edges, phi0 = G if G else graph(seed)
    E=len(edges)
    rng=np.random.default_rng(1000003*seed+101*ci+7)
    ei=rng.integers(0,E,size=T).tolist(); fl=rng.integers(0,2,size=T).tolist(); z=rng.standard_normal(size=(T,2))
    z0=z[:,0].tolist(); z1=z[:,1].tolist()
    if cond in ('N_B','N_Bf'):
        u=np.random.default_rng(9000011*seed+17).random(size=T).tolist()
    phi=list(phi0)
    sx=sum(math.cos(x) for x in phi); sy=sum(math.sin(x) for x in phi)
    sig=[SIGMA0]*(2*E)
    Rs=[]; npass=0; nfail=0; sp=0.0; sf=0.0
    passrec=[] if record_pass else None
    t09=None; t099=None
    cos=math.cos; sin=math.sin
    for t in range(T):
        e=ei[t]; a,b=edges[e]
        if fl[t]: i,j=b,a; d=2*e+1
        else: i,j=a,b; d=2*e
        pi_=phi[i]; pj=phi[j]
        if cond=='control':
            oj=pj+0.6*z0[t]; oi=pi_+0.6*z1[t]
            ni=pi_+ALPHA*cd(oj,pi_); nj=pj+ALPHA*cd(oi,pj); mv=True; passed=None
        else:
            if cond=='open': passed=True
            elif cond=='B':
                passed = abs(cd(pj+sig[d]*z0[t], pi_))<=delta
                sig[d]=max(SMIN,(0.9 if passed else 0.92)*sig[d])
            elif cond=='B_fixed':
                passed = abs(cd(pj+0.6*z0[t], pi_))<=delta
            elif cond=='noise_gate':
                passed = abs(cd(z0[t]*sig[d],0.0))<=delta
                sig[d]=max(SMIN,(0.9 if passed else 0.92)*sig[d])
            elif cond in ('N_B','N_Bf'):
                passed = u[t] < p_blocks[t//1000]
            ad=abs(cd(pi_,pj))
            if passed:
                npass+=1; sp+=ad
                m=math.atan2(sin(pi_)+sin(pj), cos(pi_)+cos(pj))
                ni=pi_+ALPHA*cd(m,pi_); nj=pj+ALPHA*cd(m,pj); mv=True
            else:
                nfail+=1; sf+=ad; mv=False
            if record_pass: passrec.append(1 if passed else 0)
        if mv:
            sx+=cos(ni)-cos(phi[i]); sy+=sin(ni)-sin(phi[i]); phi[i]=ni%TWO_PI
            sx+=cos(nj)-cos(phi[j]); sy+=sin(nj)-sin(phi[j]); phi[j]=nj%TWO_PI
        R=math.hypot(sx,sy)/N
        Rs.append(R)
        if t09 is None and R>=0.9: t09=t+1
        if t099 is None and R>=0.99:
            t099=t+1
            if stop_at=='t099': break
    out={'seed':seed,'T':T,'cond':cond,'delta':delta,'t09':t09,'t099':t099,'steps_run':len(Rs),
         'npass':npass,'nfail':nfail,'gp':(sp/npass if npass else None),'gf':(sf/nfail if nfail else None)}
    if len(Rs)==T:
        w=T//10
        out['R_last10']=float(np.mean(Rs[T-w:])); out['R_prev10']=float(np.mean(Rs[T-2*w:T-w])); out['final_R']=Rs[-1]
        out['R_w30k']=float(np.mean(Rs[27000:30000])) if T>=30000 else None
        out['R_w60k']=float(np.mean(Rs[57000:60000])) if T>=60000 else None
        out['maxR']=max(Rs)
    if record_pass:
        out['_blocks']=[sum(passrec[k:k+1000])/1000 for k in range(0,len(passrec),1000)]
    return out

def run_null(seed,T,gate,delta):
    G=graph(seed)
    g=run(seed,T,gate,delta,record_pass=True,G=G)
    n=run(seed,T,'N_B' if gate=='B' else 'N_Bf',delta,p_blocks=g.pop('_blocks'),G=G)
    return g,n
