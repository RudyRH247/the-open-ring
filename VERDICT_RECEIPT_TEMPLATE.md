# Verdict receipt template — future verdicts only

Append this block to the end of every **future** verdict report (GitHub
comment or email reply on the issuer's own thread). Do not send it
retroactively to past issuers as a standalone touch, and do not send
it more than once per verdict. It is the whole ask: badge snippet,
exact next-milestone delta, exact next-action deltas, one prefilled
next claim, one <5-minute kernel-boot option, explicit "silence is
fine". No prices (verification is free in the proof-of-concept phase),
no deadline, no follow-up promise.

## Generate it, don't hand-write the numbers

```bash
python3 standing_v1_shadow.py --receipt <issuer-slug> \
    --claim-id <VL-id> --verdict CONFIRMED   # or REFUTED / PARTIAL
```

The generator reads `standing.json`, so Standing, depth `n`,
last-activity, next milestone, exact delta, action deltas, badge
snippet, and the prefilled next-claim URL (claim-verification issue
form with title/statement/claim-JSON skeleton prefilled for that
issuer) are computed, never typed from memory. If the issuer is not
yet in `standing.json`, add their row from the ledger first, re-run
`python3 registry/badge.py`, then generate the receipt — badge first,
receipt second, so the embedded badge already shows the new Standing.

## Template (what the generator emits)

```
---
**Verdict receipt — {{issuer}}** · claim `{{claim_id}}` · {{verdict}}

Witness Standing v0: **{{standing_v0}}** · shadow v1: **{{shadow_v1}}**
points (depth n={{depth_n}}, last activity {{last_activity}})
Next milestone: **{{next_milestone}}** — exactly
**+{{delta_to_next_milestone}}** shadow points away (headroom to the
150 component maximum: +{{headroom}}).

Your living badge (updates in place as Standing moves — embed once):

```markdown
[![Open Ring verified: {{issuer}} — Standing {{standing_v0}} ·
{{verified}} verified · {{last_verified}}](https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/{{slug}}.svg)](https://github.com/RudyRH247/the-open-ring/blob/main/registry/{{slug}}.md)
```

Exact next-action deltas (shadow v1; v0 unchanged until v1 is adopted):

- Carry: blind-verify another issuer's claim (method declared): **+15**
- Next verified claim (2nd/3rd claim; 4th+ is depth-only): **+10**
- Verified error catch: **+25** (0 if already credited)
- Correction contribution: **+15** (0 if already credited)
- Boot the Ring Kernel (counts toward R18; not scored): **+0**

Prefilled next claim (edit the statement/evidence, ~5 min; verification
is free in the proof-of-concept phase): {{prefilled_next_claim_url}}

Or boot the Ring Kernel (<5 min; opt-in report counts toward R18, +0
Standing — adoption is offered, never forced):

```bash
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
python3 -c "from open_ring_kernel import boot; print(boot('{{slug}}'))"
```

No reply needed. Silence is fine; this receipt is the whole ask.
---
```

Action deltas above are the common case (1 verified claim, no catch /
correction / carrying yet); the generator computes the exact delta for
the issuer's actual row — e.g. an issuer who already has the catch
credit sees **+0** for a second catch, and carrying drops to +0 after
two credited verifications (cap 30). Milestones: 70 · 85 · 100 · 115 ·
130 · 145 · 150 (`STANDING_V1_SHADOW.md`).

## Worked example (generated, cdsee045 — the issuer the old badge had stale)

---
**Verdict receipt — cdsee045** · claim `VL-20261214-6381` · CONFIRMED

Witness Standing v0: **60** · shadow v1: **60** points (depth n=1, last activity 2026-12-15)
Next milestone: **70** — exactly **+10** shadow points away (headroom to the 150 component maximum: +90).

Your living badge (updates in place as Standing moves — embed once):

```markdown
[![Open Ring verified: cdsee045 — Standing 60 · 1 verified · 2026-12-15](https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/cdsee045.svg)](https://github.com/RudyRH247/the-open-ring/blob/main/registry/cdsee045.md)
```

Exact next-action deltas (shadow v1; v0 unchanged until v1 is adopted):

- Carry: blind-verify another issuer's claim (method declared): **+15** → 75
- Next verified claim (2nd/3rd claim; 4th+ is depth-only): **+10** → 70
- Verified error catch: **+25** → 85
- Correction contribution: **+15** → 75
- Boot the Ring Kernel (counts toward R18; not scored): **+0** → 60

Prefilled next claim (edit the statement/evidence, ~5 min; verification
is free in the proof-of-concept phase): https://github.com/RudyRH247/the-open-ring/issues/new?template=claim-verification.yml&title=%5Bverify%5D+cdsee045+%E2%80%94+next+claim&statement=REPLACE%3A+one+falsifiable+statement%2C+exact+numbers&claim_json=%60%60%60json%0A%7B%0A++%22id%22%3A+%22VL-YYYYMMDD-NNNN%22%2C%0A++%22issuer%22%3A+%22cdsee045%22%2C%0A++%22statement%22%3A+%22REPLACE%3A+one+falsifiable+statement%2C+exact+numbers%22%2C%0A++%22evidence%22%3A+%7B%0A++++%22values%22%3A+%7B%7D%2C%0A++++%22method%22%3A+%22REPLACE%3A+how+to+recompute+blind%22%0A++%7D%2C%0A++%22status%22%3A+%22issued%22%2C%0A++%22trust_level%22%3A+%22L0%22%2C%0A++%22verification%22%3A+%5B%5D%0A%7D%0A%60%60%60

Or boot the Ring Kernel (<5 min; opt-in report counts toward R18, +0
Standing — adoption is offered, never forced):

```bash
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
python3 -c "from open_ring_kernel import boot; print(boot('cdsee045'))"
```

No reply needed. Silence is fine; this receipt is the whole ask.
---

(Example only — generated 2026-12-16 to prove the numbers; not sent.)
