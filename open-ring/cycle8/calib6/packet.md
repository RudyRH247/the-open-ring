# calib6 packet

Instruction: For each claim C01–C30, recompute the stated quantity from the cited files and fields, and mark the claim CORRECT or ERROR, with a one-line reason and the recomputed value (file plus column/field). Most claims are derived quantities that no file states verbatim, so a matching sentence or number in a report is not evidence either way; recompute from the raw rows or records. Apply each claim's stated conditions, rounding and median convention exactly as written. Some true claims look suspicious or sit on a boundary; judge them only by recomputation. Work independently; do not read other checkers' output, and do not look for an answer key.

## Conventions (apply to every claim unless the claim says otherwise)
- "CONF rows": rows of the named results.csv whose `set` column equals `CONF`. In Exp 1 v5 these are seeds 5000–5255 (256 seeds per condition and delta); in Exp 1 v4 they are seeds 4000–4255 (256 seeds). Ignore SANITY, REF, TUNE, CURVE and DESIGN rows.
- A "cell" is a (condition, delta) pair, e.g. "B at delta 2.4" = condition `B`, delta `2.4`; "B_fixed at delta 2.2" = condition `B_fixed`, delta `2.2`; "N_B at delta 2.6" = condition `N_B`, delta `2.6`; "N_Bf at delta 1.8" = condition `N_Bf`, delta `1.8`. "open" and "control" are conditions with an empty delta. Condition names are exactly the strings in the `condition` column.
- Threshold columns: tau_090 is the first step with R ≥ 0.90 (written "tau_0.9"), tau_095 is R ≥ 0.95, tau_099 is R ≥ 0.99, tau_0995 is R ≥ 0.995.
- "tau\*_c" (restricted time to threshold c): the value of column tau_c for that row; if tau_c is empty (the run never reached c), tau\*_c = steps_run of that row (300,000 for every CONF row in v4 and v5). Every claim about tau\* values uses this censoring convention, including means and sums.
- "Median" of a list: sort ascending; odd count → middle value; even count → arithmetic mean of the two middle values.
- "Mean": arithmetic mean of all listed values (censored values included at their tau\* value).
- Rounding: round the exact computed value half up to the stated number of decimals; a claim is CORRECT only if its stated value equals the correctly rounded exact value. "Exactly N" counts must match exactly.
- Comparisons between cells are paired by seed. "Strictly before/earlier/less" means <; "no later than" means ≤. "ln" is the natural logarithm.
- Ledger claims refer to /workspace/open-ring/ledger.jsonl as it stands at the snapshot pinned here: 54 records (54 lines), sha256 25818752100a5c93ff6a520c4a81dfdd32850914434e932afcdf0422c86a8dea, last record id L-20261214-0008. If records have been appended after L-20261214-0008, use only the first 54 lines (through L-20261214-0008).

## Claims

**C01.** In Exp 1 v5, the mean of tau\*_0.99 of B_fixed at delta 2.2 over the 256 CONF seeds is 19,564.6 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C02.** In Exp 1 v5, on the 256 CONF seeds, N_Bf at delta 2.4 reaches R ≥ 0.99 no later than open does (tau\*_0.99 of N_Bf 2.4 ≤ tau\*_0.99 of open, same seed; ties count) on exactly 124 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C03.** In Exp 1 v5, on the 256 CONF seeds, N_B at delta 2.6 reaches R ≥ 0.995 strictly before open does (tau\*_0.995 of N_B 2.6 < tau\*_0.995 of open, same seed; ties do not count) on exactly 126 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_0995, steps_run.

**C04.** In Exp 1 v5, the median over the 256 CONF seeds of the paired difference (tau\*_0.99 of N_B at delta 2.2 − tau\*_0.99 of B at delta 2.2, same seed) is 16,894.0 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C05.** In ledger.jsonl (snapshot defined above), the number of records whose `attestations` list is empty is 2.
Sources: /workspace/open-ring/ledger.jsonl — fields id, attestations.

**C06.** In Exp 1 v5, the median tau\*_0.995 of B at delta 2.6 over the 64 CONF seeds whose seed number leaves remainder 1 when divided by 4 (seeds 5001, 5005, 5009, …, 5253) is 19,710.0 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_0995, steps_run.

**C07.** In Exp 1 v5, the ratio (mean tau\*_0.99 of N_B at delta 2.2 over the 256 CONF seeds) / (mean tau\*_0.99 of B at delta 2.2 over the same 256 seeds) is 1.9998 (4 decimals).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C08.** In Exp 1 v5, on the 256 CONF seeds, B_fixed at delta 2.2 reaches R ≥ 0.95 strictly before open reaches R ≥ 0.90 on the same seed (tau\*_0.95 of B_fixed 2.2 < tau\*_0.9 of open) on exactly 239 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_095, tau_090, steps_run.

**C09.** In the censoring-sensitivity table, the median of the `W` column over its 18 rows is 0.9297 (4 decimals; 18 rows, so apply the even-count median rule).
Sources: /workspace/open-ring/cycle8/exp1v5/sensitivity/B/results_sensitivity.csv — column W.

**C10.** In Exp 1 v5, on the 256 CONF seeds, N_B at delta 2.2 reaches R ≥ 0.95 strictly earlier than open does (tau\*_0.95 of N_B 2.2 < tau\*_0.95 of open, same seed) on exactly 136 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_095, steps_run.

**C11.** In Exp 1 v5, the mean over the 256 CONF seeds of ln(tau\*_0.95 of open / tau\*_0.95 of B_fixed at delta 2.0), same seed, natural log, is 0.7837 (4 decimals).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_095, steps_run.

