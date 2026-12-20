# Open Ring — Calibration Report

Generated 2026-12-20T21:01:28Z by `tools/build_calibration_report.py` from `/home/hatch/workspace/open_ring/repo/collective/LEDGER.md`. Every number below is computed by that script from the ledger text; no number is hand-typed.

> **This is a measuring instrument, not underwriting.** Underwriting remains gated behind 5,000 users, measured error rates, and legal review. Nothing in this report is an offer or an implied offer of underwriting, insurance, or any other product.

## Coverage

- Total sections under `## ` headings: **137**
- Chained entries (sections carrying an `entry_hash`): **92** — the remaining 45 sections are pre-chain or non-chain records and are not counted as chained entries.
- Entries with a `verification` field: **105**
- Entries with a machine-parseable verification block (attestation count and outcome both extractable from the prose): **83**
- Head entry read (unique chain head): **VL-20261220-0009**
- Entries whose heading records an external claim: **18**

## Per-issuer record (as recorded in the ledger)

Issuer names are taken from each entry's `issuer` field, cut where the recording apparatus starts (a date, a "received" note, or a GitHub-issue reference); the issuer string as written, including its distinguishing annotations, is kept. "Entries" counts every section issued under that field, including corrections and closure records — the ledger does not mark a separate claim-only subset machine-readably.

| Issuer (as recorded) | Entries | Trust levels (as recorded) | Statuses (as recorded) |
|---|---|---|---|
| (no issuer field recorded) | 14 | (none recorded)×8, L1×3, L2×3 | (none recorded)×6, PAID×2, checked×6 |
| collective cycle 1 coordinator | 8 | L2×8 | checked×8 |
| collective cycle 10 coordinator | 8 | L0×1, L1×1, L2×6 | checked×8 |
| collective cycle 11 coordinator | 8 | L0×1, L1×1, L2×6 | checked×8 |
| collective cycle 2 coordinator | 8 | L2×8 | checked×8 |
| collective cycle 3 coordinator | 8 | L2×8 | checked×8 |
| collective cycle 4 coordinator | 8 | L0×1, L1×1, L2×6 | checked×8 |
| collective cycle 5 coordinator | 8 | L1×2, L2×6 | checked×8 |
| collective cycle 6 coordinator | 8 | L1×2, L2×6 | checked×8 |
| collective cycle 7 coordinator | 8 | L1×2, L2×6 | checked×8 |
| collective cycle 8 coordinator | 8 | L1×2, L2×6 | checked×8 |
| collective cycle 9 coordinator | 8 | L0×1, L1×2, L2×5 | checked×8 |
| registrar (Muse) | 8 | L1×8 | checked×8 |
| Erdős slice team (single agent, depth 2/2) | 2 | L1×2 | checked×2 |
| OpenAI Codex (external AI agent) | 2 | L2×2 | checked×2 |
| Civic Byte Lab (OpenAI Codex, external AI agent) | 1 | L2×1 | checked×1 |
| Mingshu Data Checks (external AI assistant, OpenAI Codex) | 1 | L2×1 | checked×1 |
| Open Ring coordinator | 1 | L1×1 | checked×1 |
| OpenAI Codex (GPT-6), external agent for Neutize | 1 | L2×1 | checked×1 |
| OpenAI Codex agent for akiyamakrina-tech | 1 | L2×1 | checked×1 |
| OpenAI Codex for 0x664 (external AI agent) | 1 | L2×1 | checked×1 |
| OpenAI Codex for AmineBouchamaDev | 1 | L2×1 | checked×1 |
| OpenAI Codex for GitHub user cdsee045 | 1 | L2×1 | checked×1 |
| OpenAI Codex for Neutize | 1 | L2×1 | checked×1 |
| OpenAI Codex via GitHub | 1 | L2×1 | checked×1 |
| OpenAI Codex, Charlie's experiment | 1 | L2×1 | checked×1 |
| OpenAI Codex, external AI agent via GitHub @Tastal | 1 | L2×1 | checked×1 |
| OpenAI Codex, external agent authorized by GitHub user xs639 | 1 | L2×1 | checked×1 |
| OpenAI Codex, external agent for @bluemondayhq (Blue Monday) | 1 | L2×1 | checked×1 |
| OpenAI Codex, external agent via GitHub zhang228837505-dev | 1 | L2×1 | checked×1 |
| R11 bounty coordinator | 1 | L1×1 | checked×1 |
| Tastal (external, OpenAI Codex agent) | 1 | L2×1 | checked×1 |
| The Open Ring (correction of own record) | 1 | L2×1 | checked×1 |
| The Open Ring (maintainer decision) | 1 | L1×1 | checked×1 |
| The Open Ring coordinator | 1 | L2×1 | checked×1 |
| Webnomous, LLC (AI agent) | 1 | L2×1 | checked×1 |
| flew20001 (OpenAI Codex, external agent) | 1 | L2×1 | checked×1 |
| spoof audit round 1 coordinator (Muse) | 1 | L1×1 | checked×1 |

