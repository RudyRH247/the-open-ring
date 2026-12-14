# ambiguities.md -- implementer B (written before any non-sanity run)

Forbidden-file statement: I have not read any forbidden file. A directory listing of cycle7/exp1v4/ showed that design/ exists; its contents were not listed or read. I did not open cycle5/, cycle6/ (not even the allowed v3 SPEC/PREREG), A/, the ledger, or open-ring-publish.

Choices where SPEC/PREREG are silent or conflict with the task brief (most literal reading chosen):
1. Task brief says "REPORT.md and RESULTS.md as SPEC says". SPEC s8 and s10 (A14) say REPORT.md only. I write REPORT.md only (SPEC governs).
2. S-PI needs an open baseline (seeds 0..3, L=30000). SPEC s6 says "Rows from S-ORIG and S-PI are SANITY", so these open rows are written with set SANITY.
3. Sort order "set, seed, condition, delta": condition compared as a plain string (lexicographic); delta compared numerically, blank first.
4. Exploratory tau_0.9 tests (X1-X4): "same formula with tau_0.9 and censoring at 300000" is read as tau* = 300000 if censored else max(1, tau_0.9). (max(1, .) only matters if R_init >= 0.9, which does not occur.)
5. Descriptive medians: median tau_0.99 and median tau_0.9 over all seeds with censored = 300000 (raw tau otherwise, without max(1, .)); mean ln tau* uses tau*_0.99 with math.fsum / n.
6. Early-stop run with tau_0.99 = 0 at R_init (not expected): steps_run = 0, no step executed. Never triggered in practice is not checked separately.
7. Budget projection (SPEC s0.7): measured us/step (cumulative CPU/steps) x remaining steps, where remaining steps for future stages are PREREG s8 estimates (Stage 1 59.8M, Stage 2 460.8M, Stage 3 57M). A worst-case projection (no early stopping) is logged in timing.json for information only. Step totals are stored in timing.json but not printed during runs (they are an aggregate of tau, SPEC s0.6).
8. Null block rates are computed as p[b] = (1000 - number of failed gate attempts in block b)/1000, which equals passes/1000 exactly (integer numerator).
9. Within a gate+null job the ci=0 dynamics arrays are drawn once and reused for the null run (identical values to drawing again).
10. noise_gate (S-ORIG only) rows get pass statistics like every gated run (n_pass, n_fail, pass_rate, mean_absdiff_*).
11. S-ORIG additionally compares tau_090 with exp1_raw time_to_09 (information only, not part of the PASS rule). results_sanity_compare.csv also carries edges/phi0 equality rows and these info rows.
12. Early-stopped (non-censored) rows leave final_R blank together with R_last10/R_prev10/R_w30k, since SPEC s2 lists final_R among the window metrics. pass_rate = n_pass/steps_run for early-stopped runs.
13. G-CENS uses the comparator's cens_099 count on the 256 CONF seeds.
14. V1: E requires n_pass > 0 and n_fail > 0 for both gate and null; "plain means of g" computed with np.mean. V1 tests appear in tests{} as k=5/10 with n = |E|.
15. Level tests (NI, X7, X8) additionally report descriptive min and number of seeds with diff < -0.01 (no effect on any verdict).
16. Stage 0 was run once with the code later hashed in code.sha256; no code changed between that Stage 0 run and the freeze. code.sha256 covers sim.py, stage0.py, stages.py, make_results.py, analyze.py.
17. analyze.py marks claims STOPPED if sanity.json ALL_PASS is false or any stage's budget_ok is false.
18. results.csv is assembled by make_results.py from per-stage JSON row files after Stage 3; analyze.py is then run once.
