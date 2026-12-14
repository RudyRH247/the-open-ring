# Ambiguities resolved by implementer A (written BEFORE the first CONF run)

Forbidden-file disclosure: none read. Read: cycle8/exp1v5/PREREG.md, SPEC.md, REF/*, ORIG lines 1-60 and 140-160 (helpers copied verbatim from 23-47), cycle7/exp1v4/SPEC.md (allowed), the first ~3,000 characters of cycle7/exp1v4/A/REPORT.md (allowed). Not read: design/, B/, cycle7 code, cycle7/exp1v4/B/REPORT.md, RECONCILE.md.

1. Condition sort order in results.csv: plain Python string comparison (ASCII; uppercase first): B, B_fixed, N_B, N_Bf, control, open.
2. S-PI: B(math.pi) and B_fixed(math.pi) run alone (no paired null). The S-PI N_B run draws u from default_rng(9000011s+17) as in s3, with p = 1.0 in all 30 blocks; pass statistics computed as for any null run; delta = repr(math.pi). open rows have blank delta.
3. S-STAT: the v5 H-verdict for k = 2, 3, 7, 8 is applied to the same D/CI computed with base 404000 (the numbers checked against REF). Test 11 uses tau*_0.9 = 300000 if blank else max(1, tau_090); test 15 uses l = ln tau*(open) - ln tau*(N_B 2.2). v4's G-CENS (comparator censored > 25 turns FALSIFIED into INCONCLUSIVE-CENSORED) applied to k = 2, 3, 7, 8 as in v4 SPEC.
4. guard field: names the guard(s) that CHANGED the verdict. Because G-CENS acts only on FALSIFIED and G-GATE only on SUPPORTED, applied in order, at most one can change a verdict, so "both" cannot occur under this reading. Extra booleans gcens_condition / ggate_condition (censoring > 25) are recorded regardless of verdict.
5. threshold field: the float c for log-ratio tests; "level" for NI and X-LEVEL; null for V1 (neither a threshold nor a level).
6. Exploratory test key names: 121+g XC99, 131+g XC995, 141+g XC09, 151+g XO09, 161+g XTHROT (variant label = null condition N_B / N_Bf), 171+g XLEVEL, 181+g XSENS. X-PROP uses the primary names (HO99 ... V1). Deltas formatted with repr.
7. For XTHROT, n_gate_cens counts N's censoring (N is the "gate" there). For XSENS the census counts are 0 by construction; n_excluded added.
8. Mechanical exploratory log-ratio tests (121-169, 181-189): v5 H-verdict without guards, flagged mechanical: true. X-PROP (101-112) uses guards (mechanical: false). X-LEVEL: verdict null.
9. V1 tests are also entered in the tests dict (key k_V1_variant_delta) with D/CI/n = n_eval and the V1 verdict; NI tests carry min_x and n_below_margin.
10. Claim reasons: only the s8 list. VOID itself identifies V1 FAIL (no separate reason label). ADOPTED carries an empty reason list. ORPHAN/THRESHOLD SENSITIVE is checked for both pairs (HO99/HO995 and HN99/HN995); THROTTLING NOT EXCLUDED per c (HO99/HN99 and HO995/HN995).
11. Budget projection: us/step = Stage-0 REF CPU / REF steps; Stage-0 CPU = all Stage-0 jobs incl. S-PI and S-DET. CPU = time.process_time() inside each worker job (includes graph and array generation).
12. Within a gate+null job the dynamics arrays are drawn once and reused (SPEC s12.4). Per-block pass counts are counted at each pass.
13. "Fraction of seeds where control's tau*_c < X's tau*_c": computed on tau* (censored = 300000), strict, so both-censored is not "faster".
14. Argmin ties (descriptive): Python min returns the first (smallest delta).
15. max(0.02, x) implemented as (x if x > 0.02 else 0.02); circ_diff inlined with the identical expression; identical values.
16. analyze.py reads its folder from env A_DIR if set; this was used only for a dry run on fabricated synthetic data in work/test/ (not CONF) before freezing. The CONF analysis runs without A_DIR.
17. Intermediate files are under A/work/ (stage0.json, stage0_rows.json, stage1_timing.json, stage1_progress.log, test/).
18. results_sanity_compare.csv carries both an abs_diff column (floats) and an equal column (integers/blanks); the unused one is empty.
