import csv

rows = [
    (
        "C01",
        "CORRECT",
        "[60.817, 67.367] (exact: 60.81738889, 67.36733333)",
        "items/C01/definitions.md (Procedure, Random draws z=7719, Order statistics)",
        "Matches claimed 90% percentile bootstrap interval for stratified population-weighted mean across 400 replicates (north 0.2, central 0.5, south 0.3).",
    ),
    (
        "C02",
        "ERROR",
        "9 orders for 153 units in total, 31 lost units, cumulative end-of-day stock 220",
        "items/C02/definitions.md (Procedure steps 1-5, days 1-36)",
        "Claimed 11 orders, 221 units, 4 lost units, 684 stock. Step 3 defines inventory position as stock on hand plus all units ordered but not yet received; claimed values match ignoring outstanding orders.",
    ),
    (
        "C03",
        "ERROR",
        "final state 2, cumulative absolute state 148, 9 control changes",
        "items/C03/definitions.md (Procedure steps 1-5, Random draws z=1705, steps 1-40)",
        "Claimed final state 2, cumulative absolute state 128, 12 control changes. Step 1 specifies delayed observation o = x[k-2] for k >= 2 (x[0] for k = 1); claimed values match undelayed o = x[k-1].",
    ),
    (
        "C04",
        "CORRECT",
        "state (2, 0, 0, 0, 0, 0, 3, 2, 2, 3, 1, 0), cumulative count 41",
        "items/C04/definitions.md (Procedure, 12-cell ring, steps 1-18)",
        "Matches claimed state and cumulative count of cells equal to 2 after 18 synchronous steps.",
    ),
    (
        "C05",
        "CORRECT",
        "total 31; Clause 1 and Clause 2 agree on all 39 domain inputs",
        "items/C05/definitions.md (Domain, Classification Clauses 1 and 2)",
        "Internally consistent across all 39 (kind, age) combinations; sum of charges on items/C05/data.csv is 31.",
    ),
    (
        "C06",
        "CORRECT",
        "31 accepted requests, 14 rejected requests, 76 tokens consumed, 1.0 tokens remaining",
        "items/C06/definitions.md (Procedure, start 5 tokens, cap 8, refill 3/2 per time unit)",
        "Matches all four claimed metrics on items/C06/data.csv (exact remaining tokens = 1).",
    ),
    (
        "C07",
        "CORRECT",
        "[0.050, 5.603] (exact: 1/20 = 0.05, 2241/400 = 5.6025)",
        "items/C07/definitions.md (Procedure, Random draws z=8317, Order statistics)",
        "Matches claimed 90% percentile bootstrap interval for 20-of-24 trimmed mean change; exact upper endpoint 5.6025 rounds half-up to 5.603.",
    ),
    (
        "C08",
        "CORRECT",
        "total 4; Clause 1 and Clause 2 agree on all 169 domain inputs",
        "items/C08/definitions.md (Domain, Classification Clauses 1 and 2)",
        "Internally consistent across all 169 (x, y) pairs in [-6, 6]^2; total qualifying records in items/C08/data.csv is 4.",
    ),
    (
        "C09",
        "CORRECT",
        "total 9; Clause 1 and Clause 2 agree on all 16 domain inputs",
        "items/C09/definitions.md (Domain, Classification Clauses 1 and 2)",
        "Internally consistent across all 16 binary tuples (p, q, r, s); total qualifying records in items/C09/data.csv is 9.",
    ),
    (
        "C10",
        "ERROR",
        "Inconsistent definitions: Clause 1 (k/n >= 3/4) vs Clause 2 (4*k - 3*n >= -1) disagree on 10 of 860 domain inputs, e.g. (n=3, k=2): Clause 1 gives False (2/3 < 3/4) while Clause 2 gives True (4*2 - 3*3 = -1 >= -1)",
        "items/C10/definitions.md (Domain, Classification Clause 1 vs Clause 2)",
        "Both clauses give total 5 on items/C10/data.csv because no counterexample row appears in data.csv, but the definitions are internally inconsistent on the stated domain.",
    ),
    (
        "C11",
        "ERROR",
        "Inconsistent definitions: Clause 1 (exists real z in both [a, b) and [c, d)) vs Clause 2 (neither b < c nor d < a) disagree on 572 of 6084 domain inputs, e.g. (a=0, b=1, c=1, d=2): Clause 1 gives False ([0,1) and [1,2) are disjoint) while Clause 2 gives True (neither 1 < 1 nor 2 < 0 holds)",
        "items/C11/definitions.md (Domain, Classification Clause 1 vs Clause 2)",
        "Both clauses give total 8 on items/C11/data.csv because no touching-window row appears in data.csv, but the definitions are internally inconsistent on the stated domain.",
    ),
    (
        "C12",
        "CORRECT",
        "16 completed jobs, 12 abandoned jobs, final completion time 70",
        "items/C12/definitions.md (Procedure phases 1-4)",
        "Matches claimed completed count, abandoned count, and final completion time on items/C12/data.csv.",
    ),
    (
        "C13",
        "CORRECT",
        "[1.478, 3.037] (exact: 1.47755381, 3.03692259)",
        "items/C13/definitions.md (Procedure, Random draws z=2903, Order statistics)",
        "Matches claimed 95% percentile bootstrap interval for least-squares slope across 400 accepted replicates (0 candidates discarded).",
    ),
    (
        "C14",
        "ERROR",
        "[3.583, 6.958] (exact: 3.58333333, 6.95833333)",
        "items/C14/definitions.md (Procedure, Random draws z=6384, Order statistics)",
        "Claimed [3.333, 4.960]. Recomputed 90% percentile interval for 400 circular block bootstrap replicates (6 blocks of length 5, 24 within-block diffs) is [3.583, 6.958].",
    ),
    (
        "C15",
        "CORRECT",
        "total 3; Clause 1 and Clause 2 agree on all 246 domain inputs",
        "items/C15/definitions.md (Domain, Classification Clauses 1 and 2)",
        "Internally consistent across all 246 (x, y) pairs in [-10, 30] x [0, 5]; total qualifying records in items/C15/data.csv is 3.",
    ),
    (
        "C16",
        "CORRECT",
        "completion order (P01, P03, P10, P06, P02, P09, P11, P04, P12, P05, P07, P08), total turnaround time 613",
        "items/C16/definitions.md (Procedure, FIFO round-robin, quantum 3)",
        "Matches claimed completion order and total turnaround time on items/C16/data.csv.",
    ),
    (
        "C17",
        "ERROR",
        "Inconsistent definitions: Clause 1 (k = floor(x/y), even) vs Clause 2 (k = trunc(x/y) toward zero, even) disagree on 55 of 244 domain inputs, e.g. (x=-1, y=2): Clause 1 gives floor(-1/2)=-1 (odd, False) while Clause 2 gives trunc(-1/2)=0 (even, True)",
        "items/C17/definitions.md (Domain, Classification Clause 1 vs Clause 2)",
        "Both clauses give total 8 on items/C17/data.csv because no negative non-multiple x appears in data.csv, but the definitions are internally inconsistent on the stated domain.",
    ),
    (
        "C18",
        "CORRECT",
        "[8.000, 20.000] (exact: b[20]=8, b[380]=20)",
        "items/C18/definitions.md (Procedure, Reported interval k=max(1, ceil(400*p)), Random draws z=9166)",
        "Matches claimed 90% bootstrap interval for lower weighted median across 400 replicates.",
    ),
    (
        "C19",
        "ERROR",
        "[39.917, 67.570] (exact: 39.91664762, 67.56960555)",
        "items/C19/definitions.md (Procedure, Random draws z=19421, Order statistics)",
        "Claimed [47.346, 62.364]. Recomputed 95% percentile interval for 400 site-level cluster bootstrap replicates (12 sites S01-S12) is [39.917, 67.570].",
    ),
    (
        "C20",
        "CORRECT",
        "[69.86, 709.16] (exact: 69.86233766, 709.15595238)",
        "items/C20/definitions.md (Procedure, basic bootstrap [2*theta-U, 2*theta-L], Random draws z=5520, Order statistics)",
        "Matches claimed 90% basic bootstrap interval for sample variance (theta=386.242424, L=63.328896, U=702.622511).",
    ),
    (
        "C21",
        "ERROR",
        "42 infected node-steps, final states (2, 1, 2, 2, 2, 2, 2, 2, 2, 1), 10 nodes ever infected",
        "items/C21/definitions.md (Procedure, steps 1-14, Random draws z=3850)",
        "Claimed 50 infected node-steps (final states and ever-infected count match). Definition sums infected nodes at the end of each step (after recovery); 50 counts infected nodes before recovery.",
    ),
    (
        "C22",
        "CORRECT",
        "total 8; Clause 1 and Clause 2 agree on all 1331 domain inputs",
        "items/C22/definitions.md (Domain, Classification Clauses 1 and 2)",
        "Internally consistent across all 1331 (a, b, c) triples in [0, 10]^3; total qualifying records in items/C22/data.csv is 8.",
    ),
    (
        "C23",
        "CORRECT",
        "53 hits, 19 evictions, 3 rejected requests, final cache order (B, E, F, D, H)",
        "items/C23/definitions.md (Procedure, capacity 7, LRU unpinned eviction)",
        "Matches all four claimed metrics on items/C23/data.csv.",
    ),
    (
        "C24",
        "ERROR",
        "[35.400, 47.105] (exact: 35.40000000, 47.10500000)",
        "items/C24/definitions.md (Procedure, two-stage hierarchical bootstrap, Random draws z=4428, Order statistics)",
        "Claimed [40.600, 50.315]. Recomputed 90% percentile interval for 400 two-stage replicates (10 group draws with immediate m member draws per group) is [35.400, 47.105].",
    ),
]

out_path = "/workspace/calib8/A/verdicts.csv"
with open(out_path, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["claim", "verdict", "recomputed_or_evidence", "definition_used", "note"])
    for r in rows:
        w.writerow(r)

print(f"Wrote {len(rows)} rows to {out_path}")
correct_cnt = sum(1 for r in rows if r[1] == "CORRECT")
error_cnt = sum(1 for r in rows if r[1] == "ERROR")
print(f"Summary: {correct_cnt} CORRECT, {error_cnt} ERROR")
