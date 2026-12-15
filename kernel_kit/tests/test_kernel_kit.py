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


if __name__ == "__main__":
    test_all()
