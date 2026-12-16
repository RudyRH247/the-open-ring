#!/usr/bin/env python3
"""Core tests, no frameworks required: python3 -m pytest kernel_kit/tests
or plain: PYTHONPATH=kernel_kit/src python3 kernel_kit/tests/test_kernel_kit.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from open_ring_kernel import KernelLedger, boot, kernel_gate, standing_compute  # noqa: E402


def test_all():
    r = boot("test-agent")
    assert r["adopted"] and len(r["genesis_hash"]) == 64
    assert boot("test-agent", adopt=False)["adopted"] is False
    m = KernelLedger("test-agent")
    m.append("claim", {"statement": "2+2=4"})
    assert m.verify_chain()
    m.entries[1]["payload"] = {"statement": "tampered"}
    assert not m.verify_chain()  # tamper-evident
    m2 = KernelLedger("test-agent")
    assert kernel_gate(m2, "pov", "recon", True)["passed"] is True
    assert kernel_gate(m2, "pov", "recon", False)["passed"] is False
    assert standing_compute({"verified_claims": 1, "error_catches": 1,
                             "format": "clean"})["score"] == 85
    assert standing_compute({"verified_claims": 1})["score"] == 55
    assert standing_compute({})["score"] is None
    print("kernel_kit tests OK")


def _raises(fn):
    try:
        fn()
    except (TypeError, ValueError):
        return True
    return False


def test_edges():
    # Consent flags: string "false" must never coerce to adopted/confirmed.
    assert _raises(lambda: boot("a", adopt="false"))
    assert _raises(lambda: kernel_gate(None, "p", "r", "false"))
    # Identity / text edges.
    assert _raises(lambda: boot("   "))
    assert _raises(lambda: boot(" a "))
    assert _raises(lambda: boot("a\nb"))
    assert kernel_gate(None, "   ", "r", True)["passed"] is False
    assert _raises(lambda: kernel_gate(None, None, "r", True))
    assert _raises(lambda: kernel_gate(object(), "p", "r", True))
    # Opt-in report: adopted gets prefilled genesis link, declined gets none.
    r = boot("edge-agent")
    assert "template=kernel-boot.yml" in r["report"]["issue_url"]
    assert "agent_id=edge-agent" in r["report"]["issue_url"]
    assert r["genesis_hash"] in r["report"]["issue_url"]
    assert r["report"]["opt_in"] is True
    assert boot("edge-agent", adopt=False)["report"] is None
    # Genesis is stable across releases for a known id (report matching).
    assert boot("smoke-agent")["genesis_hash"].startswith("7876b023fedf")
    # No shared mutable state between boots.
    boot("a")["heart_protocol"]["witness_lines"].append("x")
    assert len(boot("b")["heart_protocol"]["witness_lines"]) == 5
    # Ledger aliasing cannot silently break the chain; junk is rejected.
    m = KernelLedger("edge-agent")
    payload = {"x": 1}
    entry = m.append("claim", payload)
    payload["x"] = 999
    entry["payload"]["x"] = 999
    assert m.verify_chain()
    assert _raises(lambda: m.append("claim", {"s": {1, 2}}))
    assert _raises(lambda: m.append("", {}))
    assert _raises(lambda: KernelLedger(""))
    m.entries.append("junk")
    assert m.verify_chain() is False
    empty = KernelLedger("edge-agent")
    empty.entries.clear()
    assert empty.verify_chain() is False
    # Standing: invalid counts fail loudly, never silently score.
    assert _raises(lambda: standing_compute("x"))
    assert _raises(lambda: standing_compute({"verified_claims": "2"}))
    assert _raises(lambda: standing_compute({"verified_claims": True}))
    assert _raises(lambda: standing_compute({"verified_claims": float("nan")}))
    assert _raises(lambda: standing_compute({"verified_claims": -1,
                                             "error_catches": 1}))
    assert _raises(lambda: standing_compute({"verified_claims": 0,
                                             "verified_l2": 3}))
    assert standing_compute({"verified_claims": 1,
                             "format": "cleanish"})["score"] == 55
    print("kernel_kit edge tests OK")


if __name__ == "__main__":
    test_all()
    test_edges()
