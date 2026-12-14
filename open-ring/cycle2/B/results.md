# Producer B results (cycle 2) — written 2026-12-13 ~18:25 CST (America/Chicago)
Blind: I read nothing else under /workspace/open-ring/. All files in this folder. Labels: VERIFIED = recomputed by me with code in this folder; LEAD = suggestive, not established.

## Q-02 SPARC RAR  — VERDICT (preregistered PRIMARY cut): NOT REPRODUCED
Data: Rotmod_LTG.zip (175 files) + SPARC_Lelli2016c.mrt from astroweb.cwru.edu/SPARC (sha256 in data_sha256.txt). Code: load.py, q02.py. Method/cuts fixed in prereg.md before any residual was computed.
Claim: 137 of 141 galaxies, medians 0.080755 (RAR) vs 0.484675 (Newton) dex.

PRIMARY cut (Q<3, Inc>=30, >=5 valid points): **N=149** (not 141; my prereg guessed ~153 before the >=5-point filter, actual after it is 149), **count RAR lower = 141 of 149** (claim 137; window 134..140 -> 141 is OUTSIDE by 1), **median RAR err = 0.089078** (claim 0.080755, +10.3% -> just OUTSIDE the 10% band), **median Newton err = 0.462728** (claim 0.484675, -4.5%, inside). Verdict NOT REPRODUCED (two criteria fail narrowly; sample is 149 not ~141).
Galaxies where RAR is NOT lower (8): CamB, KK98-251, NGC4068, NGC4088, NGC6195, UGC07577, UGC08837, UGC11557.

All cuts tried (nothing dropped). "N~141" criterion operationalised in code as |N-141|<=10 (this tolerance was NOT written in prereg.md; disclosed here). Percentages are my value / claim - 1.
| cut | N | count RAR lower | med RAR | med Newton | RAR vs claim | Newt vs claim | verdict |
|---|---|---|---|---|---|---|---|
| PRIMARY Q<3, i>=30, >=5 pts | 149 | 141 | 0.089078 | 0.462728 | +10.3% | -4.5% | NOT REPRODUCED |
| S1 Q<3, i>=30, >=1 pt | 153 | 145 | 0.091067 | 0.469085 | +12.8% | -3.2% | NOT REPRODUCED |
| S2 Q<3, i>=30, errV/V<0.1, >=5 pts | 132 | 129 | 0.082582 | 0.479752 | +2.3% | -1.0% | NOT REPRODUCED (count 129, N=132) |
| S3 all 175 | 175 | 158 | 0.104308 | 0.476378 | +29.2% | -1.7% | NOT REPRODUCED |
| S4 "C141a": all Q, any i, errV/V<0.1, >=5 pts | 141 | 137 | 0.087791 | 0.485269 | +8.7% | +0.1% | passes all criteria (post-hoc cut) |
| S5 "C141b": all Q, i>=40, errV/V<0.1, >=1 pt | 141 | 134 | 0.088067 | 0.479629 | +9.1% | -1.0% | passes all criteria (post-hoc cut) |
| S6 Q<3, i>=40, >=1 pt | 138 | 131 | 0.090073 | 0.462354 | +11.5% | -4.6% | NOT REPRODUCED |
| S7 Q<3, i>=45, >=1 pt | 128 | 122 | 0.087201 | 0.457845 | +8.0% | -5.5% | NOT REPRODUCED (N=128) |
Pooled all-point medians (non-headline) are ~0.078-0.094 (RAR), ~0.43-0.45 (Newton); in q02_results.json.

Reading:
- LEAD (not verified reproduction): S4 gives N=141 and count=137 exactly, medians within 9% / 0.1%. But C141a/C141b were found by scanning a grid of ~80 cuts for N=141 (2 hits); they are unnatural, tuned to the claim's N, and I cannot tie them to the original selection. Count 137 at S4 is one more coincidence than N alone, but with 80 cuts x 2 hits it is weak evidence.
- Robust (VERIFIED) across every cut: RAR beats Newton in 90-95% of galaxies (122/128 to 158/175), medians of the per-galaxy RAR error are 0.082-0.104 dex and Newtonian 0.46-0.49 dex. The qualitative claim holds; the exact 137/141 and 0.080755 are cut-dependent and not reproduced under the standard cut. The RAR median is systematically ~+8..+13% above 0.080755 under all natural cuts.
- Caveat: Y/inclination/distance not refit, g_dagger=1.2e-10 fixed; point-validity R>0,V>0,g_bar>0 as in prereg.

