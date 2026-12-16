# Smoke tests — MCP verification server

## Current run 2026-12-16 (free phase)

`python3 mcp_server/smoke_test.py` from repo root — **20/20 passed**.
All six tools free; `purchase_verification_credit` hidden (unknown-tool);
`schema_check` stays free even with enforce env set.

```
PASS  initialize  2024-11-05
PASS  tools/list free phase  ['schema_check', 'validate_claim', 'ledger_lookup', 'kernel_boot', 'kernel_standing', 'kernel_gate_check']
PASS  kernel_boot free  genesis=7876b023fedf...
PASS  kernel_boot missing agent_id  
PASS  kernel_standing 85  score=85
PASS  kernel_standing insufficient  
PASS  kernel_gate_check passed  
PASS  kernel_gate_check unconfirmed fails  
PASS  schema_check valid claim  verdict=PASS sha=71376abf3a0b… price=$0
PASS  schema_check asserted-trust claim  trust_level L2 asserted but your attestations support only L0 — set trust_level 
PASS  validate_claim valid  
PASS  validate_claim invalid  6 errors
PASS  ledger_lookup by id  title='result (R1 calibration)' trust=L2
PASS  ledger_lookup missing id  ledger_entries=62
PASS  ledger_lookup search  3 matches, 62 entries total
PASS  ledger_lookup recent  ['VL-20261214-0043', 'VL-20261214-0044', 'VL-20261214-6381']
PASS  purchase tool hidden in free phase  {'code': -32602, 'message': 'unknown tool: purchase_verification_credit'}
PASS  schema_check stays free despite enforce env  free until 5,000 users
PASS  http health  payToConfigured=False
PASS  http purchase hidden, no 402  HTTP 200, {'code': -32602, 'message': 'unknown tool: purchase_verification_credit'}

20/20 passed
```

## History

Earlier 2026-12-14 runs were 14/14 under the then-planned paid pricing
($0.25 / $75). That pricing is superseded: free until proof of concept /
5,000 users, purchase tool hidden. Do not use the old numbers.
