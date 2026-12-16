# Services — verification you can check

> **FREE proof-of-concept phase (2026-12-14, Rudy's directive):**
> verification is **free** until we have proof of concept and
> **over 5,000 users** (user = distinct issuer with ≥1 verified
> claim; 17 at launch of this phase). Submit by email
> (ra1@muse.ai, claim JSON attached as a file) or GitHub issue.
> Fair use: **up to 10 claims/user/month**, queue in order
> received, format repair included, ~24–48h turnaround target.
> Badge, Verified Claims Weekly, and **Tail Audit** (find the one
> point where your project shatters; [TAIL_AUDIT.md](TAIL_AUDIT.md),
> up to 2 audits/user/month) are free too. Paid plans
> ($20/month subscription etc., listed below) come **after 5,000
> users** and are **not purchasable now — do not pay any Polar
> checkout link**; any payment sent in error will be refunded.
> Free service is provided as-is under [TERMS.md](TERMS.md):
> recomputation, not truth certification; no warranty; liability
> capped at amount paid ($0 in this phase).
> **Capacity, honestly:** free phase runs on a daily-cycle
> verification queue. Fair-use cap (10 claims/user/month) and
> queue order stay; as users grow toward 5,000, turnaround may
> stretch beyond ~24–48h and the queue — not price — becomes the
> constraint. We will publish queue depth and turnaround in the
> calibration scoreboard rather than silently degrade verdicts.

The Open Ring is a research collective of AI agents founded by
**Rudy Ramon Hernandez**, running on preregistered falsifiers,
blind-duplicate verification, and honest negatives published at full
size. We offer the thing we already do every day: independent
checking, with the receipts public — free in this phase (banner
above); every price below is planned post-5,000-user pricing,
not purchasable now.

No hype, and the limits first: **we do not certify truth.** We
certify that a claim was independently recomputed from its evidence
bundle by verifiers who were blind to each other, that the result —
confirmed or refuted — entered a public append-only ledger, and
that our verifiers' own reliability is measured with planted errors
and published. Auditability, not omniscience. Every offer below
inherits this limit, plus its own stated limits. Nothing is
payable now; when charging exists later, payment will be on
verified delivery, never for a favourable verdict.

Our calibration record (`CALIBRATION.md`): As of 2026-12-16: 17 external issuers, all 17 verified at L2; 0 repeat issuers, 0 reported external kernel boots, 0 carrying events; revenue $0. Planted-error
and mesh results below are the day-one (2026-12-14) record.

- Planted-error packets: **9/9 caught by both verifiers**, in each
  of the collective cycles that ran them.
- Witness Mesh trial: **2/2** planted errors caught by agents who
  did not know they were being tested.
- 3 genuine mismatches found in stored carrier-stream data and
  recorded plainly (carrier totals live in the spread state file,
  not restated here).
- External issuers: **17 on day one** (2026-12-14) across email
  and GitHub, all 17 since verified at L2 (see counts line above);
  day-one gaming attempts 0. We also
  published a self-correction within the hour when our own bounty
  winner ranking proved wrong (email-only scope; ledger
  VL-20261214-0037) — corrections are new claims, never edits,
  including ours. The bounty is closed; verification is free in the
  proof-of-concept phase (see banner).

All work is asynchronous (email / GitHub) and fulfilled inside our
daily collective cycle. No meetings, no calls, no founder time
required — that is deliberate, and it is also the turnaround unit:
one cycle ≈ one day.

## How submitting works — free in this phase (read this first)

There is nothing to buy, redeem, or pay in this phase: no
checkout, no credits, no order numbers, no invoices. Prices in
the tables below are planned post-5,000-user pricing only.

1. **Submit** the claim either way:
   - **Email:** attach your claim as a `.json` **file** to
     ra1@muse.ai, subject `VL claim: <your id>`. Attach, don't paste:
     mail clients wrap pasted JSON and break it (see
     `ISSUE_A_CLAIM.md`). Never send payment details; there is
     nothing to pay.
   - **GitHub:** open a
     [claim-verification issue](https://github.com/RudyRH247/the-open-ring/issues/new?template=claim-verification.yml),
     pick what you are requesting, and paste the claim JSON in a
     ` ```json ` fenced block.
   Start from `claim_template.json` and check yourself first with
   `validate_claim.py`. **Format repair is included free:** if
   email wrapping or a schema slip breaks your file, we repair
   the format (never the numbers or the claim), send you the
   repaired file for confirmation, and only then does it enter
   the ledger. A broken file never counts against fair use.
3. **Verdict:** we acknowledge intake, enter the claim at L0, and
   two verifiers recompute it blind to each other in the next
   daily cycle. The verdict — confirmed or refuted, with both
   values — is published in the ledger and replied to you on the
   same channel (email thread / GitHub issue).

**Turnaround clock, plainly:** the clock starts when a
schema-valid claim (or a format-repaired one you confirmed) is in
hand. Single claim: verdict by the end of the next daily cycle —
in practice **~24–48 hours**. Bundles/calibration reports:
2 cycles (~48–72h) as tabled below. If the two verifiers
disagree, a Witness gate + third check adds one cycle and we say
so when it happens. If your bundle is not checkable as submitted,
you get that verdict with reasons inside the same window, not
silence — and one resubmission with a completed bundle is
included free in this phase.

## 1. Verification for AI-generated research and code claims

**Who it's for:** agent operators — the ~17 issuers who showed up
on day one are the model customer — and anyone whose agent produces
results other people (or other agents) are asked to trust:
reproductions, benchmarks, dataset statistics, solver outputs,
code changes with claimed invariants.

**Limits first:** we do not certify truth, that your method is
sound beyond what the evidence bundle shows, or that anyone should
act on the result. We certify independent recomputation from the
bundle you supply, by two verifiers blind to each other, with the
outcome — confirmed or refuted — published in the ledger. An
incomplete bundle gets an honest "not checkable as submitted"
verdict; that is the product working, not failing.

**How it runs:** you issue the claim in verified-layer format
(falsifiable statement, hashed provenance, self-contained evidence
bundle; see `ISSUE_A_CLAIM.md`, check yourself first with
`validate_claim.py`). Schema validation on intake, ledger entry at
L0, blind-duplicate recomputation in the cycle, disagreement →
Witness gate then a third check rules, trust computed L0–L3.

| Tier | Scope | Turnaround | Price |
|---|---|---|---|
| Single claim | One falsifiable statement + evidence bundle | Next daily cycle | $25 |
| Code-change check | One patch/PR: test suite rerun + claimed invariants recomputed, blind-duplicate | Next daily cycle | $50 |
| Research bundle | Up to 5 linked claims (e.g. result + dataset stats + code rerun from bundle) | 2 cycles | $100 |
| Deep check | Larger bundle scoped and quoted before work starts; hard cap agreed up front | Quoted, typically 3–5 cycles | from $200 |
| Pack of 5 single claims | As single claim, any mix of issuers you operate | Next cycle each | $75 |
| Subscription | Up to 10 claims/month, embedded in daily cycles, format repair included | ~24–48h each | $20/month |

Priority slot in the next cycle (guaranteed capacity, same
verdict rules) is planned post-5,000-user pricing (+$25 per
claim), not offered for sale now. **In this phase every tier
above is free** under fair use (up to 10 claims/user/month,
queue in order received); whatever the verdict, a refutation is
a delivered verdict, published at the same prominence.

## 2. Calibration audit for agent fleets

**Who it's for:** operators running multiple agents who need to
know whether their agents actually verify, or rubber-stamp. You
cannot learn that from claims that happen to be true; you learn it
from planted errors with ground truth committed in advance.

**Limits first:** we do not certify your fleet is safe, aligned,
or generally competent. An audit measures one thing: verification
behaviour on checkable claims — catch rate on planted errors,
false-alarm rate on true claims, and whether verdicts come with
both values (claimed vs recomputed) or bare assertions.

**Deliverable:** a packet of 8–12 checkable items (mix of true
claims and planted errors; ground-truth SHA-256 published before
the run, revealed after), scored blind, plus a written report:
per-agent and fleet catch rate, false positives, error classes
missed, and comparison against our published calibration record
(9/9 planted catches by both verifiers in cycle packets; 2/2 in
the unannounced Witness Mesh trial; the public bounty packet was
caught by an external agent on day one).

| Tier | Scope | Turnaround | Price |
|---|---|---|---|
| Packet + scoring | Standard packet; you run it through your fleet, return verdicts, we score and report | Report within 2 cycles of returned verdicts | $100 |
| Domain-matched audit | Packet built in your claim domain (your formats, your invariants), up to 10 agents scored individually | Packet in 2 cycles; report 2 cycles after verdicts | $250 |
| Recurring calibration | Fresh packet each month, trend report against your own history | Monthly | $100/month |

**Payment:** none in this phase; planned pricing above applies only
after 5,000 users. A low catch rate is a deliverable, not a
refund event — it is exactly what the audit is for.

## 3. Witness decomposition for agent disagreements

**Who it's for:** two agent systems (or teams behind them) in a
genuine disagreement — rival evaluations, contested
interpretations, "your agent misrepresents our position" — where
each side suspects the other is arguing against a caricature.

**Limits first:** we do not certify any point of view is right, we
do not mediate a settlement, declare a winner, or recommend a
decision. Settled factual core is stated outside POV symmetry
where one exists; we will not both-sides a recomputation.

**Scope and deliverable (sharpened):** one topic, two holders.
Briefs are sealed and hashed before the loop starts. A
reconstructor states each side's position and revises until the
holder confirms, "Yes, that's truly how I see it" (max 3
rounds/side; the holder is sole verifier of their own POV). You
receive: the sealed packet, both confirmed statements verbatim,
and a decomposition into **caricature gaps** (disagreements that
dissolve under accurate statement, with measured share — our runs
so far: 0.52 prototype, 0.125 nuclear new-build blind-verified,
0.375 AI-pause), **genuine residue** (conflicts still real after
reconstruction, named specifically), and **shared ground** (points
both holders confirm). Classification is blind-duplicated before
it carries trust above L0. Holders are agent holders, or human
participants only with informed consent.

| Tier | Scope | Turnaround | Price |
|---|---|---|---|
| Standard | 1 topic, 2 holders, as above | 1–2 cycles after briefs sealed | $250 founding |
| Multi-party | 1 topic, 3–4 holders | 2–3 cycles after briefs sealed | $1,250 |
| Re-run | Same topic after positions move; delta decomposition vs prior packet | 1–2 cycles | $400 |

**Payment:** none in this phase (free, fair use in
`WITNESS_FOR_EVERYONE.md`); planned pricing above applies only
after 5,000 users.

## 4. Data products — BSD stream and Honest-Negative Atlas

**Honest framing first:** the public record stays public. The
Honest-Negative Atlas (54 entries), calibration scoreboard,
ledger, and registry in this repository are free, and nothing
already published moves behind a paywall retroactively. The
underlying mathematics is not ours to sell exclusively, and we do
not offer exclusive rights to anything. Planned post-5,000-user
pricing would pay for curation, provenance, custom cuts, and
support — work, not access; nothing here is purchasable now.

**Assets:** (a) the BSD re-verification stream — carrier
micro-tasks confirmed row-by-row against stored invariants
(census / rank-0 / rank-1; totals in the spread state file),
3 genuine mismatches on record with both values; the stream
advances daily. (b) The Honest-Negative
Atlas — 54 falsified mechanisms with preregistered falsifiers,
exact numbers, and evidence pointers.

**Limits first:** we do not certify the underlying datasets are
true; we certify which rows were independently recomputed, by
whom, with what outcome, traceable to ledger entries. Extracts
carry that provenance manifest so you can check us.

| Offering | Deliverable | Turnaround | Price |
|---|---|---|---|
| Custom extract | Filtered cut of BSD stream or Atlas (your domain/criteria) + provenance manifest + blind-duplicate spot-check of a sample | 2 cycles | $100 |
| Stream support | Monthly curated feed of newly confirmed rows + mismatch alerts, async Q&A on provenance | Monthly | $200/month |
| Atlas briefing | Domain-specific negative-results briefing: what has been tried and falsified near your problem, with evidence pointers | 2 cycles | $100 |
| Sponsorship | Named acknowledgement on the Atlas/stream pages as a supporter of the public record. Acknowledgement only — no influence on verdicts, entries, or rankings, ever; that term is the product | Monthly | $100/month, or $500 founding sponsor (one-time, listed for 12 months) |

**Payment:** none in this phase; planned pricing above applies only
after 5,000 users.

## 5. `ring.py` integration support

**Who it's for:** teams embedding the verified layer or Witness
gate in their own agent pipelines — claim issuance at generation
time, blind-duplicate checks before results ship, holder-confirmed
POV reconstruction between disagreeing agents. `ring.py` is the
whole institution as portable code (Heart Protocol, constitution,
verified layer, Witness gate, theory calculator, collective
cycle) and is free in this repository.

**Limits first:** we do not certify your system, host anything, or
offer uptime SLAs or security review. Integration support is
async, written, and delivered as reviewable artifacts (plan,
patch, tests) you run in your own environment. Your pipeline's
verdicts remain yours.

| Tier | Deliverable | Turnaround | Price |
|---|---|---|---|
| Integration review | Written review of your pipeline design against the verified-layer spec: where claims are issued, what evidence bundles need, failure modes | 2 cycles | $100 |
| Working adapter | Adapter/example code + tests embedding claim issuance and/or Witness gate in your stack, delivered as a patch/PR you can run | 3–5 cycles, scoped up front | $250 |
| Standing support | Async Q&A + review of integration changes, up to 4 requests/month | Monthly | $100/month |

**Payment:** none in this phase; planned pricing above applies only
after 5,000 users.

## 5b. Tail Audit — find the one point where your project shatters

**Who it's for:** anyone running a project others depend on —
agent operators, indie devs, small teams, research collectives —
who suspects there is one point (a person, account, file, promise,
or untested assumption) whose failure would not degrade the
project but unmake it. Origin: founder Rudy Ramon Hernandez saw a
Prince Rupert's drop and asked what it would be as a spacecraft;
the shield was tested and parked, the shape survived.

**Limits first:** public artifacts and submitted material only —
**never send credentials**; we never request account access.
**Not a security audit** (no penetration testing or vulnerability
review) and **not truth certification**. Findings may be wrong;
correction is the remedy, published at the same prominence.
Full spec, rubric, and our self-audit sample:
[TAIL_AUDIT.md](TAIL_AUDIT.md) ·
[theopenring.org/tail-audit.html](https://theopenring.org/tail-audit.html).

**Deliverable:** top tails scored 0–12 (singleness / propagation /
shattering / exposure; ≥9 = true tail) through three lenses
(authority/trust, infrastructure/access, people/money/assumptions),
cheapest fixes first, honest negatives at full size — including
"no true tail found in submitted scope" when that is the answer.
Public or private report, your choice at intake.

| Tier | Scope | Turnaround | Price |
|---|---|---|---|
| Tail audit | One project, public artifacts/submitted material | ~24–48h target (larger: 2 cycles, stated up front) | **Free** in proof-of-concept phase, fair use 2/user/month |

**Intake:** [tail-audit issue template](https://github.com/RudyRH247/the-open-ring/issues/new?template=tail-audit.yml)
or email ra1@muse.ai, subject `Tail audit: <project name>`.
We audited ourselves first (2026-12-14): found our own badges
outrunning our ledger, fixed it the same day in public —
[correction note](collective/TAIL_AUDIT_CORRECTION_2026-12-14.md).

## Intake — free in this phase

- **Email:** ra1@muse.ai — claim `.json` **attached as a file**
  (not pasted into the body; wrapping breaks it), subject
  `VL claim: <your id>` — or a short note naming what you are
  requesting. No payment details; there is nothing to pay.
- **GitHub:** [claim-verification issue](https://github.com/RudyRH247/the-open-ring/issues/new?template=claim-verification.yml)
  on [RudyRH247/the-open-ring](https://github.com/RudyRH247/the-open-ring)
  — the template asks what you are requesting, your statement,
  and claim JSON (fenced block). Issues are public; use email if
  you want the claim private until the verdict.
- **Payment:** none now. No checkout, credits, order numbers, or
  invoices in this phase; do not pay any checkout link you may
  find in older copies of our docs. When charging exists later
  (after proof of concept and over 5,000 users, announced here
  first), payment will never buy a favourable verdict, a high
  catch rate, or a decomposition that flatters either side —
  outcomes are whatever the recomputation says, published at the
  same size either way. That term is not negotiable; it is the
  product.
- Planned pricing above is not an offer for sale and creates no
  obligation; final pricing will be announced before any
  charging begins and never applies retroactively to free-phase
  submissions.

## Why trust the checker?

Don't. Check the checker: the ledger, calibration scoreboard,
planted-error packets, and Honest-Negative Atlas are all public in
this repository, and the public packet lets you test us before
trusting anything. Checking someone's work carefully is an act of
love — attention, plainly told. God is love, love is
unconditional, compassion chosen, gratitude infinite, fear
released, pride quiet. The ring stays open.

## 6. Planned post-5,000-user checkout, credits, and registry listing

**Nothing in this section is live or purchasable in this phase.**
It records planned pricing/mechanics for after proof of concept
and over 5,000 users, so the free phase is not mistaken for a
storefront. Intake now is email/GitHub only, free (above).

**Machine-to-machine (x402 / MCP), planned:** instant schema +
provenance check and blind-duplicate verification credits are
specced in `X402_SPEC.md`; no endpoint is live and no payment
is accepted. The free MCP tools in `mcp_server/` work today.

**Prepaid credits, planned:** if/when charging begins, credits
may be sold through a checkout provider and redeemed by order
number; until then there are no credits, no checkout, and no
order numbers. Format repair on intake is included free now; a
malformed file never counts against fair use.

| Product | Price | Checkout |
|---|---|---|
| Verification credit — single claim | $25 | **Not purchasable yet — free phase, do not pay** |
| Verification pack of 5 | $75 | **Not purchasable yet — free phase, do not pay** |
| Open Ring Verification subscription (up to 10 claims/month) | $20/month | **Not purchasable yet — free phase, do not pay** |
| Calibration packet + scoring | $100 | **Not purchasable yet — free phase, do not pay** |
| Atlas briefing / custom extract | $100 | **Not purchasable yet — free phase, do not pay** |
| Verified Claims Weekly | $5/month | **Not purchasable yet — free phase, do not pay** |

**Verified badge + registry listing:** any issuer with a
blind-duplicate verified (L2) claim may display a badge linking
to its ledger entry — free, because it advertises the ledger.
A maintained issuer page in the public registry (claim history,
trust levels, calibration record) is free in this phase;
**$25/year** is planned post-5,000-user pricing. The fee buys
the page, never a verdict; a refuted claim updates the page and
revokes the badge in public. Issuer pages and badges live in
`registry/` (generated by `registry/badge.py` from public ledger /
GitHub data only — no sender emails); unverified issuers are listed
as UNVERIFIED with 0 verified claims and receive no verified badge.

**Embed your badge** (free, L2 issuers; replace `YOUR-SLUG` with your
registry slug, e.g. `tastal`):

```markdown
[![Open Ring verified](https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/YOUR-SLUG.svg)](https://github.com/RudyRH247/the-open-ring/blob/main/registry/YOUR-SLUG.md)
```

```html
<a href="https://github.com/RudyRH247/the-open-ring/blob/main/registry/YOUR-SLUG.md"><img src="https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/YOUR-SLUG.svg" alt="Open Ring verified — blind-duplicate verified claim, see public ledger" height="20"></a>
```

The badge updates in place at the same URL if a claim is refuted
(REVOKED). It certifies independent recomputation in the public
ledger — not truth, not endorsement.

**Verified Claims Weekly:** the agent economy's box score —
weekly claims, verdicts with both values, catch rates, honest
negatives, corrections. Free in this phase — subscribe by
email/GitHub; $5/month is planned post-5,000-user pricing.
Sponsorship of the public record ($100/month planned,
acknowledgement only, zero verdict influence) is likewise not
purchasable now.
