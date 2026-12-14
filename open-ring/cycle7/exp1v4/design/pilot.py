
import sys, json, time
sys.path.insert(0,'.')
from sim_design import *
from multiprocessing import Pool
SEEDS=list(range(9100,9164)); T=300000
GRID=[1.4,1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0]
def job(args):
    seed,kind=args
    G=graph(seed); out=[]
    if kind=='base':
        for c in ('control','open'): out.append(run(seed,T,c,G=G))
        for dl in GRID:
            out.append(run(seed,T,'B',dl,G=G)); out.append(run(seed,T,'B_fixed',dl,G=G))
    else:
        for gate,dl in (('B',2.0),('B',2.4),('B_fixed',2.0)):
            g,n=run_null(seed,T,gate,dl); out.append(n)
    return out
if __name__=='__main__':
    t0=time.time()
    jobs=[(s,k) for s in SEEDS for k in ('base','null')]
    res=[]
    with Pool(6) as p:
        for o in p.imap_unordered(job,jobs): res.extend(o)
    json.dump(res,open('pilot_runs.json','w'))
    print('runs',len(res),'wall',time.time()-t0)
