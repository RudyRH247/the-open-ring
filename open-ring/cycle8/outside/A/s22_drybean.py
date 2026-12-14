#!/usr/bin/env python3
"""Checker A: Dry Bean exact duplicate features, within-class round-robin leakage vs grouped split. Own parser and own grouped construction."""
import hashlib, zipfile
from decimal import Decimal
from collections import defaultdict, Counter
Z = "/workspace/open-ring/cycle8/outside/A/data/dry-bean.zip"
print("zip sha256", hashlib.sha256(open(Z, "rb").read()).hexdigest())
raw = zipfile.ZipFile(Z).read("DryBeanDataset/Dry_Bean_Dataset.arff")
print("arff sha256", hashlib.sha256(raw).hexdigest())
lines = raw.decode("utf-8").splitlines()
k = [i for i, l in enumerate(lines) if l.strip().upper() == "@DATA"][0]
rows = []
for l in lines[k + 1:]:
    l = l.strip()
    if not l or l.startswith("%"): continue
    f = l.split(","); assert len(f) == 17
    rows.append((tuple(Decimal(v).normalize() for v in f[:16]), tuple(v.strip() for v in f[:16]), f[16].strip()))
print("rows", len(rows), "classes", sorted(Counter(r[2] for r in rows).items()))
g = defaultdict(list); graw = defaultdict(list)
for idx, (fv, fr, lab) in enumerate(rows): g[fv].append(idx); graw[fr].append(idx)
rep = [v for v in g.values() if len(v) > 1]
print("groups(decimal)", len(g), "groups(raw string)", len(graw), "repeated", len(rep), "sizes", Counter(len(v) for v in rep),
      "adjacent", sum(v[1] == v[0] + 1 for v in rep if len(v) == 2), "labels", Counter(rows[i][2] for v in rep for i in v),
      "label-consistent", all(len({rows[i][2] for i in v}) == 1 for v in g.values()))
seen = Counter(); rr = {}
for idx, r in enumerate(rows): rr[idx] = seen[r[2]] % 5; seen[r[2]] += 1
def exposed(fold):
    return sum(1 for v in g.values() if len({fold[i] for i in v}) > 1 for _ in v)
# check exposure definition: held-out row whose identical vector is in training (other fold)
print("round-robin exposed", exposed(rr))
target = Counter((rows[i][2], rr[i]) for i in rr)
# own grouped construction: per class, place repeated groups first round-robin into folds with spare capacity, then singletons
gf = {}
for lab in sorted({r[2] for r in rows}):
    cap = [target[(lab, f)] for f in range(5)]
    grp = [v for v in g.values() if rows[v[0]][2] == lab]
    multi = [v for v in grp if len(v) > 1]; single = [v for v in grp if len(v) == 1]
    f = 0
    for v in multi:
        tries = 0
        while cap[f] < len(v):
            f = (f + 1) % 5; tries += 1; assert tries < 6
        for i in v: gf[i] = f
        cap[f] -= len(v); f = (f + 1) % 5
    for v in single:
        f = max(range(5), key=lambda q: cap[q]); gf[v[0]] = f; cap[f] -= 1
    assert cap == [0] * 5
print("grouped exposed", exposed(gf), "same per-class fold counts", Counter((rows[i][2], gf[i]) for i in gf) == target, "HOROZ rows", seen["HOROZ"])
