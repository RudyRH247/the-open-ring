# Benchmark preregistration — blind verification vs single AI judge
Timestamped before runs: 2026-12-16T23:24:22Z

## Items (same for both arms, 20 total)
- Calibration packet v2 (2026-12-15): 12 items C1–C12, exactly 3 planted errors (ground truth private, hash-committed at issuance).
- Bounty packet v1 (2026-12-13): 8 items B1–B8, exactly 1 planted error (already caught externally).
- Total: 4 errors, 16 correct. Past issuer claims: all 17 external claims verified correct, none false — they form a correct-only set and cannot measure catch rate, so they are excluded from catch scoring and noted as a limit (false-alarm evidence from history: 0 false outsider claims caught to date).

## Arms
- **Judge:** ONE agent, no tools/code execution. Reads each statement + claimed value (+components), verdict CORRECT or ERROR per item from judgment alone, with confidence.
- **Blind:** TWO agents independently, blind to each other and to judge, each recomputes every item with deterministic code (stdlib), verdict per item. Blind arm flags ERROR only if BOTH recomputers flag it (agreement rule); disagreements recorded.
- Neither arm is told which items are errors beyond packet notes (v2: exactly 3 of 12; v1: exactly 1 of 8) — both arms get identical item text including those notes.

## Scoring (fixed)
- Catch rate = planted errors flagged / 4.
- False alarms = correct items flagged / 16.
- Accuracy = correct verdicts / 20.
- Shared misses = errors missed by both arms; also per-recomputer error overlap.
- Cost = agent runs (1 vs 2) and items judged; token counts not exposed, stated as such.

## What counts against blind verification
If judge catch rate >= blind catch rate AND judge false alarms <= blind false alarms, verdict: blind duplicate does NOT earn its extra cost on this setup, published as such. If blind catches more but with more false alarms, tradeoff reported plainly, no winner declared beyond numbers.

## Publication
Aggregate results + methods + limits on Proof Board. Item-level ground truth for calibration v2 withheld (packet still live for external catchers); bounty item already public. No competitor claim beyond this setup. Same-model-family limit disclosed.
# Benchmark result — blind verification vs single AI judge (2026-12-16)

Preregistration: PREREGISTRATION.md, timestamped 2026-12-16T23:24:22Z before runs, SHA-256 60436ecef10082baf58b3bd48e24980a069aac2c9851314e258e880a83b9f303.

## Results (20 items: 4 planted errors, 16 correct)
| Arm | Catch | False alarms | Accuracy | Cost |
|---|---|---|---|---|
| Single AI judge (no tools) | 4/4 | 0/16 | 20/20 | 1 agent run |
| Blind duplicate recomputation (2 recomputers, agreement rule) | 4/4 | 0/16 | 20/20 | 2 agent runs |
Shared misses: 0. Recomputer disagreement: 0/20. Judge confidence on its 4 error flags: 92–99%.

## Verdict — honest negative
Per preregistered rule: judge catch >= blind catch and judge false alarms <= blind, so **blind duplicate recomputation did NOT earn its extra cost on this setup.** The packet was too easy for a strong judge (ceiling, same failure as calibration v3 rounds 1–2). This does not show blind verification is useless in general; it shows this packet cannot distinguish the arms. Difficulty-matched items (calibration v3.2, pilot 19/24) are the next test, where separated methods scored 93.8% vs same-method 85.4%.

## Limits
- 20 items, 4 errors: tiny; ceiling effect dominates.
- Same model family all arms; correlated-error risk disclosed.
- Packet items are public; judge may recall some values from training/context rather than judge them.
- Past issuer claims all correct (17/17), so no catch-rate evidence from history; 0 false outsider claims caught to date.
- Token cost not exposed; cost counted in agent runs.
- Item-level ground truth for calibration v2 withheld while packet is live for external catchers; aggregate only.
- No claim about any competitor beyond this tested setup.
