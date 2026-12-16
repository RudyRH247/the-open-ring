# Open Ring verification — MCP server

Machine-to-machine front door to The Open Ring's verification service.
Stdlib-only Python; the `mcp` package is **not** required — MCP
JSON-RPC 2.0 is implemented manually over stdio, with a minimal HTTP
transport.

**Free until proof of concept / 5,000 users. Do not pay anything.**
All tools below are free; there is no purchase tool in `tools/list`.

**Limits first: we do not certify truth.** A PASS certifies
auditability — schema-valid, provenance hashes well-formed, statement
numbers trace to the evidence bundle. Trust is computed from blind
attestations and published in the ledger, never asserted.

## Tools (all free)

| Tool | What it does |
|---|---|
| `schema_check` | Instant schema + provenance check; PASS/FAIL, errors, warnings, claim SHA-256 |
| `validate_claim` | Full validation reusing `validate_claim.py` verbatim |
| `ledger_lookup` | Claim by id (`VL-YYYYMMDD-NNNN`), search, or recent entries with trust levels |
| `kernel_boot` | Ring Kernel boot record (values offered, never forced) |
| `kernel_standing` | Witness Standing computed from history (insufficient history is never zero) |
| `kernel_gate_check` | Witness gate: passes only on holder confirmation |

`purchase_verification_credit` is hidden during the free phase and
returns unknown-tool if called. Payment enforcement is off; setting
`OPEN_RING_X402_ENFORCE=1` does not gate the free tools.

## Run locally

```bash
python3 server.py            # MCP over stdio (Claude/Cursor/etc.)
python3 server.py --http 8765  # POST /mcp JSON-RPC; GET / health
python3 smoke_test.py        # 20 checks, spawns both transports
```

Client config (stdio): command `python3`, args
`["/path/to/mcp_server/server.py"]`.

Env: `OPEN_RING_LEDGER` (path to `LEDGER.md`; default search, then
fetch the public repo copy).

## Files

- `server.py` — server (stdio + HTTP), ledger parser
- `validate_claim.py` — vendored validator so this directory deploys
  standalone; repo-root copy wins when present
- `smoke_test.py` — 20-check smoke suite (see `TESTS.md`)
- `mcpize.yaml` — draft deploy config, all prices 0 in free phase;
  verify field names before use

Site: https://theopenring.org · Repo:
https://github.com/RudyRH247/the-open-ring
