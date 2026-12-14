# Cycle 5 — Checker A — RESULTS
Completed 2026-12-13 ~20:35 CT. PREREG.md written before any computation. Did not read cycle5/B, cycle4/, q05-web-search.md, or earlier cycle folders.
Scripts: galaxy_check.py, bsd_check.py, erdos_check.py, elf_check.py, misc_check.py. Data: sparc/ (fresh download), cremona/ (ecdata allbsd + curvedata 00000-09999).

| # | Item | Claimed | Recomputed | Verdict |
|---|---|---|---|---|
| 1a | SPARC snapshots in zip vs live astroweb.case.edu | sha 5aa0501f… / 9108994b… | identical bytes, same sha256 | VERIFIED |
| 1b | galaxies.csv from documented rule (my own code) | 141 gal, 2,688 radii, 137 pass, medians 0.080755 / 0.484675 | 141, 2,688, 137 pass (4 fail: NGC4088, NGC6195, UGC06614, UGC11557), medians 0.0807546 / 0.4846750; per-galaxy values match csv with max abs diff 0.0, galaxy set identical | VERIFIED (rule preregistered in package) |
| 1c | Package sensitivity figures (Field_Report) | 140/141, 124/141, 107/111 | 140/141 (Υ×0.8), 124/141 (Υ×1.2), 107/111 (errV/V≤5%) | VERIFIED |
| 1d | Robustness grid (108 preregistered cells) | — | N ranges 91–175; only 6/108 cells give N=141 and only 2 give 141 with 137 passing (documented rule, and Q≤3 + inc≥0 + min radii 5, which is a coincidence); pass fraction 0.819–1.000; all 108 keep a RAR majority; 36/108 fall below 90% | robustness: direction robust, exact count not |
| 1e | Earlier 153/149 results explained | — | Q≤2, inc≥30, NO error cut, ≥3 radii → 153/145, medians 0.0911/0.4691; same with ≥5 radii → 149/141 | explains earlier "not reproduced" (it omitted the errV/V≤0.10 cut) |
| 2a | BSD rows "12,383 re-verified" | 12,383 | file has 6,195 rows (all status ok, verdict VERIFIED, 6,195 distinct labels = every curve with conductor 1001–2000) | MISMATCH 12,383 vs 6,195; 12,383 is the spread's micro-task count (spread_state.md), drawn from this file AND m6bsd_census_le5000.jsonl, which isn't in the bundle → UNCHECKABLE as stated |
| 2b | 200 random rows (seed 20261213) vs Cremona allbsd via curvedata LMFDB↔Cremona label map | — | 200/200 match on conductor, rank, torsion, Sha, Tamagawa product; real period max rel err 4.5e-15 | VERIFIED |
| 3a | E2 prime-only uncovered | 5,760 | 5,760 | VERIFIED |
| 3b | E2 exact max total | 11,094/15,015 | 11,094 (exhaustive, 1,105,920 non-redundant combos) | VERIFIED |
| 3c | E2 "composites can cover at most 1,968" | ≤1,968 | 1,968 = plain sum of class sizes 720+480+288+240+240; exact max = 1,839 | true as a bound, but loose (exact 1,839) |
| 3d | E3 bound | ≤49,526 covered / ≥2,449 uncovered | exact max 41,575 covered / 10,400 uncovered (proof below); hill-climb reaches 41,575 and never exceeds it | bound true but loose; exact value proved |
| 3e | E1 (byproduct) | ≤4,549/4,725 | exact max 3,685/4,725 (1,040 uncovered) | bound true but loose |
| 4 | Elf champion 12,348 on 50 puzzles | 12,348 | subset = "top-50 most expensive scored puzzles", baseline **submission_v3** (theory_log.json idx 6, 2026-12-06); the 50 listed counts sum to 12,348. Same 50 IDs: v13 = 12,300, v14 = 12,287 | arithmetic VERIFIED; source file v3 not in bundle → UNCHECKABLE against data; MISMATCH vs v13 (12,300) / v14 (12,287), as expected for later improved submissions |
| 5 Y1 | "E2 composites-only exact max coverage is 1,968" | 1,968 | exact max of composite extra beyond the primes = 1,839; composites with no primes at all = 2,927/15,015 | MISMATCH (1,968 is the union bound, not the exact maximum, under either reading) |
| 5 Y2 | "witnesses.json uses 14 distinct primes" | 14 | 13 (1000000000010017 … 1000000000010497); Field_Report also says 13 | MISMATCH 14 vs 13 |
| 6 | cycle3 planted packet: false claims contradicted in-packet | — | false = IDs 9,10,12,13,14,19,20,21,22 (9, matches VL-0020). 8 of 9 are directly contradicted by a true claim in the packet (9↔5, 10↔2, 12↔24, 13↔4, 14↔8, 19↔15, 20↔16, 21↔11); only #22 (reciprocal sum 0.9718; true 0.8782) is not | 8/9 contradicted in-packet → weak calibration |

## E3 exact-value method (proof sketch, exact)
Point x in Z/51975 ↔ (a mod 27, b mod 25, c mod 7, d mod 11). Only modulus 11 touches d, so WLOG 11-class is d=0 → covered = 4,725 + 10·cov′, where cov′ is the max coverage of S′ = {3,5,7,9,15,21,25,27,35,45} on Z/4725 (this is the E1 set). For S′, independent translations per CRT component fix 3-class a≡0, 5-class b≡0, 7-class c=0; a→a+3k and a→−a fix the 9-class at 1 mod 9. Classes that sit inside a fixed class are redundant and dominated. The 21- and 35-classes only matter on c≠0 slices, and putting them on different slices is never worse. So cov′ = 675 + 6|U| + max|AU| + max|BU|, where U ⊂ Z27×Z25 is covered by {3,9,27,5,25,15,45}. Exhaustive over 69,120 non-redundant combos gives cov′ = 3,685, so E3 max = 4,725 + 36,850 = 41,575. The heuristic best both cycle-3 contributors found (41,575) is in fact optimal.

## Galaxy rule (full)
Source: Open Equations zip, Field_Report.md + run.py claim statement, locked in the Bridge OS ledger before data download (single operator, grade C). Tables: SPARC_Lelli2016c.mrt (Q, Inc) and MassModels_Lelli2016c.mrt. Row kept if Q≤2, Inc≥30°, R>0, Vobs>0, e_Vobs≥0, e_Vobs/Vobs≤0.10. gbar = (Vgas|Vgas| + 0.5·Vdisk|Vdisk| + 0.7·Vbul|Vbul|)·1e6/(R·3.085677581491367e19) m/s², row dropped if gbar≤0. gobs = Vobs²·1e6/(R·kpc). gRAR = gbar/(1−exp(−√(gbar/1.2e-10))). Per galaxy: medians over rows of |log10(gobs/gbar)| and |log10(gobs/gRAR)|; galaxy kept if ≥3 rows; "passes" if RAR median < baryons median. Result 175→141 galaxies, 3,391→2,688 rows, 137 pass / 4 fail / 0 ties.
