
import sys, csv, json, time
sys.path.insert(0,'.')
from sim_design import *
ref={}
for r in csv.DictReader(open('/workspace/open-ring/cycle6/exp1v3/A/results.csv')):
    ref[(int(r['seed']),int(r['T']),r['condition'],r['delta'])]=r
t0=time.time(); worst=0
for seed in (2000,2001):
    for cond,dl in (('control',None),('open',None)):
        o=run(seed,300000,cond,dl); r=ref[(seed,300000,cond,'')]
        worst=max(worst,abs(o['R_last10']-float(r['R_last10'])),abs(o['final_R']-float(r['final_R'])))
        print(seed,cond,o['t09'],r['time_to_09'],o['t099'],o['maxR'])
    g,n=run_null(seed,300000,'B',2.4)
    for o,c in ((g,'B'),(n,'N_B')):
        r=ref[(seed,300000,c,'2.4')]
        worst=max(worst,abs(o['R_last10']-float(r['R_last10'])),abs(o['gf']-float(r['mean_absdiff_fail'])))
        print(seed,c,o['t09'],r['time_to_09'],o['nfail'],r['n_fail'],o['t099'])
print('worst',worst,'time',time.time()-t0)
