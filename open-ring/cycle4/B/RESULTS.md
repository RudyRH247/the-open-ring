# Cycle 4 — Verifier B results
Blind duplicate; 2026-12-13 CT. Preregistration: PREREG.md. Scripts: check1.py (Brocard, R3, galaxies, elf, ledger hash, ledger_ab), check2.py (calculator, M20, Erdős, E2 exact max), check3.py (BSD via cypari2 in .venv, planted packets, BSD rows), check4.py/check5.py (Observer rerun comparison; reruns in observer/), check6.py/check7.py (theory_log sums, text presence). Outputs: check*_out.json.

Counts: VERIFIED 103, MISMATCH 4, UNCHECKABLE 26, NOT REPRODUCED 1 (total 134 rows). UNCHECKABLE rows are not counted as completed checks.

Observer design notes: the provided Exp 1/2/2b code reruns bit-identical to the bundled raw files (max abs diff 0). Exp 1 code matches its docstring (N=200, 4-regular, 30,000 steps, 24 seeds, 7 conditions, α=0.3, σ0=0.6). One design point: the gate's "prediction error" is pure noise z·σ_ij, independent of the actual phase difference, so pass/fail never depends on disagreement, while control moves toward noisy observations. Exp 2b's 0.9868 is the best of 4 revision variants against one repair baseline, a +0.010 margin. The OE2 β-correction code is not in the bundle.

