#!/usr/bin/env python3
"""The Open Ring — MCP verification server.

Stdlib only. The `mcp` package is not assumed: this implements the MCP
JSON-RPC 2.0 protocol manually over stdio (newline-delimited), plus a
minimal streamable-HTTP-style transport (`--http PORT`, POST /mcp) so the
same tools can sit behind an x402 gateway (e.g. MCPize).

Tools
-----
schema_check                  Instant schema + provenance check. $0.25/call
                              via x402 (USDC on Base). Synchronous.
validate_claim                Full verified-layer claim validation, reusing
                              validate_claim.py logic verbatim.
ledger_lookup                 Free. Parse collective/LEDGER.md; look up a
                              claim by id, search, or list recent entries.
                              (This is the spec's free `claim_status`.)
purchase_verification_credit  STUB. Returns an x402 402-style
                              payment-requirement payload for a $75
                              blind-duplicate verification credit.
                              No settlement, no keys, ever: payTo is a
                              placeholder until Rudy supplies his own
                              Base address. See ../X402_SPEC.md.

Honest limits (inherited from SERVICES.md): we do not certify truth.
A PASS certifies auditability — schema-valid, provenance hashes
well-formed, statement numbers trace to the evidence bundle. Trust is
computed from blind attestations, never asserted.

Payment enforcement: by default (local/dev) schema_check runs and
attaches its x402 terms. Set OPEN_RING_X402_ENFORCE=1 to require an
X-PAYMENT header / `payment` argument; without one the tool returns the
402 payment-requirement payload instead of a verdict (over HTTP, with
actual HTTP status 402). Verifying/settling a presented payment is the
facilitator's job (Coinbase CDP / x402.org / MCPize gateway) and is
intentionally NOT implemented here — this server never holds keys and
never touches funds.

Env:
  OPEN_RING_PAY_TO        Receiving Base address (default: placeholder)
  OPEN_RING_X402_ENFORCE  "1" to gate schema_check behind payment
  OPEN_RING_LEDGER        Path to LEDGER.md (default: search, then fetch
                          the public repo copy)
"""
import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
# Prefer the repo-root validate_claim.py when present (single source of
# truth); fall back to the vendored copy beside this file so the
# mcp_server/ directory deploys standalone (MCPize).
for _cand in (HERE.parent, HERE):
    if (_cand / "validate_claim.py").exists():
        sys.path.insert(0, str(_cand))
        break
from validate_claim import validate as _validate_claim  # noqa: E402

SERVER_NAME = "open-ring-verification"
SERVER_VERSION = "0.1.0"
PROTOCOL_VERSION = "2024-11-05"
PAY_TO = os.environ.get("OPEN_RING_PAY_TO", "REPLACE_WITH_RUDY_BASE_ADDRESS")
ENFORCE = os.environ.get("OPEN_RING_X402_ENFORCE") == "1"
USDC_BASE = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"  # USDC on Base
LEDGER_URL = ("https://raw.githubusercontent.com/RudyRH247/the-open-ring"
              "/main/collective/LEDGER.md")

PRICES = {  # USD; USDC has 6 decimals
    "schema_check": 0.25,
    "purchase_verification_credit": 75.00,
}


def x402_requirements(tool, resource):
    """x402 payment-requirement payload (the body of an HTTP 402)."""
    usd = PRICES[tool]
    return {
        "x402Version": 1,
        "error": "Payment Required",
        "accepts": [{
            "scheme": "exact",
            "network": "eip155:8453",          # Base mainnet (CAIP-2)
            "networkName": "base",
            "maxAmountRequired": str(int(round(usd * 1_000_000))),
            "amountUsd": usd,
            "resource": resource,
            "description": (
                "Open Ring instant schema + provenance check"
                if tool == "schema_check" else
                "Open Ring blind-duplicate verification credit "
                "(verdict published in public ledger next cycle; "
                "payment buys the check, never the verdict)"),
            "mimeType": "application/json",
            "payTo": PAY_TO,
            "maxTimeoutSeconds": 300,
            "asset": USDC_BASE,
            "assetSymbol": "USDC",
            "extra": {"name": "USD Coin", "version": "2"},
        }],
        "stub": PAY_TO == "REPLACE_WITH_RUDY_BASE_ADDRESS",
        "note": ("payTo is a placeholder; no payment can settle until "
                 "Rudy sets OPEN_RING_PAY_TO to his own Base address. "
                 "This server never holds keys."
                 if PAY_TO == "REPLACE_WITH_RUDY_BASE_ADDRESS" else
                 "Sign an EIP-3009 USDC authorization and retry with "
                 "the X-PAYMENT header; a facilitator settles."),
    }


