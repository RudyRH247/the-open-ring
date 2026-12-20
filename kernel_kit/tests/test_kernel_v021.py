"""Kernel v0.2.1 regression tests — outside-review fix batch.

Each test reproduces one defect confirmed in the 2026-12-19
consolidated answer to the Claude + ChatGPT outside reviews
(PREREGISTRATION_KERNEL_V021_FIXES.md). Script-style, like the
other kit suites: run `python3 tests/test_kernel_v021.py`.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from open_ring_kernel import (  # noqa: E402
    CalibrationTracker, KernelLedger, boot, calibration_run,
    carrying_assignment, kernel_gate, record_carrying_outcome,
    verification_gate)

GOOD_EVIDENCE = [{"basis_tag": "primary recomputation",
                  "primary_source": "deadbeef" * 8, "mediated": False}]


def _raises(fn):
    try:
        fn()
    except (TypeError, ValueError):
        return True
    return False


def _verifier(name, mc, verdict="agree"):
    return {"verifier": name, "method_class": mc,
            "verdict": verdict, "blind": True}


def test_verifier_dedupe():
    # One verifier under two method labels is ONE check (item 2).
    out = verification_gate("VL-T-1", verifications=[
        _verifier("v", "brute_force"),
        _verifier("v", "exact_symbolic")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())
    # Deduped BEFORE counting (the plan's rule): one verification
    # remains, so this is L1 — a single check — with the duplicate
    # reported, not an L2 and not a two-check L1.5.
    assert out["grade"] == "L1", out
    assert out["effective_verifier_count"] == 1
    assert out["duplicates_ignored"] == 1
    assert out["blind"] == "claimed"
    # Two distinct verifiers, distinct classes: still L2.
    out = verification_gate("VL-T-1", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "exact_symbolic")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())
    assert out["grade"] == "L2" and out["effective_verifier_count"] == 2
    print("v0.2.1 verifier dedupe OK")


def test_verifier_identity_refusals():
    # Null / empty verifier ids cannot count (ChatGPT audit #3).
    for bad in (None, "", "   "):
        assert _raises(lambda: verification_gate(
            "VL-T-1", verifications=[
                {"verifier": bad, "method_class": "brute_force",
                 "verdict": "agree", "blind": True}],
            evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())), bad
    # The issuer cannot verify their own claim (item 3).
    assert _raises(lambda: verification_gate(
        "VL-T-1", verifications=[_verifier("issuer-1", "brute_force")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker(),
        issuer="issuer-1"))
    print("v0.2.1 verifier identity refusals OK")


def test_contested_grade():
    out = verification_gate("VL-T-1", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "exact_symbolic"),
        _verifier("c", "dynamic_programming", verdict="refute")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())
    assert out["contested"] is True, out
    assert out["grade"] == "L2-contested", out
    assert out["base_grade"] == "L2"
    print("v0.2.1 contested grade OK")


def test_calibration_key_strip():
    seen_keys = []

    def snooping_checker(packet):
        seen_keys.append(set(packet.keys()))
        return packet.get("planted_error") is True  # tries to cheat

    packets = [{"planted_error": True, "id": 1},
               {"planted_error": False, "id": 2}]
    report = calibration_run(packets, snooping_checker,
                             tracker=CalibrationTracker())
    assert all("planted_error" not in keys for keys in seen_keys)
    # The cheating checker saw no key, flagged nothing, missed 1.
    assert report["run"]["missed"] == 1, report
    print("v0.2.1 calibration key strip OK")


def test_carrying_outcome_binding():
    memory = KernelLedger("agent-a")
    memory.append_claim({"statement": "target"},
                        claim_id="VL-20261219-0001", date="20261219")
    # Another agent cannot record an outcome on this ledger.
    assert _raises(lambda: record_carrying_outcome(
        memory, "agent-b", "VL-20261219-0001", "completed"))
    # A nonexistent target cannot be recorded against.
    assert _raises(lambda: record_carrying_outcome(
        memory, "agent-a", "VL-NONEXISTENT", "attempted"))
    # The ledger's own agent + an existing target: works.
    out = record_carrying_outcome(memory, "agent-a", "VL-20261219-0001",
                                  "declined")
    assert out["boot_status"] == "complete"
    print("v0.2.1 carrying outcome binding OK")


def test_carrying_packet_warning():
    leaky = carrying_assignment("agent-a", target={
        "id": "VL-T-2", "statement": "The claimed answer is 12345.",
        "provenance": {"answer": 12345},
        "values": {"answer": 12345}})
    assert leaky["packet_warnings"], leaky
    clean = carrying_assignment("agent-a", target={
        "id": "VL-T-3", "statement": "Recompute the panel minimum.",
        "provenance": {"issue": "abc"}, "values": {"min": 12}})
    assert clean["packet_warnings"] == [], clean
    print("v0.2.1 carrying packet warning OK")


def test_kernel_gate_claimed_confirmation():
    out = kernel_gate(None, "pov", "recon", True)
    assert out["confirmation_basis"] == "caller-claimed", out
    assert boot("smoke-agent")["kernel_version"] == "0.3.0"
    print("v0.2.1 claimed confirmation label OK")


if __name__ == "__main__":
    test_verifier_dedupe()
    test_verifier_identity_refusals()
    test_contested_grade()
    test_calibration_key_strip()
    test_carrying_outcome_binding()
    test_carrying_packet_warning()
    test_kernel_gate_claimed_confirmation()
    print("ALL v0.2.1 kit regression tests passed")
