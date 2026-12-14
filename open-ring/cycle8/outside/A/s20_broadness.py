#!/usr/bin/env python3
"""Checker A: Broadness label sensitivity. Own: derive labels from pinned CSV, L1 loss via explicit medians."""
import csv, hashlib
from itertools import combinations, product
P = "/workspace/open-ring/cycle8/outside/A/data/ranked_philosophers.csv"
print("sha256", hashlib.sha256(open(P, "rb").read()).hexdigest())
rows = sorted(csv.DictReader(open(P)), key=lambda r: int(r["Rank"]))
ranks = [int(r["Rank"]) for r in rows]
print("rows", len(rows), "ranks 1..87 contiguous", ranks == list(range(1, 88)), "broadness values", sorted({r["Broadness"] for r in rows}))
lab = [int(round(2 * float(r["Broadness"]))) for r in rows]
claimed = "222020012212210022200020000210210001000122000000000011000020000000120211120000012002100"
print("digit string matches claim", "".join(map(str, lab)) == claimed)
def l1(vals):
    v = sorted(vals)
    if not v: return 0
    med = v[len(v) // 2]
    return sum(abs(x - med) for x in v)
def total(l):
    return sum(l1([ranks[i] for i in range(87) if l[i] == g]) for g in (0, 1, 2))
const = l1(ranks)
print("best constant", const, "unedited", total(lab))
for k in (1, 2):
    losses = []
    for pos in combinations(range(87), k):
        for newv in product(*[[g for g in (0, 1, 2) if g != lab[p]] for p in pos]):
            l = lab[:]
            for p, g in zip(pos, newv): l[p] = g
            losses.append(total(l))
    print(k, "configs", len(losses), "min", min(losses), "hits(<=0.9*const)", sum(10 * x <= 9 * const for x in losses), "strict<", sum(10 * x < 9 * const for x in losses))
