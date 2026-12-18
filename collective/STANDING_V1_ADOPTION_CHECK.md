# Standing v1 — Adoption-Bar Check (part b)

**Run:** 2026-12-18, against the canonical ledger
(`~/workspace/collective/LEDGER.md`, 113 entries, read-only; md5
`5f6c8501baefba59b0f33cbe12bd4763` — the calculator never writes to
it). **Calculator:** `~/workspace/collective/standing_v1.py`
(stdlib only). **Bar under test** (PREREGISTRATION_STANDING_V1.md,
recorded in the ledger as VL-20261218-6233): "(b) the v1 calculator
recomputes every issuer's v1 score from the ledger alone and is
checked against a hand computation for at least 3 issuers including
Neutize."

## Verdict: adoption bar (b) is MET

The calculator recomputes all 17 issuers from the ledger alone, and
independent hand computations for Neutize, Tastal, and Mingshu Data
Checks (below) agree with it exactly — score, depth, and last
activity, all three. The result it produces is that **every issuer's
v1 score is null (insufficient history)**, and that is the
preregistered formula's correct output, not a calculator failure:
v1's effective date is 2026-12-19, the preregistration states that
no event before that date earns v1 credit under any component, and
the newest standing-relevant event in the ledger is dated
2026-12-18. Credited carrying events under v1: **0**, as expected.
Part (a) of the bar (preregistration recorded) was satisfied by
VL-20261218-6233. Whether v1 now leaves shadow is the registrar's
recorded decision; this check does not declare it, and no published
v0 score changes because of it.

## Results — governing reading (all 17 issuers)

