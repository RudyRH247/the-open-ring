# calib6 score (calibration batch 6)

Date: 2026-12-14 (America/Chicago). Scorer: Grok Bot (not blind; scored after both checkers finished).
Packet sha256 4d8ee166910c3ddd93118fd36ded074f89e7c4bec06e2a6a7b37b2dee264ee49, matches. Key: KEY.md. Checker verdicts copied in as checker_A_verdicts.csv and checker_B_verdicts.csv.

## Scores [VERIFIED by recomputing from the two verdicts.csv files]

| checker | plants caught | false alarms (of 20 true claims) | verdicts |
|---|---|---|---|
| A | 10/10 | 0 | 20 CORRECT, 10 FALSE |
| B | 10/10 | 0 | 20 CORRECT, 10 FALSE |

- Deviations from the expected result: none. Both checkers refuted exactly C03, C06, C10, C12, C16, C19, C21, C25, C27 and C30, and confirmed the other 20.
- A vs B agreement: 30/30 verdicts identical.
- Recomputed values: both checkers' recomputed values match the key's true values on all 30 claims, including all 10 plants. Their stated values match the key's stated values on all 30.
- Catch-rate bound: the exact one-sided 95% lower bound on the catch probability is 0.05^(1/10) = 0.741 per checker with 10/10. The headline is the per-checker figure. Pooling both checkers (20/20) would give 0.861, but the two checkers are not independent, so the pooled figure overstates the evidence.
- False-alarm bound: 0 false alarms in 20 true claims per checker gives a one-sided 95% upper bound on the false-alarm rate of 1 - 0.05^(1/20) = 0.139.

| claim | stated | key true value | A recomputed | B recomputed | key status | A verdict | B verdict |
|---|---|---|---|---|---|---|---|
| C01 | 19564.6 | 19,564.6 | 19564.6 | 19564.6 | true | CORRECT | CORRECT |
| C02 | 124 | 124 | 124 | 124 | true | CORRECT | CORRECT |
| C03 | 126 | 124 | 124 | 124 | FALSE (plant) | FALSE | FALSE |
| C04 | 16894.0 | 16,894.0 | 16894.0 | 16894.0 | true | CORRECT | CORRECT |
| C05 | 2 | 2 | 2 | 2 | true | CORRECT | CORRECT |
| C06 | 19710.0 | 19,701.5 | 19701.5 | 19701.5 | FALSE (plant) | FALSE | FALSE |
| C07 | 1.9998 | 1.9998 | 1.9998 | 1.9998 | true | CORRECT | CORRECT |
| C08 | 239 | 239 | 239 | 239 | true | CORRECT | CORRECT |
| C09 | 0.9297 | 0.9297 | 0.9297 | 0.9297 | true | CORRECT | CORRECT |
| C10 | 136 | 120 | 120 | 120 | FALSE (plant) | FALSE | FALSE |
| C11 | 0.7837 | 0.7837 | 0.7837 | 0.7837 | true | CORRECT | CORRECT |
| C12 | 15317.0 | 15,521.0 | 15521.0 | 15521.0 | FALSE (plant) | FALSE | FALSE |
| C13 | 6 | 6 | 6 | 6 | true | CORRECT | CORRECT |
| C14 | 5019.3 | 5,019.3 | 5019.3 | 5019.3 | true | CORRECT | CORRECT |
| C15 | 0.5781 | 0.5781 | 0.5781 | 0.5781 | true | CORRECT | CORRECT |
| C16 | 10 | 13 | 13 | 13 | FALSE (plant) | FALSE | FALSE |
| C17 | 442830 | 442,830 | 442830 (A) / 442830 (B) | A=442830 B=442830 | true | CORRECT | CORRECT |
| C18 | 14901.0 | 14,901.0 | 14901.0 | 14901.0 | true | CORRECT | CORRECT |
| C19 | 6.6 | 395.2 | 395.2 | 395.2 | FALSE (plant) | FALSE | FALSE |
| C20 | 21 | 21 | 21 | 21 | true | CORRECT | CORRECT |
| C21 | 4 | 5 | 5 | 5 | FALSE (plant) | FALSE | FALSE |
| C22 | 3.84 | 3.84 | 3.84 | 3.84 | true | CORRECT | CORRECT |
| C23 | 241 | 241 | 241 | 241 | true | CORRECT | CORRECT |
| C24 | 2395 | 2,395 | 2395 | 2395 | true | CORRECT | CORRECT |
| C25 | 295576 | 295,296 | 295296 | 295296 | FALSE (plant) | FALSE | FALSE |
| C26 | 98 | 98 | 98 | 98 | true | CORRECT | CORRECT |
| C27 | 2.2832 | 2.2833 | 2.2833 | 2.2833 | FALSE (plant) | FALSE | FALSE |
| C28 | 8 | 8 | 8 | 8 | true | CORRECT | CORRECT |
| C29 | 0.0315 | 0.0315 | 0.0315 | 0.0315 | true | CORRECT | CORRECT |
| C30 | 45098.7 | 47,090.1 | 47090.1 | 47090.1 | FALSE (plant) | FALSE | FALSE |

## Labels
The packet asks for CORRECT or ERROR. Both checkers wrote CORRECT and FALSE, not ERROR. The meaning is clear (FALSE = ERROR) and no verdict is affected, but the label sets differ.

## Ambiguities
- The brief for this job says both checkers flagged ambiguity on C19 and C21 but resolved it the intended way. In the files I have, only A says so explicitly: A's C19 note calls the stated 6.6 a unit error, and A's C21 note says 4 holds only if the count is restricted to verified records, while the claim says "whatever their label". B's notes for C19 and C21 give only the computation ("jobs/wall*60", "records dated 12-14 trust L2") and do not mention an ambiguity. Both reached the intended values, 395.2 and 5. So the statement is confirmed for A and not visible in B's output.
- A labels its C19 note "lead: planted units slip". That is A's guess about the design, not a key fact.

## Limits
- Both checkers finished in under a minute and caught everything, including the 4th-decimal plant (C27). The batch still did not find the miss threshold. calib7 needs harder plant types: semantic or definitional errors, plausible but wrong conventions, claims that need multi-file joins, and fewer explicit conventions.
- The designer said small-integer plants cannot be fully grep-checked.
- C03's true value (124) happens to equal C02's stated value (124). A checker that mixed the two claims up could still land on the right number.
- The two checkers could share a parsing bug on claims that have the same derivation, so their agreement is weaker evidence than two fully independent methods would be.
- Both checkers are agents working from the same packet and the same files. Agreement shows reproducibility, not that the packet is a hard test.
- I did not rerun the checkers' scripts. I scored their verdicts.csv files and checked the values against the key.
