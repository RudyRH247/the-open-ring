# REGISTRY.md — Open Ring founding page: checkable claims

Prepared 2026-12-13 (America/Chicago) by Ring. Source: the founding page (HTML, 133 KB); a tag-stripped text copy is in page.txt (same folder).
**Nothing here has been verified.** These are verifier briefs. Every "expected" value is the page's own claim, copied. Blind verifiers run next. Status below is for the next phase to fill in.

## Checkable claims (17)

Each has a self-contained brief in claims/C-XX.md. "Basis" says what a verifier needs. All are checkable from the page text, standard tools, or public sources.

| ID | What is checked | Expected per page | Basis | Cost |
|----|------------------|-------------------|-------|------|
| C-01 | Brocard–Ramanujan: n!+1 is not a square for every n in [10^15+1, 10^15+10000] (witness prime, Wilson's theorem, Jacobi −1) | 0 failures over 10,000 n (10 slices of 1,000) | recompute (python/sympy) | low |
| C-02 | Erdős #7 slice E1 {3,5,7,9,15,21,25,27,35,45}: no covering; max coverage | UNSAT; coverage <= 4549/4725 | exact ILP/SAT | medium |
| C-03 | Slice E2 {3,5,7,11,13,15,21,33,35,39} | UNSAT; exact max 11,094/15,015 | exact ILP/SAT | medium |
| C-04 | Slice E3 {3,5,7,9,11,15,21,25,27,35,45} | UNSAT; coverage <= 49,526/51,975 | exact ILP/SAT (51,975 points) | medium–high |
| C-05 | Slice E4 {3,5,7,9,11,13,15,21,25,27,35}: UNSAT, and "core coverage" | UNSAT; core <= 4444/4725 ("core" undefined; brief tests the reading S minus {11,13}) | exact ILP/SAT, ambiguity flagged | medium–high |
| C-06 | Arithmetic: 155/231 as a decimal (the system itself is not on the page) | 0.670996 | arithmetic | trivial |
| C-07 | Elf counts: 124,541−124,444 = 97; 124,493−122,358 = 2,135; 8,471/12,790; 0.656355 on 12,833 | Δ97; gap 2,135; 0.662314; an integer count exists | arithmetic | trivial |
| C-08 | Elf campaign ratios: 35,809/12,348; ~85 doublings; coverage "roughly doubling"; engine/adopted ratios | 2.900; ~85; ~2×; "~3–6×" | arithmetic | trivial |
| C-09 | Falsifier Ledger A/B arithmetic: 1,721/802; 127/86; outlier-excluded 1.22; counts | 2.15×; +48%; 1.22×; 20 tasks/40 runs | arithmetic | trivial |
| C-10 | Witness Engine statistics: 1.75 mean rounds; 14/27; rating means as sums/8 | 1.75; 0.519; 4.875 and 6.375 | arithmetic | trivial |
| C-11 | Witness Table statistics as averages over 12 directions | 2.08 (=25/12); +1.00; −0.25; −0.42 | arithmetic | trivial |
| C-12 | Observer Exp 1/OE2: margin arithmetic and ordering; "best gate" vs the δ=1.6 value | −0.164; ordering 0.7165 < 0.7255 < 0.9527 | arithmetic + reading question | trivial |
| C-13 | Cycle and ID bookkeeping; spread totals (825 × 15 vs 12,383; 22,400 carriers) | counts add up; no expected value for the spread relations | arithmetic + reading questions | trivial |
| C-14 | Reference test (8 claims) tallies and the VL-007 Δ97 | [5,2,0]; 8/8; Δ97 | arithmetic + reading | trivial |
| C-15 | Atlas Domains 5–6 numbers: 338/74,038; 2897/3072; byte/GiB; "~130×"; margin ratios | 0.457%; ~94.3%; ~447 GiB; ~130× | arithmetic (some interpretation-dependent) | trivial |
| C-16 | Public data: conductor-1710 rank-1 curve with Sha 1, torsion order 2, point (179/4, −179/8) | such a curve exists | LMFDB/Cremona/PARI/Sage; may be INCONCLUSIVE (model not named) | medium |
| C-17 | Public literature: Λ in [0, 0.2]; Erdős #7 is open (distinct odd moduli covering) | [0, 0.2]; open | web sources | low |

Suggested dispatch: two independent blind verifiers per claim (the constitution's L2). Add 2–3 planted-false variants (a tampered expected value) to each batch for auditor calibration, and keep the planted-error key away from verifiers and coordinators until the reports are in. Verification results (verdict, observed value, both values on mismatch) go to the ledger via ledger.py, not into the brief files.

Status columns for the next phase: C-01 … C-17: verifier A __ | verifier B __ | agree? __ | notes.

## NOT checkable from the page (17 groups)

Being uncheckable is a finding. The page says "any number it publishes can be audited from its document alone." For these items it cannot be, so for these numbers that statement does not hold.

| # | Item (page's claim) | Why it cannot be checked |
|---|---|---|
| U-01 | VL-0001: elliptic-curve row: omega 0.28619217239944555, Tamagawa 2, torsion 2, Sha 16 | The curve (ainvs/label) and dataset are not given. |
| U-02 | R3 system: "smallest uncovered integer 4" (and the coverage 155/231 beyond its decimal) | The residues of the system are not given. Only moduli dividing 231 are suggested. C-06 checks the decimal only. |
| U-03 | Galaxy RAR: 137 of 141 galaxies; medians 0.080755 vs 0.484675 dex | Data source, selection cuts and baryonic model are not identified. 141 does not map to a named public subset on the page. A lead: SPARC is public, but matching a 141-galaxy cut would be a guess. |
| U-04 | Construction-grammar statistic: 100 programs, 12,790 instructions, 8,471 additive | The programs and the definition of "additive" are not given (C-07 checks only the division). |
| U-05 | Lattice sample-size table, six cells audited consistent | The table and its stated inputs are not on the page. |
| U-06 | Elf Calculator: 1,000-program audit 124,493 (min 2, max 265), 125,103, rows 101–200 additive count, Kaggle #1 = 122,358 | The programs and the checker are not on the page. The #1 score is a leaderboard snapshot dated 2026-12-10 that "may have moved". |
| U-07 | Every theory-calculator score (93.33, 64.44, 93.40, 71.95, 80.91, 69.44, 49.98, 78.27, 98.21, 98.81, 96.43, 94.09, 91.13, 71.47, 75.92, 42.16, 60.34, 0.0 and the baselines) | The instrument's formula and the predictions it scored are not on the page. |
| U-08 | Observer Engine: R = 0.953, 0.789, 0.821, 0.7165, components, 2/24 seeds etc. | The model (update rule, noise, coupling, tolerance) and code are not on the page; only one RNG-seed formula appears (rng = default_rng(1000003·seed + 101·ci + 7)). Re-simulation could not match numbers. C-12 checks only the arithmetic. |
| U-09 | Witness Engine/Table: rounds per side, felt-understood ratings, hostility, stance, sealed-conflict classification | Agent-run transcripts and ratings are not on the page. The page itself says (Atlas 1.7, 1.8) the confirmed statements were not saved, so even the authors cannot rerun this. |
| U-10 | Falsifier Ledger A/B per-task times, "slower on 17 of 20, never faster", calibration 53.25 vs 50.5 | The per-task data (results.json) is not on the page. |
| U-11 | Cycle outcomes: 14/14 adoptions, pairs agreed, planted errors 9/9 caught, 0 false alarms on 15 true, "ledger audit clean 16/16", 0 genuine errors, costs | Process records held in a ledger the page only cites. These are counts of agent runs, not recomputable facts. |
| U-12 | Spread: 22,400 carriers, 12,383 confirmed verifications, 3 real mismatches, batch 825 | The batch records and dataset (a "mathematical dataset" of elliptic-curve rows) are not identified. |
| U-13 | Reference-test fixtures VL-001…VL-009: Sha=4 vs 1, Elf v13 | Curves and programs are not given. VL-001…009 are "quarantined from the production ledger" per Atlas 1.2. |
| U-14 | Atlas Domain 4: puzzle-level totals, win counts, ratios (4.1–4.9) | Source is private campaign files (theory_log.json, LOOP_STATE.md). C-08 checks only the arithmetic between numbers stated on the page. |
| U-15 | Atlas Domain 5 (HEART physics): R̂, drift, τ_int, acceptance, S/E values | Model code and chains are not on the page. |
| U-16 | Atlas Domain 6 (Millennium programmes): counts, margins, Farkas certificates, "20,300,625 geometries", the M-numbered runs | Source is a private STATE.md; the objects (M27-P, (LM), forms, exhibits) are not defined on the page. The few third-party items (Alpöge–Buckmaster, PR #398) are named too loosely to check. C-15 checks only a few arithmetic relations. |
| U-17 | Non-numeric claims: the Witness gate "converges", the verified layer "adopted", creed statements, "any number... can be audited" | Not claims a computation can settle. |

Count: 17 groups (I did not count the individual figures inside them). Main reasons (a group can have more than one):
1. Source records are not on the page (ledger, private files, raw timings): U-05, U-06, U-10, U-11, U-12, U-14, U-15, U-16. That is 8.
2. The object is not identified (no curve, residues, dataset, programs, galaxies): U-01, U-02, U-03, U-04, U-13. That is 5, plus U-06 in part.
3. The model or instrument is not defined on the page (calculator, simulation, agent ratings): U-07, U-08, U-09. That is 3.
4. Time-varying external data: part of U-06 (the Kaggle #1 snapshot).
5. Not computational: U-17.

## Page-reading notes: internal inconsistencies (leads from reading and light arithmetic; NOT verified)
1. **Cycles per day.** Section 6 says day one "ran two full collective cycles" and then reports a Cycle 3 "same day, later". Section 8 describes one collective cycle per day.
2. **Provenance range.** Section 10 says every number traces to ledger claims VL-20261213-0001…0016. Section 6 and Atlas 1.9 cite claims 0017–0024 (Cycle 3).
3. **"Best gate" in Exp 1.** Section 5 calls R = 0.789 (δ=0.8) the "best gate condition". Atlas 2.1 also gives R = 0.821 at δ=1.6, which is higher. Atlas 2.1 says "best gate in band"; Section 5 drops "in band", and the band is never defined. The margin would be −0.132 using 0.821 (0.821 − 0.953), instead of −0.164.
4. **Spread totals.** 22,400 carriers vs 12,383 confirmed verifications, while each counted carrier does "one row" and a carrier without a report "is not counted". 825 batches × 15 carriers = 12,375 (close to 12,383, off by 8), but 22,400 / 825 = 27.2 per batch, not 15. The page does not say how carriers and verifications differ.
5. **Batch count vs founding date.** "Batch 825" of a "daily" batch implies about 825 days, but the institution was founded on 2026-12-13 and the page calls the spread its "embryo". Either batches are not daily, or the stream is older, and the page does not say which.
6. **Erdős #7 "five sets".** Atlas 3.1 is titled "Five modulus sets admit no covering system", but the R3 entry reports a coverage of 155/231 for one specific system and never states a modulus set. So only four sets (E1–E4) are on the page and none of them is R3. Also the E4 "core" in "core coverage <= 4444/4725" is never defined (4549 − 4444 = 105 = 4725/45, which fits "E1 without modulus 45", suggesting core = E4 without 11 and 13).
7. **"~130× thinner".** Atlas 6.6 compares the M35-P margin to M33-P's. With the margins given (M33-P: 1/9, 1/41, 1/24, 4/67, 1/7; M35-P: 2/931 and 746/5220765) the ratios I computed range from about 11 to about 1,000, and none is about 130. Possibly another quantity is meant.
8. **Disk arithmetic.** Atlas 6.15: 47,975,628,800 bytes = 44.68 GiB; ten such files = 446.8 GiB, which is "~447 GiB", but the page calls 447 GiB the amount "needed" for the 600-per-segment target. The page does not define how many files or segments.
9. **"Slower on 17 of 20, never faster."** That implies 3 exact ties in wall time, which is odd for second-resolution timings.
10. **Engine ratio.** Atlas 4.1: "~3–6× longer" but the stated totals give 6.17× and 5.49× vs the adopted 33,135.
11. **Atlas 5.7 notes its own mismatch:** Δ(1024) = 0.094 in the preregistration vs 0.097 in the results.
12. **Creed vs record.** "ERRORS = NONE" (and "adoption never forced", though every contributor must "confirm adoption" and 14/14 did) sit beside a page that is mostly a record of errors and retractions. This is a tension in values, not an arithmetic error.
13. **Preregistration scope.** Section 7 says preregistration is "not wired into every micro-task brief" (law), but Section 9 says contributors do one unit "under a preregistered reading".
14. **ID formats.** The page uses VL-YYYYMMDD-NNNN, VL-002, VL-009, VL-010 and OE-2026-12-13-001; the page itself says organ-local IDs are aliases pending migration.

Reading aids I used while writing the briefs (stated so verifiers know they are mine, not evidence): the lcm denominators 4725, 15015, 51975 match the page's fractions; 4549−4444 = 105.
