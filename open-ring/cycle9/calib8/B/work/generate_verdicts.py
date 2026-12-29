#!/usr/bin/env python3
"""Generate /workspace/calib8/B/verdicts.csv from verified results."""

import csv
from pathlib import Path

OUT = Path("/workspace/calib8/B/verdicts.csv")

ROWS = [
    (
        "C01",
        "CORRECT",
        "[60.817, 67.367] (exact: [60.81738889, 67.36733333])",
        "items/C01/definitions.md (Procedure, Random draws z=7719, Order statistics)",
        "Matches claim; 400 stratified replicates (north=0.2, central=0.5, south=0.3), 90% percentile interval [q(0.05), q(0.95)].",
    ),
    (
        "C02",
        "ERROR",
        "9 orders for 153 units in total, 31 lost units, cumulative end-of-day stock 220",
        "items/C02/definitions.md (Procedure steps 1-5, days 1-36)",
        "Claimed (11 orders, 221 units, 4 lost, 684 cum stock) matches using stock on hand instead of inventory position (stock on hand plus outstanding orders) in steps 3-4.",
    ),
    (
        "C03",
        "ERROR",
        "final state 2, cumulative absolute state 148, 9 control changes",
        "items/C03/definitions.md (Procedure steps 1-5, Random draws z=1705)",
        "Claimed (final state 2, cum abs state 128, 12 control changes) matches using o=x[k-1] instead of the 2-step delayed observation o=x[k-2] for k>=2 in step 1.",
    ),
    (
        "C04",
        "CORRECT",
        "state (2, 0, 0, 0, 0, 0, 3, 2, 2, 3, 1, 0), cumulative count 41",
        "items/C04/definitions.md (Procedure, 12-cell ring, 18 synchronous steps)",
        "Matches claim.",
    ),
    (
        "C05",
        "CORRECT",
        "total 31; Clause 1 and Clause 2 agree on all 39/39 domain inputs",
        "items/C05/definitions.md (Domain, Classification Clauses 1-2)",
        "Consistent over entire domain ({standard, priority, manual} x 0..12); all 20 data.csv rows in domain, sum=31.",
    ),
    (
        "C06",
        "CORRECT",
        "31 accepted, 14 rejected, 76 tokens consumed, 1.0 tokens remaining",
        "items/C06/definitions.md (Procedure, start=5, cap=8, rate=3/2, reserve 2/0)",
        "Matches claim using exact rational arithmetic over all 45 requests in ascending request order.",
    ),
    (
        "C07",
        "CORRECT",
        "[0.050, 5.603] (exact: [0.05, 5.6025])",
        "items/C07/definitions.md (Procedure, Random draws z=8317, Order statistics); packet.md half-up rounding",
        "Matches claim; exact upper endpoint 5.6025 = 2241/400 rounds half-up (ties away from zero) to 5.603.",
    ),
    (
        "C08",
        "CORRECT",
        "total 4; Clause 1 and Clause 2 agree on all 169/169 domain inputs",
        "items/C08/definitions.md (Domain, Classification Clauses 1-2)",
        "Consistent over entire domain (-6..6 x -6..6); all 16 data.csv rows in domain, sum=4.",
    ),
    (
        "C09",
        "CORRECT",
        "total 9; Clause 1 and Clause 2 agree on all 16/16 domain inputs",
        "items/C09/definitions.md (Domain, Classification Clauses 1-2)",
        "Consistent over entire domain ({0,1}^4); all 16 data.csv rows in domain, sum=9.",
    ),
    (
        "C10",
        "ERROR",
        "Inconsistent definitions: Clause 1 ('k/n >= 3/4') vs Clause 2 ('4*k - 3*n >= -1') disagree on 10 domain inputs, e.g. (n=3, k=2): Clause 1 gives 0 (2/3 < 3/4), Clause 2 gives 1 (4*2 - 3*3 = -1 >= -1)",
        "items/C10/definitions.md (Domain 1<=n<=40, 0<=k<=n; Classification Clauses 1-2)",
        "Both clauses yield 5 on data.csv, but definitions are internally inconsistent on the stated domain (packet.md requires ERROR).",
    ),
    (
        "C11",
        "ERROR",
        "Inconsistent definitions: Clause 1 (exists real z in both [a,b) and [c,d)) vs Clause 2 (neither b<c nor d<a holds) disagree on 572 domain inputs, e.g. [0,1) and [1,2): Clause 1 gives 0 (disjoint half-open intervals), Clause 2 gives 1 (neither 1<1 nor 2<0)",
        "items/C11/definitions.md (Domain 0<=a<b<=12, 0<=c<d<=12; Classification Clauses 1-2)",
        "Both clauses yield 8 on data.csv, but definitions are internally inconsistent on the stated domain (packet.md requires ERROR).",
    ),
    (
        "C12",
        "CORRECT",
        "16 completed jobs, 12 abandoned jobs, final completion time 70",
        "items/C12/definitions.md (Procedure phases 1-4)",
        "Matches claim across all 28 jobs in data.csv.",
    ),
    (
        "C13",
        "CORRECT",
        "[1.478, 3.037] (exact: [1.47755381, 3.03692259], 0 candidates discarded)",
        "items/C13/definitions.md (Procedure, Random draws z=2903, Order statistics)",
        "Matches claim; 400 retained slopes, 95% percentile interval [q(0.025), q(0.975)].",
    ),
    (
        "C14",
        "ERROR",
        "[3.583, 6.958] (exact: [3.58333333, 6.95833333])",
        "items/C14/definitions.md (Procedure circular blocks mod 30, Random draws z=6384, Order statistics)",
        "Claimed [3.333, 4.960] matches non-circular draws of 26 objects (indices 0..25) instead of circular draws of 30 objects with (s+j) mod 30.",
    ),
    (
        "C15",
        "CORRECT",
        "total 3; Clause 1 and Clause 2 agree on all 246/246 domain inputs",
        "items/C15/definitions.md (Domain, Classification Clauses 1-2)",
        "Consistent over entire domain (-10..30 x 0..5); all 16 data.csv rows in domain, sum=3.",
    ),
    (
        "C16",
        "CORRECT",
        "order (P01, P03, P10, P06, P02, P09, P11, P04, P12, P05, P07, P08), total turnaround time 613",
        "items/C16/definitions.md (Procedure, FIFO round-robin, quantum=3)",
        "Matches claim across all 12 processes in data.csv.",
    ),
    (
        "C17",
        "ERROR",
        "Inconsistent definitions: Clause 1 (k = floor(x/y) is even) vs Clause 2 (k = x/y truncated toward zero is even) disagree on 55 domain inputs, e.g. (x=-1, y=2): Clause 1 gives 0 (floor(-1/2)=-1 odd), Clause 2 gives 1 (trunc(-1/2)=0 even)",
        "items/C17/definitions.md (Domain -20<=x<=40, y in {2,3,4,5}; Classification Clauses 1-2)",
        "Both clauses yield 8 on data.csv, but definitions are internally inconsistent on the stated domain (packet.md requires ERROR).",
    ),
    (
        "C18",
        "CORRECT",
        "[8.000, 20.000] (exact: b[20]=8, b[380]=20)",
        "items/C18/definitions.md (Procedure, Reported interval b[max(1, ceil(400*p))], Random draws z=9166)",
        "Matches claim; 400 replicates of lower weighted median.",
    ),
    (
        "C19",
        "ERROR",
        "[39.917, 67.570] (exact: [39.91664762, 67.56960555])",
        "items/C19/definitions.md (Procedure cluster resampling of 12 sites, Random draws z=19421, Order statistics)",
        "Claimed [47.346, 62.364] matches row-level resampling (60 draws of 60 rows) instead of cluster resampling (12 draws of 12 sites).",
    ),
    (
        "C20",
        "CORRECT",
        "[69.86, 709.16] (exact: theta=386.242424, L=63.328896, U=702.622511, basic=[69.862337, 709.155952])",
        "items/C20/definitions.md (Procedure basic bootstrap [2*theta-U, 2*theta-L], Random draws z=5520, Order statistics)",
        "Matches claim; 90% basic bootstrap interval for sample variance.",
    ),
    (
        "C21",
        "ERROR",
        "42 infected node-steps, final states (2, 1, 2, 2, 2, 2, 2, 2, 2, 1), 10 nodes ever infected",
        "items/C21/definitions.md (Procedure steps 1-14, end-of-step infected count, Random draws z=3850)",
        "Claimed 50 infected node-steps matches counting infected nodes after edge transmission before recovery instead of at the end of each step.",
    ),
    (
        "C22",
        "CORRECT",
        "total 8; Clause 1 and Clause 2 agree on all 1331/1331 domain inputs",
        "items/C22/definitions.md (Domain, Classification Clauses 1-2)",
        "Consistent over entire domain (0..10^3); all 16 data.csv rows in domain, sum=8.",
    ),
    (
        "C23",
        "CORRECT",
        "53 hits, 19 evictions, 3 rejected requests, final cache order (B, E, F, D, H)",
        "items/C23/definitions.md (Procedure, capacity=7, LRU unpinned eviction, reject without eviction if pinned+size>7)",
        "Matches claim across all 80 requests in data.csv.",
    ),
    (
        "C24",
        "ERROR",
        "[35.400, 47.105] (exact: [35.4, 47.105])",
        "items/C24/definitions.md (Procedure two-stage hierarchical bootstrap, Random draws z=4428, Order statistics)",
        "Claimed [40.600, 50.315] matches 1-stage group-only resampling without stage-2 member resampling within each selected group.",
    ),
]

with open(OUT, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["claim", "verdict", "recomputed_or_evidence", "definition_used", "note"])
    writer.writerows(ROWS)

print(f"Wrote {len(ROWS)} rows to {OUT}")
