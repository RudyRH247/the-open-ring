# calib5 — checker B verdicts

Packet sha256: fa82ccf5d895ea75b2e98080d417292d3042e05a1296e0f825295d75554513b3 (matches the expected value).
Ledger snapshot: the first 52 lines of ledger.jsonl, sha256 40a5c159caf32b6faece51ebff63bed4c148f65b3e62b06eb0b5556d1bb0c755 (matches), last record L-20261214-0006. The file now has 53 lines; record 53 (L-20261214-0007) was left out.

Code: check.py (main pass), check2 output in check2_output.txt (independent cross-check of C01/C02/C06, plus alternative readings of C03/C04), check3_output.txt (alternative readings of C06).
All values come from CONF rows only. Empty tau fields were replaced with steps_run (300,000 on every CONF row). Even-count medians are the mean of the two middle values.

| Claim | Claimed | Checker B | Verdict |
|---|---|---|---|
| C01 | 240 | 240 (16 later, 0 ties) | CONFIRMED |
| C02 | 41 | 41 (215 earlier, 0 ties) | CONFIRMED |
| C03 | 17,998 | 19,076 (seeds 5128–5255) | REFUTED |
| C04 | 146 | 147 | REFUTED |
| C05 | 19,639 | 19,639 (37,884.5 − 18,245.5) | CONFIRMED |
| C06 | 225 | 230 (26 later, 0 ties) | REFUTED |
| C07 | 36,038 | 36,038 | CONFIRMED |
| C08 | 168,298 | 168,298 | CONFIRMED |
| C09 | 47 | 47 | CONFIRMED |
| C10 | 2.0828 | 2.0828 (37,884.5 / 18,189 = 2.08282478…) | CONFIRMED |
| C11 | 14,641.5 | 14,641.5 | CONFIRMED |
| C12 | 8 | 8 | CONFIRMED |
| C13 | 140 | 140 (0 equalities) | CONFIRMED |
| C14 | 219 | 219 (1 tie) | CONFIRMED |
| C15 | 3 | 3 | CONFIRMED |
| C16 | 3,636 | 3,636 (37,884.5 − 34,248.5) | CONFIRMED |
| C17 | 15,661 | 15,661 | CONFIRMED |
| C18 | 138 | 138 | CONFIRMED |
| C19 | 607.5 | 607.5 | CONFIRMED |
| C20 | 69 | 69 of 117 | CONFIRMED |

Totals: 17 CONFIRMED, 3 REFUTED (C03, C04, C06), 0 UNCHECKABLE.

## Notes on the refuted claims
- C03: the second-half median (seeds 5128–5255) is 19,076. The claimed 17,998 is the median over the FIRST half (seeds 5000–5127). B_fixed 2.2 has no empty tau_099, so censoring plays no part.
- C04: n_fail ≥ 1000 holds on 147 seeds. Exactly one of those seeds has n_fail = 1000, and n_fail > 1000 holds on 146. The claim says "at least 1,000 (n_fail ≥ 1000)", so 147 is the correct count.
- C06: B 2.6 beats N_B 2.6 on 230 seeds, with 0 ties. The claimed 225 equals the count for B_fixed 2.6 vs N_Bf 2.6.

## Ambiguities
- C20: 9 of the 117 entries in `tests` have verdict null. These are counted as not SUPPORTED, which leaves 69 SUPPORTED. The other verdicts are PASS 18, FALSIFIED 18 and INCONCLUSIVE 3.
- C14: "strictly before" excludes the 1 tie. Counting ties would give 220, which does not match the claim.
- The packet asks for CORRECT/ERROR labels; the task asks for CONFIRMED/REFUTED. CONFIRMED means CORRECT and REFUTED means ERROR.
