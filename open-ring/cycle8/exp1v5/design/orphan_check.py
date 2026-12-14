
import csv, math, sys, collections
sys.path.insert(0,'/workspace/open-ring/cycle8/exp1v5/design')
src=open('/workspace/open-ring/cycle8/exp1v5/design/sim5.py').read().replace('    if record_blocks:\n        out["_blocks"] = blocks','    out["_phi"]=phi\n    if record_blocks:\n        out["_blocks"] = blocks')
ns={}; exec(compile(src,'sim5phi','exec'),ns)
rows=list(csv.DictReader(open('/workspace/open-ring/cycle8/exp1v5/REF/v4_conf_rows.csv')))
cnt=collections.Counter(); ex=collections.defaultdict(list)
for r in rows:
    v=float(r['R_last10'])
    if v<0.999: cnt[(r['condition'],r['delta'])]+=1; ex[(r['condition'],r['delta'])].append((int(r['seed']),round(v,5)))
print('v4 CONF seeds with R_last10 < 0.999 per condition:')
for k in sorted(cnt,key=str): print('  ',k,cnt[k],ex[k][:8])
edges,phi0=ns['graph_and_phi0'](4026)
res=ns['simulate'](edges,phi0,'B',2.2,300000,ns['dyn_seed'](4026))
phi=res['_phi']
mx=math.atan2(sum(math.sin(x) for x in phi),sum(math.cos(x) for x in phi))
dev=sorted(((abs(ns['circ_diff'](x,mx)),i) for i,x in enumerate(phi)),reverse=True)[:4]
print('seed 4026 B(2.2): R_last10',res['R_last10'],'final_R',res['final_R'],'largest |phase - mean| (rad, node):',[(round(a,4),i) for a,i in dev])
o=dev[0][1]; nb=[v if u==o else u for u,v in edges if o in (u,v)]
print('orphan node',o,'neighbours',nb,'|phase diff to neighbours|',[round(abs(ns['circ_diff'](phi[o],phi[j])),4) for j in nb])
