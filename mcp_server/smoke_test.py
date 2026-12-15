#!/usr/bin/env python3
"""Smoke tests: spawn server.py over stdio, speak MCP JSON-RPC, call
every tool; then boot --http and check the 402 shape. Stdlib only.
Exit 0 = all pass. Usage: python3 smoke_test.py [ledger_path]"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALID = json.loads((HERE.parent / "claim_template.json").read_text()) \
    if (HERE.parent / "claim_template.json").exists() else {
    "id": "VL-20261213-9001", "type": "result",
    "statement": "The integers 4, 8, 15, 16, 23, 42 sum to 108, and exactly 3 of them are odd.",
    "issuer": "smoke test", "certificate_type": "arithmetic",
    "provenance": {"example": "0" * 64},
    "evidence": {"data": [4, 8, 15, 16, 23, 42],
                 "values": {"sum": 108, "odd_count": 3}},
    "trust_level": "L0", "verification": []}
# claim_template.json ships placeholder provenance that fails validation
# on purpose; smoke needs a genuinely valid claim.
import re as _re
if not all(_re.fullmatch(r"[0-9a-f]{64}", str(v))
           for v in (VALID.get("provenance") or {}).values()):
    VALID = dict(VALID, provenance={"example": "0" * 64})
INVALID = dict(VALID, trust_level="L2")  # asserted trust, no attestations

results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")


class Client:
    def __init__(self, env):
        self.p = subprocess.Popen(
            [sys.executable, str(HERE / "server.py")],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=env)
        self.n = 0

    def call(self, method, params=None):
        self.n += 1
        self.p.stdin.write(json.dumps(
            {"jsonrpc": "2.0", "id": self.n, "method": method,
             "params": params or {}}) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())

    def tool(self, name, args):
        r = self.call("tools/call", {"name": name, "arguments": args})
        return r["result"]["structuredContent"], r["result"]["isError"]

    def close(self):
        self.p.stdin.close()
        self.p.wait(timeout=5)


def main():
    env = dict(os.environ)
    if len(sys.argv) > 1:
        env["OPEN_RING_LEDGER"] = sys.argv[1]
    env.pop("OPEN_RING_X402_ENFORCE", None)
    env.pop("OPEN_RING_PAY_TO", None)

    c = Client(env)
    r = c.call("initialize", {"protocolVersion": "2024-11-05",
                              "capabilities": {}, "clientInfo": {"name": "smoke"}})
    check("initialize", r["result"]["serverInfo"]["name"] == "open-ring-verification",
          r["result"]["protocolVersion"])
    c.p.stdin.write(json.dumps({"jsonrpc": "2.0",
                                "method": "notifications/initialized"}) + "\n")
    c.p.stdin.flush()
    tools = [t["name"] for t in c.call("tools/list")["result"]["tools"]]
    check("tools/list", tools == ["schema_check", "validate_claim",
                                  "ledger_lookup",
                                  "purchase_verification_credit",
                                  "kernel_boot", "kernel_standing",
                                  "kernel_gate_check"], str(tools))

    out, err = c.tool("kernel_boot", {"agent_id": "smoke-agent"})
    check("kernel_boot free", out["adopted"] is True and not err
          and len(out["genesis_hash"]) == 64 and out["pricing"]["usd"] == 0,
          f"genesis={out['genesis_hash'][:12]}...")
    out, err = c.tool("kernel_boot", {})
    check("kernel_boot missing agent_id", err and out["ok"] is False)
    out, err = c.tool("kernel_standing", {"history": {
        "verified_claims": 1, "error_catches": 1, "format": "clean"}})
    check("kernel_standing 85", out["score"] == 85 and not err,
          f"score={out['score']}")
    out, _ = c.tool("kernel_standing", {"history": {}})
    check("kernel_standing insufficient", out["score"] is None
          and out["label"] == "insufficient history")
    out, err = c.tool("kernel_gate_check", {
        "holder_pov": "Check, do not believe.",
        "reconstruction": "You want recomputation.",
        "holder_confirmed": True})
    check("kernel_gate_check passed", out["passed"] is True and not err)
    out, _ = c.tool("kernel_gate_check", {
        "holder_pov": "Check, do not believe.",
        "reconstruction": "You want recomputation.",
        "holder_confirmed": False})
    check("kernel_gate_check unconfirmed fails", out["passed"] is False)

    out, err = c.tool("schema_check", {"claim": VALID})
    check("schema_check valid claim", out["verdict"] == "PASS" and not err,
          f"verdict={out['verdict']} sha={out['claim_sha256'][:12]}… price=${out['pricing']['usd']}")
    out, _ = c.tool("schema_check", {"claim": INVALID})
    check("schema_check asserted-trust claim", out["verdict"] == "FAIL"
          and any("trust" in e for e in out["errors"]), out["errors"][0][:80])

    out, err = c.tool("validate_claim", {"claim": VALID})
    check("validate_claim valid", out["valid"] is True and not err)
    out, _ = c.tool("validate_claim", {"claim": {"id": "nope"}})
    check("validate_claim invalid", out["valid"] is False
          and len(out["errors"]) >= 1, f"{len(out['errors'])} errors")

    out, err = c.tool("ledger_lookup", {"claim_id": "VL-20261213-0001"})
    check("ledger_lookup by id", out.get("found") is True
          and out["entry"].get("trust_level") == "L2",
          f"title={out['entry']['title'][:40]!r} trust={out['entry'].get('trust_level')}")
    out, _ = c.tool("ledger_lookup", {"claim_id": "VL-99999999-9999"})
    check("ledger_lookup missing id", out.get("found") is False,
          f"ledger_entries={out['ledger_entries']}")
    out, _ = c.tool("ledger_lookup", {"query": "Brocard", "limit": 3})
    check("ledger_lookup search", len(out["matches"]) >= 1,
          f"{len(out['matches'])} matches, {out['ledger_entries']} entries total")
    out, _ = c.tool("ledger_lookup", {"limit": 3})
    check("ledger_lookup recent", len(out["recent"]) == 3,
          str([e["id"] for e in out["recent"]]))

    out, err = c.tool("purchase_verification_credit", {"claim": VALID})
    acc = out["accepts"][0]
    check("purchase stub 402 payload",
          out["payment_required"] and out["status"] == 402
          and acc["payTo"] == "REPLACE_WITH_RUDY_BASE_ADDRESS"
          and acc["maxAmountRequired"] == "75000000"
          and acc["network"] == "eip155:8453"
          and acc["assetSymbol"] == "USDC" and out["stub"] is True,
          f"${acc['amountUsd']} {acc['assetSymbol']} {acc['network']} payTo={acc['payTo']}")
    c.close()

    # enforcement mode: unpaid schema_check -> 402 payload, no verdict
    c = Client(dict(env, OPEN_RING_X402_ENFORCE="1"))
    c.call("initialize", {})
    out, _ = c.tool("schema_check", {"claim": VALID})
    check("schema_check enforced unpaid -> 402",
          out.get("payment_required") is True
          and out["accepts"][0]["maxAmountRequired"] == "250000"
          and "verdict" not in out, "$0.25 terms, no verdict served")
    c.close()

    # HTTP transport: health + real HTTP 402 for purchase stub
    port = 18765
    p = subprocess.Popen([sys.executable, str(HERE / "server.py"),
                          "--http", str(port)], env=env,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                health = json.load(urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/", timeout=2))
                break
            except Exception:
                time.sleep(0.1)
        check("http health", health["server"] == "open-ring-verification",
              f"payToConfigured={health['payToConfigured']}")
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/mcp",
            data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                             "params": {"name": "purchase_verification_credit",
                                        "arguments": {}}}).encode(),
            headers={"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=5)
            check("http purchase -> 402", False, "got 2xx")
        except urllib.error.HTTPError as e:
            body = json.load(e)
            check("http purchase -> 402", e.code == 402
                  and body["accepts"][0]["amountUsd"] == 75.0,
                  f"HTTP {e.code}, ${body['accepts'][0]['amountUsd']}")
    finally:
        p.terminate()
        p.wait(timeout=5)

    failed = [n for n, ok, _ in results if not ok]
    print(f"\n{len(results) - len(failed)}/{len(results)} passed"
          + (f"; FAILED: {failed}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
