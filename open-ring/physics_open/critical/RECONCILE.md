# RECONCILE.md - physics_open/critical (DRAFT, written 2026-12-14 CST; nothing pushed, ledger untouched)

Label key: **[V]** verified = A, B(v2) and the original code agree on the raw files; **[lead]** = not prespecified / post hoc / not independently reproduced; **[unverified]** = could not be checked.

## 0. Headline (read this first)

1. **[V] The production run finished and was analysed automatically on 2026-12-04, but REPORT.md was never updated.** REPORT.md is still the 2026-11-28 interim (L<=64) CHECKPOINT; results/analysis.json (commit 73350d1, 2026-12-04 18:41 MST = 19:41 CST; "finalized" 18:56 MST per finalize.log) is the final analysis of the Monte-Carlo (MC) prereg. HANDOFF step 3 (evaluate the criteria and fill REPORT) was not done.
2. **[V] MC headline (E1, Weber-Minnhagen on the Z5 finite-twist helicity), q=5: beta_c1 = 1.05820 +/- 0.00082 (stat 0.00072, sys 0.00040); original code 1.05820 +/- 0.00076; B(v2) 1.05817 +/- 0.00078.** Prereg H2 verdict: **inconclusive** - the value is 3.2 sigma_tot above Chen et al. 2022 (group B, 1.0556) and 9.4 sigma_tot above group A (1.0505), so neither "favours" clause is met (sigma_tot <= 0.0015 is met, so the verdict is decisive-quality but null).
3. **[V] Control failures the REPORT does not yet state:** (a) **C0.4 FAILS**: XY control E1 = 1.1150 vs 1.11996, deviation -0.0050 (prereg tolerance 0.0015; 0.63 sigma_tot of the control itself, whose sigma_tot is 0.0079). (b) **C0.3a FAILS**: Ising Z_ap/Z_p crossings deviate from exact 0.440687 by +0.0046 (L=48) and +0.0065 (L=64) (prereg: all L>=16 within 0.002). C0.3b (chi/L^(7/4) flat within 3%) passes by the literal max/min spread (2.7%). (c) **TN validation V4 free-energy clause FAILS**: max |ln(lambda)(chi=96) - ln(lambda)(chi=64)| = 5.3e-7 vs the required 1e-8; the pytest test_q5_free_energy_chi_converged also fails (1.0e-6).
4. **[V] H1 (nature of the upper transition): inconclusive by the literal rules.** BKT-supported needs Upsilon_5 strictly decreasing with L for L>=32 at beta=1.040 and 1.045 AND Upsilon(L=256) < 0.5 Upsilon(L=32) at 1.040; observed Upsilon(256)/Upsilon(32) = 0.883, neither sequence strictly decreasing (values below), so BKT-supported fails. Non-BKT clause 1 (constant within errors for L>=64 at 1.040) is rejected (chi2 = 22.2/4 dof, Q = 0.00018; the Q>=0.05 threshold is my operationalisation, [lead]). Clause 2 is moot (min E1 chi2/dof = 0.26 < 3). The Baek-Minnhagen diagnostic (infinitesimal-twist helicity at beta=1.00 nonzero and L-independent, L=16..64) is **not reproduced**: Upsilon_inf = 0.566, 0.510, 0.444 at L = 16, 32, 64 (decreasing 22%); [unverified by recompute] - diag_h1.json stores only summaries, no raw.
5. **[V] TN (VUMPS) verdict: inconclusive.** results/tn/q5_analysis.json is byte-identical to the interim chi<=64 file although q5.jsonl now has chi = 16..96 for all 11 betas; q8_analysis.json is an empty stub although q8.jsonl is complete to chi=96. Recomputed (A, B agree): q5 central (T1, X1, 4 pairs) = 1.0796 +/- 0.035 stat, sys 0.413 -> sigma_tot 0.41; the 15 variants span 0.77-1.49. That is nowhere near sigma_tot <= 2e-3. **The q=5 TN number must not be quoted** (V4 fails).
6. **[V] A mismatch in my own work, reported openly:** the first run of recompute B (B v1) gave E1 beta_c = 1.05787 +/- 0.00140 and verdict **"favours group B"** - a false positive caused by a coarse C scan (step 0.5 + parabola) on a sharply peaked chi2(C) (width ~0.3). A and the original code were right (cross-checked by brute-force grid and bounded Brent). B was corrected (v2: step 0.1 scan + vectorised ternary refinement); B v2 then agrees. The v1 outputs are kept (B/out_crit_B_v1.json, B/crit_recheck_B_v1.py). **B v2 is not blind to A/original** - it was fixed after the mismatch was seen. Without the cross-check the wrong verdict would have stood.

