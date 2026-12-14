# RECONCILE.md - physics_open/conjecture (DRAFT, written 2026-12-14 CST; nothing pushed, ledger untouched)

Label key: **[V]** verified = reproduced by two independent-style recomputes and by the original code on the raw files; **[lead]** = not prespecified, post-hoc, or not independently reproduced; **[unverified]** = could not be checked.

## 0. Headline (read this first)

1. **[V] results/summary.json (D = -0.0005 +/- 0.0058, H3 inconclusive) is NOT the production result.** It is the 12:04 CST 2026-11-28 "interim pipeline check" on ~5% of the data (commit e2703f5; bootstrap n=100, below the preregistered >=500). Evidence: the committed summary.json is byte-identical to the e2703f5 version; the e2703f5 raw files minus two batches (L48_b1 and L128_b8, which finished between the analysis and the commit) reproduce its theta, d_f, D, Q and split-D to <=1e-15 with the original code (sample counts identical: 8:2000, 12:2000, 16:2000, 24:2000, 32:2000, 48:1000, 64:1500, 96:750, 128:800, 192:50). REPORT.md saying CHECKPOINT was correct: the production run had not been analysed.
2. **[V] The preregistered analysis on all raw data now on the box (287,700 samples in 468 batches; see section 2) gives D = -0.000853639 +/- 0.00539042 (sigma_stat 0.000884548, sigma_sys 0.00531734); theta = -0.273908 +/- 0.00747045; d_f = 1.27427 +/- 0.00469151.** Verdicts under the prereg rules: **H1 PASS, H2 PASS, H3 "inconclusive at our precision", H4 "Fisch theta not excluded"**. A, B and the original code agree on 96 of 96 comparisons (4 data variants); 0 outside tolerance.
3. **[V] H3 is inconclusive; the data cannot separate D = 0 from KW's D = -0.00247**: |D|/sigma_D = 0.16, |D - D_KW|/sigma_D = 0.30; sigma_D,tot = 0.0054 is 2.2x the size of the effect tested. The prereg predicted this. **The dominant error is the fit-form systematic (sigma_sys = 0.0053, 6.0x sigma_stat = 0.00088)**, so more samples at L<=128 would not help.
4. **Not a discovery, not a refutation of KW, not support for the SLE relation (R).** It is an independent-code reproduction of theta and d_f consistent with KW and with (R).

## 1. Inventory

| item | what exists | status |
|---|---|---|
| Preregistration | PREREGISTRATION.md. Original blob c6d5661 (sha256 9d7ee870f734e3a9c9f5fe889727eb8bfc9674cf07de4042d97ee03cf09cf59e) committed 95c2876 on 2026-11-28 11:47:48 CST before production. Amendment 1 (batch reordering, "before any estimate", adds the >=25-sample rule and the L<=128 co-analysis) committed feb7b0f 11:55:41 CST. Current blob 991b14a, sha256 d47656d44eeff7cf4a54d08e04622e8431342cca10b4c1d0a9f3cc64a9dad6fe | [V] in the folder own local git repo (5 commits). **[V] NOT on GitHub**: no physics_open path in origin/main of /workspace/open-ring-publish/stage (fetched 2026-12-14), no pickaxe hit for the prereg text. Freeze + push has not happened. /workspace/open-ring itself is not a git repository. |
| Code | src/sg2d.py (PyMatching 2.4.0 Z2-chain solver), src/transfer.py, scripts/worker.py, analyze.py, plots.py, quantization_check.py; tests/test_sg2d.py | [V] pytest re-run today: 13 passed (4.8 s) |
| Raw outputs | results/raw/L*_b*.npz, 468 files; fingerprint sha256(sorted per-file sha256s) = d4d82284825baed3c3b1f36bad6dcab9f5c51266b32e6c6e958808e69dc972f1 | [V] integrity: seeds = L*10^7+index in every file, 0 duplicate seeds across files, all EP/EA finite, ell>0, no missing batch below the highest index of any L |
| Analysis outputs | results/summary.json, summary_Lmax128.json, bootstrap*.npy | [V] all are the interim 5% check; stale w.r.t. the raw data |
| Reports | REPORT.md (CHECKPOINT), HANDOFF.md (steps 2-3 never executed), figures/main_result.png (interim) | stale |
| Workers | none running; logs end 2026-12-06 17:51 (as logged); 3 stale claim files (L96_b71, L128_b179, L256_b0); no DONE line | run stopped with no recorded reason |

