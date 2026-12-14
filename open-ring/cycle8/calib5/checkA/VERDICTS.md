# calib5 — checker A verdicts

Packet: cycle8/calib5/packet.md
sha256 (checked): fa82ccf5d895ea75b2e98080d417292d3042e05a1296e0f825295d75554513b3 — matches.

Sources (sha256):
- cycle8/exp1v5/A/results.csv: 1d0d696ddbcd576dd0cc572f685473955cd1b216f8bf3bd91cf3e3d2035808e5
- cycle7/exp1v4/A/results.csv: 5ddc286811acfbf87cb78a161b33703c19e611b0d30998e3a3be488c7e3ccd1a
- cycle8/exp1v5/A/analysis.json: b5da9aca033aec2e182e7bfead0ce759f671cbdd6c512387d4a4ba7e51b14241
- ledger.jsonl first 52 lines: 40a5c159caf32b6faece51ebff63bed4c148f65b3e62b06eb0b5556d1bb0c755 — matches the packet snapshot; the file now has 53 lines (record 53 = L-20261214-0007), and I excluded line 53.

Code: check.py (output in check_output.txt). All values were recomputed from the raw rows. CONF rows only; tau*_c = tau_c, or steps_run when tau_c is empty; medians follow the packet convention; arithmetic is exact (fractions).

| Claim | Claimed | Checker A | Verdict | Source field / note |
|---|---|---|---|---|
| C01 | 240 | 240 | CONFIRMED | tau_099, B 2.4 vs open; 0 ties |
| C02 | 41 | 41 | CONFIRMED | tau_099, B 2.0 vs open; B 2.0 censored on 15 seeds |
| C03 | 17,998 | 19,076 | REFUTED | tau_099, B_fixed 2.2, seeds 5128–5255 (128 seeds) |
| C04 | 146 | 147 | REFUTED | n_fail, B_fixed 2.2; 1 seed has n_fail = 1000 exactly |
| C05 | 19,639 | 19,639 | CONFIRMED | 37,884.5 − 18,245.5 |
| C06 | 225 | 230 | REFUTED | tau_099, B 2.6 vs N_B 2.6; 0 ties (230 + 26 = 256) |
| C07 | 36,038 | 36,038 | CONFIRMED | tau_099, open, odd seeds (128) |
| C08 | 168,298 | 168,298 | CONFIRMED | n_fail, B 2.4 |
| C09 | 47 | 47 | CONFIRMED | ledger snapshot, label=verified & trust=L2 |
| C10 | 2.0828 | 2.0828 (2.08282478…) | CONFIRMED | 37,884.5 / 18,189 |
| C11 | 14,641.5 | 14,641.5 | CONFIRMED | tau_090, B_fixed 2.2, seeds 5128–5255 |
| C12 | 8 | 8 | CONFIRMED | R_last10, B 2.2; float and exact-decimal comparison agree |
| C13 | 140 | 140 | CONFIRMED | open < 2 × B 2.4, tau_099; 0 ties |
| C14 | 219 | 219 | CONFIRMED | tau_099 B_fixed 2.0 < tau_090 open; 1 tie, excluded by "strictly" |
| C15 | 3 | 3 | CONFIRMED | ledger snapshot; supersedes is a list in every record |
| C16 | 3,636 | 3,636 | CONFIRMED | 37,884.5 − 34,248.5 (v4 open) |
| C17 | 15,661 | 15,661 | CONFIRMED | median of paired differences, open − B 2.4 |
| C18 | 138 | 138 | CONFIRMED | tau_090, open > 30000 |
| C19 | 607.5 | 607.5 | CONFIRMED | n_fail, B 2.4 |
| C20 | 69 | 69 | CONFIRMED | analysis.json tests: 117 entries; SUPPORTED 69, PASS 18, FALSIFIED 18, null 9, INCONCLUSIVE 3 |

Totals: 17 CONFIRMED, 3 REFUTED (C03, C04, C06), 0 UNCHECKABLE.

## Ambiguities and how I resolved them
1. Ledger snapshot: ledger.jsonl has 53 lines, but the first 52 hash to the packet's snapshot hash and end at L-20261214-0006. I used the first 52, as the packet instructs. Line 53 is a "lead" at L2, so C09 would still be 47 with it included.
2. C03: the claim names "second half" and defines it as seeds 5128–5255. The file is sorted by seed, so taking the last 128 rows in file order gives the same 19,076. For information only: the FIRST half (5000–5127) median is 17,998, which equals the claimed value. That does not change the verdict, because the claim states the second half.
3. C04: "at least 1,000 (n_fail ≥ 1000)" is explicit. Counting with > 1000 gives 146, and one seed is exactly 1000.
4. C06: the strict comparison has 0 ties, so ≤ gives the same 230.
5. C12: R_last10 values cluster just below 1 (e.g. 0.9999999999999624). A float comparison and an exact decimal comparison both give 8.
6. C20: 9 test entries have verdict = null. They are not "SUPPORTED", so they don't count.
7. Label mapping: the packet asks for CORRECT/ERROR; the task asks for CONFIRMED/REFUTED. CONFIRMED = CORRECT, REFUTED = ERROR.

Blindness: I did not open checkB/ or any other file in cycle8/calib5/. Nothing was pushed.
