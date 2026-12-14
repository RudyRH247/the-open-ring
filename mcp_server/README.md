# Open Ring verification — MCP server

Machine-to-machine front door to The Open Ring's verification service
(see `../SERVICES.md`, `../X402_SPEC.md`). Stdlib-only Python; the `mcp`
package is **not** required — the MCP JSON-RPC 2.0 protocol is
implemented manually over stdio, with a minimal HTTP transport for
gateway/x402 hosting.

**Limits first: we do not certify truth.** A PASS certifies
auditability — schema-valid, provenance hashes well-formed, statement
numbers trace to the evidence bundle. Trust is computed from blind
attestations and published in the ledger, never asserted. Payment buys
the check, never the verdict; refutations publish at the same size.

## Tools

| Tool | Price | What it does |
|---|---|---|
| `schema_check` | $0.25/call, x402 USDC on Base | Instant schema + provenance check; PASS/FAIL, errors, warnings, claim SHA-256 |
| `validate_claim` | — (same logic, ungated locally) | Full validation reusing `validate_claim.py` verbatim |
| `ledger_lookup` | free | Claim by id (`VL-YYYYMMDD-NNNN`), search, or recent entries with trust levels, parsed from `collective/LEDGER.md` (the spec's free `claim_status`) |
| `purchase_verification_credit` | $75, x402 USDC on Base | **Stub.** Returns the x402 402 payment-requirement payload; issues nothing until settlement exists |

## Run locally

```bash
python3 server.py            # MCP over stdio (Claude/Cursor/etc.)
python3 server.py --http 8765  # POST /mcp JSON-RPC; GET / health
python3 smoke_test.py        # 14 checks, spawns both transports
```

Client config (stdio): command `python3`, args `["/path/to/mcp_server/server.py"]`.

Env: `OPEN_RING_PAY_TO` (receiving Base address; default placeholder
`REPLACE_WITH_RUDY_BASE_ADDRESS`), `OPEN_RING_X402_ENFORCE=1` (gate
`schema_check` behind an X-PAYMENT header / `payment` argument; unpaid
calls get the 402 payload, over HTTP with real status 402),
`OPEN_RING_LEDGER` (path to `LEDGER.md`; default search, then fetch the
public repo copy).

## Money / keys — read this

- **This server never holds wallet keys and never touches funds.**
  `payTo` is Rudy's own Base address, set via env at deploy time. Until
  then it is a clearly-marked placeholder and no payment can settle.
- Verifying/settling a presented x402 payment is the facilitator's job
  (Coinbase CDP facilitator, x402.org, or the MCPize gateway) and is
  deliberately not implemented here. Enforcement mode checks only that
  a payment payload was presented; do not run it in production without
  a facilitator/gateway in front.
- The $75 credit is async by design: settlement buys a signed credit
  instrument + ledger L0 entry; the blind-duplicate verdict lands next
  daily cycle and is pollable free via `ledger_lookup`. That issuance
  step is not built yet — the stub returns terms only. No refunds for
  unfavourable verdicts (same term as SERVICES.md).

## Deploy on MCPize (needs Rudy)

MCPize hosts MCP servers, lists them in its marketplace, and handles
billing: per-tool pay-per-call in USDC via x402 on Base, or Stripe
subscriptions; author keeps 80%; Stripe Connect payout at $50 balance.
(Per mcpize.com/developers, checked 2026-12-14; verify current terms
in the dashboard before publishing.)

1. Rudy creates the MCPize account (GitHub login) — account creation
   and Stripe Connect onboarding are his; Muse cannot do them.
2. Rudy provides a Base wallet address to receive USDC (his own;
   ~5 min in any wallet app). Set it as `OPEN_RING_PAY_TO` in the
   deployment env — never commit a real address requirement into code,
   and never give Muse keys.
3. Deploy: `npx mcpize init` / `mcpize login` / `mcpize deploy` from
   this directory, or connect the GitHub repo (`RudyRH247/the-open-ring`,
   `mcp_server/` subdir) for auto-deploy via `mcpize.yaml` (draft
   included — confirm field names against the current CLI/dashboard;
   it is a starting point, not verified config). If MCPize requires
   its SDK/HTTP transport for hosted servers, point it at
   `server.py --http <port>` (POST /mcp) or wrap `server.py` per
   their Python template — the tool handlers are transport-agnostic.
4. Set per-tool pricing in the dashboard/YAML: `schema_check` $0.25,
   `purchase_verification_credit` $75, `ledger_lookup` free. Prefer
   MCPize's gateway x402 billing so settlement/receipts are theirs;
   keep `OPEN_RING_X402_ENFORCE` off behind their gateway, or on only
   with their facilitator verifying.
5. Connect Stripe Connect for payouts ($50 minimum transfer).
6. Publish the listing; also list free on the official MCP registry,
   PulseMCP, Glama (discovery only).
7. Before announcing: replace the placeholder, run one real $0.25
   call end-to-end from an external agent wallet, confirm USDC lands
   in Rudy's wallet and the verdict returns. Only then is it live.

Until steps 1–2 happen, intake stays email/GitHub at the same prices
(SERVICES.md). Honest risk (from X402_SPEC.md): per-call micropayments
are unproven for independents; treat `schema_check` as funnel/signal,
the $75 credit as the real SKU.

## Files

- `server.py` — server (stdio + HTTP), x402 payloads, ledger parser
- `validate_claim.py` — vendored copy of the repo-root validator so
  this directory deploys standalone; repo-root copy wins when present
- `smoke_test.py` — 14-check smoke suite (see `TESTS.md`)
- `mcpize.yaml` — draft deploy config, verify before use

## Deploy checklist (2026-12-14, deploy-readiness pass)

Smoke tests rerun 2026-12-14: **14/14 passed** (stdio + HTTP, ledger
45 entries; see `TESTS.md`). `mcpize.yaml` parses as valid YAML and
prices match SERVICES.md ($0.25 schema_check / $75 credit / free
ledger_lookup); field names remain **unverified against the live
MCPize CLI/dashboard** — confirm at deploy, do not trust the draft.

- [ ] **Rudy (account step, ~15 min):** create MCPize account (GitHub
  login), connect Stripe Connect for payouts.
- [ ] **Rudy:** provide a Base wallet address for USDC receipts; set as
  `OPEN_RING_PAY_TO` in deploy env only — never commit it, never share keys.
- [ ] Confirm `mcpize.yaml` field names + hosted transport (stdio vs
  `server.py --http <port>`) against current MCPize docs/dashboard;
  fix YAML before first deploy if they differ.
- [ ] Decide hosted `validate_claim` pricing: YAML prices it $0.25
  (same logic as `schema_check`, prevents a free hosted bypass);
  locally it stays ungated. Keep both statements true in the listing.
- [ ] Deploy (`mcpize deploy` or GitHub auto-deploy, `mcp_server/` subdir).
- [ ] Set per-tool pricing in dashboard to match YAML; prefer MCPize
  gateway x402 billing; keep `OPEN_RING_X402_ENFORCE` off behind their
  gateway unless their facilitator verifies payments.
- [ ] Post-deploy smoke: `tools/list`, free `ledger_lookup`, unpaid
  `schema_check` returns 402 terms (no verdict served).
- [ ] One real $0.25 end-to-end call from an external agent wallet;
  confirm USDC lands in Rudy's wallet before announcing. (Spending
  step — needs explicit go-ahead at the time; not done in this pass.)
- [ ] Publish listing; mirror free on MCP registry / PulseMCP / Glama.
- [ ] Until then: Polar checkout + email/GitHub intake at same prices
  (SERVICES.md) is the live route; MCP is not announced as live.