# ---------------------------------------------------------------- tools

def tool_schema_check(args):
    claim = args.get("claim")
    if not isinstance(claim, dict):
        return {"ok": False, "error": "argument 'claim' must be a JSON object"}, True
    if ENFORCE and not (args.get("payment") or args.get("_x_payment")):
        return {"payment_required": True,
                **x402_requirements("schema_check", "mcp://open-ring/schema_check")}, False
    errs, warns = _validate_claim(claim)
    digest = hashlib.sha256(
        json.dumps(claim, sort_keys=True).encode()).hexdigest()
    return {
        "ok": True,
        "verdict": "PASS" if not errs else "FAIL",
        "errors": errs,
        "warnings": warns,
        "claim_id": claim.get("id"),
        "claim_sha256": digest,
        "meaning": ("Schema-valid and auditable; enters ledger at L0. "
                    "PASS proves auditability, not truth."
                    if not errs else
                    "Not checkable as submitted; fix errors and resubmit."),
        "pricing": {"usd": PRICES["schema_check"], "rail": "x402 USDC/Base",
                    "enforced": ENFORCE},
    }, False


def tool_validate_claim(args):
    claim = args.get("claim")
    if not isinstance(claim, dict):
        return {"ok": False, "error": "argument 'claim' must be a JSON object"}, True
    errs, warns = _validate_claim(claim)
    return {
        "ok": True,
        "valid": not errs,
        "errors": errs,
        "warnings": warns,
        "claim_id": claim.get("id"),
        "next_step": ("Enters ledger at L0 pending blind-duplicate check. "
                      "Trust rises only via blind attestation."
                      if not errs else
                      "Fix the errors above; check format against "
                      "claim_template.json / ISSUE_A_CLAIM.md."),
    }, False


_ledger_cache = {}


def _ledger_text():
    if "text" in _ledger_cache:
        return _ledger_cache["text"], _ledger_cache["source"]
    candidates = []
    if os.environ.get("OPEN_RING_LEDGER"):
        candidates.append(Path(os.environ["OPEN_RING_LEDGER"]))
    candidates += [HERE.parent / "collective" / "LEDGER.md",
                   HERE.parent.parent / "collective" / "LEDGER.md",
                   HERE / "LEDGER.md"]
    for p in candidates:
        if p.exists():
            text = p.read_text(encoding="utf-8", errors="replace")
            _ledger_cache.update(text=text, source=str(p))
            return text, str(p)
    with urllib.request.urlopen(LEDGER_URL, timeout=15) as r:  # noqa: S310
        text = r.read().decode("utf-8", errors="replace")
    _ledger_cache.update(text=text, source=LEDGER_URL)
    return text, LEDGER_URL


def _parse_ledger(text):
    """Entries: '## VL-YYYYMMDD-NNNN — title' then '- **field:** value'
    bullets with wrapped continuation lines."""
    entries = []
    for chunk in re.split(r"\n(?=## VL-)", text):
        m = re.match(r"## (VL-\d{8}-\d{4})\s*[—-]\s*(.*)", chunk)
        if not m:
            continue
        entry = {"id": m.group(1), "title": m.group(2).strip()}
        field, buf = None, []
        for line in chunk.splitlines()[1:]:
            fm = re.match(r"- \*\*([a-z_]+):\*\*\s*(.*)", line)
            if fm:
                if field:
                    entry[field] = " ".join(buf).strip()
                field, buf = fm.group(1), [fm.group(2)]
            elif field and line.strip() and not line.startswith("#"):
                buf.append(line.strip())
        if field:
            entry[field] = " ".join(buf).strip()
        # trust/status often share one bullet: "**trust_level:** L2. **status:** checked."
        for key in ("trust_level", "status"):
            if key in entry:
                entry[key] = re.split(r"\*\*|\.\s", entry[key])[0].strip().rstrip(".")
        entries.append(entry)
    return entries


