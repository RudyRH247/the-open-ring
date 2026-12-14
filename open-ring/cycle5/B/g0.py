
import hashlib, math, csv, statistics as st, json, re, itertools
D='/tmp/oeB/open-equations/lab/data/'
m=open(D+'5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243','rb').read()
mm=open(D+'9108994b12cc401b94a1768beca61c53ec354779385c9c9cc571049f3043244c','rb').read()
print('hash ok', hashlib.sha256(m).hexdigest()[:8], hashlib.sha256(mm).hexdigest()[:8])
# own parser: table1 data lines -> whitespace split; first token name, Inc is field index? inspect header
lines=m.decode().splitlines()
for l in lines[:100]:
    if re.match(r'^\s*\d+-\s*\d+',l) or re.match(r'^\s+\d+\s+[AIF]',l): print(l)