## 2. Did the run complete? Did it follow the prereg?

**[V] The run did NOT reach its preregistered targets.** The stopping rule is "targets reached or compute time runs out, never based on values", so stopping short is allowed, but **no freeze time or reason is recorded** and there is no DONE line. Per prereg "whatever complete batches exist at freeze are all used": all 468 files were used. That the stop was value-blind is **[unverified]** (no record), though nothing in the logs suggests otherwise.

| L | samples in raw | preregistered target | fraction |
|---|---|---|---|
| 8 | 36000 | 40000 | 90.0% |
| 12 | 36000 | 40000 | 90.0% |
| 16 | 36000 | 40000 | 90.0% |
| 24 | 36000 | 40000 | 90.0% |
| 32 | 36000 | 40000 | 90.0% |
| 48 | 36000 | 40000 | 90.0% |
| 64 | 36000 | 40000 | 90.0% |
| 96 | 17750 | 20000 | 88.8% |
| 128 | 17900 | 20000 | 89.5% |
| 192 | 50 | 6000 | 0.8% |
| 256 | 0 | 3000 | 0.0% |

**Deviations from / ambiguities in the prereg, each stated:**
1. [V] Amendment 1 (documented, committed before any estimate): batch order, >=25-sample rule, L<=128 co-analysis.
2. [V] Targets not reached (table above). L=192 enters the all-sizes primary fit with only 50 samples (allowed by the >=25 rule); L=256 absent. The L<=128 co-analysis (also prespecified by Amendment 1) gives the same four verdicts.
3. [V] The committed summary.json used n_boot = 100; the prereg requires >= 500. (It was labelled a pipeline check.) The re-runs here use 500 (original code), 2000 (A), 1500 (B).
4. [lead] The prereg says the bootstrap re-runs "the full fit". The original code, and A/B's primary result, hold Lmin fixed at its central value in each replica. The literal reading (re-apply the Lmin rule inside every replica) is a sensitivity variant: sigma_stat(D) = 0.00266 (A) / 0.00267 (B) instead of 0.00088 / 0.00092; sigma_tot(D) = 0.00595 (A) / 0.00595 (B) vs 0.00539. **The H3 verdict is unchanged (inconclusive)**; the Lmin rule changes in about 85% of replicas. The prereg does not say which is meant.
5. [lead] The original bootstrap is not bit-reproducible: it iterates an unsorted glob, so sample order depends on the file system. On the identical interim subset a fresh run of the original script reproduced the central values to 1e-15 but gave sigma_tot(D) = 0.00550 vs the committed 0.00577 (n=100, expected SE about 7%).
6. [lead] Q >= 0.10 picks the smallest Lmin; no fallback is specified if none qualifies. Not triggered here (rule met at Lmin = 16 for theta and d_f in all four variants).
7. [V] Everything else in the Analysis plan (WLS on log-log, secondary forms, sigma_sys = |primary - secondary|, split-sample D, H1-H4) is implemented as written; A and B implemented it from the prereg text.

## 3. Recomputed numbers - A vs B vs original

Agreement tolerances: deterministic quantities (theta, d_f, D, secondary fits, sigma_sys, Q, D_split) <= 1e-6 absolute; bootstrap SDs 3*sqrt(se1^2 + se2^2)*value with se = 1/sqrt(2(n_boot-1)); sigma_tot tolerance propagated; discrete items (Lmin, verdict strings, sample counts) exact.

