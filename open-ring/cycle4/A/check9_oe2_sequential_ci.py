
import sys, json, statistics
sys.path.insert(0,'/workspace/open-ring/cycle4/A'); sys.path.insert(0,'/workspace/open-ring/cycle4/A/observer_rerun')
import importlib.util, numpy as np
spec=importlib.util.spec_from_file_location('c6','/workspace/open-ring/cycle4/A/check6_oe2_reconstruction.py')
src=open('/workspace/open-ring/cycle4/A/check6_oe2_reconstruction.py').read().split('raw=json.load')[0]
exec(src)
raw=json.load(open('/workspace/open-ring/cycle4/A/observer_rerun/results/exp1_raw.json'))
order=[(None,0),(0.1,0),(0.1,.02),(0.1,.05),(0.1,.1),(0.4,0),(0.4,.02),(0.4,.05),(0.4,.1)]
out={}
for ci,(d,b) in enumerate(order):
    if d is None or b==0: continue
    Rs=[]
    for seed in range(24):
        g=raw['graphs'][str(seed)]; edges=[tuple(x) for x in g['edges']]
        R,C=run_beta(edges,g['phi0'],d,30000,np.random.default_rng(1000003*seed+101*ci+7),b); Rs.append(R)
    out[str((d,b,ci))]=round(statistics.mean(Rs),4); print(d,b,ci,out[str((d,b,ci))],flush=True)
S=json.load(open('/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp2b_summary.json'))
print('prov_exact largest', S['revision_provenance_exact'].get('mean_relations_largest'), 'gate largest', S['gate_0.05'].get('mean_relations_largest'))
S2=json.load(open('/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp2_summary.json'))
print('exp2 repair rel', S2['repair']['mean_relations'], 'exp2 gate0.05', S2['gate_0.05']['mean_largest_consistent_frac'], S2['gate_0.05']['mean_fidelity_population'], S2['gate_0.05']['total_leaks'])
json.dump(out,open('/workspace/open-ring/cycle4/A/out9_seqci.json','w'))
