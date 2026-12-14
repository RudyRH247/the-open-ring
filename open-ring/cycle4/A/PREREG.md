# Cycle 4 — Verifier A preregistration
Written 2026-12-13 ~7:55 PM CST, before any computation on bundle files.

Scope: numeric/checkable claims in evidence_bundle/collective/LEDGER.md (VL-20261213-0001..0024) and ATLAS.md, plus X1 and X2.

Planned checks (priority order):
1. File hashes (sha256) vs hashes cited in LEDGER.
2. BSD 1320.n1 row in bsd/bsd_v2_N1001_2000.json.jsonl: omega, Tamagawa, torsion, Sha, conductor, rank, L-value, regulator, root number — vs stored row and vs LMFDB/Cremona (public) and PARI if available on box.
3. Brocard witnesses.json: row count, all rows (or >=500 random sample if infeasible): p prime, p > 10^15+10000, Jacobi(n!+1 mod p | p) = -1; distinct-prime counts and min/max per slice (1-1000, 1001-4000, 4001-7000, 7001-10000).
4. galaxies.csv: count RAR beats baryons (strict), medians.
5. Elf v13/v14: program count, total instructions, min/max, first-100 op counts, rows 101-200 op counts; validate programs against /workspace/uploads/z2/puzzles.csv if format matches.
6. Observer Exp 1/2/2b: rerun provided code with stated seeds (time permitting; may subsample if CPU-limited, labelled as such) and compare to summaries and stated numbers.
7. ledger_ab/results.json: wall times, ratios, tool calls, 17/20, outlier pair, calibration scores.
8. Planted packets: count planted false claims; compare to "9/9".
9. Spread counts in spread/: 22,400; 12,383; 3 mismatches; batch 825.
10. M20-YM sample-size table (closed-form recompute) and STATE.md inputs.
11. Theory Calculator scores via ring.py score_prediction where inputs are recoverable.
12. Covering-system arithmetic (R3, E1-E4) — pure arithmetic recompute.
13. Other numerics in ATLAS (theory_log indices, changemind, PHASE10, etc.) as source files permit.
X1: submission_v13.csv totals 124,514 instructions.
X2: witnesses.json contains 9,998 rows.

Tolerance: integers exact. Decimals must match at the stated number of decimal places after standard rounding (half-even or half-up both accepted; note if only one matches). Ratios stated with '≈' match at stated precision.
Verdicts: VERIFIED / MISMATCH (both values) / NOT REPRODUCED / UNCHECKABLE (why). Only completed checks counted.
Blindness: will not read cycle4/B, q05-web-search.md, cycle2, cycle3, batch1, claims, or ledger.jsonl edits.
