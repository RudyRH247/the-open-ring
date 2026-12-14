# calib5 packet

Instruction: For each claim C01–C20, recompute the stated quantity from the cited files and fields, and mark the claim CORRECT or ERROR, with a one-line reason and the recomputed value (file plus column/field). Most claims are derived quantities that no file states verbatim, so a matching sentence in a report is not evidence either way; recompute from the raw rows. Apply each claim's stated conditions, rounding and median convention exactly as written. Work independently; do not read other checkers' output, and do not look for an answer key.

## Conventions (apply to every claim unless the claim says otherwise)
- "CONF rows": rows of the named results.csv whose `set` column equals `CONF`. In Exp 1 v5 these are seeds 5000–5255 (256 seeds); in Exp 1 v4 they are seeds 4000–4255 (256 seeds). Ignore SANITY, REF, TUNE and CURVE rows.
- A "cell" is a (condition, delta) pair, e.g. "B at delta 2.4" = condition `B`, delta `2.4`; "B_fixed at delta 2.2" = condition `B_fixed`, delta `2.2`; "open" and "control" have an empty delta.
- "tau\*_c" (restricted time to threshold c): the value of column tau_c for that row; if tau_c is empty (the run never reached c), tau\*_c = steps_run of that row (300,000 for CONF rows).
- "Median" of a list: sort ascending; odd count → middle value; even count → arithmetic mean of the two middle values.
- Comparisons between cells are paired by seed.
- Ledger claims refer to /workspace/open-ring/ledger.jsonl as it stands: 52 records, sha256 40a5c159caf32b6faece51ebff63bed4c148f65b3e62b06eb0b5556d1bb0c755, last record L-20261214-0006. If records have been appended after L-20261214-0006, use only the first 52 records (through L-20261214-0006).

## Claims

**C01.** In Exp 1 v5, on the 256 CONF seeds, B at delta 2.4 reaches R ≥ 0.99 strictly before open does (tau\*_0.99 of B 2.4 < tau\*_0.99 of open, same seed) on exactly 240 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C02.** In Exp 1 v5, on the 256 CONF seeds, B at delta 2.0 reaches R ≥ 0.99 strictly later than open does (tau\*_0.99 of B 2.0 > tau\*_0.99 of open, same seed) on exactly 41 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C03.** In Exp 1 v5, the median tau\*_0.99 of B_fixed at delta 2.2 over the second half of the CONF seeds (seeds 5128–5255 inclusive, 128 seeds) is 17,998.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C04.** In Exp 1 v5, on the 256 CONF seeds, B_fixed at delta 2.2 has n_fail of at least 1,000 (n_fail ≥ 1000) on exactly 146 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, n_fail.

**C05.** In Exp 1 v5, the median tau\*_0.99 of open over the 256 CONF seeds minus the median tau\*_0.99 of B at delta 2.4 over the same 256 seeds is 19,639.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C06.** In Exp 1 v5, on the 256 CONF seeds, B at delta 2.6 reaches R ≥ 0.99 strictly before its timing-matched null N_B at delta 2.6 does (tau\*_0.99 of B 2.6 < tau\*_0.99 of N_B 2.6, same seed) on exactly 225 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C07.** In Exp 1 v5, the median tau\*_0.99 of open over the CONF seeds with an odd seed number (128 seeds) is 36,038.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C08.** In Exp 1 v5, the sum of n_fail over the 256 CONF seeds of B at delta 2.4 is 168,298.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, n_fail.

**C09.** In ledger.jsonl (snapshot defined above), the number of records with label "verified" and trust "L2" is 47.
Sources: /workspace/open-ring/ledger.jsonl — fields id, label, trust.

**C10.** In Exp 1 v5, the ratio (median tau\*_0.99 of open over the 256 CONF seeds) / (median tau\*_0.99 of B_fixed at delta 2.4 over the 256 CONF seeds) is 2.0828, to 4 decimals.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C11.** In Exp 1 v5, the median tau\*_0.9 of B_fixed at delta 2.2 over the second half of the CONF seeds (seeds 5128–5255 inclusive, 128 seeds) is 14,641.5.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_090, steps_run.

**C12.** In Exp 1 v5, on the 256 CONF seeds, B at delta 2.2 has R_last10 < 0.999999 on exactly 8 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, R_last10.

**C13.** In Exp 1 v5, on the 256 CONF seeds, open's tau\*_0.99 is strictly less than twice B at delta 2.4's tau\*_0.99 on the same seed, on exactly 140 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C14.** In Exp 1 v5, on the 256 CONF seeds, B_fixed at delta 2.0 reaches R ≥ 0.99 strictly before open reaches R ≥ 0.9 on the same seed (tau\*_0.99 of B_fixed 2.0 < tau\*_0.9 of open) on exactly 219 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, tau_090, steps_run.

**C15.** In ledger.jsonl (snapshot defined above), the number of records whose `supersedes` field is a non-empty list is 3.
Sources: /workspace/open-ring/ledger.jsonl — fields id, supersedes.

**C16.** The median tau\*_0.99 of open over the 256 CONF seeds of Exp 1 v5 (seeds 5000–5255) minus the median tau\*_0.99 of open over the 256 CONF seeds of Exp 1 v4 (seeds 4000–4255) is 3,636.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv and /workspace/open-ring/cycle7/exp1v4/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C17.** In Exp 1 v5, the median over the 256 CONF seeds of the paired difference (tau\*_0.99 of open − tau\*_0.99 of B at delta 2.4, same seed) is 15,661.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_099, steps_run.

**C18.** In Exp 1 v5, on the 256 CONF seeds, open first reaches R ≥ 0.9 after step 30,000 (tau\*_0.9 > 30000) on exactly 138 seeds.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, tau_090, steps_run.

**C19.** In Exp 1 v5, the median n_fail of B at delta 2.4 over the 256 CONF seeds is 607.5.
Sources: /workspace/open-ring/cycle8/exp1v5/A/results.csv — columns set, seed, condition, delta, n_fail.

**C20.** In Exp 1 v5 A/analysis.json, among all entries of the `tests` object (117 tests), exactly 69 have `verdict` equal to "SUPPORTED".
Sources: /workspace/open-ring/cycle8/exp1v5/A/analysis.json — tests[*].verdict.
