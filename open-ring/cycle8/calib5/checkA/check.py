#!/usr/bin/env python3
"""calib5 checker A: recompute C01-C20 from raw rows."""
import csv, json, hashlib
from fractions import Fraction
R = "/workspace/open-ring/"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
V5 = R+"cycle8/exp1v5/A/results.csv"
V4 = R+"cycle7/exp1v4/A/results.csv"
LED = R+"ledger.jsonl"
AJ = R+"cycle8/exp1v5/A/analysis.json"

def load(p):
    rows = [x for x in csv.DictReader(open(p)) if x['set']=='CONF']
    d = {}
    for x in rows:
        k = (x['condition'], x['delta'])
        s = int(x['seed'])
        assert s not in d.setdefault(k, {}), "dup"
        d[k][s] = x
    return d
v5 = load(V5); v4 = load(V4)
S5 = list(range(5000,5256)); S4 = list(range(4000,4256))
for k in v5: assert sorted(v5[k])==S5, k
for k in v4: assert sorted(v4[k])==S4, k

def tau(row, col):
    v = row[col]
    return int(v) if v != '' else int(row['steps_run'])

def med(xs):
    xs = sorted(xs); n = len(xs)
    if n % 2: return Fraction(xs[n//2])
    return Fraction(xs[n//2-1] + xs[n//2], 2)
def fmt(f):
    f = Fraction(f)
    return str(f.numerator) if f.denominator == 1 else str(float(f)) if f.denominator==2 else str(float(f))

def T(cond, delta, col='tau_099', seeds=S5, d=None):
    d = v5 if d is None else d
    return {s: tau(d[(cond,delta)][s], col) for s in seeds}

out = {}
b24 = T('B','2.4'); op = T('open','')
out['C01'] = sum(b24[s] < op[s] for s in S5)
b20 = T('B','2.0')
out['C02'] = sum(b20[s] > op[s] for s in S5)
H2 = list(range(5128,5256)); assert len(H2)==128
bf22 = T('B_fixed','2.2', seeds=H2)
out['C03'] = med(bf22.values())
out['C04'] = sum(int(v5[('B_fixed','2.2')][s]['n_fail']) >= 1000 for s in S5)
out['C05'] = med(op.values()) - med(b24.values())
b26 = T('B','2.6'); nb26 = T('N_B','2.6')
out['C06'] = sum(b26[s] < nb26[s] for s in S5)
odd = [s for s in S5 if s % 2 == 1]; assert len(odd)==128
out['C07'] = med(T('open','', seeds=odd).values())
out['C08'] = sum(int(v5[('B','2.4')][s]['n_fail']) for s in S5)

raw = open(LED,'rb').read().splitlines(keepends=True)
snap = b''.join(raw[:52])
print("ledger lines total", len(raw), "snapshot sha256", hashlib.sha256(snap).hexdigest())
L = [json.loads(l) for l in raw[:52]]
print("last snapshot id", L[-1]['id'])
out['C09'] = sum(1 for x in L if x.get('label')=='verified' and x.get('trust')=='L2')

bf24 = T('B_fixed','2.4')
ratio = med(op.values()) / med(bf24.values())
out['C10'] = ratio
out['C10_4dp'] = f"{float(ratio):.4f}"
out['C11'] = med(T('B_fixed','2.2','tau_090', seeds=H2).values())
out['C12'] = sum(float(v5[('B','2.2')][s]['R_last10']) < 0.999999 for s in S5)
out['C12_strict_decimal'] = sum(Fraction(v5[('B','2.2')][s]['R_last10']) < Fraction(999999,1000000) for s in S5)
out['C13'] = sum(op[s] < 2*b24[s] for s in S5)
bf20 = T('B_fixed','2.0'); op90 = T('open','','tau_090')
out['C14'] = sum(bf20[s] < op90[s] for s in S5)
out['C15'] = sum(1 for x in L if isinstance(x.get('supersedes'), list) and len(x['supersedes'])>0)
out['C15_types'] = sorted(set(type(x.get('supersedes')).__name__ for x in L))
op4 = T('open','', seeds=S4, d=v4)
out['C16'] = med(op.values()) - med(op4.values())
out['C17'] = med([op[s]-b24[s] for s in S5])
out['C18'] = sum(op90[s] > 30000 for s in S5)
out['C19'] = med([int(v5[('B','2.4')][s]['n_fail']) for s in S5])
a = json.load(open(AJ))['tests']
print("tests type", type(a).__name__, "n", len(a))
vals = list(a.values()) if isinstance(a, dict) else a
import collections
print("verdict counts", collections.Counter(repr(v.get('verdict')) for v in vals))
out['C20'] = sum(1 for v in vals if v.get('verdict') == 'SUPPORTED')
# extras
print("medians: open099", fmt(med(op.values())), "B2.4 099", fmt(med(b24.values())), "Bf2.4 099", fmt(med(bf24.values())), "open v4 099", fmt(med(op4.values())))
print("ties C01", sum(b24[s]==op[s] for s in S5), "ties C02", sum(b20[s]==op[s] for s in S5), "ties C06", sum(b26[s]==nb26[s] for s in S5), "ties C13", sum(op[s]==2*b24[s] for s in S5), "ties C14", sum(bf20[s]==op90[s] for s in S5))
print("B2.2 R_last10 values near threshold:", sorted(set(v5[('B','2.2')][s]['R_last10'] for s in S5 if float(v5[('B','2.2')][s]['R_last10'])<1)))
print("censored (empty tau) counts used: B2.4", sum(v5[('B','2.4')][s]['tau_099']=='' for s in S5), "B2.0", sum(v5[('B','2.0')][s]['tau_099']=='' for s in S5), "open", sum(v5[('open','')][s]['tau_099']=='' for s in S5), "B2.6", sum(v5[('B','2.6')][s]['tau_099']=='' for s in S5), "N_B2.6", sum(v5[('N_B','2.6')][s]['tau_099']=='' for s in S5), "Bf2.0", sum(v5[('B_fixed','2.0')][s]['tau_099']=='' for s in S5))
for k,v in out.items():
    print(k, fmt(v) if isinstance(v, Fraction) else v)
print("sha", sha(V5), sha(V4), sha(AJ))