## Q-03 Erdős #7 covering maxima (one residue class per odd modulus; maximise covered integers mod L)
### S5 = {3,5,7,9,15,21,25,27,33,35,45}, L = 51975 : exact max = **41120 / 51975** (79.12%), NOT a full covering (10855 uncovered). Optimality: VERIFIED (exhaustive, see below).
Certificate (residues, same order as moduli) [3,5,7,9,15,21,25,27,33,35,45] -> [0,0,0,1,2,2,3,7,11,1,4]; brute force over all 51975 integers (numpy) = 41120 covered. (CP-SAT found other optimal certificates, e.g. [2,1,0,6,4,10,0,0,22,2,3] -> brute 41120.)
Proof of optimality (CRT reduction + exhaustive search, s5_exact.c, ~20 s, gcc):
1. Z_51975 = Z_27 x Z_25 x Z_7 x Z_11. Only modulus 33 involves 11, via (u mod 3, z). So covered = 51975 - 11|U0| + |U0 ∩ {u%3 = s}| where U0 is the set of points in Z_4725 not covered by the other 10 moduli and s = a33 mod 3 (a33 mod 11 is free).
2. Translations t mod 3,5,7 are independent (CRT) and the objective is translation-invariant, so fix a3=a5=a7=0 (symmetry break, only 3 fixes, nothing else assumed).
3. Moduli 3,9,5,7,15,21,35,45 depend only on cell (x%9, x%5, x%7); 27 and 25 are optimised exactly given the rest (only a27%9 and a25%5 matter).
4. Enumerate all 9*15*21*35*45*3 = 13,395,375 combos x 45 (c9,d5): max = 41120 (12,960 combos attain it under the symmetry fix). Validation: the 'check' mode compares the reduced optimiser with a direct Z_4725 formula maximised over ALL 27x25 residues for 40 random cases (0 mismatches); 'eval' mode and numpy brute force agree with 41120 on the certificate; q03_S5_reduced.py checked the reduction formula vs full brute force on 20 random assignments.
Independent solver status (VERIFIED as negative result): CP-SAT (OR-Tools 9.15) full model, 4 workers, 900 s: found 41120 within seconds but could NOT prove it: best bound pair [41120, 50304]. CP-SAT on the CRT-reduced model, 900 s: [41120, 48245]. So CP-SAT alone does NOT prove optimality for S5; the proof is the exhaustive search above (my own code, a single implementation; the CP-SAT lower bound 41120 agrees with it).

### S6 = {3,5,7,9,11,13,15,21,33,35,39}, L = 45045 : exact max = **35457 / 45045** (78.71%), NOT a full covering (9588 uncovered). Optimality: VERIFIED by CP-SAT status OPTIMAL (4.1 s, 4 workers) with a stated symmetry break; no second independent exhaustive proof.
Certificate [3,5,7,9,11,13,15,21,33,35,39] -> [2,0,0,0,0,0,7,13,3,1,1]; numpy brute force over all 45045 integers = 35457 covered.
Symmetry break used: translation x->x+t is a bijection of Z_L; the CRT components t mod 9, 5, 7, 11, 13 are independent, and moduli 9,5,7,11,13 hold the full prime power of 3,5,7,11,13, so a9=a5=a7=a11=a13=0 (implemented as fixing, for each prime, the residue mod the largest power of it in the largest-power modulus found first, i.e. a9=0 mod 9, a5=0, a7=0, a11=0, a13=0 -- see q03.py). Sanity run without any symmetry fix (3 workers, 400 s): also found 35457 but only reached bound pair [35457, 44845] (not closed).
Both S5 and S6 are far from covering (coverage ~79%); neither can be a full covering since a covering requires 100% (the maxima are < L).

## Files
prereg.md, load.py, q02.py, q02_results.json, q02_primary_per_galaxy.json, data_sha256.txt, q03.py (+logs q03_S5.log, q03_S6.log, q03_S6_nofix.log, jsons), q03_S5_reduced.py(+log), s5_exact.c (+ s5_exact.out), data/ (downloaded SPARC files).
