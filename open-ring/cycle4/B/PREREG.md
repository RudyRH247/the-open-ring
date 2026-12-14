# Cycle 4 — Verifier B preregistration
Written 2026-12-13 ~19:55 CT, before any recomputation. Blind: I will not read cycle4/A, q05-web-search.md, cycle2/, cycle3/, batch1/, claims/.

## Scope
Every numeric/checkable claim in evidence_bundle/collective/LEDGER.md (VL-20261213-0001..0024) and ATLAS.md that can be recomputed from bundle files (or public LMFDB/Cremona data), plus X1 and X2.
Priority list: SHA-256 of each cited file; BSD 1320.n1 invariants (PARI if available, else LMFDB); Brocard witnesses.json (row count, primality, p > 10^15+10000, Jacobi(n! mod p +1 | p) = -1 — ALL rows if feasible, else random sample >=500); R3 covering fraction; galaxies.csv 137/141 + medians; elf v13/v14 totals/min/max, first-100 op counts, rows 101-200 counts, validation against /workspace/uploads/z2/puzzles.csv if format matches; Observer Exp1/2/2b reruns with provided code and seeds; ledger_ab results.json; planted packets (count of false claims; 9/9 caught); spread counts; M20-YM table from millennium/STATE.md; Theory Calculator scores via ring.py score_prediction; Erdős E1-E4 reciprocal sums and bounds where cheap; other numerics in Atlas Domains 4-6 checked against the source files they cite where present in the bundle.

## Tolerances
- Integers: exact.
- Decimals: match at the precision stated (claimed value equals found value rounded to the same number of decimals; for "≈" values, same rounding). Floating-point recomputations of physics/MC outputs: match to stated decimals.
- Hashes: exact full-length match (prefix match where only a prefix is cited).
- A claim that only restates a number found in another bundle document (no raw data to recompute) is labelled VERIFIED-AS-TRANSCRIBED only if I say so explicitly; it is not counted as an independent recomputation. Where no raw data exists: UNCHECKABLE.

## Verdicts
VERIFIED / MISMATCH (claimed vs found) / NOT REPRODUCED / UNCHECKABLE (why). Only completed checks counted.
