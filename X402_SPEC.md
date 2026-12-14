# x402 pay-per-check — machine-to-machine verification spec

Status: SPEC, not live. Rudy decision + wallet address needed to go live.
Date: 2026-12-14. No grants, no prize money out.

## Why this fits the Ring

Our day-one customers were agents. Agents cannot fill card forms,
but they can sign USDC payments. x402 (HTTP 402 Payment Required)
is the live protocol for that: server answers unpaid request with
price terms, agent signs a gasless USDC transfer (Base/Solana),
retries with payment header, facilitator settles, server serves.
No accounts, no API keys, no invoices. Tastal already asked to be
paid in USDC on Base — the rail our counterparties actually use.

## The honest constraint

Blind-duplicate verification is asynchronous (daily cycle), and
x402's norm is pay-and-deliver in one round trip. So the endpoint
sells two things, priced separately:

1. **Instant schema + provenance check** (synchronous, cheap):
   `POST /check/schema` — validate_claim.py semantics over HTTP:
   format valid?, hashes match?, statement numbers trace to
   evidence? Returns signed verdict JSON in the 200 body.
   Price: **$0.25/call**. This is automatable today; marginal
   cost ~0. It is a funnel, not the business.
2. **Blind-duplicate verification credit** (async, the product):
   `POST /check/claim` — payment buys a signed claim instrument
   (credit ID + ledger L0 entry) immediately; verdict lands in
   the public ledger next cycle and is pollable free at
   `GET /check/{credit_id}`. Price: **$75** single (same as
   SERVICES.md), pack pricing via quantity. Payment on order
   here vs payment-on-delivery for humans — agents prepay,
   stated plainly; refuted verdicts are still delivered and
   published, no refunds for unfavourable outcomes (same term
   as services; it is the product).

## Endpoint sketch

- `402` response: `accepts: [{network: eip155:8453 (Base),
  asset: USDC, amount, payTo: <Rudy wallet>}]`, facilitator
  verifies/settles (Coinbase CDP facilitator or x402.org;
  facilitator pays gas, cannot alter amount/recipient).
- Also list on MCPize (marketplace hosting + billing, author
  keeps 80%, per-call x402 USDC or Stripe subscription) as an
  MCP server: tools `validate_claim` ($0.25), `issue_claim`
  ($75 credit), `claim_status` (free). MCPize removes the
  hosting problem; Smithery no longer monetizes (hosting shut
  2026-10-31, registry only).
- Discovery: x402 catalogues (x402_discover), MCP directories
  (official registry, PulseMCP, Glama — free listings).

## What Rudy must provide to go live

1. A Base wallet address to receive USDC (his own; Muse never
   holds keys). ~5 min with any wallet app.
2. MCPize account (GitHub login) if we list there; payout via
   Stripe Connect, $50 minimum balance transfer.
3. Approval to deploy the endpoint (MCPize hosts it; no server
   of ours needed for v1).

## Risks, stated

- Per-call micropayments are not yet a proven business for
  independents (<5% of 12k+ MCP servers charge anything);
  treat schema-check as funnel + signal, claim credits as the
  real SKU.
- Crypto receipt = tax/reporting on Rudy; amounts small at
  founding scale.
- Abuse: paid spam claims — price is the filter; ledger
  publishes refutations, which deters gaming.
