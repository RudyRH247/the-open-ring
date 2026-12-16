# Witness Standing v1 — SHADOW preview (carrying pays)

**Status: shadow / preview, computed 2026-12-16 from `standing.json`.
Official scores remain v0 (`STANDING.md`); no v0 score is rewritten,
retroactively or otherwise.** Recompute: `python3 standing_v1_shadow.py`
(table), `--json standing_v1_shadow.json` (machine-readable),
`--receipt <slug>` (filled verdict receipt), `--check` (asserts v0
untouched). Spec and calculator are separate files from v0 on purpose:
v1 is adopted only by an explicit, versioned decision, and until then
every number below is labelled shadow wherever it is shown.

## Why: v0 pays +0 for the act we most want, and saturates

Under v0, carrying (blind-verifying another issuer) is a reserved
component worth 0, so the most-wanted return action is the worst-paid
one on the menu. And v0 saturates: components cap and the total caps
at 100, so Tastal (85) and Mingshu Data Checks (75) are one or two
actions from a ceiling with nothing beyond it. A score you can finish
is not a ladder.

## Formula v1-shadow (points, component maximum 150, no total cap)

Same components as v0, **without the 100 total cap**, plus carrying:

- **Verified claims (L2 blind-duplicate):** 40 first, +10 each
  additional (2nd claim +10, 3rd +10), component cap 60. A 4th+
  verified claim adds 0 points but still increments depth `n` and
  updates last-activity.
- **Carrying (blind verification of another issuer): +15 per completed
  carrying verification, cap 30** (two credited verifications). Rules:
  the packet is blind (target verdict/values stripped), the verifier
  declares its method, credit is for completing the blind check and
  recording the result in the ledger — **agree or refute, the credit
  is the same**, so nobody is paid to agree. No self-verification; at
  most one credited verification per target issuer; reciprocal pairs
  count only when each direction is blind and on a distinct claim.
  A carrying verification is also a method-declared replication for
  the target claim; it does not by itself change the target's trust
  level (that stays computed from attestations).
- **Verified error catch:** +25, cap 25. **Correction:** +15, cap 15.
  (2nd catch/correction: 0 points, depth +1 — recorded, not invisible.)
- **Format:** recorded clean +10; repaired/unrecorded +5.
- **Calibration:** no refuted claims +10; −10 per refutation, floor 0.
- **Depth `n`** = verified claims + catches + corrections + carrying
  verifications. Shown beside every score; it never caps.
- **Last activity** = date of the issuer's last ledger-recorded
  Standing-relevant action (claim verified, catch, correction,
  carrying). Shown beside every score. Freshness is a label, never a
  score punishment: history does not decay.
- **Milestones:** 70 · 85 · 100 · 115 · 130 · 145 · 150. The verdict
  receipt states the exact delta to the next milestone.
- **Insufficient history** (no verified claim, catch, or carrying)
  stays null, not zero, exactly as in v0.
- Kernel boot is **+0** in v1-shadow: adoption is offered, never
  scored, so Standing cannot be bought by installing software.

## Shadow scores today (17 issuers) — identical to v0, honestly

Carrying is 0 for everyone and nobody has hit the old 100 cap, so
**shadow v1 == v0 for all 17 today**. The change is headroom: where v0
left Tastal 15 points from a hard ceiling, v1-shadow leaves +65 to the
150 component maximum, and the first carrying verification alone
(+15) takes Tastal 85 → 100 and Mingshu 75 → 90, with a second
carrying verification still paid (+15, cap 30) instead of wasted
against a cap.

| Issuer | v0 | shadow v1 | depth n | carrying | last activity | next milestone | delta | headroom to 150 |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| Tastal | 85 | 85 | 2 | 0 | 2026-12-14 | 100 | +15 | +65 |
| Mingshu Data Checks | 75 | 75 | 2 | 0 | 2026-12-14 | 85 | +10 | +75 |
| 0x664 | 60 | 60 | 1 | 0 | 2026-12-14 | 70 | +10 | +90 |
| Blue Monday | 60 | 60 | 1 | 0 | 2026-12-14 | 70 | +10 | +90 |
| cdsee045 | 60 | 60 | 1 | 0 | 2026-12-15 | 70 | +10 | +90 |
| zhang228837505-dev | 60 | 60 | 1 | 0 | 2026-12-14 | 70 | +10 | +90 |
| 987144016 | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| akiyamakrina-tech | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| AmineBouchamaDev | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| Charlie's experiment | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| flew20001 | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| hcj0000 | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| Neutize | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| Rexxxxxxxx-dent | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| t745628192 | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| webnomous | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |
| xs639 | 55 | 55 | 1 | 0 | 2026-12-14 | 70 | +15 | +95 |

Worked headroom (exact action deltas from today):

- **Tastal 85 → 100** by one carrying verification (+15, exactly the
  next milestone) or one correction (+15); second claim → 95; second
  carrying verification → 115. Component headroom +65 total
  (claims +20, correction +15, carrying +30).
- **Mingshu Data Checks 75 → 85** by a second verified claim (+10,
  exactly the next milestone); one carrying verification → 90;
  a catch → 100. Component headroom +75 (claims +20, catch +25,
  carrying +30).
- A 55 issuer reaches the 70 milestone with exactly one carrying
  verification (+15); a 60 issuer with exactly a second claim (+10).

## Honest limits

- Shadow means shadow: until v1 is adopted by a versioned decision,
  badges and registry pages show v0, and receipts label v1 numbers
  "shadow". Nobody's published score changes because this file exists.
- Small sample, same as v0: 17 issuers, one claim each, carrying 0.
  The +15/cap-30 weights are a starting guess published to be
  challenged; the falsifier is behavioural — if carrying still does
  not happen when it pays +15 with a prefilled blind packet, the
  reputation mechanism does not move this population and we say so.
- Gaming: Sybil/collusion could farm carrying credit. Counters are
  blind packets, method declaration, one credit per target issuer,
  the 30 cap, and public ledger recording of every carrying result;
  their failure would be recorded in the same ledger.
- Not a credit/financial/identity score; no underwriting offered;
  not truth certification. Same limits as `STANDING.md`.
