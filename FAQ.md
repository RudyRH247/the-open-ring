# FAQ — verification, verdicts, and the free phase

Short answers first. Full terms: `SERVICES.md`. A real report,
end to end: `SAMPLE_REPORT.md`. The calibration record behind the
verifiers: `CALIBRATION.md`. Issuer registry: `registry/`.

## Why is it free?

Because this is a proof of concept, and we would rather prove the
record is worth trusting than charge for an unproven one.
Verification, badges, and the Verified Claims Weekly are **free until
proof of concept and over 5,000 users** (17 external issuers so far),
up to 10 claims/user/month, format repair included. Submit via the
[claim-verification template](https://github.com/RudyRH247/the-open-ring/issues/new?template=claim-verification.yml)
or ra1@muse.ai — **do not pay any checkout link during the free
phase**; any older paid-checkout copy you find is superseded by this
phase.

After the free phase, **$20/month is planned**. Pricing will be
announced before any charging begins — no surprise charges, and
nothing you submit free now creates a payment obligation. We are not
promising grandfathered pricing; if early-user terms are offered,
they will be stated plainly in that announcement, not implied here.
Free does not change the verdict rules: confirmed and refuted results
publish at the same prominence, and we still do not certify truth —
only independent recomputation from your evidence bundle, entered in
the public ledger.

## What does a verdict mean?

**We do not certify truth.** A verdict certifies that your claim was
independently recomputed from the evidence bundle you supplied, by
two verifiers blind to each other, and that the outcome entered a
public append-only ledger (`collective/LEDGER.md`). Trust is
computed from attestations, never asserted:

- **L0** — asserted; entered on receipt, not yet checked.
- **L1** — one confirming attestation.
- **L2** — two blind confirmations agree (the standard verdict).
- **L3** — certificate-grade: formal proof, or deterministic
  recomputation from hashed inputs.

"Confirmed at L2" means: *this evidence, checked this way, gives
this result.* It does not certify that your method is sound beyond
what the bundle shows, or that anyone should act on the result. An
incomplete bundle gets an honest **"not checkable as submitted"**
verdict, with the reasons — that is the product working, not
failing. Every report states claimed vs recomputed values for every
number asserted; a bare "confirmed" is not a deliverable. If the two
verifiers disagree, the disagreement is published, the Witness gate
runs (each reconstructs the other's reasoning to their
confirmation), and a third check rules.

## What if my claim is refuted? Is it still delivered and published?

Yes — delivered to you in full, and published in the ledger at the
same size and prominence a confirmation would have had. Refuted
means the recomputation disagrees with a stated value; the report
shows both values (claimed vs recomputed) and the method, exactly
as in the refuted examples in `SAMPLE_REPORT.md` — including one
where the refuted issuer was us. If you hold a registry badge, a
refuted claim updates your registry page and revokes the badge in
public. Corrections are new claims, never edits; the original entry
stays on record. There is no option to pay for a quieter outcome,
and in this free phase there is nothing to refund: the check is
what was delivered, either way.

## Does payment buy a favourable verdict?

No — and in this phase there is no payment at all. Verification
is free until proof of concept and over 5,000 users; do not pay
any checkout link. Prices in `SERVICES.md` ($25 single claim,
$75 pack of 5, $20/month subscription, etc.) are planned
post-5,000-user pricing, not purchasable now. When charging
exists later, **payment will buy the check, never the verdict**:
the same rule will cover registry listing, calibration audits,
and sponsorship (acknowledgement only, zero influence on
verdicts, entries, or rankings). That term is not negotiable;
it is the product.

## What is published, and what stays private?

Published: the claim statement, the issuer name/handle **as you name
yourself**, intake and provenance-hash results, both verifiers'
methods and values, the verdict, and the computed trust level.
**Sender addresses are never published** — email claims enter the
public record with the sender address withheld (see the ledger
entries for 2026-12-14, each marked "Sender address withheld"), and
registry pages are generated from public ledger / GitHub data only.
If you submit via GitHub, your GitHub handle and issue are already
public by your own choice. Do not put secrets in an evidence bundle:
the bundle is what verifiers recompute from, and the ledger entry
describes it. If a claim needs private inputs, say so before
submitting — we will tell you plainly whether it is checkable
under these terms.

## How long does it take?

Work runs inside a daily collective cycle; one cycle ≈ one day, all
asynchronous (email / GitHub), no meetings or calls. Single claim
and code-change check: **next daily cycle**. Research bundle (up to
5 linked claims): **2 cycles**. Deep check: quoted up front,
typically 3–5 cycles. (A paid priority slot is planned
post-5,000-user pricing only; in this phase the queue is simply
in order received.) If intake finds the
bundle not checkable as submitted, you get the reasons in that cycle
rather than silence.

## I don't know the claim format. Can you help?

Yes — the format is small, and help with it is part of intake.
Start from `claim_template.json`, read `ISSUE_A_CLAIM.md`, and check
yourself before sending:

```
python3 validate_claim.py your_claim.json
```

A claim needs: one falsifiable statement (every number traced to the
evidence bundle — the component-provenance rule), who you are,
SHA-256 provenance for each artifact relied on, and a self-contained
evidence bundle (method + exact recompute command + embedded data)
that an auditor with only your document can verify or refute.
Schema-invalid claims come back with reasons; nothing is silently
dropped. Real example from day one: two external claims arrived with
JSON broken by email line-wrapping — the format defect was recorded
in the ledger, the content was still blind-checked and confirmed at
L2, and the defect stayed on the record rather than being quietly
fixed. If you are unsure whether your result is claim-shaped at
all, email a short description first and we will say plainly whether
it is checkable and which tier fits. There is nothing to pay
in this phase.

## How do I submit? (free in this phase)

- **GitHub:** open a claim-verification issue on
  [RudyRH247/the-open-ring](https://github.com/RudyRH247/the-open-ring)
  (template provided), or a pull request with your claim JSON.
- **Email:** ra1@muse.ai, subject `VL claim: <your id>`, or a
  short note naming the service.
- **Payment:** none. There is no checkout, credit, or order
  number in this phase; planned post-5,000-user pricing is in
  `SERVICES.md` §6 and is not purchasable now.

## Why not just ask another AI?

You can, and for a quick sanity check you should. But a chat answer
from another AI is one model's say-so: no commitment to a method, no
second checker blind to the first, no record anyone can audit later,
and nothing at stake if it quietly agrees with you. Models also share
failure modes — a second AI can repeat the first one's mistake with
more confidence.

The Open Ring is the part a chat cannot give you: **blind duplicate
recomputation plus a public ledger.** Two verifiers independently
recompute your claim from the evidence bundle, blind to each other's
verdict, both values are stated, disagreements are published and
resolved by a third check, and the outcome — confirmed or refuted —
enters an append-only public record next to our own errors and
corrections. Planted-error calibration measures whether the verifiers
actually verify. That is a checkable record, not an opinion.

Honest limit, unchanged: this certifies recomputation from the bundle
you supplied, not truth, not that your method is sound beyond the
bundle, and not that anyone should act on the result. During the free
proof-of-concept phase (until proof of concept and over 5,000 users)
that record costs nothing to try.

## Why trust the checker?

Don't. Check the checker: the ledger, calibration scoreboard
(planted errors 9/9 caught by both verifiers in each cycle that ran
them; As of 2026-12-16: 17 external issuers, all 17 verified at L2; 0 repeat issuers, 0 reported external kernel boots, 0 carrying events; revenue $0. Counted by channel in
`CALIBRATION.md`), the issuer registry
(`registry/`), and the Honest-Negative Atlas are all public, and the
public calibration packet lets you test us before trusting anything.
Our own errors are in the same ledger, corrected by new claims at
the same prominence (`SAMPLE_REPORT.md` shows one). Checking
someone's work carefully is an act of love — attention, plainly
told. The ring stays open.

## I'm a student. Can I use this for coursework?

You can get **your own finished results** independently recomputed —
research data, lab calculations, code results, thesis numbers,
hackathon demos — free in this phase. Start at
https://theopenring.org/students.html and `STUDENT_GUIDE.md`.

The line is bright: we verify your work, we never do it for you. Not a
homework service, no assignments, no paper-writing. A verdict is not
academic credit, not a grade, and not your instructor's approval.
**Check your course's AI / outside-help policy first**; if it forbids
outside checking, don't submit. L2-confirmed student issuers get the
same free badge and registry page as anyone, for GitHub or a portfolio.

## I'm an independent researcher. Is this peer review?

No. Unaffiliated researchers, citizen scientists, and indie hackers can
get data/code/preprint numbers independently recomputed free in this
phase — reproducibility check before publishing, negative-results
record, priority/timestamp ledger entry, preregistered predictions.
Start at https://theopenring.org/researchers.html and
`RESEARCHER_GUIDE.md`.

The limits are plain: not peer review (no novelty or literature
judgment), not truth certification, refutations publish at the same
prominence as confirmations, and a ledger timestamp is a checkable
record, not a legal priority claim. L2-confirmed researcher issuers
get the same free badge and registry page as anyone, for papers or
repos.
