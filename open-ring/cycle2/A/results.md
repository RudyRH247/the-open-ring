# Cycle 2 — Producer A results (Q-02, Q-03)
Run 2026-12-13 (America/Chicago). Labels: VERIFIED = recomputed by me this run; LEAD = observed, not established; SPECULATION = no evidence. Files are all in this folder.

## Q-02 — SPARC RAR  → **NOT REPRODUCED** (on the preregistered primary cut)
Data: astroweb.cwru.edu/SPARC — SPARC_Lelli2016c.mrt (175 galaxies) + Rotmod_LTG.zip (175 files, all matched). Fetched this run.
prereg.md was written before any residual was computed (I had looked only at galaxy counts per cut).
Method: Υdisk=0.5, Υbul=0.7, g_bar=(Vgas|Vgas|+Υd Vdisk|Vdisk|+Υb Vbul|Vbul|)/R, g_obs=V²/R, g†=1.2e-10, RAR g=g_bar/(1−exp(−√(g_bar/g†))); per-galaxy median |log10 residual|, RAR vs Newtonian (g_bar); count = RAR strictly lower; overall = median across galaxies. Point filter: R>0,V>0,g_bar>0 only. Script q02_rar.py, output q02_output.txt, per-galaxy values q02_primary_per_galaxy.json.

**PRIMARY (Q<3 & Inc>=30°; VERIFIED):** n=153 | RAR better in **145** | median RAR err **0.091067** dex | median Newtonian err **0.469085** dex.
Claim: 137 of ~141 | 0.080755 | 0.484675.
- count 145 vs 137: off by +8 (limit ±3) → FAIL
- RAR median 0.091067 vs 0.080755: +12.8% (limit 10%) → FAIL
- Newtonian median 0.469085 vs 0.484675: −3.2% → pass
- Verdict: NOT REPRODUCED. (Direction of the claim — RAR wins in the large majority of galaxies — is reproduced; the numbers are not.) The 8 galaxies where RAR is NOT better: CamB, KK98-251, NGC4068, NGC4088, NGC6195, UGC07577, UGC08837, UGC11557.
- I could not find a justified galaxy-level cut that gives 141. The standard cut gives 153 (= McGaugh+2016's sample size). Cut-dependent: yes, strongly.

**SECONDARY grid (exploratory; all 40 rows reported; 4 of 40 pass the rule; NOT used for the verdict).** Columns: Q<=, Inc>=, errV/V cut, min points | n, count, med RAR, med Newt. Full table: q02_output.txt / q02_grid.json.
Selected rows (verbatim):
| Q<= | Inc>= | errcut | minpts | n | count | med RAR | med Newt | rule |
|2|30|0|1|153|145|0.091067|0.469085|NOT|
|2|35|0|1|144|137|0.088677|0.462354|passes rule|
|2|35|0.1|1|139|135|0.081414|0.479875|passes rule|
|3|35|0.1|1|147|139|0.087791|0.479629|passes rule|
|3|40|0.1|1|**141**|134|0.088067|0.479629|passes rule (n=141 hit)|
|3|30|0.1|1|155|146|0.088067|**0.484675**|NOT (count 146)|
Caveats (important): 4 of the 40 grid rows pass the rule and I tried 40 cuts, so passing rows are expected by chance and are POST HOC — I treat them as leads, not reproduction. Note the 141-galaxy hit (Q<=3, Inc>=40, errV/V<0.1) has count 134, RAR 0.088067 (+9.05%), Newt 0.479629 (−1.0%), so it barely passes only because the rule's tolerances are loose.
**LEAD (exploratory, q02_explore.py):** the Newtonian median under Q<=3, Inc>=30°, errV/V<0.1 (n=155) is 0.484675, equal to the claimed 0.484675 to 7 digits (ratio 1.00000009). Under that cut the RAR median is 0.088067 (+9.05%) and the count 146 (claim 137, +9). So the claim's Newtonian number looks derived from that sample, but its RAR median and count do not match under any cut I tried. Pooled-point medians for that cut: RAR 0.08134, Newt 0.43234 (not the claim's definition). I did not tune anything to hit 0.080755.