### 3a. All sizes (primary, prereg). Original = fresh run of the original analyze.py (500 boot) on the current raw files.
| quantity | A (numpy/scipy, 2000 boot) | B (plain python, 1500 boot) | original code, rerun (500 boot) | within tolerance? |
|---|---|---|---|---|
| theta | -0.273908 | -0.273908 | -0.273908 | yes |
| sigma_stat(theta) | 0.00264557 | 0.0025963 | 0.00279431 | yes |
| sigma_sys(theta) | 0.00698631 | 0.00698631 | 0.00698632 | yes |
| sigma_tot(theta) | 0.00747045 | 0.00745314 | 0.00752441 | yes |
| d_f | 1.27427 | 1.27427 | 1.27427 | yes |
| sigma_stat(d_f) | 0.000868219 | 0.000887632 | 0.000801856 | yes |
| sigma_sys(d_f) | 0.00461047 | 0.00461046 | 0.00461047 | yes |
| sigma_tot(d_f) | 0.00469151 | 0.00469513 | 0.00467968 | yes |
| D | -0.000853639 | -0.000853639 | -0.000853639 | yes |
| sigma_stat(D) | 0.000884548 | 0.000922533 | 0.000849894 | yes |
| sigma_sys(D) | 0.00531734 | 0.00531733 | 0.00531735 | yes |
| sigma_tot(D) | 0.00539042 | 0.00539677 | 0.00538484 | yes |
| D_split (even seeds->theta, odd->d_f) | -0.00188065 | -0.00188065 | -0.00188065 | yes |
| sigma(D_split) | 0.00126025 | 0.00126025 | 0.00126025 | yes |
| theta secondary (A L^theta + C L^-2) | -0.280895 | -0.280895 | -0.280895 | yes |
| d_f secondary (A L^d (1+B/L)) | 1.26966 | 1.26966 | 1.26966 | yes |
| Q (theta primary fit) | 0.266242 | 0.266242 | 0.266242 | yes |
| Q (d_f primary fit) | 0.343431 | 0.343431 | 0.343431 | yes |
| Lmin(theta) | 16 | 16 | 16 | yes |
| Lmin(d_f) | 16 | 16 | 16 | yes |
| H1 | PASS | PASS | PASS | yes |
| H2 | PASS | PASS | PASS | yes |
| H3 | inconclusive at our precision | inconclusive at our precision | inconclusive at our precision | yes |
| H4 | Fisch theta not excluded | Fisch theta not excluded | Fisch theta not excluded | yes |

### 3b. L <= 128 (Amendment 1 co-analysis)
| quantity | A (numpy/scipy, 2000 boot) | B (plain python, 1500 boot) | original code, rerun (500 boot) | within tolerance? |
|---|---|---|---|---|
| theta | -0.273999 | -0.273999 | -0.273999 | yes |
| sigma_stat(theta) | 0.00263688 | 0.00270285 | 0.00279539 | yes |
| sigma_sys(theta) | 0.00716511 | 0.00716511 | 0.0071651 | yes |
| sigma_tot(theta) | 0.00763492 | 0.00765795 | 0.00769109 | yes |
| d_f | 1.27429 | 1.27429 | 1.27429 | yes |
| sigma_stat(d_f) | 0.000849798 | 0.000852017 | 0.000807161 | yes |
| sigma_sys(d_f) | 0.00449864 | 0.00449864 | 0.00449861 | yes |
| sigma_tot(d_f) | 0.0045782 | 0.00457862 | 0.00457045 | yes |
| D | -0.0008345 | -0.0008345 | -0.0008345 | yes |
| sigma_stat(D) | 0.00088012 | 0.000880411 | 0.000865597 | yes |
| sigma_sys(D) | 0.0052237 | 0.00522371 | 0.00522368 | yes |
| sigma_tot(D) | 0.00529733 | 0.00529738 | 0.00529491 | yes |
| D_split (even seeds->theta, odd->d_f) | -0.00187223 | -0.00187223 | -0.00187223 | yes |
| sigma(D_split) | 0.00126124 | 0.00126124 | 0.00126124 | yes |
| theta secondary (A L^theta + C L^-2) | -0.281164 | -0.281164 | -0.281164 | yes |
| d_f secondary (A L^d (1+B/L)) | 1.2698 | 1.2698 | 1.2698 | yes |
| Q (theta primary fit) | 0.231124 | 0.231124 | 0.231124 | yes |
| Q (d_f primary fit) | 0.292393 | 0.292393 | 0.292393 | yes |
| Lmin(theta) | 16 | 16 | 16 | yes |
| Lmin(d_f) | 16 | 16 | 16 | yes |
| H1 | PASS | PASS | PASS | yes |
| H2 | PASS | PASS | PASS | yes |
| H3 | inconclusive at our precision | inconclusive at our precision | inconclusive at our precision | yes |
| H4 | Fisch theta not excluded | Fisch theta not excluded | Fisch theta not excluded | yes |

