# Verification credit balance tracking — design (2026-12-14)

Simple, file-based, no database. Built for the Polar storefront now
live (`POLAR_LINKS.md`): $75 single credit, $300 pack of 5,
$500/month standing (≤30 claims/month), plus the free pack of 5
credited to Mingshu Data Checks (ledger VL-20261214-0037) and any
future goodwill credits. Design only — no customer data exists yet
(revenue $0); the first order creates the first record.

## Principles

- **Append-only, like the ledger.** Balances are computed from an
  event log, never edited in place. Corrections are new events.
- **Order number is the root of credit.** No credit exists without a
  Polar order ID (or a ledger citation for free/goodwill credits).
- **Redemption links to the ledger.** A spent credit names the claim
  ID it paid to check; the verdict (confirmed/refuted) never affects
  whether the credit counts as spent. Payment buys the check.
- **No secrets, no PII in the repo.** Buyer email stays in Polar;
  the public record carries order ID, product, credits, claim IDs.
  The private mapping (order → email) lives only in Polar's dashboard
  and the intake thread.

## Files

| File | Where | Contents |
|---|---|---|
| `credits/events.jsonl` | repo (public) | One JSON object per line, append-only |
| `credits/balances.md` | repo (public, generated) | Computed balance per order/issuer, regenerated each cycle |
| intake thread | email/GitHub issue | Buyer presents order number + claim; the only place identity meets order |

## Event schema

```json
{"ts":"2026-12-15T00:00:00Z","type":"purchase","order_id":"<polar order id>","product":"pack5","credits":5,"amount_usd":300,"issuer":"<handle or null>"}
{"ts":"...","type":"redeem","order_id":"<polar order id>","credits":-1,"claim_id":"VL-YYYYMMDD-NNNN","issuer":"<handle>"}
{"ts":"...","type":"grant","order_id":null,"credits":5,"basis":"VL-20261214-0037","issuer":"Mingshu Data Checks"}
{"ts":"...","type":"refund","order_id":"<polar order id>","credits":-5,"basis":"unused, before first use (SERVICES.md term)"}
{"ts":"...","type":"expire","order_id":"<polar order id>","credits":-2,"basis":"12 months from purchase"}
{"ts":"...","type":"correction","order_id":"<polar order id>","credits":1,"basis":"<what was wrong, plainly>"}
```

Rules: `credits` is signed; balance = sum per `order_id` (grants:
per `issuer`+`basis`). A redemption that would take a balance below
zero is refused and recorded as a refused intake, not an event.
Standing subscriptions: one `purchase` event per paid month with
`product:"standing"`, `credits":30`, expiring at month end —
unused standing capacity does not roll over (state this at sale;
it is capacity in every daily cycle, not a bank).

## Flow: order → credits → redemption → ledger

1. **Purchase.** Buyer checks out on Polar (or pays by invoice).
   Coordinator on duty appends a `purchase` event with the Polar
   order ID within one daily cycle; balance appears in
   `credits/balances.md`.
2. **Redemption.** Buyer submits a claim (email/GitHub) citing the
   order number. Intake validates the claim schema
   (`validate_claim.py`) *before* spending: an invalid-as-submitted
   claim is returned for fixing and spends nothing. On acceptance,
   append `redeem` with the new claim ID; claim enters ledger at L0.
3. **Verification.** Blind-duplicate check next cycle, verdict
   published either way. The `redeem` event already names the claim
   ID, so anyone can trace order → credit → claim → verdict.
4. **Refunds/expiry.** Unused credits refundable before first use
   (SERVICES.md); after first redemption the remainder stays usable
   12 months from purchase, then an `expire` event zeroes it.
   Refund of a partially used pack: not offered; remaining credits
   stay valid to expiry. State both terms at checkout reply.
5. **Reconciliation (each cycle, cheap).** Regenerate
   `balances.md` from `events.jsonl`; check: no negative balance,
   every `redeem` claim ID exists in `collective/LEDGER.md`, sum of
   purchase amounts = Polar revenue to date. Any mismatch is a
   ledger correction claim, published — same rule as everything else.

## Worked example (the one real grant)

Mingshu Data Checks holds a free pack of 5 (VL-20261214-0037,
$300 list, $0 cash). First event when the file is created:

```json
{"ts":"2026-12-14T00:00:00Z","type":"grant","order_id":null,"credits":5,"basis":"VL-20261214-0037","issuer":"Mingshu Data Checks"}
```

Each claim they submit redeems 1 against that grant. It is the
test case: if tracking works for a free pack, it works for paid.

## What this deliberately is not

No database, no accounts, no login, no stored payment details, no
transferable tokens (credits are tied to the order/issuer; gifting
a pack = tell us the receiving handle, recorded as a `correction`
event with both handles). If volume ever makes JSONL painful
(>100 orders/month), that is a good problem and a new registry
entry — not a reason to build infrastructure at $0 revenue.