| Claim | Claimed | Found | Verdict | Method |
|---|---|---|---|---|
| H1 bsd file sha (VL-0001) | b9eb84a0…7367 | b9eb84a0…7367 | VERIFIED | sha256sum |
| H2 witnesses.json sha (VL-0002/9/10/11) | cdb19c37…0c51 | cdb19c37…0c51 (standalone and zip copy identical) | VERIFIED | sha256sum |
| H3 galaxies.csv sha (VL-0004) | dd9fbc13…fe50 | dd9fbc13…fe50 (standalone and zip copy identical) | VERIFIED | sha256sum |
| H4 submission_v14.csv sha (VL-0005/7/21) | b6cddbed…50fc | b6cddbed…50fc | VERIFIED | sha256sum |
| H5 cycle2 packet sha (VL-0012) | 35192e61…de79 | 35192e61…de79 | VERIFIED | sha256sum |
| H6 cycle3 packet sha (VL-0020) | 4097829f…87e3 | 4097829f…87e3 | VERIFIED | sha256sum |
| H7 exp1_gate_vs_exchange.py sha (VL-0019) | 9724cf61…ec52 | 9724cf61…ec52 | VERIFIED | sha256sum |
| H8 LEDGER.md 0001–0016 at dispatch (VL-0023) | d01453f8…d363 | d01453f8…d363 when the prefix before '## VL-20261213-0017' is trailing-whitespace-stripped + one newline; raw byte prefix gives 2f53d3e7…37fc | VERIFIED | sha256 of reconstructed prefix (normalisation noted) |
| H9 millennium/STATE.md sha (VL-0006) | e1b7ba6f…5fe6 | f7fe60fc…5d3a | MISMATCH | sha256sum — bundle STATE.md is a different version from the one VL-0006 cites (M20-YM numbers themselves are present unchanged) |
| VL-0001a conductor | 1320 | 1320 | VERIFIED | cypari2 ellglobalred on ainvs [0,1,0,-77440,-8320480] |
| VL-0001b omega | 0.28619217239944555 | 0.28619217239944555 (2·/Re ω1/; LMFDB 0.286192172399445559…) | VERIFIED | cypari2 + LMFDB page |
| VL-0001c Tamagawa | 2 ({2:1,3:1,5:1,11:2}) | 2 ({2:1,3:1,5:1,11:2}); LMFDB 1·1·1·2 | VERIFIED | elllocalred[3] per bad prime |
| VL-0001d torsion | 2 | 2 (LMFDB Z/2Z) | VERIFIED | elltors |
| VL-0001e Sha | 16 | 16.0000 (LMFDB Sha_an 16 exact) | VERIFIED | L·tors²/(Ω·Reg·Tam) |
| VL-0001f analytic rank | 0 | 0 | VERIFIED | ellanalyticrank |
| VL-0001g leading L-value | 2.2895373791955644 | 2.2895373791955644 (LMFDB 2.28953737919556447…) | VERIFIED | ellanalyticrank[1] |
| VL-0001h regulator | 1.0 | 1 (rank 0) | VERIFIED | LMFDB / rank 0 |
| VL-0001i root number | +1 | +1 | VERIFIED | ellrootno(E) |
| VL-0001j label↔ainvs | 1320.n1 = [0,1,0,-77440,-8320480] | LMFDB 1320.n1 (Cremona 1320m5): y²=x³+x²−77440x−8320480 | VERIFIED | public LMFDB curve page |
| VL-0001k stored row | row matches recomputation | stored row 1320.n1: all fields equal recomputed values, verdict VERIFIED | VERIFIED | jsonl read + compare |
| VL-0002 Brocard rows 1–1000 | all verify, 0 failures, 10 distinct primes 1000000000010017…1000000000010203 | 0 failures; 10 primes; 1000000000010017…1000000000010203 | VERIFIED | own Wilson-route n! mod p, sympy isprime (deterministic <2^64), jacobi; ALL rows checked |
| VL-0009 Brocard 1001–4000 | 0 failures, 11 primes …10017…10293 | 0 failures, 11 primes, …10017…10293 | VERIFIED | as above |
| VL-0010 Brocard 4001–7000 | 0 failures, 13 primes …10017…10497 | 0 failures, 13 primes, …10017…10497 | VERIFIED | as above |
| VL-0011 Brocard 7001–10000 + complete | 0 failures, 10 primes …10017…10203; 10,000/10,000 | 0 failures, 10 primes, …10017…10203; 10,000/10,000 verify; n contiguous 10^15+1…10^15+10000; all p prime and > 10^15+10000; 13 distinct primes overall | VERIFIED | as above; negative control: fixed p over all n gives jacobi +1 5,108 / −1 4,892, so the check discriminates |
| Brocard row count (VL-0002 provenance) | 10,000 | 10,000 | VERIFIED | len(json) |
| X2 | witnesses.json contains 9,998 rows | 10,000 rows | MISMATCH | len(json) |
| VL-0003 period | 17,325 | 17,325 | VERIFIED | lcm |
| VL-0003 covered residues | 11,625 | 11,625 | VERIFIED | exact enumeration |
| VL-0003 fraction | 155/231 ≈ 0.670996 | 155/231 = 0.670996 | VERIFIED | Fraction |
| VL-0003 smallest uncovered | 4 | 4 | VERIFIED | scan |
| VL-0004 count | 141 galaxies | 141 rows | VERIFIED | csv |
| VL-0004 RAR beats baryons | 137/141 | 137/141 (losers NGC4088, NGC6195, UGC06614, UGC11557) | VERIFIED | strict < |
| VL-0004 median rar | 0.080755 | 0.0807546 → 0.080755 | VERIFIED | median (71st) |
| VL-0004 median baryons | 0.484675 | 0.4846750 → 0.484675 | VERIFIED | median |
| VL-0005 instructions first 100 | 12,790 | 12,790 | VERIFIED | own csv+json parse |
| VL-0005 additive | 8,471 | 8,471 | VERIFIED | count + and − |
| VL-0005 fraction | 0.662314 | 0.662314 | VERIFIED |  |
| VL-0005 op counts | +4,352 −4,119 *4,029 /290 | +4,352 −4,119 *4,029 /290; ops ASCII | VERIFIED |  |
| VL-0006 recomputed n_req | 5,577.8/22,311.2; 924.8/3,699.2; 80.0/320.0 | identical | VERIFIED | 20×(ratio/tier)², tiers 1.0/0.5 |
| VL-0006 claimed n_req in rounding interval | 5,585/22,340; 927/3,705; 81/322 | all 6 inside [20(r−0.05)², ⌈20(r+0.05)²⌉]; implied ratios 16.711/16.711, 6.808/6.805, 2.012/2.006 | VERIFIED | inversion |
| VL-0006 source values in STATE.md | ratios 16.7/6.8/2.0 and table | present verbatim in bundle STATE.md M20-YM | VERIFIED | text match (see H9 for hash mismatch) |
| VL-0007 programs | 1,000 | 1,000 | VERIFIED | parse |
| VL-0007 total v14 | 124,493 | 124,493 | VERIFIED | sum of lengths |
| VL-0007 min/max | 2 / 265 | 2 / 265 | VERIFIED |  |
| VL-0007 parse failures | 0 | 0 | VERIFIED |  |
| v14 validity (extra) | checker OK, 1,000 puzzles, 0 invalid (Atlas D4) | 1,000/1,000 valid vs /workspace/uploads/z2/puzzles.csv | VERIFIED | own validator (regs, defined sources, exact div, a>b for −, 1..value_limit, all targets produced) |
| v13 total (Atlas 1.3 checker value) | 124,541 | 124,541 | VERIFIED | sum of lengths |
| X1 | submission_v13.csv totals 124,514 | 124,541 | MISMATCH | sum of lengths |
| Atlas 1.3 VL-007 planted Δ | 124,444 vs 124,541, Δ97 | 124,541−124,444 = 97 | VERIFIED | arithmetic on recomputed total |
| v13 min/max / validity (extra) | — | 1,000 programs, min 2, max 265, 1,000/1,000 valid; v13→v14: 41 programs shortened, total −48 | VERIFIED | as above |
| v13 first 100 (extra, not claimed) | — | 12,791 instr; +4,353 −4,119 *4,029 /290; additive 8,472 | VERIFIED | for reference only |
| VL-0021 v14 rows 101–200 instructions | 12,833 | 12,833 | VERIFIED | rows scored_0101–0200 |
| VL-0021 op counts | +4,405 −4,018 *4,101 /309 | identical | VERIFIED |  |
| VL-0021 additive / fraction | 8,423 / 0.656355 | 8,423 / 0.656355 | VERIFIED |  |
| VL-0008 calculator | 98.21 (baseline 75.0) | 98.21 / 75.0 | VERIFIED | ring.py score_prediction([6,0,14,7],[7,0,14,7]) |
| VL-0008 pairs/adoptions/contributors | 7/7 agreed, 14/14 adoptions | no contributor reports in bundle | UNCHECKABLE | source absent |
| VL-0012 packet size | 24 claims | 24 | VERIFIED | json |
| VL-0012 false IDs | 9 false: 2,3,4,5,6,9,16,20,22 | 9 false: 2,3,4,5,6,9,16,20,22 (true values 5, 18.6, 279, 57, 4, +1, 12, 0.85, 5) | VERIFIED | own recomputation of all 24 |
| VL-0012 caught by both blind | 9/9 both, 0 false alarms | no contributor reports in bundle | UNCHECKABLE | source absent |
| VL-0020 packet size | 24 | 24 | VERIFIED | json |
| VL-0020 false IDs | 9 false: 9,10,12,13,14,19,20,21,22 | 9 false: 9,10,12,13,14,19,20,21,22 | VERIFIED | own recomputation of all 24 |
| VL-0020 caught by both | 9/9 both | no contributor reports in bundle | UNCHECKABLE | source absent |
| ring.py / VL-0016 / VL-0024 '9/9 planted errors caught' | 9/9 | each packet does contain exactly 9 planted errors; that they were caught cannot be checked | UNCHECKABLE | packet half verified above; catch half has no source |
| VL-0013 reciprocal sum | 4864/4725 ≈ 1.029418 | 4864/4725 = 1.029418 | VERIFIED | Fraction |
| VL-0013 bound | 3∩5 overlap 315, excess 139, coverage ≤ 4549/4725 → UNSAT | 315, 139, 4549; bound implies no covering | VERIFIED | arithmetic + argument (mod-3 and mod-5 classes always meet in 1/15) |
| VL-0013 search node counts | 19 / 133,929 nodes | not reproducible from bundle | UNCHECKABLE | solver logs absent |
| VL-0014 reciprocal sum | 15658/15015 ≈ 1.042824 | identical | VERIFIED | Fraction |
| VL-0014 prime-uncovered | 5,760 | 5,760 | VERIFIED | enumeration, prime residues WLOG 0 by CRT translation |
| VL-0014 exact max coverage | 11,094/15,015 | 11,094 (composite classes add exactly 1,839) | VERIFIED | exhaustive over useful composite residues (8·12·20·24·24 combos) |
| VL-0014 composites cover ≤ 1,968 | ≤ 1,968 | true as a bound; the exact maximum is 1,839 | VERIFIED | exhaustive (bound not tight; its derivation not reproduced) |
| VL-0014 1,535,625 combos / ≤12,240 bound | — | method details not reproducible | UNCHECKABLE | logs absent |
| VL-0017 reciprocal sum | 58229/51975 ≈ 1.12033 | 58229/51975 = 1.120327 | VERIFIED | Fraction |
| VL-0017 UNSAT | no covering | no covering: E3 = E1 ∪ {11}; 11 is coprime to 4725 and covers ≤ 1/11 of the ≥176/4725 E1 holes | VERIFIED | CRT argument on top of VL-0013 bound |
| VL-0017 coverage ≤ 49,526 (≥2,449 uncovered) | ≤ 49,526 | my argument gives only ≤ 50,215; tighter mod-3 proof not attempted | UNCHECKABLE | not derived |
| VL-0017 heuristic best 41,575 | 41,575 | no heuristic output in bundle | UNCHECKABLE | source absent |
| VL-0018 reciprocal sum | 793937/675675 ≈ 1.17503 | 793937/675675 = 1.175028 | VERIFIED | Fraction |
| VL-0018 core bound | class sizes 4759, overlap 315, ≤ 4444/4725 | 4759, 4444 | VERIFIED | arithmetic |
| VL-0018 UNSAT via CRT | 11/13 cannot repair core holes | holds: 11,13 classes cover ≤ 23/143 of each hole's lifts | VERIFIED | CRT argument |
| VL-0018 SAT stats / heuristic 540,075 | — | logs absent | UNCHECKABLE | source absent |
| VL-0015/0019 control | R 0.9527, component 0.0690 | 0.9527 / 0.0690 | VERIFIED | rerun of provided Exp 1 code (bit-identical to exp1_raw.json) |
| VL-0019 δ=0.1 β=0 | R 0.6563, comp 0.2700 | 0.6563 / 0.2700 | VERIFIED | Exp 1 rerun (ci=2) |
| VL-0015/0019 δ=0.4 β=0 | R 0.7255, comp 0.4140 | 0.7255 / 0.4140 | VERIFIED | Exp 1 rerun (ci=4) |
| VL-0015 seed rule / ci assignment | default_rng(1000003·seed+101·ci+7); control 0, δ0.1 2, δ0.4 4 | matches code and condition order | VERIFIED | code read |
| VL-0015/0019 β>0 rows (0.5890…0.7165, comp to 0.4606), sequential-stream 0.8452 | as stated | no OE2 (β) code in bundle | UNCHECKABLE | source absent |
| VL-0016 calculator | 98.81 (baseline 77.38) | 98.81 / 77.38 | VERIFIED | ring.py |
| VL-0024 calculator | 96.43 (baseline 73.81) | 96.43 / 73.81 | VERIFIED | ring.py |
| VL-0016/0024 cycle counts (pairs, adoptions, 21/21) | as stated | no contributor reports | UNCHECKABLE | source absent |
| VL-0022 Witness prototype 25/27 | 25 of 27 | prototype artifacts (BRIEFS.md, RESULTS.md, LOOP_RECORD.md) not in bundle | UNCHECKABLE | source absent |
| VL-0023 ledger audit | 16 claims, 0 gaps/dups, 0 missing fields, 16/16 checked | 16, sequence 0001–0016 complete, 0 dups, 0 missing of the 6 fields, 16/16 checked | VERIFIED | own parse of prefix |
| A1.1 tasks/truth | 20 tasks, 11 true / 9 false, 40 runs | 20, 11/9, 40 | VERIFIED | results.json rows |
| A1.1 verdicts / false endorsements | 20/20 both, 0 vs 0 | 20/20, 0/0 | VERIFIED | per-row recompute |
| A1.1 wall time | 802 s vs 1,721 s (2.15×) | 802 / 1,721; 2.146 | VERIFIED | per-row sum |
| A1.1 median paired ratio | 1.33× (+33%) | 1.3326 | VERIFIED | per-task ratios |
| A1.1 tool calls | 86 vs 127 (+48%) | 86 / 127 (+47.7%) | VERIFIED | per-row sum |
| A1.1 B slower | 17/20 tasks | 18/20 (B faster only on task09 247→65 s and task15 39→38 s) | MISMATCH | per-task compare |
| A1.1 outlier | 823 s vs 66 s; ratio ex-outlier 1.22× | task10 A 66 / B 823; 1.2201 | VERIFIED |  |
| A1.1 calibration | 53.25 vs baseline 50.5 | 53.25 (MAE 0.4675 from p_registered); baseline 50.5 = base-rate 0.55 predictor | VERIFIED | 100·(1−MAE) |
| A1.1 ex-ante p mostly 35–55% | mostly 35–55% | 19/20 in 35–55, one at 15 | VERIFIED |  |
| A1.3 score | 93.33 vs 64.44 | 93.33 / 64.44 | VERIFIED | ring.py([6,2,0],[5,2,0]) |
| A1.5 BSD stream 12,383 rows | 12,383 | bundle bsd file has 6,195 rows (all VERIFIED); census file absent | UNCHECKABLE | source incomplete |
| A1.7 Witness prototype 0.519 / 93.40 | as stated | numbers appear in witness docs; no raw data | UNCHECKABLE | transcription only |
| A1.9 scores 98.21/98.81/96.43 | as stated | reproduced (see VL rows) | VERIFIED | ring.py |
| A1.10 Witness Table sim (12/12, 2.08, +1.00, −0.42, 80.91) | as stated | primary records absent (Atlas says so itself) | UNCHECKABLE | source absent |
| A2.1 control R | 0.953 (sd 0.006) | 0.9527 (sd 0.0057 sample / 0.0056 pop.) | VERIFIED | Exp 1 rerun |
| A2.1 best gate in band | δ=0.8, R 0.789, margin −0.164 | δ=0.8, 0.7886, −0.1641 | VERIFIED | Exp 1 rerun |
| A2.1 δ=1.6 | 0.821 | 0.8206 | VERIFIED |  |
| A2.1 calculator | 49.98 < 50 FALSIFIED (baseline 78.27) | 49.98 / 78.27 | VERIFIED | ring.py on summary predictions vs rerun means |
| A2.1 reach R≥0.9 | δ=0.05 2/24, control 24/24 | 2/24, 24/24 | VERIFIED |  |
| A2.1 component | control 0.069, δ0.4 0.414, δ1.6 0.650 | 0.0690, 0.4140, 0.6504 | VERIFIED |  |
| A2.1 'independent recomputation max dev 3.4e-08' | 3.4e-08 | my rerun deviates 0 from exp1_raw.json; their recompute log absent | UNCHECKABLE | source absent |
| Exp 2 rerun | exp2_summary.json / EXP2_RESULTS (repair 0.978, merge 0.887, gate 0.916) | bit-identical raw (max diff 0 over 144 runs); repair 0.9783, merge 0.8874, gate_0 0.9162 | VERIFIED | rerun provided code, seeds 0–23 |
| Exp 2b fidelity | provenance 0.9868 > repair 0.9769 | 0.9868 / 0.9769; raw bit-identical (144 runs) | VERIFIED | rerun provided code |
| Exp 2b table | revisions 886/894/746/783/454; dropped 0.136/0.133/0.150/0.159/0.188; burden 5.1/5.1/3.9/3.9/2.3 | identical to stated rounding | VERIFIED | rerun |
| A2.2 0.7165 / 0.4606 / A2.3 0.8452 | as stated | no β code | UNCHECKABLE | source absent |
| A4 ctx gap | 2,135 = 124,493 − 122,358 | 2,135 | VERIFIED | arithmetic (122,358 itself is a leaderboard snapshot, uncheckable) |
| A4 ctx adopted set 125,103 | 125,103 | theory_log idx4 actual sum 125,103 (consistent; underlying file not in bundle) | UNCHECKABLE | no submission file for 125,103 in bundle |
| A4.1 adopted worst-150 total | 33,135 | 33,135 (theory_log idx3 actual sum) | VERIFIED | sum |
| A4.1 engine totals 204,539/181,969, ratios 4.80/2.73 | as stated | text only in theory_log notes | UNCHECKABLE | no per-puzzle engine data |
| A4.4 champion top-50 / v2 / ratio | 12,348; 35,809; 2.900× | 12,348; 35,809; 2.8999→2.900 | VERIFIED | theory_log idx6/7 arrays |
| A4.4 calculator | 42.16 FALSIFIED | 42.16 | VERIFIED | ring.py on idx7 arrays |
| A4.4 phase 4 40,320 / median 3.25× | as stated | no per-puzzle phase-4 array | UNCHECKABLE | transcription only |
| A4.5 score | 0.0, 0 completions | actual array empty → 0.0 by registered rule | VERIFIED | theory_log idx8 |
| A4.6 score / slope / doublings | 60.34; ~1.04%/doubling; ~85 doublings | 60.34 (11 completed ids); 1.04% linear (1.05% geometric); 85.1 | VERIFIED | ring.py by id; arithmetic from 2.535→2.4313 |
| A4.7 / A4.8 scores | 94.09 / 91.13 | 94.09 / 91.13 | VERIFIED | ring.py idx10/11 |
| A4.9 score / baseline | 71.47 / 75.92 | 71.47 / 75.92 | VERIFIED | ring.py idx12 |
| A4.6–4.9 band ratios (2.4313, 2.2986/2.7377/2.5028, 2.217/2.8793/2.4531, 3.80/8.43/7.95), coverage 43.41/22.77/27.16/7.76, hub rank 249–558 | as stated | present in elf docs; band champion splits not recomputed | UNCHECKABLE | transcription only |
| Domain 5 changemind numbers (CM1–CM6) | as stated | 45/48 strings found in changemind docs; WL-A '46.8M', '5M', '33 of 260' not found in bundle; no raw chains | UNCHECKABLE | no raw data |
| Domain 6 Millennium numbers | as stated | 59/59 found in STATE.md text; no raw data | UNCHECKABLE | no raw data |
| Spread 22,400 carriers | 22,400 | no batch logs | UNCHECKABLE | source absent |
| Spread 12,383 micro-tasks | 12,383 | no batch logs | UNCHECKABLE | source absent |
| Spread internal arithmetic | 825 batches × 15-carrier shape | 825×15 = 12,375; neither 22,400 nor 12,383 follows from the stated shape | NOT REPRODUCED | arithmetic (earlier batch shapes may have differed; not documented) |
| Spread 3 mismatches | 1440.h1, 1602.c1, 1602.c2; Sha 1 either way | all 3 rows exist; stored Sha 1, verdict VERIFIED; the carrier-side mismatch itself is not on file | UNCHECKABLE | stored-row half consistent; event unverifiable |
| Spread notable Sha | 1320.n1 16, n2 4, n3 16 | 16 / 4 / 16 in stored rows | VERIFIED | jsonl |
| Spread anchors exist | 1320.n5, 1714.b1 | both rows present | VERIFIED | jsonl |
