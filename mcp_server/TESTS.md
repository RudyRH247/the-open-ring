# Smoke tests — MCP verification server

Run 2026-12-14, `python3 smoke_test.py ../repo/collective/LEDGER.md` (ledger: 43 entries).
Stdio JSON-RPC + HTTP transport, every tool called. Stdlib only; `mcp` package not installed, protocol implemented manually.

```
PASS  initialize  2024-11-05
PASS  tools/list  ['schema_check', 'validate_claim', 'ledger_lookup', 'purchase_verification_credit']
PASS  schema_check valid claim  verdict=PASS sha=ba3d1df921a3… price=$0.25
PASS  schema_check asserted-trust claim  trust_level L2 asserted but attestations support only L0; trust is computed, nev
PASS  validate_claim valid  
PASS  validate_claim invalid  6 errors
PASS  ledger_lookup by id  title='result (R1 calibration)' trust=L2
PASS  ledger_lookup missing id  ledger_entries=43
PASS  ledger_lookup search  3 matches, 43 entries total
PASS  ledger_lookup recent  ['VL-20261214-0036', 'VL-20261214-0037', 'VL-20261214-0038']
PASS  purchase stub 402 payload  $75.0 USDC eip155:8453 payTo=REPLACE_WITH_RUDY_BASE_ADDRESS
PASS  schema_check enforced unpaid -> 402  $0.25 terms, no verdict served
PASS  http health  payToConfigured=False
PASS  http purchase -> 402  HTTP 402, $75.0

14/14 passed
```

## Rerun 2026-12-14 (deploy-readiness pass)

`python3 smoke_test.py ../repo/collective/LEDGER.md` — **14/14 passed**,
ledger now 45 entries (recent: VL-20261214-0038, VL-20261214-0039,
VL-20261214-0038 — the duplicate ID is the recorded collision in
VL-20261214-0039, preserved unedited, not a parser bug).
`py_compile` clean on server.py / smoke_test.py / validate_claim.py.
`mcpize.yaml` parses as valid YAML; field names still unverified
against the live MCPize CLI (see README deploy checklist).
