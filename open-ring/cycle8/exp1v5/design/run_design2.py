
import sys, json, time, csv, math
sys.path.insert(0, '/workspace/open-ring/cycle8/exp1v5/design')
import sim5 as sim
from multiprocessing import Pool
mode = sys.argv[1]
def key(r): return (int(r['seed']), r['condition'], r['delta'])
if mode == 'validate':
    ref = {}
    for r in csv.DictReader(open('/workspace/open-ring/cycle7/exp1v4/A/results.csv')):
        if r['set']=='CONF' and int(r['seed']) in (4000, 4175):
            ref[(int(r['seed']), r['condition'], r['delta'])] = r
    tasks = [('CONF', s, 300000, False, [('control',None,0),('open',None,0),('Bjob',2.2,0),('Bfjob',2.0,0)]) for s in (4000,4175)]
    with Pool(4) as p: res = p.map(sim.run_cells, tasks)
    maxd = 0.0; mism = 0; n=0
    for rows,_,_ in res:
        for r in rows:
            k = (r['seed'], r['condition'], '' if r['delta'] is None else repr(r['delta']))
            a = ref[k]; n+=1
            for c in ['final_R','R_last10','R_prev10','R_w30k','mean_absdiff_pass','mean_absdiff_fail']:
                if a[c]=='' : mism += r[c] is not None; continue
                maxd = max(maxd, abs(float(a[c]) - r[c]))
            for c in ['tau_090','tau_099','n_pass','n_fail']:
                v = '' if r[c] is None else str(r[c])
                if v != a[c]: mism += 1; print('MISMATCH', k, c, v, a[c])
    print('validate rows', n, 'max float diff', maxd, 'int/blank mismatches', mism)
else:
    seeds = range(900, 964)
    cells = [('control',None,0),('open',None,0)] + [('Bjob',d,0) for d in (2.0,2.2,2.4,2.6)] + [('Bfjob',d,0) for d in (1.8,2.0,2.2,2.4,2.6)]
    tasks = [('DESIGN', s, 300000, False, cells) for s in seeds]
    t0=time.time(); rows=[]; cpu=0; steps=0
    with Pool(4) as p:
        for r,c,st in p.imap_unordered(sim.run_cells, tasks): rows+=r; cpu+=c; steps+=st
    json.dump(rows, open('/workspace/open-ring/cycle8/exp1v5/design/design_runs2.json','w'))
    print('design rows', len(rows), 'wall', round(time.time()-t0,1), 'cpu', round(cpu,1), 'steps', steps, 'us/step', round(cpu/steps*1e6,3))