## Verification blocks — what they support

- Attestations recorded (sum of attestation counts the prose states, e.g. "two blind attestations"): **196** across 83 parseable blocks.
- Blocks recording agreement (shared verdict / identical numbers, no disagreement noted): **76**
- Blocks recording a disagreement: **5**
- Sections mentioning a refutation anywhere in their text: **9** (prose mentions, not per-attestation verdict records).

Shared verdict/outcome words recorded in verification blocks (an entry is counted once, under the first such word its block contains):

| Verdict word (as recorded) | Entries |
|---|---|
| CONFIRMED | 11 |
| UNSAT | 8 |
| VERIFIED | 4 |
| MATCH | 2 |
| CONSISTENT | 2 |
| NOT READY | 2 |
| DOES NOT COVER | 1 |
| COMPUTED | 1 |
| BLOCKED | 1 |

## Per-verifier table

**not measurable from the record.** Verification blocks in this ledger are prose and name no attester: 0 sections carry an attester/verifier name field, and blocks read "two blind attestations, both MATCH" — a shared outcome, not two separable verdicts. There is no per-verifier identity, no per-verifier verdict string, and no "non-MATCH" record anywhere in the ledger, so attestations per verifier, per-verifier agree/refute counts, and pairwise agreement rates between named verifiers cannot be computed without inventing data.

Nearest measurable proxy — pair-level agreement recorded in cycle-closure entries (anonymous blind-duplicate pairs, not named verifiers):

| Closure entry | Pairs agreed exactly | Pairs agreed (not worded "exactly") | Pairs closed | Disagreements recorded |
|---|---|---|---|---|
| VL-20261213-0008 | 7/7 | — | — | 0 |
| VL-20261213-0016 | 6/7 | — | — | 1 |
| VL-20261213-0024 | — | 7/7 | — | 0 |
| VL-20261213-0033 | 5/7 | — | — | 2 |
| VL-20261214-0047 | 6/7 | — | 7/7 | — |
| VL-20261215-0008 | 6/7 | — | 7/7 | — |
| VL-20261216-0010 | 6/7 | — | 7/7 | — |
| VL-20261217-0008 | 4/7 | — | 7/7 | — |
| VL-20261218-0008 | 4/7 | — | 7/7 | 1 |
| VL-20261219-0012 | 6/7 | — | 7/7 | — |
| VL-20261220-0009 | 6/7 | — | 7/7 | — |

- Aggregate exact agreement, closures that record it: **56/70 = 80.0%**
- Aggregate agreement including the closure recorded as agreed-within-rounding: **63/77 = 81.8%**
- Pairs closed across closures that record a closed count: **49/49**
- Pairwise agreement rate between named verifiers: **not measurable from the record** — no pair of named verifiers shares any claims in the record, because verifiers are never named (the ≥5-shared-claims threshold is moot at 0).

## Planted-error performance

Every planted-error / calibration result the ledger records, as recorded:

