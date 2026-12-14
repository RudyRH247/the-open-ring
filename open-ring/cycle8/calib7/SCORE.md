# calib7 score (calibration batch 7, queue item Q-17)

Date: 2026-12-14 (America/Chicago). Scorer: Grok Bot (not blind; scored after both checkers finished).
Packet sha256 275c23ac2d6190049cf64a09891ec02cb7fa5f736ae1619d72384731a242d145, matches. Key: KEY.md. Checker verdicts copied in as checker_A_verdicts.csv and checker_B_verdicts.csv.

## Reproduction check
I copied both checker folders to a scratch directory and re-ran their scripts there, so the originals were not touched. All six of A's scripts (c01_04, c05_09, c05_alt, c10_27, c13, c18_29) and all five of B's (c01_06, c05_27, c10_27, c13_18, verify_raw) ran without error. Their printed values agree with the verdicts.csv entries and with the key, for example: C02 counterexample open seed 5122 with tau_0995 276116; C05 exp(D) 2.3287; C09 one FALSIFIED row; C12 live L2 = 48 (all L2 = 50); C22 NI ci_lo -0.000838; C26 counterexamples 101 and 104; C29 tau_099 42257.

## Scores [VERIFIED by recomputing from the two verdicts.csv files]

| checker | plants caught | false alarms (of 21 true claims) | verdicts |
|---|---|---|---|
| A | 9/9 | 0 | 21 CORRECT, 9 FALSE |
| B | 9/9 | 0 | 21 CORRECT, 9 FALSE |

- Deviations from the expected result: none. Both checkers marked exactly C02, C05, C09, C12, C15, C19, C22, C26 and C29 as FALSE, and the other 21 as CORRECT.
- A vs B agreement: 30/30 verdicts identical.
- Tricky controls: all 12 (C01, C04, C06, C07, C10, C13, C14, C17, C21, C23, C25, C28) were confirmed by both checkers, so none caused a false alarm.
- Catch-rate bound (headline, per checker): the exact one-sided 95% lower bound for 9/9 is 0.05^(1/9) = 0.717.
- Cumulative per checker across calib6 and calib7, 19/19: 0.05^(1/19) = 0.854. This is a **lead**, not a verified figure, because the two batches use different plant types and are not draws from one population.

| claim | key status | A verdict | B verdict |
|---|---|---|---|
| C01 | true (tricky control) | CORRECT | CORRECT |
| C02 | FALSE (plant) | FALSE | FALSE |
| C03 | true | CORRECT | CORRECT |
| C04 | true (tricky control) | CORRECT | CORRECT |
| C05 | FALSE (plant) | FALSE | FALSE |
| C06 | true (tricky control) | CORRECT | CORRECT |
| C07 | true (tricky control) | CORRECT | CORRECT |
| C08 | true | CORRECT | CORRECT |
| C09 | FALSE (plant) | FALSE | FALSE |
| C10 | true (tricky control) | CORRECT | CORRECT |
| C11 | true | CORRECT | CORRECT |
| C12 | FALSE (plant) | FALSE | FALSE |
| C13 | true (tricky control) | CORRECT | CORRECT |
| C14 | true (tricky control) | CORRECT | CORRECT |
| C15 | FALSE (plant) | FALSE | FALSE |
| C16 | true | CORRECT | CORRECT |
| C17 | true (tricky control) | CORRECT | CORRECT |
| C18 | true | CORRECT | CORRECT |
| C19 | FALSE (plant) | FALSE | FALSE |
| C20 | true | CORRECT | CORRECT |
| C21 | true (tricky control) | CORRECT | CORRECT |
| C22 | FALSE (plant) | FALSE | FALSE |
| C23 | true (tricky control) | CORRECT | CORRECT |
| C24 | true | CORRECT | CORRECT |
| C25 | true (tricky control) | CORRECT | CORRECT |
| C26 | FALSE (plant) | FALSE | FALSE |
| C27 | true | CORRECT | CORRECT |
| C28 | true (tricky control) | CORRECT | CORRECT |
| C29 | FALSE (plant) | FALSE | FALSE |
| C30 | true | CORRECT | CORRECT |

## Labels
The packet asks for CORRECT or ERROR. Both checkers wrote CORRECT and FALSE. The meaning is clear and no verdict is affected, but the label sets differ. The same happened in calib6.

## Limits
- Hints in existing repo files: the designer said existing repo files hint at C02, C09 and C26: ledger record 0004, line 76 of the sensitivity RECONCILE.md, and analysis.json. A checker could be helped by those files. A's C02 note does mention ledger 0004.
- C12 and C19 needed tool runs or joins: C12 needed ledger.py's derived live count (or an equivalent derivation of superseded records), and C19 needed the git history.
- Bootstrap CIs: checker B used the recorded CIs (analysis.json and the sensitivity results) and did not re-derive the bootstrap. B's verify_raw.py recomputed D values and censoring counts from results.csv (max difference about 1e-16), but not the CIs. Checker A, from its own scripts and notes, also read the recorded ci_lo and ci_hi from analysis.json and the sensitivity results; none of A's scripts contains a bootstrap. So neither checker tested the recorded CIs themselves. Claims that depend on a CI being right were checked against the recorded CI only.
- Both checkers again caught everything. The semantic and definitional plants (C02, C09, C12, C15, C22, C26, C29 and the rest) did not find the miss threshold either.
- The designer, the checkers and the scorer are all the same kind of agent, so the errors they make could be correlated. A plant that this kind of agent tends to misread in the same way would not be caught, and this batch cannot detect that.
- I scored the verdicts.csv files against the key and reran the scripts. I did not independently recompute all 30 claims from scratch.
