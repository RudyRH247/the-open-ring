
import json, statistics
H='/workspace/open-ring/cycle4/B/observer/results/'
b=json.load(open(H+'exp2b_raw.json'))
keys=list(b['runs'][0]['metrics'].keys()); print(keys)
for c in b['design']['conditions']:
    rs=[r['metrics'] for r in b['runs'] if r['condition']==c]
    def m(k): 
        v=[x[k] for x in rs if isinstance(x.get(k),(int,float))]; return round(statistics.mean(v),4) if v else None
    print(c, {k:m(k) for k in keys if k in ('fidelity_population','relations','revisions_total','dropped_flipped_frac','burden_mean','burden_max','largest_consistent_frac','leaks','n_relations')})