### 3c. Reconstructed interim subset (the 5% data behind summary.json): validates the recompute and shows what summary.json was
| quantity | A (numpy/scipy, 2000 boot) | B (plain python, 1500 boot) | committed summary.json (100 boot) | within tolerance? |
|---|---|---|---|---|
| theta | -0.277982 | -0.277982 | -0.277982 | yes |
| sigma_stat(theta) | 0.0120551 | 0.0121658 | 0.0127657 | yes |
| sigma_sys(theta) | 0.0208081 | 0.0208081 | 0.0208081 | yes |
| sigma_tot(theta) | 0.0240479 | 0.0241036 | 0.0244119 | yes |
| d_f | 1.27503 | 1.27503 | 1.27503 | yes |
| sigma_stat(d_f) | 0.0038269 | 0.00383966 | 0.00426113 | yes |
| sigma_sys(d_f) | 0.00563637 | 0.00563643 | 0.00563637 | yes |
| sigma_tot(d_f) | 0.00681276 | 0.00682 | 0.00706582 | yes |
| D | -0.000502293 | -0.000502293 | -0.000502293 | yes |
| sigma_stat(D) | 0.00402642 | 0.00401482 | 0.00455496 | yes |
| sigma_sys(D) | 0.00354608 | 0.00354615 | 0.00354608 | yes |
| sigma_tot(D) | 0.00536533 | 0.00535667 | 0.00577255 | yes |
| D_split (even seeds->theta, odd->d_f) | 0.000964464 | 0.000964464 | 0.000964464 | yes |
| sigma(D_split) | 0.00556533 | 0.00556533 | 0.00556533 | yes |
| theta secondary (A L^theta + C L^-2) | -0.257174 | -0.257174 | -0.257174 | yes |
| d_f secondary (A L^d (1+B/L)) | 1.26939 | 1.26939 | 1.26939 | yes |
| Q (theta primary fit) | 0.642794 | 0.642794 | 0.642794 | yes |
| Q (d_f primary fit) | 0.784307 | 0.784307 | 0.784307 | yes |
| Lmin(theta) | 16 | 16 | 16 | yes |
| Lmin(d_f) | 16 | 16 | 16 | yes |
| H1 | PASS | PASS | PASS | yes |
| H2 | PASS | PASS | PASS | yes |
| H3 | inconclusive at our precision | inconclusive at our precision | inconclusive at our precision | yes |
| H4 | Fisch theta not excluded | Fisch theta not excluded | Fisch theta not excluded | yes |

(The interim L<=128 variant is in conj_reconcile.json; all within tolerance.)

