
import json, hashlib, shlex
from itertools import combinations
from collections import Counter
H=lambda s: hashlib.sha256(s.encode()).hexdigest()
L=lambda n: json.load(open(f'claims/{n}.json'))
out={}
c=L(14); out[14]=H(shlex.split(c['evidence']['recompute'])[3])==list(c['provenance'].values())[0]
c=L(15); src=shlex.split(c['evidence']['recompute'])[2]; out[15]=(H(src)==list(c['provenance'].values())[0])
c=L(16); out[16]=H(c['evidence']['data'])==list(c['provenance'].values())[0]
c=L(17); pv=list(c['provenance'].values()); out[17]=(H(json.dumps(c['evidence']['data'],sort_keys=True,separators=(',',':')))==pv[0], H('\n'.join(c['evidence']['program'])+'\n')==pv[1])
c=L(18); r=c['evidence']['recompute']; body=r.split("<<'PY'\n",1)[1].rsplit('PY',1)[0]; out[18]=H(body)==list(c['provenance'].values())[0]
c=L(19); pv=list(c['provenance'].values()); out[19]=(H(json.dumps(c['evidence']['data'],sort_keys=True,separators=(',',':')))==pv[0], H(c['evidence']['python'])==pv[1])
c=L(20); pv=list(c['provenance'].values()); r=c['evidence']['recompute']; body=r.split("<<'PY'\n",1)[1].rsplit('PY',1)[0]; out[20]=(H(c['evidence']['data'])==pv[1], H(body)==pv[2])
c=L(23); pv=list(c['provenance'].values()); src=c['evidence']['recompute'].split('"',1)[1].rsplit('"',1)[0]; out[23]=(H(json.dumps(c['evidence']['data'],sort_keys=True,separators=(',',':')))==pv[0], H(src)==pv[1])
c=L(24); ev=c['evidence']; out[24]={k:H(ev[k])==v for k,v in c['provenance'].items()}
print(out)
pairs=[(0,1),(0,2),(0,3),(1,4),(1,7),(2,5),(2,8),(3,6),(3,9),(4,5),(5,6),(6,7),(7,8),(8,9),(4,9)]
print('17 example', sorted(Counter(sum(1 for e in pairs if set(e)<=set(S)) for S in combinations(range(10),4)).items()))