## Q-03 — Erdős #7 covering maxima  (both VERIFIED optimal; neither is a full covering)
Method: (a) full CP-SAT model on Z_L (q03_cpsat.py); (b) CRT-reduced exact model solved by CP-SAT to OPTIMAL (q03_reduced.py); (c) brute-force recomputation of the coverage of the certificate on all of Z_L (q03_verify.py); (d) reduction formula test + exhaustive enumeration (q03_check_reduction.py).
Symmetry used: translation x→x+t is a symmetry; since 3,5,7 are pairwise coprime I fix r3=r5=r7=0 (WLOG).
CRT reductions (stated):
- S5: L=51975=4725·11, gcd=1; only modulus 33 involves 11. Every other modulus divides 4725. For F on Z_4725 (the 10 other moduli) with U uncovered cells and U_α those with x≡α (mod 3), and r33≡α (mod 3), r33≡δ (mod 11): #uncovered = 11U − U_α. I minimise this for each α∈{0,1,2}.
- S6: L=45045=315·143; moduli 11,13,33,39 involve 11/13; the other 7 divide 315. For cells x on Z_315 with t=x mod 3: #uncovered = Σ over F-uncovered x of (11−d_t)(13−e_t), d_t=1+[α33=t], e_t=1+[α39=t] (taking δ33≠δ11, ε39≠ε13, WLOG since equality only reduces coverage). Minimise over 9 (α33,α39).
Reduction formulas matched direct coverage in 400/400 random assignments (0 mismatches).

### S5 = {3,5,7,9,15,21,25,27,33,35,45}, L=51975
**Max covered = 41120 / 51975 (uncovered 10855, 79.12%). NOT a full covering. Optimality PROVEN** (reduced CP-SAT: α33=0 → min 11440 OPTIMAL; α33=1 → 10855 OPTIMAL; α33=2 → 10855 OPTIMAL; bounds equal objective). Brute-force coverage of certificate = 41120.
Certificate (x ≡ r mod m): m:r = 3:0, 5:0, 7:0, 9:8, 15:7, 21:13, 25:4, 27:14, 33:22, 35:1, 45:2.
A second, different optimal assignment found independently by the full CP-SAT model also brute-force verifies at 41120: 3:0,5:0,7:0,9:7,15:14,21:2,25:23,27:19,33:32,35:1,45:22.
Full unreduced CP-SAT (840 s, with competing load on the machine) did NOT prove optimality on its own: best 41120, upper bound 42228 (pair [41120, 42228]). The proof rests on the reduction; it is consistent with the full model's best (same value 41120), but the reduction proof was not independently re-derived by exhaustive search for S5 (3×10⁹ assignments; I did not run it).

### S6 = {3,5,7,9,11,13,15,21,33,35,39}, L=45045
**Max covered = 35457 / 45045 (uncovered 9588, 78.71%). NOT a full covering. Optimality PROVEN** by (i) reduced CP-SAT OPTIMAL for all 9 (α33,α39) (best 9588 at (1,2) and (2,1); others 9594, 10008, 10100, 10560) and (ii) an independent exhaustive enumeration with no solver: all 99,225 assignments of r9,r15,r21,r35 × 9 α-combos → min uncovered 9588 (agrees). Brute-force coverage of certificate over all 45045 integers = 35457.
Certificate: 3:0, 5:0, 7:0, 9:7, 11:1, 13:1, 15:8, 21:20, 33:22, 35:1, 39:26.

### Mismatch / honesty notes
- Full-model CP-SAT for S5 failed to close the gap by itself ([41120, 42228] after 840 s). Reported as such; the exact value relies on the CRT reduction.
- I did not read any file outside cycle2/A (the box had other processes from another producer running concurrently; they slowed my full S5 run).