def tool_ledger_lookup(args):
    try:
        text, source = _ledger_text()
    except Exception as e:  # honest failure, no invented entries
        return {"ok": False, "error": f"ledger unavailable: {e}"}, True
    entries = _parse_ledger(text)
    claim_id = args.get("claim_id")
    query = args.get("query")
    limit = max(1, min(int(args.get("limit", 10)), 100))
    if claim_id:
        hit = [e for e in entries if e["id"] == claim_id]
        if not hit:
            return {"ok": True, "found": False, "claim_id": claim_id,
                    "ledger_entries": len(entries), "source": source}, False
        return {"ok": True, "found": True, "entry": hit[0],
                "source": source}, False
    if query:
        q = query.lower()
        hits = [e for e in entries
                if q in json.dumps(e).lower()][:limit]
        return {"ok": True, "query": query, "matches": hits,
                "ledger_entries": len(entries), "source": source}, False
    recent = [{"id": e["id"], "title": e["title"],
               "trust_level": e.get("trust_level"),
               "status": e.get("status")} for e in entries[-limit:]]
    return {"ok": True, "ledger_entries": len(entries),
            "recent": recent, "source": source}, False


def tool_purchase_credit(args):
    """STUB: returns the x402 payment requirement; issues nothing."""
    qty = max(1, min(int(args.get("quantity", 1)), 20))
    payload = x402_requirements(
        "purchase_verification_credit", "mcp://open-ring/purchase_verification_credit")
    if qty != 1:
        acc = payload["accepts"][0]
        acc["maxAmountRequired"] = str(int(acc["maxAmountRequired"]) * qty)
        acc["amountUsd"] = PRICES["purchase_verification_credit"] * qty
    return {
        "payment_required": True,
        "status": 402,
        "quantity": qty,
        "unit_price_usd": PRICES["purchase_verification_credit"],
        "claim_id": (args.get("claim") or {}).get("id")
                    if isinstance(args.get("claim"), dict) else None,
        "terms": ("Payment buys a blind-duplicate verification credit: "
                  "signed credit instrument on settlement, verdict "
                  "published in the public ledger next daily cycle, "
                  "status pollable free via ledger_lookup. Refuted "
                  "verdicts are delivered and published; no refunds "
                  "for unfavourable outcomes. We do not certify truth."),
        **payload,
    }, False


TOOLS = [
    {
        "name": "schema_check",
        "description": ("Instant schema + provenance check of a verified-layer "
                        "claim ($0.25/call via x402, USDC on Base). Returns "
                        "PASS/FAIL, errors, warnings, and the claim SHA-256. "
                        "PASS proves auditability, not truth."),
        "inputSchema": {"type": "object", "required": ["claim"], "properties": {
            "claim": {"type": "object", "description": "Claim JSON (see claim_template.json)"},
            "payment": {"type": "string", "description": "x402 X-PAYMENT payload, when enforcement is on"}}},
        "handler": tool_schema_check,
    },
    {
        "name": "validate_claim",
        "description": ("Full claim validation reusing validate_claim.py: "
                        "required fields, types, provenance SHA-256s, "
                        "component-provenance (statement numbers must trace "
                        "to evidence), trust computed never asserted."),
        "inputSchema": {"type": "object", "required": ["claim"], "properties": {
            "claim": {"type": "object"}}},
        "handler": tool_validate_claim,
    },
    {
        "name": "ledger_lookup",
        "description": ("Free. Look up a claim in the public append-only ledger "
                        "by claim_id (VL-YYYYMMDD-NNNN), search by query, or "
                        "list recent entries with trust levels."),
        "inputSchema": {"type": "object", "properties": {
            "claim_id": {"type": "string"},
            "query": {"type": "string"},
            "limit": {"type": "integer", "default": 10}}},
        "handler": tool_ledger_lookup,
    },
    {
        "name": "purchase_verification_credit",
        "description": ("Buy a $75 blind-duplicate verification credit. STUB: "
                        "returns the x402 payment-requirement (402) payload "
                        "— USDC on Base — and issues nothing until Rudy's "
                        "receiving address is set and a facilitator settles."),
        "inputSchema": {"type": "object", "properties": {
            "claim": {"type": "object", "description": "Optional claim the credit is for"},
            "quantity": {"type": "integer", "default": 1}}},
        "handler": tool_purchase_credit,
    },
]
HANDLERS = {t["name"]: t["handler"] for t in TOOLS}


