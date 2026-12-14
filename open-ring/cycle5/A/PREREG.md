# Cycle 5 — Checker A — PREREGISTRATION
Written 2026-12-13 ~20:20 CT, BEFORE any computation. Read so far (no computation): directory listing, zip listing, Field_Report.md in the Open Equations zip, ATLAS.md lines on BSD 12,383 / E-slices / champion 12,348, LEDGER.md VL-0013/0014/0017 text, lab/data/*.json metadata (SPARC snapshot URLs).
Not read (per instructions): cycle5/B, cycle4/, q05-web-search.md, earlier cycle folders.

Verdict labels: VERIFIED, MISMATCH (both values), NOT REPRODUCED, UNCHECKABLE.

## 1. Galaxy construction
Documented rule found in zip Field_Report.md (written in the package itself, dated 2026-11-17 zip timestamp, i.e. before Cycle 2/3 of the Ring): Q in {1,2}; Inc >= 30 deg; Vobs>0, R>0, gbar>0; errV/Vobs <= 0.10; >=3 qualifying radii; Upsilon_disk=0.5, Upsilon_bul=0.7; g_dagger=1.2e-10; per-galaxy statistic = median over radii of |log10(gobs/gpred)|; galaxy "passes" if rar_abs_dex < baryons_abs_dex. Report claims 175/3391 raw, 141/2688 eligible, 137/4/0.
Plan:
 a. Hash the zip's SPARC snapshots (table1 mrt, MassModels mrt) and compare to a fresh download from astroweb.case.edu/SPARC (tolerance: byte-identical or explain diff).
 b. Independently implement the rule (my own code, not run.py) on fresh public SPARC data. Success = exactly 141 galaxies, 2688 radii, 137 pass, medians 0.080755 / 0.484675 within 1e-6, and per-galaxy values in galaxies.csv match to 1e-9 (report max abs diff and number of galaxy-set differences).
 c. Then run the package's own run.py if feasible, as a cross-check.
 d. Robustness grid (fixed in advance, all combos): Q<=2 vs Q<=3; Inc>=30 vs >=0 vs >=45; errV/V<=0.10 vs <=0.05 vs none; min radii 3 vs 5; Upsilon (0.5,0.7) vs (0.4,0.56) vs (0.6,0.84). Report N, pass count, pass fraction per cell; count how many cells give N!=141 and how many give pass fraction < 90%.
 Verdict: VERIFIED-preregistered if (b) reproduces exactly with the documented rule; NOT REPRODUCED otherwise, with the closest documented-rule result.

## 2. BSD rows
Count lines/rows in bsd/bsd_v2_N1001_2000.json.jsonl; compare to 12,383 (exact). Random 200 rows with fixed seed 20261213 (python random.Random). Compare conductor, rank, torsion, analytic Sha, Tamagawa product (exact integers) and real period (|rel diff| < 1e-12) against Cremona allbsd files (github JohnCremona/ecdata) or LMFDB API. If data source is unreachable: UNCHECKABLE.

## 3. Erdős bounds
E3 moduli {3,5,7,9,11,15,21,25,27,35,45}, period 51975: try to compute the exact maximum coverage (exhaustive/ILP/branch-and-bound over CRT structure); report whether <=49,526 (>=2,449 uncovered) is consistent and the exact value if provable. E2 {3,5,7,11,13,15,21,33,35,39}, period 15015: recompute prime-only uncovered (claim 5760), composite max extra (claim 1968), total max (claim 11,094). Tolerance: exact integers.

## 4. Elf champion 12,348
Identify a 50-puzzle subset (candidates: top-50 by v13 or v14 per-puzzle instruction count, first 50, etc., guided by theory_log.json/LOOP_STATE.md). Recompute sum exactly. VERIFIED only if a documented subset gives exactly 12,348.

## 5. Y1 / Y2
Y1: E2 composites exact max coverage = 1,968 — check by exhaustive computation (meaning: max extra residues composite classes cover beyond primes, given optimal primes; also report the alternative reading). Y2: count distinct primes in witnesses.json; claim 14 (note: Field_Report says 13 — I will count, exact).

## 6. Calibration critique
For collective/cycle3_planted_packet.json: identify false claims (by the packet's own key if present, otherwise by ledger VL record), and for each, whether another claim in the same packet directly contradicts it (same quantity, different value). Report count.
