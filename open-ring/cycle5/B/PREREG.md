# Cycle 5 — Checker B — PREREGISTRATION
Written 2026-12-13 (America/Chicago) BEFORE any computation. Only documentation/code text has been read so far
(run.py and Field_Report.md inside the Open Equations zip; ledger/Atlas statements). No numbers have been computed.

Labels: VERIFIED / MISMATCH (both values) / NOT REPRODUCED / UNCHECKABLE. Negatives reported with equal prominence.

## Job 1 — Galaxy construction (RAR 137/141)
Already-observed (from reading, not computing): the zip contains run.py with function galaxy() and the locked claim text:
Q<=2, Inc>=30 deg, R>0, Vobs>0, e_Vobs>=0, e_Vobs/Vobs<=0.10, gbar>0, >=3 eligible radii per galaxy, disk M/L 0.5,
bulge M/L 0.7, signed squares of component velocities, gdagger=1.2e-10, per-galaxy MEDIAN |log10(gobs/gpred)|,
one vote per galaxy, strict win (baryon err - RAR err > 0). Sources: SPARC_Lelli2016c.mrt + MassModels_Lelli2016c.mrt,
snapshots stored in zip lab/data with sha256 5aa0501f... and 9108994b....
Plan:
 1a. Verify snapshot hashes match the .json receipts.
 1b. Independently re-implement the rule (my own parser, not run.py's) on the zip snapshots; compare per-galaxy table to
     galaxies.csv row by row. Tolerance: galaxy set identical; radii counts exact; per-galaxy values |diff| <= 1e-9;
     n, wins exact; medians match stated 0.080755 / 0.484675 to 6 decimals.
 1c. Download live SPARC files from astroweb.case.edu (and cwru mirror) and compare sha256 to snapshots; rerun on live data.
 1d. Also run run.py's own galaxy() on the snapshots as a cross-check (second implementation).
 1e. Documentation check: is this rule in the locked claim (lab/ledger.jsonl, locked before download per Field_Report)?
     => "preregistered" if rule text is in the locked claim and lock hash precedes fetch in the ledger.
 1f. Robustness grid (all combinations, fixed in advance):
     Q max in {1,2,3}; Inc min in {0,20,30,40} deg; error cut in {0.05,0.10,0.20,none};
     min radii in {1,3,5}; (disk,bulge) in {(0.5,0.7),(0.4,0.56),(0.6,0.84)}; per-galaxy statistic in {median, mean}.
     = 3*4*4*3*3*2 = 864 cuts. Report: count giving n==141; count giving (n,wins)==(141,137); count where majority holds;
     range of n and of win fraction. Also report the specific cut "Q<3, Inc>=30, no err cut, min radii 1" (prior cycles'
     cut) to explain 153/149 vs 141.
## Job 2 — BSD rows
 Count lines / JSON rows / unique labels / verdict counts in bsd/bsd_v2_N1001_2000.json.jsonl. Compare with cited 12,383.
 Random sample of 200 rows, Python random.seed(20261213), random.sample over rows. Compare against LMFDB API
 (ec_curvedata): conductor, rank, torsion, analytic Sha, Tamagawa product, real period. Tolerance: integers exact;
 period relative error <= 1e-12. If LMFDB API is unreachable, try Cremona allbsd files; else UNCHECKABLE for that part.
## Job 3 — Uncheckable bounds (E2/E3)
 E3 moduli {3,5,7,9,11,15,21,25,27,35,45}, period 51975. E2 {3,5,7,11,13,15,21,33,35,39}, period 15015.
 Method: exact maximum coverage via exact optimization (CP-SAT/ILP if available; else exhaustive with symmetry reduction),
 with independent verification by explicit enumeration of the optimal assignment. Use structure: modulus 11 in E3 is
 coprime to the rest, so maxcov(E3) = 51975 - 10*(4725 - maxcov(core on period 4725)). Report exact max covered and
 exact min uncovered; compare to ">= 2,449 uncovered / <= 49,526", heuristic 41,575, E2 exact 11,094, composites 1,968.
 An optimality result counts as VERIFIED only if solver reports OPTIMAL (proved) and the assignment re-enumerates to the value.
## Job 4 — Elf champion 12,348 for 50-puzzle subset
 Identify the subset definition from LOOP_STATE.md / theory_log.json / PHASE10_REPORT.md. Recompute sum over that subset
 in v13 and v14 (instruction counts per program as defined in those docs). Exact match required.
## Job 5 — Y1, Y2
 Y1: compute exact max coverage of the composites-only system {15,21,33,35,39} on period 15015 AND the max extra coverage
 composites add to the 5,760 prime-uncovered residues; exact match to 1,968 required.
 Y2: count distinct primes in witnesses.json (exact). Also verify each witness (n!+1 nonresidue mod p) if cheap.
## Job 6 — Calibration critique
 For collective/cycle3_planted_packet.json: identify false claims (from packet/ledger key) and count those directly
 contradicted by another claim in the same packet (same quantity, incompatible value). Report count and list.
