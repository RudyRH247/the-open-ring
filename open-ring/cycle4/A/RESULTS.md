# Cycle 4 — Blind verifier A — RESULTS
Completed 2026-12-13 ~8:05 PM CST. Source: /workspace/open-ring/sources/upload1/evidence_bundle/ (hashes in H rows). Preregistration: PREREG.md (written before any computation).
Blindness: I didn't read cycle4/B, q05-web-search.md, cycle2/3, batch1, claims or ledger.jsonl. Nothing outside cycle4/A was written.

## Verdict counts (127 rows)
- VERIFIED: 94
- MISMATCH: 4
- UNCHECKABLE: 17
- VERIFIED (transcription only): 12

"Depth": recomputed = recomputed from the data; transcription = the Atlas number matches its source file text, but I couldn't recompute it; reconstruction = code not in the bundle, rebuilt from the stated design; reconstructed rules = Elf machine rules inferred, not the official checker; derived = follows logically from verified values.
Note: the "B1 / X2" row confirms the 10,000 count; the "X2" row is the mismatch verdict on claim X2.

## MISMATCH rows (equal prominence)
- **H8**: millennium/STATE.md sha256 (VL-0006 provenance). Claimed e1b7ba6f…5fe6, found f7fe60fc…a70e.
- **X2**: X2: witnesses.json contains 9,998 rows. Claimed 9,998, found 10,000.
- **X1**: X1: submission_v13.csv totals 124,514. Claimed 124,514, found 124,541 (Δ −27).
- **A1.1f**: B slower on N of 20 tasks. Claimed 17/20, found 18/20 (B faster only on task09 247→65 s and task15 39→38 s).

## NOT REPRODUCED rows
- none

