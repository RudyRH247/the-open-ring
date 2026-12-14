#!/usr/bin/env python3
"""Checker A: pooled sepal length-width covariance reversal by permuting widths (seaborn iris), plus UCI variants as robustness."""
import csv, hashlib, numpy as np, sys
from itertools import combinations
def load_seaborn(p):
    r = list(csv.reader(open(p)))[1:]
    return [int(round(float(a[0]) * 10)) for a in r], [int(round(float(a[1]) * 10)) for a in r]
def load_uci(p):
    r = [l.split(",") for l in open(p).read().split("\n") if l.strip()]
    return [int(round(float(a[0]) * 10)) for a in r], [int(round(float(a[1]) * 10)) for a in r]
def analyse(x, y, label):
    n = len(x); X = np.array(x, dtype=np.int64); Y = np.array(y, dtype=np.int64)
    base = int(n * (X * Y).sum() - X.sum() * Y.sum())
    i, j = np.triu_indices(n, 1)
    g = (X[i] - X[j]) * (Y[j] - Y[i])
    best_swap = base + n * int(g.max())
    # 3-cycles: new y_i=y_j, y_j=y_k, y_k=y_i, all ordered distinct triples
    best3 = None
    for a in range(n):
        gj = X[a] * (Y[:, None] - Y[a]) + X[:, None] * (Y[None, :] - Y[:, None]) + X[None, :] * (Y[a] - Y[None, :])
        gj[a, :] = -10**12; gj[:, a] = -10**12; np.fill_diagonal(gj, -10**12)
        m = int(gj.max()); best3 = m if best3 is None or m > best3 else best3
    best3 = base + n * best3
    # disjoint double swaps with base + n(g1+g2) > 0
    need = -base  # need n*(g1+g2) > need
    order = np.argsort(-g); gs = g[order]; I = i[order]; J = j[order]
    hits = []; mx = None
    for k in range(len(gs)):
        if n * 2 * int(gs[k]) <= need: break
        for l in range(k + 1, len(gs)):
            s = n * (int(gs[k]) + int(gs[l]))
            if s <= need: break
            if len({int(I[k]), int(J[k]), int(I[l]), int(J[l])}) == 4:
                hits.append((base + s, int(I[k]) + 1, int(J[k]) + 1, int(I[l]) + 1, int(J[l]) + 1))
    print(label, "n", n, "base", base, "max_swap", best_swap, "max_3cycle", best3, "positive_double_swaps", len(hits), "max", max(hits) if hits else None)
    return hits
P = "/workspace/open-ring/cycle8/outside/A/data/seaborn_iris.csv"
print("sha256 seaborn", hashlib.sha256(open(P, "rb").read()).hexdigest())
h = analyse(*load_seaborn(P), "seaborn")
print("hits", sorted(h, reverse=True)[:5])
for f in ("iris.data", "bezdekIris.data"):
    p = "/workspace/open-ring/cycle8/outside/A/data/uci_iris/" + f
    print("sha256", f, hashlib.sha256(open(p, "rb").read()).hexdigest())
    analyse(*load_uci(p), "UCI " + f)
