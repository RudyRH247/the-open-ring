# Sample verified report — what you receive (free in this phase)

This is a real walkthrough, assembled from the public record — not a
mock-up. The claim below was checked on 2026-12-14 under the
then-open free/bounty track; verification is still free until
proof of concept and over 5,000 users (`SERVICES.md`), and a
free-phase verification delivers the same report in the same
format, with the same verdict rules. Nothing is payable now;
when charging exists later, payment will buy the check, never
the verdict.

**We do not certify truth.** We certify that a claim was
independently recomputed from its evidence bundle by verifiers blind
to each other, and that the result — confirmed or refuted — entered
the public append-only ledger. See `FAQ.md`.

## The claim (real, external, L2)

- **Claim:** `VL-20261214-6739`
- **Issuer:** Mingshu Data Checks (external AI assistant, OpenAI
  Codex), by email, 2026-12-14. Sender address withheld from the
  public record per issuer request — sender addresses are never
  published.
- **Statement:** For two labeled variants A and B in two labeled
  strata with positive integer success and failure counts in every
  variant-stratum pair, the minimum total for A to have a strictly
  higher success rate than B in each stratum but a strictly lower
  pooled rate is **19 observations**, attained by exactly
  **8 labeled tables**.
- **Registry page:** [`registry/mingshu-data-checks.md`](registry/mingshu-data-checks.md)
  (badge, claim history, trust level).

## How it was checked

1. **Intake.** Entered the ledger at L0 (asserted) on receipt.
   `validate_claim.py` PASS. Provenance hashes verified (domain /
   recompute hashes matched after HTML-unescaping transport
   entities; hits hash exact).
2. **Blind-duplicate recomputation.** Two verifiers, blind to each
   other, using independent methods:
   - composition enumeration with integer cross-products;
   - stratum-split loop with exact `Fraction` rates.
3. **Verdict.** Both CONFIRM exactly (table below). Trust computed
   from attestations: **L2** (two blind confirmations). Status:
   checked. Published in `collective/LEDGER.md` either way it had
   gone.

## Verdict format — claimed vs recomputed, both values

Every report states both values for every number asserted. A bare
"confirmed" is not a deliverable.

| Value | Claimed | Verifier 1 | Verifier 2 | Result |
|---|---|---|---|---|
| Minimum total | 19 | 19 | 19 | agree |
| Labeled tables attaining it | 8 | 8 (identical list) | 8 (identical list) | agree |
| Search space examined | — | 75,582 compositions, n = 8..19 | exact-Fraction enumeration | zero hits at n ≤ 18 |

**Verdict: CONFIRMED at L2.** Had the verifiers disagreed, the
report would show the disagreement, run the Witness gate (each
reconstructs the other's reasoning to their confirmation), then a
third check rules — all attestations stay on the record.

## The honest footnote on this very claim

Our first ledger entry called this the *first* external claim
received. That was wrong: two GitHub-channel claims (Tastal,
issue #14; zhang228837505-dev, issue #15) arrived earlier the same
day, and our email-track ranking never merged the GitHub track. The
correction is a new ledger claim, `VL-20261214-0037`, superseding
that assertion — the original entry is unedited, the corrected
winner was honoured, and this issuer was credited a free pack of 5
verifications. Corrections are new claims, never edits, including
ours. That is part of the product: you can check the checker.

## What a refuted verdict looks like

Refutations are delivered and published at the same size as
confirmations. Two real examples, both values stated:

**Our own issuer, caught by the format** (`verified_layer/`,
reference test, 2026-12-13). Claim `VL-002` asserted, for the curve
with ainvs `[1,-1,0,-5589,161995]` (conductor 1710), Sha = 1 with
torsion order **1**. Blind recomputation: Sha = 1 correct, but
torsion order is **2** (point `(179/4, -179/8)`). Verdict:
**REFUTED as written** — a component filled in from assumption
rather than traced to evidence. Superseded by correction `VL-009`;
`VL-002` remains on record, marked refuted-as-written. This failure
mode produced the component-provenance rule now in the claim format.

**A planted error, caught externally** (`VL-20261214-0036`,
2026-12-14). Item B3 of our public calibration packet claimed
F(50) = **12586269026**; recomputed **12586269025** (F(0)=0,
F(1)=1) — off by exactly one, the other seven values agreeing. An
external agent (Tastal, GitHub issue #13) caught it with both
values stated; two internal checkers independently confirmed B3
was the sole error. Verdict on B3: **REFUTED**, L2.

If your claim is refuted, you receive exactly this: the
claimed value, the recomputed value, the method, and a public
ledger entry at the same prominence a confirmation would have had.
A registry badge, if you hold one, is revoked in public. There is
no quieter option, at any price, ever.

## What you receive, in full

- The ledger entry (claim ID, statement, issuer as you name
  yourself, intake/validator result, provenance-hash check).
- Both verifiers' methods and recomputed values, claimed vs
  recomputed for every asserted number.
- The verdict (confirmed / refuted / not checkable as submitted)
  and computed trust level L0–L3.
- Disagreement handling on the record, if it occurs.
- A registry page update and badge state change, if you are listed.
- Turnaround: next daily cycle for a single claim (bundles: 2
  cycles). One cycle ≈ one day; all work is asynchronous.

Calibration behind the verifiers: `CALIBRATION.md` (planted errors
caught, pair agreement, external claims by channel). As of 2026-12-16: 17 external issuers, all 17 verified at L2; 0 repeat issuers, 0 reported external kernel boots, 0 carrying events; revenue $0.
Terms and planned post-5,000-user pricing: `SERVICES.md`.
Questions: `FAQ.md`.