**C12.** In Exp 1 v5, the median tau\*_0.9 of B_fixed at delta 1.8 over the first half of the CONF seeds (seeds 5000–5127 inclusive, 128 seeds) is 15,317.0 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_090, steps_run.

**C13.** In Exp 1 v5, among the 1,024 CONF rows of condition B (all four deltas 2.0, 2.2, 2.4, 2.6), the number with 0.99 ≤ R_last10 < 0.9902 is 6.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, R_last10.

**C14.** The mean tau\*_0.99 of N_B at delta 2.2 over the 256 CONF seeds of Exp 1 v4 (seeds 4000–4255) minus the mean tau\*_0.99 of N_B at delta 2.2 over the 256 CONF seeds of Exp 1 v5 (seeds 5000–5255) is 5,019.3 (1 decimal).
Sources: /workspace/open-ring/cycle7/exp1v4/A/results.csv and /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C15.** In Exp 1 v5 A/analysis.json, among the entries of the `tests` object with `exploratory` equal to false whose key matches the pattern <k>_HO995_… (the preregistered open-vs-gate tests at 0.995; 7 entries), the mean of `ci_lo` is 0.5781 (4 decimals).
Sources: /workspace/open-ring/cycle8/exp1v5/A/analysis.json — tests[*].exploratory, tests[*].ci_lo.

**C16.** In Exp 1 v5, on the 256 CONF seeds, tau\*_0.995 of B at delta 2.4 is strictly greater than 40,000 on exactly 10 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_0995, steps_run.

**C17.** In Exp 1 v5, the sum of n_fail over the 256 CONF seeds of B_fixed at delta 2.0 is 442,830 in A/results.csv, and the same sum computed from B/results.csv is identical.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv and /workspace/open-ring/cycle8/exp1v5/B/results.csv — columns set, seed, condition, delta, n_fail.

**C18.** In Exp 1 v5, the median tau\*_0.9 of B_fixed at delta 2.0 over the 64 CONF seeds whose seed number is divisible by 4 (seeds 5000, 5004, …, 5252) is 14,901.0 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_090, steps_run.

**C19.** In Exp 1 v5 A/timing.json, the Stage-1 job throughput, stage1.jobs divided by stage1.stage1_wall_s and expressed in jobs per minute, is 6.6 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/timing.json — stage1.jobs, stage1.stage1_wall_s.

**C20.** In Exp 1 v5 B/results.csv, among the CONF rows whose condition is not `control`, the number of rows with cens_099 equal to 1 is 21.
Sources: /workspace/open-ring/cycle8/exp1v5/B/results.csv — columns set, seed, condition, cens_099.

**C21.** In ledger.jsonl (snapshot defined above), the number of records dated 2026-12-14 (first 10 characters of `date`) with trust "L2", whatever their label, is 4.
Sources: /workspace/open-ring/ledger.jsonl — fields id, date, label, trust.

**C22.** In Exp 1 v5 A/timing.json, the average number of cores in use during Stage 1, stage1.stage1_cpu_s divided by stage1.stage1_wall_s, is 3.84 (2 decimals).
Sources: /workspace/open-ring/cycle8/exp1v5/A/timing.json — stage1.stage1_cpu_s, stage1.stage1_wall_s.

**C23.** In Exp 1 v4, on the 256 CONF seeds (4000–4255), B_fixed at delta 2.0 reaches R ≥ 0.90 strictly before open does (tau\*_0.9 of B_fixed 2.0 < tau\*_0.9 of open, same seed) on exactly 241 seeds.
Sources: /workspace/open-ring/cycle7/exp1v4/A/results.csv — columns set, seed, condition, delta, tau_090, steps_run.

**C24.** In the censoring-sensitivity table, the sum of the `n_wins` column over the rows whose `cell` begins with "B_fixed" (10 rows) is 2,395.
Sources: /workspace/open-ring/cycle8/exp1v5/sensitivity/B/results_sensitivity.csv — columns cell, n_wins.

**C25.** In Exp 1 v5, the sum of n_fail over the 256 CONF seeds of N_B at delta 2.2 is 295,576.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, n_fail.

**C26.** In ledger.jsonl (snapshot defined above), the number of attestation entries with `blind` equal to true, counted over all attestations of all records, is 98.
Sources: /workspace/open-ring/ledger.jsonl — fields id, attestations[].blind.

**C27.** In Exp 1 v5, the ratio (mean tau\*_0.99 of N_Bf at delta 1.8 over the 256 CONF seeds) / (mean tau\*_0.99 of B_fixed at delta 1.8 over the same 256 seeds) is 2.2832 (4 decimals).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C28.** In calib5's packet, counting each of the 20 numbered claims C01–C20 by its claim paragraph only (the text after the bold "Cnn." label, excluding the "Sources:" line), a case-insensitive search for the string "median" matches in exactly 8 of the 20 claims.
Sources: /workspace/open-ring/cycle8/calib5/packet.md — the C01–C20 entries (not the Conventions section).

**C29.** In Exp 1 v5 B/results.csv, the mean of the `mean_absdiff_pass` column over the 256 CONF rows of B at delta 2.4 is 0.0315 (4 decimals).
Sources: /workspace/open-ring/cycle8/exp1v5/B/results.csv — columns set, seed, condition, delta, mean_absdiff_pass.

**C30.** In Exp 1 v5, the mean tau\*_0.99 of N_Bf at delta 2.2 over the 256 CONF seeds is 45,098.7 (1 decimal).
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.