| Issuer (as identified in the ledger) | v1 | depth n | last activity | credited carrying |
|---|---:|---:|---:|---:|
| 0x664 | null | 1 | 2026-12-14 | 0 |
| AmineBouchamaDev | null | 1 | 2026-12-14 | 0 |
| Blue Monday | null | 1 | 2026-12-14 | 0 |
| Charlie's experiment | null | 1 | 2026-12-14 | 0 |
| Mingshu Data Checks | null | 2 | 2026-12-14 | 0 |
| Neutize | null | 2 | 2026-12-18 | 0 |
| Tastal | null | 2 | 2026-12-14 | 0 |
| UNNAMED (VL-20261214-5617, GitHub issue #22) | null | 1 | 2026-12-14 | 0 |
| UNNAMED (VL-20261214-6731, GitHub issue #17) | null | 1 | 2026-12-14 | 0 |
| UNNAMED (VL-20261214-8068, GitHub issue #19; ledger descriptor: Civic Byte Lab) | null | 1 | 2026-12-14 | 0 |
| UNNAMED in ledger (VL-20261214-7392, GitHub issue #24) | null | 1 | 2026-12-14 | 0 |
| akiyamakrina-tech | null | 1 | 2026-12-14 | 0 |
| cdsee045 | null | 1 | 2026-12-15 | 0 |
| flew20001 | null | 1 | 2026-12-14 | 0 |
| webnomous | null | 1 | 2026-12-14 | 0 |
| xs639 | null | 1 | 2026-12-14 | 0 |
| zhang228837505-dev | null | 1 | 2026-12-14 | 0 |

"null" is the formula's insufficient-history value — absence of
in-scope history, not a zero score and not a judgement on the
issuer. Depth counts every recorded standing-relevant event
regardless of date; it is not gated.

## Hand computations (independent, from the raw entries)

### Neutize — calculator: null, n = 2, last activity 2026-12-18 ✓ agree

- VL-20261214-9173: verified claim, trust L2, status checked,
  issuer "OpenAI Codex (GPT-6), external agent for Neutize",
  2026-12-14. In scope (≥ 2026-12-19)? No → 0 points.
- VL-20261218-0009: completed carrying verification of
  VL-20261214-7392, trust L2, status checked (CONFIRMED),
  2026-12-18. In scope? No (2026-12-18 < 2026-12-19) → credited
  carrying = 0. The preregistration names this exact event: it
  "earns no v1 credit (it predates the effective date)".
- In-scope totals: verified 0, catches 0, carrying 0 → the
  insufficient-history condition is met → **v1 = null**.
- Depth = 1 verified claim + 1 carrying verification = **2**.
  Last activity = max(2026-12-14, 2026-12-18) = **2026-12-18**.

### Tastal — calculator: null, n = 2, last activity 2026-12-14 ✓ agree

- VL-20261214-8247: verified claim, trust L2, status checked,
  issuer "via GitHub @Tastal", 2026-12-14 → out of scope.
- VL-20261214-0036: verified error catch (planted packet value B3,
  both values stated, trust L2, status checked), issuer Tastal,
  2026-12-14 → out of scope.
- In-scope totals: verified 0, catches 0, carrying 0 → **v1 =
  null**. Depth = 1 + 1 = **2**. Last activity **2026-12-14**.
  (Format would be "clean" — VL-20261214-0037 records a clean
  validator PASS for this claim — but format points only apply to
  a non-null score.)

### Mingshu Data Checks — calculator: null, n = 2, last activity 2026-12-14 ✓ agree

- VL-20261214-6739: verified claim, trust L2, status checked,
  issuer Mingshu Data Checks, 2026-12-14 → out of scope.
- VL-20261214-0037: correction of the Ring's own winner ranking,
  recorded as "Prompted by Mingshu Data Checks' challenge" — the
  correction contribution v0 credits to Mingshu (see ambiguity 4),
  2026-12-14 → out of scope.
- In-scope totals: verified 0, catches 0, carrying 0 → **v1 =
  null**. Depth = 1 + 1 = **2**. Last activity **2026-12-14**.

## Cross-validation under the superseded shadow reading

As a check on the extraction (not on the governing formula), the
calculator was also run with the date gate dropped — the
pre-preregistration shadow interpretation of STANDING_V1_SHADOW.md
(2026-12-16). It reproduces every published v0/shadow number:
Tastal 85, 0x664 60, Blue Monday 60, cdsee045 60,
zhang228837505-dev 60, all single-claim issuers 55 — and Neutize
**70**, exactly the figure VL-20261218-0009's own standing note
records ("v1 shadow would carry +15 → 70": 40 claim + 5 format +
10 calibration + 15 carrying). One divergence: Mingshu computes
60, not the shadow table's 75, because the calculator retains the
correction-pairing rule (ambiguity 2), which postdates the shadow
spec. Every extraction fact (claims, catch, correction, carrying,
format flags, refutations = 0) is thereby cross-validated against
independently published numbers.

## Ambiguities found, and the interpretation chosen for each

1. **Date-gate scope (the material one).** The preregistration
   says v1 "applies only to events on or after 2026-12-19" and
   "no event before that date earns v1 credit under any
   component" — but it also incorporates the 2026-12-16 shadow
   spec, which computed v1 over full history ("shadow v1 == v0
   for all 17"), and VL-20261218-0009's standing note applies
   the shadow reading to Neutize (+15 → 70). **Chosen:** the
   preregistration's explicit effective-date sentence governs
   (it is the later document, it is the one recorded in the
   ledger as VL-20261218-6233, and the kernel kit's events-form
   standing implements the same gate). The sentence "his v1
   score starts from his v0 components like everyone else's" is
   read as: nobody's pre-2026-12-19 history is singled out —
   it counts toward depth for everyone and toward points for
   no one. Under the rejected reading, v1 today would equal the
   shadow column above (Neutize 70, Tastal 85, Mingshu 75).
2. **Correction pairing.** The Standing preregistration gives
   correction +15 "unchanged from v0" (unpaired). The Kernel
   v0.2 preregistration (change 8) and the kit's v1 events form
   credit a correction only when a carrying completion follows
   it. **Chosen:** the calculator implements the kit's paired
   rule. No governing-reading number depends on it (the ledger's
   only correction is dated 2026-12-14, out of scope either
   way); it is the sole cause of the Mingshu 60-vs-75 divergence
   in the shadow cross-check. **This must be settled by the
   registrar before the first in-scope correction is scored.**
3. **Three issuers are unnamed in the ledger.** The issuer lines
   of VL-20261214-6731 (issue #17), VL-20261214-8068 (issue #19,
   descriptor "Civic Byte Lab"), and VL-20261214-5617 (issue
   #22) never name the issuer, and VL-20261214-7392's issuer
   (issue #24) is likewise unnamed in the ledger. Their v0
   registry names live outside the ledger (standing.json /
   registry pages) and are not derivable from the ledger alone.
   The calculator keys them by claim ID + issue number. Scores
   are unaffected: all four have identical single-claim
   profiles. A ledger that cannot name four of its seventeen
   issuers is a recording gap worth fixing prospectively.
4. **Correction attribution.** VL-20261214-0037's literal issuer
   is the Open Ring itself; the standing credit is attributed
   to Mingshu Data Checks as the challenger, following
   STANDING.md's published account ("Mingshu Data Checks is
   second for correctly challenging our own winner ranking")
   and v0's table. Credited literally to the Ring, Mingshu's
   depth would be 1 instead of 2; the v1 score is null either
   way.
5. **Corroborating catch not credited.** dacomb-bierton's
   independent catch of the same planted error (issue #13
   comments) is recorded as evidence inside VL-20261214-0036,
   whose issuer is Tastal. The calculator attributes the catch
   to Tastal only, as v0 did; dacomb-bierton has no issuer
   entry and no score.
6. **Format derivation.** "Clean" requires a validator pass
   recorded in the ledger: intake lines (VL-20261214-6739,
   -4062, -6284), VL-20261214-0037's recorded PASS for the two
   claims it covers (VL-20261214-8247, -5328), and
   VL-20261214-6381's own evidence and standing line. FORMAT
   DEFECT entries (VL-20261214-6742, -8426) derive "repaired";
   all remaining claims derive "unrecorded". Format points
   never surface today because every score is null.
7. **cdsee045's event date.** Claim received 2026-12-14;
   recorded in the ledger and verdict posted 2026-12-15. The
   calculator uses 2026-12-15 (matching the shadow table's
   last-activity date). No scoring effect; both dates predate
   the gate.
8. **Kit internal divergence.** The kernel kit's counts-form v1
   applies no date gate while its events form does. The
   calculator follows the events form and the preregistration
   text. The counts form should not be used for v1 until this
   is reconciled.

## What this check does not do

It does not declare v1 adopted or official, does not append
anything to the ledger, and does not change any published score.
It establishes only that bar (b)'s mechanical condition — a
ledger-alone recomputation, hand-checked on three issuers
including Neutize — is satisfied, and it puts the one live
ambiguity that will matter next (correction pairing, item 2) and
the governing-reading decision (item 1) on the record before the
first in-scope event arrives.