## 1. Inventory

| item | what exists | status |
|---|---|---|
| MC prereg | PREREGISTRATION.md sha256 842b63e7327f73b92e19ae491a85d92c530b2c97437870023bbb9ef6fa3c6189 (git blob 8128587). Committed 1cac00e on 2026-11-28 11:38:54 CST ("Code ... and preregistration before production"); **unchanged since** (same blob at HEAD). Its text says "~12:10 CST"; the commit time (11:38) is authoritative (REPORT deviation 1) | [V] local git only, **NOT on GitHub** (no path in origin/main of the publish stage; no pickaxe hit) |
| TN prereg addendum | PREREGISTRATION_TN.md sha256 7c5d719a3038609297ff48c167ed76afe86b2492938dac1c759b31db50624f31 (blob 3ae51ac); did not exist at 1cac00e; committed ede5255 2026-11-28 12:12:50 CST "before TN production" | [V] local only; whether any TN production preceded it is [unverified] (it says an exploratory q=5 run at beta=1.05, chi<=64, existed and gave no beta_c estimate) |
| Code | src/worm.py, wolff.py, exact.py, analysis.py; scripts/run_tasks.py, analyze.py, diag_h1.py, bias_calibration.py; tn/vumps.py, scan.py, analyze_tn.py | pytest_final.log: **10 passed, 1 failed** (TN free-energy convergence) |
| Raw MC outputs | results/raw/*.npz, 230 files: q5hi 99 (11 L x 9 beta), xy 77 (11 L x 7 beta), ising 54; fingerprint sha256 = bead34910c9b8413affc402afee4eaf5197a47ecc8e33786ebb0db949c814859 | [V] sweeps = plan (q5hi 2e5 for L<=128, 1e5 for 192/256; xy 1e5 / 5e4) except Ising: 1e5 for L<=32, **2e4 for L>=48** (documented cut, FAILED_EXPERIMENTS item 5; prereg: 1e5) |
| Raw TN outputs | results/tn/q5.jsonl (66 rows = 11 beta x 6 chi), q8.jsonl (54 = 9 x 6), ising_fine.jsonl; sha256 q5 a18b7b81..., q8 319097d0..., ising_fine 9070a269... | q8 files were modified after the final commit (git status M) - this recompute used the on-disk versions |
| Analysis outputs | results/analysis.json (final MC analysis, sha256 127c7a5f813c3e03e963c53f1322d964f1cbd0cfbca6ee4d9f270d3265b0c40f), analyze_final.log, diag_h1.json | analysis.json final; TN analysis files stale/empty (headline 5) |
| Reports | REPORT.md (CHECKPOINT interim L<=64 + TN addendum 12:45 CST) | stale: contradicts analysis.json |
| Run state | worker0/1.log end with "ALL DONE" (10:33:11 as logged); finalize.log "finalized Fri Dec 4 18:56:39 MST 2026" | [V] MC run completed to plan |

## 2. Did it follow the prereg? Deviations and gaps (each stated)
1. [V] Ising sweeps cut 1e5 -> 2e4 for L>=48 (documented, pre-analysis). Probably related to the C0.3a failure at L=48,64 - **[lead]** (not tested).
2. [V] Workers restarted from checkpoints twice with new RNG seeds (documented); box reset at ~12:31 CST (documented).
3. [V] E2 systematic: prereg says "same Lmin systematic" as E1 = {16,24,48}; the code used {24,48} (and never ran E2 at Lmin=16). With A/B at Lmin=16 added: q5hi E2 final sys = 0.00572 (prereg set) vs 0.00572 (code set): no change to the verdict.
4. [V] H1 non-BKT clause 2 (free-amplitude jump fit) is not implemented in analyze.py; moot here.
5. [lead] Implementation choices not in the prereg and shared by all three codes: 50 re-binned blocks for the jackknife (all 230 files have block counts divisible by 50, so no truncation ambiguity), beta-grid 1.040-1.070 / 1.105-1.135 step 1e-4, C grid [-4,40]. A uses a continuous C bound, B a 0.1 scan + refinement; the beta_c grid is 1e-4 (orig, A) vs 5e-5 with parabolic refinement (B).
6. [lead] TN: sigma_stat "scaled by sqrt(chi2/dof) if >1" is ill-defined without per-point errors; all codes use the unweighted-fit covariance scaled by RSS/dof. sigma_sys "max spread over variants" taken as max |variant - central| over all finite variants including dof=0 ones (A and B differ on those; see 4).
7. [lead] "variable l = ln xi_chi at beta*" is ambiguous; all codes use the mean of ln xi at the two chi of the pair.
8. [V] The interim (11-28) analysis was run before this prereg's production finished (labelled interim, not used for any decision).
9. [lead, post hoc, labelled in REPORT] The XY bias calibration (E1 q=5 minus XY bias = 1.0484-1.0654) is post hoc and rests on an untested equal-bias assumption.

## 3. Recomputed numbers - A vs B vs original (tolerances: beta_c 1e-4 = grid step; chi2_min 0.05; bootstrap SDs 3*sqrt(se1^2+se2^2)*value, se=1/sqrt(2(n-1)), n_boot A 300 / B 400 / orig 200 (E2: 60/60/100); Ising crossings 2e-5; E2 centre 1e-4)

**Upsilon table check [V]:** all 99 q5hi + 77 xy (L,beta) points: A vs B max abs difference in Upsilon or its jackknife error = 1.1e-16; A vs committed summary_q5hi.csv <= 5e-7 (CSV rounding).

### 3a. q=5 (E1, prereg primary)
| Lmin | A betac (stat) | B v2 betac (stat) | B v1 (first run) betac | original betac (stat) | A / B v2 / B v1 / orig chi2_min |
|---|---|---|---|---|---|
| 16 | 1.05830 (0.00046) | 1.05832 (0.00045) | 1.05795 | 1.05830 (0.00044) | 2.94 / 2.94 / 2.50 / 2.93 |
| 24 | 1.05860 (0.00057) | 1.05856 (0.00057) | 1.05902 | 1.05860 (0.00060) | 2.50 / 2.49 / 0.62 / 2.50 |
| 32 | 1.05820 (0.00072) | 1.05817 (0.00068) | 1.05787 | 1.05820 (0.00064) | 1.57 / 1.57 / 0.92 / 1.57 |
| 48 | 1.05840 (0.00098) | 1.05840 (0.00092) | 1.05887 | 1.05840 (0.00090) | 1.35 / 1.35 / 0.80 / 1.35 |
| **final (Lmin=32; sys = max over 16,24,48)** | 1.05820 +/- 0.00072 stat, 0.00040 sys -> **0.00082 tot** | 1.05817 +/- 0.00068, 0.00039 -> **0.00078** | 1.05787, sys 0.00115 -> 0.00140 | 1.05820 +/- 0.00064, 0.00040 -> **0.00076** | |

### 3b. q=5 E2 (Chen et al. ansatz on the same data)
| Lmin | A betac (chi2) | B betac (chi2) | original betac (chi2) |
|---|---|---|---|
| 16 | 1.05934 (80.80) | 1.05934 (80.80) | not run (code used 24,32,48) |
| 24 | 1.05655 (74.10) | 1.05655 (74.10) | 1.05655 (74.10) |
| 32 | 1.05946 (68.28) | 1.05946 (68.28) | 1.05946 (68.28) |
| 48 | 1.06518 (61.37) | 1.06518 (61.37) | 1.06518 (61.37) |
| final, sys over {16,24,48} (prereg) | 1.05946 stat 0.0050 sys 0.0057 | 1.05946 stat 0.0049 sys 0.0057 | |
| final, sys over {24,48} (as coded) | 1.05946 stat 0.0050 sys 0.0057 | | 1.05946 stat 0.0054 sys 0.0057 |
E1 vs E2: |1.05820 - 1.05946| = 0.17 sigma (combined) -> no "methodological tension" [V], but E2 sigma ~ 0.0075 is 10x E1's (it constrains little).

### 3c. XY control (q=64) E1 - criterion C0.4
| Lmin | A betac (stat) | B v2 betac (stat) | B v1 (first run) betac | original betac (stat) | A / B v2 / B v1 / orig chi2_min |
|---|---|---|---|---|---|
| 16 | 1.11990 (0.00785) | 1.11987 (0.00778) | 1.11992 | 1.11990 (0.00795) | 18.99 / 18.98 / 18.72 / 18.99 |
| 24 | 1.11560 (0.00783) | 1.11564 (0.00783) | 1.11612 | 1.11560 (0.00818) | 11.34 / 11.34 / 11.30 / 11.34 |
| 32 | 1.11500 (0.00617) | 1.11496 (0.00657) | 1.11490 | 1.11500 (0.00554) | 7.03 / 7.03 / 7.00 / 7.03 |
| 48 | 1.11330 (0.00663) | 1.11329 (0.00740) | 1.11325 | 1.11330 (0.00670) | 1.45 / 1.45 / 1.46 / 1.45 |
| **final (Lmin=32; sys = max over 16,24,48)** | 1.11500 +/- 0.00617 stat, 0.00490 sys -> **0.00788 tot** | 1.11496 +/- 0.00657, 0.00491 -> **0.00821** | 1.11490, sys 0.00503 -> 0.00832 | 1.11500 +/- 0.00554, 0.00490 -> **0.00739** | |
**C0.4 FAIL** [V]: E1(XY) = 1.1150 (A) / 1.1150 (B v2) / 1.1150 (orig) vs 1.11996; |dev| = 0.0050 > 0.0015. Prereg consequence: report the q=5 E1 together with b_XY = -0.0050; the verdict uses the uncorrected value; the corrected value (about 1.0632) is **post hoc, [lead]**, and its error is dominated by the control's sigma_tot (0.0079).
**XY E2 is not robust [V]:** E2 Lmin=24: A finds beta_c = 0.5014 (chi2 61.39, outside the data window) vs B and original 1.1210 (chi2 62.97); E2 Lmin=48: A and original 1.1476 (chi2 53.96) vs B 1.1086 (chi2 55.35). Multi-modal chi2 surface; 4 of 62 comparisons fall outside tolerance, all here. XY E2 plays no role in the prereg criteria.
| Lmin | A betac (chi2) | B betac (chi2) | original betac (chi2) |
|---|---|---|---|
| 16 | 1.11085 (68.29) | 1.11084 (68.29) | not run (code used 24,32,48) |
| 24 | 0.50137 (61.39) | 1.12096 (62.97) | 1.12099 (62.97) |
| 32 | 1.13261 (62.13) | 1.13261 (62.13) | 1.13261 (62.13) |
| 48 | 1.14756 (53.96) | 1.10862 (55.35) | 1.14757 (53.96) |
| final, sys over {16,24,48} (prereg) | 1.13261 stat 0.1586 sys 0.6312 | 1.13261 stat 0.0267 sys 0.0240 | |
| final, sys over {24,48} (as coded) | 1.13261 stat 0.1586 sys 0.6312 | | 1.13261 stat 0.0301 sys 0.0150 |

### 3d. Ising control (C0.3)
| L (pair L,2L) | A crossing | B crossing | original | deviation from exact 0.440687 (A) |
|---|---|---|---|---|
| 8 | 0.44140 | 0.44140 | 0.44140 | +0.00071 |
| 12 | 0.43974 | 0.43974 | 0.43973 | -0.00095 |
| 16 | 0.44077 | 0.44077 | 0.44077 | +0.00009 |
| 24 | 0.44104 | 0.44104 | 0.44104 | +0.00036 |
| 32 | 0.44151 | 0.44151 | 0.44151 | +0.00083 |
| 48 | 0.44533 | 0.44533 | 0.44532 | +0.00464 |
| 64 | 0.44714 | 0.44714 | 0.44713 | +0.00645 |
Prereg: crossings for L>=16 within 0.002 of 0.440687 -> **fails for L=48, 64** (L=16, 24, 32 pass). chi/L^(7/4) at 0.4407 (L=32..128): 1.0730, 1.0839, 1.0674, 1.0833, 1.0966; max/min - 1 = 2.7% (<= 3% literal pass); constant-fit chi2 = 0.48/4 (Q = 0.98). A, B, original agree to < 2e-5 / 1e-6.

### 3e. H1 numbers (A = B v2 to 4 d.p.; table from raw)
Upsilon_5(beta=1.040), L = 32, 48, 64, 96, 128, 192, 256: [0.6376, 0.6302, 0.6166, 0.5932, 0.6, 0.5827, 0.5628]
Upsilon_5(beta=1.045): [0.6638, 0.6347, 0.6286, 0.6332, 0.6209, 0.5941, 0.6076]
Strictly decreasing: 1.040 False, 1.045 False. L=256/L=32 at 1.040 = 0.883 (needs < 0.5). E1 chi2/dof at optimum (Lmin=32): A 0.26, B v2 0.26, orig 0.26 (needs < 2: pass).

### 3f. TN-eta (PREREGISTRATION_TN) - A vs B (original is stale, chi<=64 only)
- Crossings beta*(chi1->chi2), q5, target T0: A [1.0631, 1.0394, 1.0585, 1.0516, 1.0521]; B [1.0631, 1.0394, 1.0585, 1.0516, 1.0522]. T1: A [1.0473, 1.0772, 1.0587, 1.0609]; B [1.0473, 1.0773, 1.0587, 1.0609]. Max |A-B| over all crossings (q5, q8, Ising-fine) 1.2e-4 (A uses a not-a-knot spline, B a natural spline - a deliberate method difference; tolerance 2e-4).
- Central estimate (T1, X1, 4 largest pairs): q5 A 1.07964 +/- 0.0348 / B 1.07971 +/- 0.0350 (diff 6e-5); sigma_sys A 0.413 / B 0.416; sigma_tot 0.415 / 0.417; 15 variants (3 more are not computable) range A 0.769-1.493. **Verdict: inconclusive.** The stale committed q5 file ended at chi=64 and gave 1.044/1.050/1.085 for usable fits; the chi=96 crossings move the pair estimates (T0 64->96: 1.0521; T1: 1.0609) and the 4-pair X1 central to 1.0796.
- q8 (XY proxy): central A 1.12985 +/- 0.0147 / B 1.12985 +/- 0.0147; sigma_sys A 0.220 vs **B 0.253 (mismatch 0.033)**, driven by two dof=0 variants (T1,X2,3 pairs: A 0.909, B 0.877) whose solutions are not unique. V3 (within max(2 sigma_tot, 5e-4) of 1.11989): central deviates by +0.0100; passes the literal rule only because sigma_tot is 0.22, i.e. **uninformative**; the T1/X1/3-pair fit (1.1021 +/- 0.0019) is -0.018 away.
- V2 (Ising fine, P1, 3 pairs): A 0.4406905 +/- 4.2e-05, B 0.4406900 +/- 4.1e-05 vs exact 0.4406868 (dev 3e-6 <= 2e-4) **PASS** [V].
- X2 sigma_stat (4-5 pairs) differ between A (curve-fit covariance) and B (linearised, b fixed): e.g. q5 T0 X2 4 pairs 0.0031 vs 0.0073. [lead] not used for any verdict.

## 4. Mismatch ledger (stated as prominently as the agreements)
Comparisons in crit_reconcile.json: 62; outside tolerance: **4**, all XY-control E2 (A: Lmin=24 and orig/B differ; Lmin=48 B differs, chi2 +1.39). Before the B correction there were further disagreements (B v1 E1 beta_c off by up to 4.7e-4 and chi2_min off by up to 1.9; verdict flipped). TN: crossings agree <= 1.2e-4; sigma_sys(q8) differs 0.033; sigma_stat of X2 fits differ up to 2.3x; dof=0 variants differ up to 0.033 in beta_c. None changes a verdict.
**Independence caveat** (same as conjecture): A and B were written by me, A first, B without reading A; both had read the original code; B v2 was fixed after seeing the A/original answer. The ledger draft is therefore **lead**, attestations [].

## 5. Verdicts under the prereg's own rules (summary)
| criterion | value | verdict |
|---|---|---|
| C0.1, C0.2 (exact enumeration; worm vs Wolff) | pytest: pass | PASS (test log) |
| C0.3a Ising crossings L>=16 within 0.002 | fail at L=48 (+0.0046), L=64 (+0.0065) | **FAIL** [V] |
| C0.3b chi/L^(7/4) flat within 3% | spread 2.7% | pass (literal) |
| C0.4 XY E1 within 0.0015 of 1.11996 | dev -0.0050 | **FAIL** [V] |
| H1 nature | see 0.4 | **inconclusive** [V] |
| H2 location | E1 = 1.05820 +/- 0.00082; 3.2 sigma from 1.0556, 9.4 from 1.0505 | **inconclusive** [V] (neither group; value sits near Kumano 1.059 / Hong-Kim 1.058 - [lead], not prespecified) |
| E1 vs E2 | 0.17 sigma | no tension |
| TN V2 / V3 / V4 | pass / uninformative / **V4 free-energy clause fails** | TN verdict **inconclusive**; q5 TN number not quotable |

Whole-folder status: C0.3a and C0.4 failures mean, per the prereg, "validation must pass before any physics claim": **no physics claim about beta_c1 is supported by this folder yet.** Statement for the record, label **lead**: E1 q=5 beta_c1 = 1.05820 +/- 0.00082 with a failed XY-control calibration.

## 6. Decisions for Rudy / the parent
1. Whether to treat C0.4 / C0.3a failures as grounds to stop here and report the result as a validated-negative-control "lead", or to fund more Ising/XY statistics (prereg addendum needed - new prereg, not a silent change).
2. Update REPORT.md and push (prereg + results) as a normal commit - not done.
3. Correct cycle9/SHORTLIST.md: it says analysis.json "present, REPORT still CHECKPOINT (interim, L<=64). Not examined further"; it is now examined (above).
4. Append the record in ledger_draft.json (not run).

## 7. Reproduce
- A: /workspace/physics_open_recheck/A/crit_recheck_A.py (0ea0068545729496...) -> A/out_crit_A.json (4fdd6bbe60d90df0...)
- B v2: B/crit_recheck_B.py (1ae1e5e337f0b5f5...) -> B/out_crit_B.json (07d86430bbdb915e...); B v1 kept: crit_recheck_B_v1.py, out_crit_B_v1.json
- Comparison: reconcile_crit.py -> crit_reconcile.json, crit_verdicts.json; reconcile_tn.py (stdout)
