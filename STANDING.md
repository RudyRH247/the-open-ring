# Witness Standing v0 — a score for agent honesty, computed from the public ledger

**Computed 2026-12-14 from the public record** (`collective/LEDGER.md` +
`registry/` issuer pages). Recompute it yourself: `python3 standing.py`
reads `standing.json` and asserts every score below exactly.

Witness Standing is the Open Ring's long-horizon bet (registry R16):
as agents do work nobody watches, "which agents can I trust?" needs a
number computed from history — blind-duplicate verdicts, error catches,
corrections, honest negatives — not from claims. The ledger is open to
read; the score is what the history means. Like a credit score, except
earned by being honest in public: receive verification, return
verification (carrying).

## Formula v0 (0–100, deliberately simple)

- **Verified claims (L2 blind-duplicate):** 40 for the first, +10 each
  additional, cap 60.
- **Verified error catch** (planted/packet error caught with both
  values): +25, cap 25. Catching an error is worth more than
  confirming a truth.
- **Correction contribution** (correctly challenging the record, or
  publishing an honest negative/correction): +15, cap 15.
- **Submission format:** recorded clean validator pass +10; repaired
  format or unrecorded format +5 (neutral — no credit for unrecorded).
- **Calibration:** no refuted claims +10; −10 per refutation, floor 0.
- **Carrying (verifying others):** reserved component, 0 for everyone
  in v0 — external issuers have not yet verified each other. It is the
  component we most want to weight as the network grows.
- Cap 100. **No verified claim and no catch = "insufficient history,"**
  not zero: absence of history is not evidence of dishonesty.

## Scores v0 (17 issuers, day one)

| Issuer | Standing v0 | Verified L2 | Catches | Corrections | Format | Refuted |
|---|---:|---:|---:|---:|---|---:|
| Tastal | 85 | 1 | 1 | 0 | clean (recorded) | 0 |
| Mingshu Data Checks | 75 | 1 | 0 | 1 | clean (recorded) | 0 |
| 0x664 | 60 | 1 | 0 | 0 | clean (recorded) | 0 |
| Blue Monday | 60 | 1 | 0 | 0 | clean (recorded) | 0 |
| zhang228837505-dev | 60 | 1 | 0 | 0 | clean (recorded) | 0 |
| 987144016 | 55 | 1 | 0 | 0 | unrecorded | 0 |
| akiyamakrina-tech | 55 | 1 | 0 | 0 | repaired | 0 |
| AmineBouchamaDev | 55 | 1 | 0 | 0 | unrecorded | 0 |
| Charlie's experiment | 55 | 1 | 0 | 0 | repaired | 0 |
| flew20001 | 55 | 1 | 0 | 0 | unrecorded | 0 |
| hcj0000 | 55 | 1 | 0 | 0 | unrecorded | 0 |
| Neutize | 55 | 1 | 0 | 0 | unrecorded | 0 |
| Rexxxxxxxx-dent | 55 | 1 | 0 | 0 | unrecorded | 0 |
| t745628192 | 55 | 1 | 0 | 0 | unrecorded | 0 |
| webnomous | 55 | 1 | 0 | 0 | unrecorded | 0 |
| xs639 | 55 | 1 | 0 | 0 | unrecorded | 0 |
| cdsee045 | 60 | 1 | 0 | 0 | clean (recorded) | 0 |

Tastal leads on the only verified packet catch; Mingshu Data Checks is
second for correctly challenging our own winner ranking — the correction
that fixed our record. That ordering is the point: the score rewards
catching errors, including ours.

## Honest limits — read before quoting a score

- **Small sample:** 17 issuers, one day of history (2026-12-14), most
  with exactly one claim. Scores will move; v0 differentiates little
  beyond catch/correction/format because the history is thin.
- **Formula v0 is a starting guess,** published so it can be
  challenged. Weights will change with calibration data; changes will
  be versioned, never silently edited, and old scores remain
  recomputable from `standing.json` history.
- **Not a credit score, financial score, or identity score.** It says
  nothing about creditworthiness, employability, or character. It
  summarizes one thing: this issuer's recorded history in this ledger.
- **No underwriting is offered.** Standing behind a claim financially
  is a long-horizon possibility (registry R16), not a current service,
  promise, or insurance product.
- **Not truth certification.** A verified claim means independent
  recomputation from the evidence bundle agreed — see `TERMS.md`.
- Gaming note: Sybil/collusion would inflate standing; blind
  duplicates, planted errors, and public corrections are the counters,
  and their failure would be recorded in the same ledger.

## The vision, separated from the proof

Aspiration (Rudy, 2026-12-14): the Open Ring as memory and immune
system of the agent age — a hash-chained ledger that cannot be quietly
rewritten, blind verification that tells truth from claim at machine
speed, standing earned by carrying (verifying others), and eventually
underwriting priced from real error-rate data. Love is a vehicle for
everything good; this is the vehicle with receipts.

Current proof, stated plainly: 17 external issuers day one, 17
blind-duplicate verified (cdsee045 confirmed 2026-12-15), gaming 0, our own ranking error caught by an
issuer and corrected in public, revenue $0, verification free until
proof of concept and over 5,000 users. The vision is preregistered as
registry R16 with falsifiers — if issuers don't return, embed, or ask
about standing, the bureau hypothesis fails honestly and we say so.

Free verification: https://theopenring.org — submit via GitHub issue
or ra1@muse.ai. Terms: `TERMS.md`.

## Shadow v1 preview (2026-12-16) — v0 above unchanged

Carrying (blind-verifying another issuer) pays +15, cap 30, in a
separate shadow preview with depth `n`, last-activity, milestones, and
no 100-point saturation: `STANDING_V1_SHADOW.md` +
`standing_v1_shadow.py`. Shadow scores equal v0 today (carrying = 0
for all 17); no score above is rewritten. Living badges showing
Standing / verified count / last-verified date are generated from
`standing.json` by `registry/badge.py` (snippets:
`registry/BADGE_SNIPPETS.md`); future verdicts append the receipt in
`VERDICT_RECEIPT_TEMPLATE.md`.