## Design observations (not verdicts)
- Transcription rows (5.x, D6, 4.1/4.2/4.5) use an automated check (check7.py): only numbers with 3 or more significant characters were matched against the source text, so short numbers like 1/100 or 30M weren't individually checked. Treat these rows as weaker than recomputed ones.
- Exp 1 gate: the pass test is |z·σ_ij| ≤ δ. The "prediction error" is pure noise and never depends on the two observers' actual phases. A pass moves both observers to the exact circular mean (no observation noise), while control moves them toward noisy observations. Failure only shrinks σ. So the gate measures noise luck, not POV agreement. That's consistent with the docstring but is a narrower mechanism than "verified reconciliation" suggests.
- Exp 1 docstring says 7 conditions; OE2 (9 conditions, β correction) has no code in the bundle. My reconstruction reproduces the published tables exactly, which pins down the implied rule (initiator moves β toward the neighbour's true phase on failure, no extra RNG draws).
- cycle3 planted packet: 8 of its 9 false claims contradict a true twin in the same packet, so catching them needs no external computation. That's a weak calibration test.
- Elf validation used puzzles.csv from /workspace/uploads/z2 (not in the bundle) with inferred rules. Exact integer division and floor division both give 1000/1000 for v13 and v14. Truncating division fails 8 puzzles.

## Full table
| ID | Claim | Claimed | Found | Verdict | Depth | Method / note |
|---|---|---|---|---|---|---|
| H1 | bsd_v2_N1001_2000.json.jsonl sha256 | b9eb84a0…7367 | b9eb84a0…7367 | VERIFIED | recomputed | sha256sum |
| H2 | witnesses.json sha256 | cdb19c37…0b51 | cdb19c37…0b51 (zip copy identical) | VERIFIED | recomputed | sha256sum, also unzip -p |
| H3 | galaxies.csv sha256 | dd9fbc13…fe50 | dd9fbc13…fe50 (zip copy identical) | VERIFIED | recomputed | sha256sum |
| H4 | submission_v14.csv sha256 | b6cddbed…50fc | b6cddbed…50fc | VERIFIED | recomputed | sha256sum |
| H5 | cycle2 planted packet sha256 | 35192e61…de79 | 35192e61…de79 | VERIFIED | recomputed | sha256sum |
| H6 | cycle3 planted packet sha256 | 4097829f…87e3 | 4097829f…87e3 | VERIFIED | recomputed | sha256sum |
| H7 | exp1_gate_vs_exchange.py sha256 (VL-0019) | 9724cf61…ec52 | 9724cf61…ec52 | VERIFIED | recomputed | sha256sum |
| H8 | millennium/STATE.md sha256 (VL-0006 provenance) | e1b7ba6f…5fe6 | f7fe60fc…a70e | MISMATCH | recomputed | sha256sum. STATE.md is a living file; the bundle copy is not the version hashed at VL-0006. The M20-YM inputs are still present verbatim in it. |
| H9 | LEDGER.md claims 0001–0016 sha256 at dispatch (VL-0023) | d01453f8…e363 | d01453f8…e363 | VERIFIED | recomputed | LEDGER.md cut before '## VL-20261213-0017', trailing whitespace normalised to one newline |
| 0001a | 1320.n1 omega | 0.28619217239944555 | 0.28619217239944555 (row); LMFDB real_period 0.2861921723994455591… | VERIFIED | recomputed | stored row + LMFDB ec_mwbsd API |
| 0001b | 1320.n1 Tamagawa product (2:1,3:1,5:1,11:2) | 2 | 2; LMFDB local c_p = 1,1,1,2 | VERIFIED | recomputed | row + LMFDB ec_localdata |
| 0001c | 1320.n1 torsion order | 2 | 2 (LMFDB generator (-161,0)) | VERIFIED | recomputed | row + LMFDB |
| 0001d | 1320.n1 Sha | 16 | 16 (row, LMFDB sha=16, sha_an=16.000…, and L·T²/(Ω·Reg·Tam)=16.0000) | VERIFIED | recomputed | recomputed BSD quotient |
| 0001e | 1320.n1 conductor | 1320 | 1320 | VERIFIED | recomputed | row + LMFDB |
| 0001f | 1320.n1 analytic rank | 0 | 0 (LMFDB rank_bounds [0,0]) | VERIFIED | recomputed | row + LMFDB |
| 0001g | 1320.n1 leading L-value | 2.2895373791955644 | 2.2895373791955644 (row); LMFDB 2.28953737919556447… | VERIFIED | recomputed | row + LMFDB |
| 0001h | 1320.n1 regulator | 1.0 | 1.0 (rank 0) | VERIFIED | recomputed | row + LMFDB |
| 0001i | 1320.n1 root number | +1 | no root-number field in row; +1 follows from analytic rank 0 (w=(−1)^r) | VERIFIED | derived | derived, not read directly |
| 0001j | 1320.n1 ainvs | [0,1,0,-77440,-8320480] | [0,1,0,-77440,-8320480] | VERIFIED | recomputed | LMFDB ec_curvedata |
| B1 / X2 | witnesses.json row count | 10,000 (VL-0002); X2 says 9,998 | 10,000 | VERIFIED | recomputed | len(json) |
| X2 | X2: witnesses.json contains 9,998 rows | 9,998 | 10,000 | MISMATCH | recomputed | len(json) |
| B2 | n = 10^15+1 … 10^15+10000, consecutive | yes | yes, consecutive, no duplicates | VERIFIED | recomputed | direct |
| B3 | every witness p is prime | all prime | 13 distinct p, all prime | VERIFIED | recomputed | deterministic Miller–Rabin (12 prime bases; valid far beyond 10^16) |
| B4 | every p > 10^15+10000 | all | all 10,000 | VERIFIED | recomputed | direct |
| B5 | jacobi(n!+1 mod p, p) = −1 for every row | 10,000/10,000, 0 failures | 10,000/10,000, 0 failures (ALL rows, not a sample) | VERIFIED | recomputed | Wilson route n! ≡ −1/∏_{k=n+1}^{p−1}k (mod p), own Jacobi; code sanity-tested against brute force on all primes <3000 (0 failures) |
| 0002 | slice 1: distinct primes, min…max | 10; …10017……10203 | 10; 1000000000010017…1000000000010203 | VERIFIED | recomputed | direct |
| 0009 | slices 2–4 (1001–4000) | 11; …10017……10293 | 11; …10017……10293 | VERIFIED | recomputed | direct |
| 0010 | slices 5–7 (4001–7000) | 13; …10017……10497 | 13; …10017……10497 | VERIFIED | recomputed | direct |
| 0011 | slices 8–10 (7001–10000) | 10; …10017……10203 | 10; …10017……10203 | VERIFIED | recomputed | direct |
| 0003 | R3 congruence system coverage | 155/231 ≈ 0.670996; period 17,325; 11,625 covered; smallest uncovered 4 | 155/231 = 0.670996; 17,325; 11,625; 4 | VERIFIED | recomputed | full period enumeration |
| 0004a | galaxies.csv rows | 141 | 141 | VERIFIED | recomputed | csv |
| 0004b | RAR beats baryons-only (strict) | 137/141 | 137/141 (exceptions NGC4088, NGC6195, UGC06614, UGC11557) | VERIFIED | recomputed | strict < |
| 0004c | median rar_abs_dex | 0.080755 | 0.0807546 → 0.080755 | VERIFIED | recomputed | statistics.median |
| 0004d | median baryons_abs_dex | 0.484675 | 0.4846750 → 0.484675 | VERIFIED | recomputed | statistics.median |
| 0005a | v14 first 100: instructions | 12,790 | 12,790 | VERIFIED | recomputed | own csv+json parse, file order scored_0001–0100 |
| 0005b | v14 first 100: + / − / * / ÷ | 4,352 / 4,119 / 4,029 / 290 | 4,352 / 4,119 / 4,029 / 290 | VERIFIED | recomputed | counts |
| 0005c | v14 first 100: additive, fraction | 8,471; 0.662314 | 8,471; 0.6623143 | VERIFIED | recomputed |  |
| 0005d | op characters ASCII + - * / | yes | yes, only these four; every instruction has 4 fields | VERIFIED | recomputed |  |
| 0007a | v14 program count | 1,000 | 1,000 | VERIFIED | recomputed |  |
| 0007b | v14 total instructions | 124,493 | 124,493 | VERIFIED | recomputed |  |
| 0007c | v14 min / max length | 2 / 265 | 2 / 265 | VERIFIED | recomputed |  |
| 0007d | v14 parse failures | 0 | 0 | VERIFIED | recomputed |  |
| 0007e | v14 valid on all 1,000 puzzles (LOOP_STATE: checker OK, 0 invalid) | 1,000 OK | 1,000/1,000 OK | VERIFIED | reconstructed rules | own simulator on /workspace/uploads/z2/puzzles.csv (sha b0c70d84…): 48 registers, start values in r0.., exact integer division, \|value\| ≤ value_limit, sticky target coverage. Rules inferred, not the official checker; floor division also 1000/1000, truncating division 992/1000 |
| 0021a | v14 rows 101–200: instructions | 12,833 | 12,833 | VERIFIED | recomputed | rows scored_0101–0200 |
| 0021b | v14 rows 101–200: + / − / * / ÷ | 4,405 / 4,018 / 4,101 / 309 | 4,405 / 4,018 / 4,101 / 309 | VERIFIED | recomputed |  |
| 0021c | v14 rows 101–200: additive, fraction | 8,423; 0.656355 | 8,423; 0.6563547 | VERIFIED | recomputed |  |
| V13a | v13 total instructions (Atlas 1.3: checker says 124,541) | 124,541 | 124,541 | VERIFIED | recomputed | own parse; 1,000 programs, min 2, max 265; 1,000/1,000 valid under same reconstructed rules |
| X1 | X1: submission_v13.csv totals 124,514 | 124,514 | 124,541 (Δ −27) | MISMATCH | recomputed | own parse |
| A1.3a | VL-007 planted error: claimed 124,444 vs checker 124,541, Δ97 | 124,541; Δ97 | 124,541; 124,541−124,444 = 97 | VERIFIED | recomputed |  |
| 0006a | M20-YM recomputed n_req from rounded ratios | 5,577.8/22,311.2; 924.8/3,699.2; 80.0/320.0 | 5,577.8/22,311.2; 924.8/3,699.2; 80.0/320.0 | VERIFIED | recomputed | 20×(ratio/tier)² |
| 0006b | claimed n within rounding interval; implied ratios | 16.711; 6.808/6.805; 2.012/2.006 | 16.711; 6.808/6.805; 2.012/2.006, all inside ±0.05 of 16.7/6.8/2.0 | VERIFIED | recomputed | inversion √(n/20)×tier |
| 0006c | unrounded ratios behind 5,585/22,340 etc. (JK errors ÷ Cornell a²σ) | 16.7×/6.8×/2.0× | not computable: per-β Cornell a²σ used for the ratios is not stated in STATE.md (a√σ values 0.176/0.134/0.110 give 18.0/7.0/1.97, a different reading) | UNCHECKABLE |  | source value missing |
| 0006d | 1/√n predicted ratio n=20 vs 200 | 0.316 | 0.3162 | VERIFIED | recomputed |  |
| 0008 | Cycle 1 calculator score / baseline | 98.21 / 75.0 | 98.21 / 75.0 | VERIFIED | recomputed | ring.py score_prediction([6,0,14,7],[7,0,14,7]) |
| 0016a | Cycle 2 calculator score / baseline | 98.81 / 77.38 | 98.81 / 77.38 | VERIFIED | recomputed | score_prediction([5,0,9,14,7,9],[6,0,9,14,7,9]) |
| 0024a | Cycle 3 calculator score / baseline | 96.43 / 73.81 | 96.43 / 73.81 | VERIFIED | recomputed | score_prediction([5,0,9,14,7,1],[7,0,9,14,7,2]) |
| A1.3b | VL reference test score / baseline | 93.33 / 64.44 | 93.33 / 64.44 | VERIFIED | recomputed | score_prediction([6,2,0],[5,2,0]) |
| 0008b | Cycle closure counts (contributors, adoptions, pairs agreed, tool calls) for cycles 1–3 | 14/14, 7/7, 6/7, 7/7, etc. | no contributor reports or preregistrations in bundle | UNCHECKABLE |  | source missing |
| 0012a | cycle2 packet: 24 claims, exactly 9 false, IDs 2,3,4,5,6,9,16,20,22 | 9: {2,3,4,5,6,9,16,20,22} | 9: {2,3,4,5,6,9,16,20,22} | VERIFIED | recomputed | own recomputation of all 24 (correct values: 2→5, 3→18.60, 4→279, 5→57, 6→4, 9→+1, 16→12, 20→0.85, 22→5) |
| 0020a | cycle3 packet: 24 claims, exactly 9 false, IDs 9,10,12,13,14,19,20,21,22 | 9: {9,10,12,13,14,19,20,21,22} | 9: {9,10,12,13,14,19,20,21,22} | VERIFIED | recomputed | own recomputation (e.g. 22 → 0.8782). Note: 8 of the 9 false claims directly contradict a true twin in the same packet (5/9, 2/10, 4/13, 8/14, 15/19, 16/20, 11/21, 12/24), so this packet is a weak test |
| 0012b/0020b/0016/0024 | 'both blind contributors caught all 9' (9/9 caught, cycles 2 and 3) | 9/9 by both, 0 false alarms | packets contain no answer key and contributor reports are not in the bundle; only the count of false claims (9 each) is confirmable | UNCHECKABLE |  | catch reports missing |
| 0013 | E1: reciprocal sum, overlap, bound, UNSAT | 4864/4725 ≈1.029418; 315; excess 139; ≤4549/4725; UNSAT | 4864/4725 = 1.029418; 315; 139; 4549; UNSAT follows (union ≤ Σ\|classes\| − \|A3∩A5\|) | VERIFIED | recomputed | exact fractions + counting argument checked |
| 0014 | E2: reciprocal sum, 5,760 uncovered by primes, composites ≤1,968, exact max 11,094, UNSAT | 15658/15015 ≈1.042824; 5,760; 1,968; 11,094 | 15658/15015 = 1.042824; 5,760; 1,968; exact max 11,094 (composites add at most 1,839) | VERIFIED | recomputed | own exhaustive search (prime classes WLOG at 0 by per-coordinate residue relabelling; all composite choices) |
| 0013/0014b | search sizes (19 / 133,929 nodes; 1,535,625 combos; B&B bound 12,240) | as stated | not reproducible: method internals | UNCHECKABLE |  | implementation detail |
| 0017a | E3 reciprocal sum | 58229/51975 ≈1.12033 | 58229/51975 = 1.120327 | VERIFIED | recomputed |  |
| 0017b | E3 UNSAT | UNSAT | UNSAT (own argument: E3 = E1 ∪ {11}; E1 leaves ≥176 holes per 4,725, a mod-11 class covers 1 of each 11-point lift, so ≥1,760 holes per 51,975) | VERIFIED | recomputed | independent proof, weaker bound |
| 0017c | E3 bound ≤49,526/51,975 (≥2,449 uncovered) | 2,449 | arithmetic 51,975−49,526 = 2,449 is fine, but the mod-3 proof of 2,449 isn't in the bundle and I did not re-derive it (my bound is only ≥1,760) | UNCHECKABLE |  | proof missing |
| 0017d/0018c | heuristic bests 41,575/51,975 and 540,075/675,675; SAT stats | as stated | no residue assignments or CNF in bundle | UNCHECKABLE |  | source missing |
| 0018 | E4: reciprocal sum, core sizes 4,759, overlap 315, core ≤4444/4725, UNSAT | 793937/675675 ≈1.17503; 4,759; 315; 4,444; UNSAT | 793937/675675 = 1.175028; 4,759; 315; 4,444; UNSAT (each core-hole fiber has 143 points, mod-11 and mod-13 classes cover ≤23) | VERIFIED | recomputed |  |
| OE1-rerun | Exp 1 code with stated seeds reproduces exp1_raw.json | — | byte-identical runs and graphs (168 runs) | VERIFIED | recomputed | reran exp1_gate_vs_exchange.py unmodified |
| A2.1a | Exp1 control R mean / sd | 0.953 / 0.006 | 0.95270 / 0.00560 | VERIFIED | recomputed |  |
| A2.1b | Exp1 best gate δ=0.8 R; margin vs control | 0.789; −0.164 | 0.78855; −0.16414 | VERIFIED | recomputed |  |
| A2.1c | Exp1 δ=1.6 R | 0.821 | 0.82055 | VERIFIED | recomputed |  |
| A2.1d | Exp1 calculator score / baseline | 49.98 / 78.27 | 49.98 / 78.27 | VERIFIED | recomputed | score_prediction |
| A2.1e | δ=0.05 reached R≥0.9 vs control | 2/24 vs 24/24 | 2/24 vs 24/24 | VERIFIED | recomputed |  |
| A2.1f | largest component control / δ0.4 / δ1.6 | 0.069 / 0.414 / 0.650 | 0.0690 / 0.4140 / 0.6504 | VERIFIED | recomputed |  |
| A2.1g | independent recomputation PASS, max deviation 3.4e-08 | 3.4e-08 | that recomputation isn't in the bundle (my rerun is bit-identical, deviation 0) | UNCHECKABLE |  | source missing |
| 0015a/0019 | OE2 canonical table (16 values: δ0.1 β0/.02/.05/.1 R .6563/.5890/.5977/.6198, comp .2700/.1790/.1954/.2587–.2588; δ0.4 R .7255/.7165/.7155/.6755, comp .4140/.4317/.4573/.4606; control .9527/.0690) | as stated | all 16 identical to 4 dp (component 0.2587) | VERIFIED | reconstruction | OE2 code not in bundle: Exp1 code + on gate failure initiator moves β toward neighbour's phase, no extra RNG draws, Exp1 ci per δ |
| 0015b / A2.3 | sequential-ci replicate: best β>0 R | 0.8452 | 0.8452 (δ=0.4, β=0.05, ci=7) with ci order [control, δ0.1×β0..0.1, δ0.4×β0..0.1] | VERIFIED | reconstruction | ordering inferred |
| OE2-rerun | Exp 2 and Exp 2b code with stated seeds reproduces raw files | — | exp2_raw (144 runs) and exp2b_raw (144 runs) byte-identical | VERIFIED | recomputed | reran unmodified |
| EXP2-sum | Exp2/2b summary means = means of raw metrics | — | 42 + 78 mean fields checked, 0 differ (>1e-9) | VERIFIED | recomputed |  |
| EXP2B-fid | Exp2b fidelity revision_provenance vs repair | 0.9868 vs 0.9769 | 0.98681 vs 0.97693 | VERIFIED | recomputed | from rerun raw |
| EXP2B-tab | Exp2b table (retained 451/142/447/557/531/307; revisions 886/0/894/746/783/454; dropped-flipped .136/.133/.150/.159/.188; burden) | as stated | all match after rounding (142 from 141.5) | VERIFIED | recomputed |  |
| EXP2-cmp | Exp2 vs Exp2b baselines: 0.978, 446, 0.094, 0.916, leaks 28 vs 26 | as stated | 0.9783, 445.96, 0.0944, 0.9162, 28 vs 26 | VERIFIED | recomputed |  |
| EXP2-score | Exp2 / Exp2b calculator scores (summaries) | 96.75 / 96.14 | 96.75 / 96.14 | VERIFIED | recomputed | score_prediction |
| A1.1a | Ledger A/B: tasks, true/false, runs | 20 tasks (11 true, 9 false), 40 runs | 20 (11/9), 40 | VERIFIED | recomputed | results.json rows |
| A1.1b | verdicts correct; false endorsements | 20/20 both; 0 vs 0 | 20/20 both; 0 vs 0 | VERIFIED | recomputed |  |
| A1.1c | wall time A vs B; ratio | 802 s vs 1,721 s; 2.15× | 802 vs 1,721; 2.146 | VERIFIED | recomputed |  |
| A1.1d | median paired ratio | 1.33× | 1.333 | VERIFIED | recomputed |  |
| A1.1e | tool calls A vs B; +48% | 86 vs 127; +48% | 86 vs 127; +47.7% | VERIFIED | recomputed |  |
| A1.1f | B slower on N of 20 tasks | 17/20 | 18/20 (B faster only on task09 247→65 s and task15 39→38 s) | MISMATCH | recomputed | per-task duration compare |
| A1.1g | outlier pair; ratio excluding it | 823 s vs 66 s; 1.22× | task10 A 66 s, B 823 s; 1.220 | VERIFIED | recomputed |  |
| A1.1h | ex-ante calibration vs dumb baseline | 53.25 vs 50.5 | 53.25 vs 50.5 | VERIFIED | recomputed | 100·(1−MAE) of p_registered vs truth |
| A1.1i | ex-ante probabilities mostly 35–55% | mostly | 19/20 in 35–55% (one 15%) | VERIFIED | recomputed |  |
| A1.2 | VL-002 correction: conductor-1710 rank-1 curve, Sha 1, torsion 2, point (179/4, −179/8) | torsion 2, Sha 1 | LMFDB 1710.i1 [1,−1,0,−5589,161995]: rank 1, Sha 1, torsion 2, point lies on curve (a 2-torsion point y = −x/2) | VERIFIED | recomputed | LMFDB + exact rational check. VL-002's own ainvs aren't in the bundle, so the curve identity is matched via the point |
| A1.3c | VL-008 Sha=4 vs recomputed 1.0000 | 1 | curve not identified in bundle | UNCHECKABLE |  | source missing |
| A1.10 | Witness Table simulation numbers (12/12, 2.08, +1.00, 6/6 vs 5/6, −0.25, −0.42, 80.91) | as stated | ARCHITECTURE.md / Table records not in bundle | UNCHECKABLE |  | source missing |
| 0022 | Witness packet audit 25 of 27 items | 25/27 | prototype artifacts not in bundle (witness/ has only the nuclear_packet run) | UNCHECKABLE |  | source missing |
| 0023 | LEDGER 0001–0016: 16 claims, no gaps or duplicates, 0 missing fields, 16/16 checked | 16; 0; 0; 16/16 | 16; 0; 0; 16/16 (whole file: 24 claims, IDs 1–24 contiguous) | VERIFIED | recomputed | own parse |
| S1 | spread: 22,400 carriers at batch 825 | 22,400 | no batch logs in bundle. Note: 825 × 15 = 12,375 ≠ 22,400 if every batch had the stated 15 carriers; the shape of earlier batches isn't recorded | UNCHECKABLE |  | source missing |
| S2 / A1.5 | 12,383 micro-tasks / rows | 12,383 | census file (m6bsd_census_le5000.jsonl) not in bundle; rank streams give 1,044 rank-0 rows through 1320.n5 + 2,103 rank-1 rows through 1714.b1 | UNCHECKABLE |  | source missing |
| S3 | 3 mismatches on record: 1440.h1, 1602.c1, 1602.c2 (factor-2 pairing, Sha 1 either way) | 3 | stored rows for all three show all_checks=true, Tamagawa and Ω match LMFDB, Sha 1. The mismatches were in carrier reports, which aren't in the bundle | UNCHECKABLE |  | carrier reports missing; Sha=1 part confirmed |
| S4 | batch 825: 15/15 carriers and verdicts | 15/15 | no batch record | UNCHECKABLE |  | source missing |
| S5 | batch-825 notable Sha 1320.n1=16, n2=4, n3=16; other rank-stream rows Sha 1 | 16/4/16 | 16/4/16; 1320.n4, n5 and rank-1 rows 1712.j1…1714.b1 all Sha 1 | VERIFIED | recomputed | bsd file, 5 rows per stream back from anchors |
| D4-ctx | v14 = 124,493; 1,000 puzzles, 0 invalid; gap to #1 2,135 | 124,493; 0 invalid; 2,135 | 124,493; 0 invalid (reconstructed rules); 124,493−122,358 = 2,135 | VERIFIED | recomputed |  |
| D4-ctx2 | #1 = 122,358 (snapshot 2026-12-10); adopted set 125,103 | 122,358; 125,103 | leaderboard and 125,103 submission not in bundle (values appear in LOOP_STATE/theory_log). theory_log idx3 cites an older #1 of 122,585 (12-06 snapshot) | UNCHECKABLE |  | external / missing file |
| 4.1 | re-solve: totals 204,539 / 181,969 vs 33,135; ratios 4.80× / 2.73×; zero swaps | as stated | match theory_log idx 3 notes; idx 3 score 100.0 recomputes | VERIFIED | transcription | source text + score_prediction |
| 4.2 | local search: zero swaps over 1,000 | 0 | theory_log idx 4 score 100.0 (pred=actual for 1,000) recomputes; text matches | VERIFIED | transcription |  |
| 4.3 | splicing: 0 cut pairs ~111,000; predicted saving 1,249 | as stated | idx 5 score 99.53, MAE 1.249 × 1,000 = 1,249 recomputes | VERIFIED | recomputed |  |
| 4.4a | global DAG v2 total 35,809; 2.900×; score 42.16 | 35,809; 2.900×; 42.16 | Σactual = 35,809; 35,809/12,348 = 2.900; score 42.16 (baseline 77.08) | VERIFIED | recomputed | theory_log idx 7 |
| 4.4b | champion 12,348 on top 50; phase-4 40,320, median 3.25× | 12,348; 40,320 | 40,320 and 3.25× match idx 6 notes; 12,348 not recomputable (top-50 sum is 12,300 in v13 and 12,287 in v14; the champion set then in use isn't in bundle) | UNCHECKABLE |  | champion file missing |
| 4.5 | Phase 6: 0/12 at each width, 36 runs, score 0.0 | 0/12; 0.0 | idx 8 notes: 0/12 at w1/w8/w32; score 0.0 by registered zero-completion rule | VERIFIED | transcription |  |
| 4.6 | Phase 7: score 60.34; best ratio 2.4313; 1.04%/doubling | 60.34; 2.4313 | score 60.34 recomputes on 11 completed ids (baseline 68.44); ratio and slope match idx 9 notes | VERIFIED | recomputed |  |
| 4.7 | Phase 8: ratios 2.2986/2.7377/2.5028; score 94.09 | 94.09 | score 94.09 recomputes (baseline 71.46); ratios in source | VERIFIED | recomputed |  |
| 4.8 | Phase 9: ratios 2.217/2.8793/2.4531; score 91.13; coverage 43.41% vs 22.77% | 91.13 | score 91.13 recomputes (baseline 77.13); other numbers present in source | VERIFIED | recomputed |  |
| 4.9 | Phase 10: ratios 3.80/8.43/7.95; score 71.47 vs baseline 75.92 | 71.47 / 75.92 | 71.47 / 75.92 recompute; ratios = 3.7968/8.4299/7.9485 rounded | VERIFIED | recomputed |  |
| TL0-2 | theory_log idx 0–2 scores (not in Atlas): 92.12 / 92.31 / 85.55 | as logged | 92.12 (on the 193 ids with actuals) / 92.31 / 85.55 | VERIFIED | recomputed |  |
| 5.1 | CM1: R̂ 2.362, drift −3.39σ, τ_int ≈215, S/E 0.88→0.10 | as stated | all numbers present in CM1_RESULTS / PREREGISTRATION_CM1 | VERIFIED | transcription | transcription only |
| 5.2 | PT: ~166 replicas, ~92,000 swap cycles, ~720 h | as stated | present in changemind preregistrations | VERIFIED | transcription | transcription only |
| 5.3 | WL-A: 46.8M steps, levels 0–8 capped at 5M, 33/260 bins, S/E ≥0.78 | 46.8M | 33/260 and 0.78 found; 46.8M not in any bundle file (PREREGISTRATION_WLB.md missing). It's consistent with 9 levels × 5M = 45M + remainder | UNCHECKABLE |  | source missing |
| 5.4 | WL-B: 30M steps, S/E never below 0.095 | as stated | 3+-digit numbers present in changemind files (WLB prereg and wl_B.log themselves not in bundle) | VERIFIED | transcription | transcription only |
| 5.5 | CM3 PA: 0.1959±0.0014, 0.094–0.102, +7.6σ…+32.7σ, 1/100 ancestors, ESS 43–98 | as stated | present in CM3_RESULTS | VERIFIED | transcription | transcription only |
| 5.6 | CM3 torus: d_vol 1.9917, d_weyl 1.9696, acceptance 0.0000, ~12M proposals | as stated | present in CM3_RESULTS | VERIFIED | transcription | transcription only |
| 5.7 | CM4: R̂ 5.40/3.15, drift −196σ…−413σ, Δ 0.097→0.067→0.064, d_weyl 1.45/1.82/1.97, 0.094 vs 0.097 | as stated | present in CM4 files | VERIFIED | transcription | transcription only |
| 5.8 | CM6: 542 moves, error 0, Hastings 1.0000, +1.30σ, acceptance 0.0042 vs 0.0014, S/E 0.0605, −340σ, 1.0909 = 12/11 | as stated | present in CM6_BLOCKMOVE_TESTS; 12/11 = 1.0909 recomputed | VERIFIED | transcription | transcription + arithmetic |
| 5.9 | CM5 design: 30,000 sweeps, seeds 701–703, 711 | as stated | present in PREREGISTRATION_CM5 | VERIFIED | transcription | transcription only |
| D6 | Domain 6 (entries 6.1–6.21): all multi-digit numbers (e.g. 3072/3072, 2897, 2.2550, 20,300,625, 74,038, 822,551, 0.457%, 47.20271630796516, 23.81552829367169, 1.3482, 47,975,628,800, −0.128±0.031, 5.31, 2,965 files, 606 vs 610) | as stated | every multi-digit number in 6.1–6.21 appears in millennium/STATE.md; nothing recomputed (underlying data not in bundle) | VERIFIED | transcription | automated transcription check (check7); confirms the Atlas copies STATE.md faithfully, NOT that the math is right |

## Scripts and outputs
check1 (BSD/Brocard/RAR/Elf counts), check2 (Elf validation), check3 (A/B, packets, covering, M20), check4–5 (calculator scores, Exp2 summaries, E2 exact max), check6 (OE2 reconstruction), check7 (Atlas transcription), check8 (ledger audit, spread rows, Exp2b table), check9 (OE2 sequential-ci), check10 (Brocard code sanity test). Outputs: out*.json, lmfdb_1320n1.json, observer_rerun/ (byte-identical reruns).