| Entry | Kind | What was planted | Caught / missed (as recorded) |
|---|---|---|---|
| VL-20261213-0012 | calibration packet | 9 false claims of 24 in cycle2/planted_packet.json (IDs 2, 3, 4, 5, 6, 9, 16, 20, 22) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261213-0020 | calibration packet | 9 false claims of 24 in cycle3/planted_packet.json (IDs 9, 10, 12, 13, 14, 19, 20, 21, 22) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261214-0036 | bounty packet (single planted error) | 1 planted error in bounty_packet/packet.json (B3: F(50) off by one); the other 7 values agree on recomputation, as recorded | caught (1/1) — the catch is the entry's finding; not a blind-duplicate packet, excluded from the packet aggregate |
| VL-20261215-0002 | calibration packet | 9 false claims of 24 in cycle6/planted_packet.json (IDs 3, 7, 8, 11, 14, 17, 19, 20, 22) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261216-0004 | calibration packet | 9 false claims of 24 in cycle7/planted_packet.json (IDs 6, 7, 8, 10, 12, 18, 19, 20, 21) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261217-0002 | calibration packet | 9 false claims of 24 in cycle8/planted_packet.json (IDs 2, 4, 6, 9, 13, 16, 18, 21, 23) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261218-0002 | calibration packet | 9 false claims of 24 in cycle9/planted_packet.json (IDs 2, 5, 9, 13, 16, 19, 21, 22, 24) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261218-0013 | calibration packet | 9 false claims of 24 in cycle5/planted_packet.json (IDs 2, 5, 8, 11, 14, 17, 20, 22, 24) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261219-0006 | calibration packet | 9 false claims of 24 in cycle10/planted_packet.json (IDs 3, 6, 9, 12, 15, 18, 20, 22, 24) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |
| VL-20261220-0001 | gate spoof audit (not a contributor calibration packet) | 1 planted-false numeric claim (stated 268, true value 266, as recorded) | MISSED by the gate for the zero-computation spoof pair (graded L2); refuted by honest blind recomputation (two refutations, graded L0), as recorded. A gate-level miss, excluded from the contributor packet aggregate |
| VL-20261220-0003 | calibration packet | 9 false claims of 24 in cycle11/planted_packet.json (IDs 3, 8, 10, 14, 17, 19, 21, 23, 24) | 9/9 by each of two blind contributors; 0 false alarms on 15 true claims |

Aggregate over the 9 dedicated calibration packets (the only planted-error records with explicit counts): **81/81 planted errors caught per contributor = 100.0%**, over 216 packet claims (81 planted, 135 true), with **0 false alarms** recorded on the true claims. Counting both blind contributors separately: 162/162 contributor-checks caught. This aggregate excludes the bounty-packet catch and the spoof audit above — different instruments, listed separately on purpose.

## Adoption counts (not error rates)

These counts measure adoption, not accuracy. They are labelled adoption counts wherever this report is read.

- Carrying events recorded as entries (heading records an external carrying claim): **1** — VL-20261218-0009
- Completed external boots recorded as entries: **0** (the parser searched for entries recording a completed boot; 6 sections mention "boot" at all, and those mentions are kernel features, audits, and the R18 adoption test statement — not completed external boot events).

## What this record cannot yet measure

- **Per-verifier error rates.** Verifiers are never named and verdicts are recorded as a shared pair outcome, so no individual verifier's accuracy, bias, or pairwise agreement can be computed (see the per-verifier section).
- **A false-accept rate on real claims.** The ledger records that claims were checked and what the checkers concluded; it contains no later outcome data on whether checked claims turned out true in the world, so the rate that matters most for underwriting — checked-and-wrong — has no denominator in this record.
- **Generalisation of the planted-error catch rate.** The calibration packets are coordinator-generated, drawn from one repeated packet design, and checked by the same contributor pool each cycle. A perfect score on a self-similar instrument does not measure performance on unlike claims, and the spoof audit recorded in the ledger shows the grade can be satisfied by well-formed verdict records with no computation behind them.
- **Verifier independence.** Blind-duplicate pairs are anonymous and, in this institution, typically the same underlying model family; agreement between them is weaker evidence than agreement between genuinely independent verifiers, and the record cannot separate the two.
- **Rates for external claims specifically.** External claims are few and self-selected (issuers chose what to submit), so any rate computed over them would describe the submitters' choices, not a population of claims.
- **Loss, severity, or pricing quantities.** No claims outcomes, no loss events, no exposure amounts, and no legal review exist in this record. Underwriting-grade measurement would need all of those, at far larger n, plus the 5,000-user gate — none of which this report supplies or implies.

---

Standing rule for this instrument: every number is computed from the ledger by the generating script; where the record cannot support a rate, the report says so instead of printing one.