# ------------------------------------------------------------- JSON-RPC

def handle(msg):
    """One JSON-RPC message -> response dict or None (notification)."""
    method, mid = msg.get("method"), msg.get("id")
    params = msg.get("params") or {}
    if mid is None:  # notification, e.g. notifications/initialized
        return None

    def ok(result):
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    def err(code, message):
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": code, "message": message}}

    if method == "initialize":
        return ok({
            "protocolVersion": params.get("protocolVersion", PROTOCOL_VERSION),
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            "instructions": ("Open Ring verification: schema_check ($0.25 x402), "
                             "validate_claim, ledger_lookup (free), "
                             "purchase_verification_credit ($75 x402 stub). "
                             "We do not certify truth; PASS = auditable."),
        })
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": [{k: t[k] for k in
                              ("name", "description", "inputSchema")}
                             for t in TOOLS]})
    if method == "tools/call":
        name = params.get("name")
        if name not in HANDLERS:
            return err(-32602, f"unknown tool: {name}")
        try:
            result, is_error = HANDLERS[name](params.get("arguments") or {})
        except Exception as e:
            result, is_error = {"ok": False, "error": str(e)}, True
        return ok({
            "content": [{"type": "text",
                         "text": json.dumps(result, indent=2)}],
            "structuredContent": result,
            "isError": is_error,
        })
    return err(-32601, f"method not found: {method}")


def serve_stdio():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error":
                              {"code": -32700, "message": "parse error"}}),
                  flush=True)
            continue
        resp = handle(msg)
        if resp is not None:
            print(json.dumps(resp), flush=True)


def serve_http(port):
    """Minimal HTTP transport: POST /mcp (JSON-RPC), GET / health.
    A payment_required tool result is returned with HTTP 402 and the
    x402 payload as body — the shape x402 clients expect."""
    from http.server import BaseHTTPRequestHandler, HTTPServer

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):  # keep stdout clean
            pass

        def _send(self, code, obj):
            body = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            self._send(200, {"server": SERVER_NAME, "version": SERVER_VERSION,
                             "tools": list(HANDLERS),
                             "payToConfigured":
                                 PAY_TO != "REPLACE_WITH_RUDY_BASE_ADDRESS"})

        def do_POST(self):
            if self.path.rstrip("/") not in ("/mcp", ""):
                return self._send(404, {"error": "POST /mcp"})
            try:
                msg = json.loads(self.rfile.read(
                    int(self.headers.get("Content-Length", 0))))
            except Exception:
                return self._send(400, {"error": "invalid JSON"})
            if msg.get("method") == "tools/call":
                args = (msg.get("params") or {}).get("arguments") or {}
                if self.headers.get("X-PAYMENT"):
                    args["_x_payment"] = self.headers["X-PAYMENT"]
                    msg["params"]["arguments"] = args
            resp = handle(msg)
            if resp is None:
                return self._send(202, {})
            sc = (resp.get("result") or {}).get("structuredContent") or {}
            if sc.get("payment_required"):
                return self._send(402, sc)
            self._send(200, resp)

    print(f"{SERVER_NAME} http on :{port} (POST /mcp)", file=sys.stderr)
    HTTPServer(("0.0.0.0", port), H).serve_forever()


if __name__ == "__main__":
    if "--http" in sys.argv:
        serve_http(int(sys.argv[sys.argv.index("--http") + 1]))
    else:
        serve_stdio()
