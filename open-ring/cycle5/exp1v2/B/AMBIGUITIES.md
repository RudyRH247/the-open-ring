# Implementer B — ambiguities (written BEFORE any run)

Written 2026-12-13 ~20:25 CST, before running any simulation. Each item: where SPEC/PREREG is silent or inconsistent, and the choice I made (most literal reading of ORIG).

1. **Output file names.** The launching brief asks for AMBIGUITIES.md, CODE.sha256, RESULTS.md; PREREG section 8 asks for ambiguities.md, code.sha256, REPORT.md. I write both names with identical content (RESULTS.md == REPORT.md, etc.).
2. **"Single implementation file" vs analyze.py.** SPEC 0.5 says hash a single implementation file; SPEC 7 asks for a separate analyze.py. I hash both sim.py and analyze.py in code.sha256, and write analyze.py BEFORE the first non-sanity run, so neither changes after any non-sanity data exists.
3. **Numpy scalars vs Python floats.** I convert edge_idx, flip, z to Python lists via .tolist() before the loop (exact same IEEE doubles; faster). phi0 is kept as the np.float64 list exactly as ORIG:150.
4. **R_last10 summation.** Recorded R_t values (after each step t >= T - T//10) are averaged with float(np.mean(list)). (Pairwise summation; could differ from another implementation's sum by ~1e-16, irrelevant to the 1e-6 agreement criterion.)
5. **time_to_09.** Checked after every step from the incremental sums, exactly as ORIG:124-125; 0 if R0 >= 0.9.
6. **mean_absdiff_pass / fail for noise_gate (S3).** Computed the same way as for B/C: |circ_diff(phi[i], phi[j])| on PRE-step true phases. For open: pass = all attempts, fail blank. For control: both blank.
7. **pass_rate.** passes/T. open = 1.0. noise_gate, B, B_fixed, C = passes/T. control blank.
8. **V1 "averaged over seeds".** Per CONF seed take that run's mean_absdiff_pass and mean_absdiff_fail for B(delta*_B); average each over seeds (a seed with no fails/no passes, i.e. blank, is excluded from that column's average; count reported). diff = mean_fail - mean_pass. V1 passes iff diff >= 0.05.
9. **Verdict labels for secondary tests D3..D10.** Apply the H1 rule (SUPPORTED iff D >= 0.02 and CI lo > 0; FALSIFIED iff CI hi < 0.02; else INCONCLUSIVE) to every D, labelled exploratory. For D7 (open-control) I also apply the same rule mechanically.
10. **Bootstrap call order (affects the shared rng stream).** One rng = default_rng(20261213) for the whole analysis, calls in this order: H1 (D1), H2 (D2), D3, D4, D5, D6, D7, then S-5 curve cells: for variant in [B, B_fixed, C], for delta ascending: (mean R_last10 CI, diff-to-control CI, diff-to-open CI); then control mean CI, open mean CI; then S-6: D8, D9, D10 (n=32 LONG seeds). Only H1/H2 order is normative; the rest is my fixed choice.
11. **S-8 for control.** "Seeds where variant is below control by > 0.1" is 0 by definition for control itself. I report control as 0 and, additionally, the number of control seeds below median(control) - 0.1.
12. **S4 determinism.** Rerun control seed 0 (SANITY set) and seed 100 (CONF) twice, compare R_last10 exactly.
13. **SEL control seeds 0..23.** Reused from SANITY control runs (same stream ci=0); in results.csv they appear once with set=SANITY and once with set=SEL (duplicated row, same numbers) so per-set tables are complete.
14. **LONG set metrics.** R_last10 = mean over last T//10 = 15000 steps; all other columns as for T=30000. delta*_B, delta*_C from SEL (T=30000).
15. **Largest component** computed on final stored (wrapped) phases, tol 0.1, ORIG:50-72 verbatim.
16. **Selection tie** = exact float equality of the SEL means, then smaller delta.
17. **noise_gate in SEL/CONF**: not run (SANITY only), as SPEC 5.
18. **Parallelism.** Runs are independent; I use a multiprocessing pool. Results don't depend on scheduling.
19. **Ordering in results.csv:** set, seed, condition order [control, open, noise_gate, B, B_fixed, C], delta ascending.
20. **No-peeking:** progress logs print only counts/timings for SEL... NOTE: SEL aggregates are needed to choose delta*; the selection step prints SEL means per delta (allowed: SEL is the selection set). CONF and LONG aggregates are not printed until results.csv exists.
21. **Sign of the S2 margin.** PREREG 6 S2 says "(control mean minus delta=0.8 mean) lies in [-0.1691, -0.1591] (reference -0.1641)". Literally control minus gate is about +0.164, so the literal text can never pass. The reference value -0.1641 is the page's "margin" = gate minus control. I check (gate mean - control mean) against the stated intervals, i.e. the reference's sign convention, and report both signs. (Added before the sanity run; noticed while writing the check.)
22. **Per-run noted**: one pre-sanity smoke call simulate(seed 0, control) was run to time the code (0.07 s/run); it returned final_R 0.9510788580530871 = original seed-0 control. That is a sanity-condition run, allowed.
