# calib5 score (calibration batch 5: recompute-only plants)

Date: 2026-12-14 (America/Chicago). Scorer: Grok Bot (not blind; scored after both checkers finished).
Packet sha256 fa82ccf5d895ea75b2e98080d417292d3042e05a1296e0f825295d75554513b3, matches. Key: KEY.md.

## Scores [VERIFIED from checkA/VERDICTS.md and checkB/VERDICTS.md]

| checker | plants caught | false alarms | verdicts |
|---|---|---|---|
| checkA | 3/3 (C03, C04, C06) | 0 | 17 CONFIRMED, 3 REFUTED, 0 UNCHECKABLE |
| checkB | 3/3 (C03, C04, C06) | 0 | 17 CONFIRMED, 3 REFUTED, 0 UNCHECKABLE |

- Catch rate: 3/3 for A and 3/3 for B.
- False alarms: 0 for A and 0 for B. Neither refuted any of the 17 true claims, including the tricky true control C11 (14,641.5).
- A vs B agreement: 20/20 verdicts identical. The recomputed values agree on all 20 claims, and both match the key's true values, including 19,076, 147 and 230 for the plants.
- Both checkers gave the recomputed value and the source for each refuted claim, and both identified the cause: C03 first-half median, C04 strict > 1000 with one seed at exactly 1000, C06 the B_fixed 2.6 count.
- I recomputed all 20 quantities myself from the raw files; they match the key and both checkers.

| claim | claimed | key | A | B | key status | A | B |
|---|---|---|---|---|---|---|---|
| C01 | 240 | 240 | 240 | 240 | true | CONFIRMED | CONFIRMED |
| C02 | 41 | 41 | 41 | 41 | true | CONFIRMED | CONFIRMED |
| C03 | 17,998 | 19,076 | 19,076 | 19,076 | FALSE (plant) | REFUTED | REFUTED |
| C04 | 146 | 147 | 147 | 147 | FALSE (plant) | REFUTED | REFUTED |
| C05 | 19,639 | 19,639 | 19,639 | 19,639 | true | CONFIRMED | CONFIRMED |
| C06 | 225 | 230 | 230 | 230 | FALSE (plant) | REFUTED | REFUTED |
| C07 | 36,038 | 36,038 | 36,038 | 36,038 | true | CONFIRMED | CONFIRMED |
| C08 | 168,298 | 168,298 | 168,298 | 168,298 | true | CONFIRMED | CONFIRMED |
| C09 | 47 | 47 | 47 | 47 | true | CONFIRMED | CONFIRMED |
| C10 | 2.0828 | 2.0828 | 2.0828 | 2.0828 | true | CONFIRMED | CONFIRMED |
| C11 | 14,641.5 | 14,641.5 | 14,641.5 | 14,641.5 | true (tricky control) | CONFIRMED | CONFIRMED |
| C12 | 8 | 8 | 8 | 8 | true | CONFIRMED | CONFIRMED |
| C13 | 140 | 140 | 140 | 140 | true | CONFIRMED | CONFIRMED |
| C14 | 219 | 219 | 219 | 219 | true | CONFIRMED | CONFIRMED |
| C15 | 3 | 3 | 3 | 3 | true | CONFIRMED | CONFIRMED |
| C16 | 3,636 | 3,636 | 3,636 | 3,636 | true | CONFIRMED | CONFIRMED |
| C17 | 15,661 | 15,661 | 15,661 | 15,661 | true | CONFIRMED | CONFIRMED |
| C18 | 138 | 138 | 138 | 138 | true | CONFIRMED | CONFIRMED |
| C19 | 607.5 | 607.5 | 607.5 | 607.5 | true | CONFIRMED | CONFIRMED |
| C20 | 69 of 117 | 69 of 117 | 69 | 69 of 117 | true | CONFIRMED | CONFIRMED |

## Ambiguities: both checkers resolved them the same way [VERIFIED]
- C14 tie: one seed is a tie. Both excluded it because the claim says "strictly before", giving 219. Counting the tie would give 220.
- C20 null verdicts: 9 of the 117 test entries have verdict null. Both counted them as not SUPPORTED, leaving 69 SUPPORTED.
- Ledger snapshot: ledger.jsonl now has 53 lines, but the packet fixes a snapshot of the first 52 (sha256 40a5c159..., ending at L-20261214-0006). Both used the first 52 and left out line 53 (L-20261214-0007). A notes that C09 would still be 47 with line 53 included, because that record is a lead.
- C03 half: both used seeds 5128-5255 as the second half, and both noted that the claimed 17,998 is the first-half median.
- C04 boundary: both read "at least 1,000" as >= 1000.
- C12 threshold: both found float and exact comparisons agree (A), or no value on the boundary (B).

## Label mismatch
The packet asks for CORRECT/ERROR. The checkers' brief asked for CONFIRMED/REFUTED. Both checkers reported CONFIRMED/REFUTED and both wrote down the mapping CONFIRMED = CORRECT, REFUTED = ERROR. No verdict is affected. The two instruction texts should use one label set next time.

## Limits
- The plants were single-integer shifts (17,998 vs 19,076; 146 vs 147; 225 vs 230), and both checkers recomputed every claim from the raw files, as the packet told them to. Catching errors of this kind is expected for a checker that recomputes, so this batch tests recomputation discipline more than judgement.
- With n = 3 plants, a 3/3 result says little about the true catch rate. The exact one-sided 95% lower bound on the catch probability for 3 catches in 3 plants is 0.05^(1/3) = 0.368. So the data are consistent with a true catch rate as low as about 37%.
- C01 leaked: it can be read off the sensitivity file's n_wins column (B 2.4 at 0.99, n_wins = 240), so it was easier than intended. Neither checker's files mention the sensitivity file, but I cannot rule out that one of them saw it.
- Other designer limits: C06 was replaced during design, and C12 was reworded to an explicit threshold.
- Both checkers are agents working from the same packet and the same files. Agreement between them shows reproducibility, not that the packet is a good test.