**Mismatches: 0 of 96 comparisons.** Largest A-B gap on a deterministic quantity: 6.44e-08. Largest relative A-B gap on a bootstrap SD: 4.9% (tolerance about 7%). Caution on 3c: A, B and the committed value agree only within bootstrap noise for the interim sigma_stat(D): A 0.00403, B 0.00401, committed 0.00455.

## 4. How independent were A and B? (limits)
- Both were written by the same agent (me): A first, B second, B without reading A's code or output. Different style (numpy/scipy vs plain-python statistics with its own chi2 tail, variable-projection secondary fits, multinomial-count bootstrap), different seeds (20261214, 4242; original 12345) and replica counts (2000, 1500, 500).
- Both authors had read the original analyze.py first, so choices where the prereg is silent (fixed-Lmin bootstrap, ddof=1 SEM, same-index resampling of dE and ell, even/odd split by seed parity) are **shared, not independently confirmed**.
- A and B are a blind duplicate in procedure only; they are not two different verifiers in the Ring's sense. The ledger draft therefore carries label **lead** and attestations **[]**.

## 5. Verdicts under the prereg's own rules (full data, all sizes)
- H1 (theta vs KW -0.2793): |diff| = 0.0054 = 0.72 sigma_tot -> **PASS** [V]
- H2 (d_f vs KW 1.27319): |diff| = 0.00108 = 0.23 sigma_tot -> **PASS** [V]
- H3 (relation R): D/sigma_D = -0.158 (needs <= -3 for "support for KW"); |D| = 0.16 sigma_D (<= 2) but |D - D_KW| = 0.30 sigma_D (needs >= 3 for "supports R") -> **inconclusive at our precision** [V]
- H4 (Fisch theta = -0.275255): 0.18 sigma_tot -> **Fisch theta not excluded** [V]
- The same four verdicts hold for L<=128 and for the interim subset. Between interim and final, sigma_stat(D) fell 0.0046 -> 0.00088 as predicted, but sigma_sys did not shrink (0.0035 -> 0.0053).

## 6. What may and may not be claimed
- May (label lead until freeze/push and an outside check): "Independent-code reproduction of theta and d_f at L<=192 (36 000 samples per L<=64) consistent with KW; relation test inconclusive (D = -0.0009 +/- 0.0054)."
- May not: that (R) holds or fails; that D = -0.0005 +/- 0.0058 is a result (it is the interim check); that the run met its targets.
- **Correction needed elsewhere [V]:** cycle9/HANDOFF.md and cycle9/scouting/SHORTLIST.md in /workspace/open-ring-publish/stage (already on origin/main, commit 14eb391, 2026-12-14 16:02 CST) quote D = -0.0005 +/- 0.0058 as the unreconciled lead. That is the interim 5% value; the all-data value is D = -0.000853639 +/- 0.00539042. Per the Ring's rule this should be corrected openly (new record / new commit), not silently edited. I did not touch those files.

## 7. Decisions for Rudy / the parent
1. Freeze: declare the 468 batches the frozen dataset (stop L=192/256), or let the workers continue? The prereg allows either; the choice should be value-blind, but the interim value has been seen (it was labelled a pipeline check).
2. Replace the REPORT.md CHECKPOINT with these results after approval, and push prereg + results as a normal commit (not done).
3. Append the record in ledger_draft.json (not run).

## 8. Reproduce
- A: /workspace/physics_open_recheck/A/conj_recheck_A.py (sha256 2f5eb0c1b4e8106f...), output A/out_conj_A.json (c5250cf4ab08fbc3...)
- B: /workspace/physics_open_recheck/B/conj_recheck_B.py (ecbb2a2764179189...), output B/out_conj_B.json (665c2792db87c92e...)
- Original, fresh run: /workspace/physics_open_recheck/orig_conj_full (analyze.py 500, symlinked raw); interim subset: orig_conj_interim + manifest_conj_interim.txt (22 files)
- Comparison: /workspace/physics_open_recheck/reconcile_conj.py -> conj_reconcile.json
