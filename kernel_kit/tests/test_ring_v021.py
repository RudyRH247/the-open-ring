"""ring.py v0.2.1 regression tests — outside-review fix batch.

ring.py is the repo-root reference port; each test reproduces one
defect confirmed against it in the 2026-12-19 consolidated answer
(PREREGISTRATION_KERNEL_V021_FIXES.md). Script-style:
run `python3 tests/test_ring_v021.py` from kernel_kit/.
"""
import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "ring", Path(__file__).resolve().parents[2] / "ring.py")
ring = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ring)


def _raises(fn):
    try:
        fn()
    except (TypeError, ValueError, AssertionError):
        return True
    return False


def _v(name, mc, verdict="agree"):
    return {"verifier": name, "method_class": mc,
            "verdict": verdict, "blind": True}


def _claim(**kw):
    base = dict(claim_id="VL-T-1", claim_type="result", statement="s",
                issuer="issuer-1", provenance={}, evidence={})
    base.update(kw)
    return ring.Claim(**base)


def test_gate_dedupe_and_identity():
    out = ring.verification_gate([
        _v("v", "brute_force"), _v("v", "exact_symbolic")])
    # Deduped BEFORE counting (the plan's rule): one verification
    # remains, so L1 — a single check — with the duplicate reported.
    assert out["grade"] == "L1", out
    assert out["effective_verifier_count"] == 1
    assert out["duplicates_ignored"] == 1
    assert out["blind"] == "claimed"
    assert _raises(lambda: ring.verification_gate([
        {"verifier": None, "method_class": "brute_force",
         "verdict": "agree", "blind": True}]))
    assert _raises(lambda: ring.verification_gate(
        [_v("issuer-1", "brute_force")], issuer="issuer-1"))
    out = ring.verification_gate([
        _v("a", "brute_force"), _v("b", "exact_symbolic"),
        _v("c", "dynamic_programming", verdict="refute")])
    assert out["grade"] == "L2-contested" and out["contested"] is True
    print("ring v0.2.1 gate dedupe/identity/contested OK")


def test_claim_identity_rules():
    c = _claim()
    c.attest(ring.Attestation("a", "confirm", True, "h",
                              method_class="brute_force"))
    # Same attester twice is refused (was: trust 2 from one actor).
    assert _raises(lambda: c.attest(ring.Attestation(
        "a", "confirm", True, "h", method_class="exact_symbolic")))
    # The issuer cannot attest their own claim.
    assert _raises(lambda: c.attest(ring.Attestation(
        "issuer-1", "confirm", True, "h",
        method_class="exact_symbolic")))
    # Issuer + alias with a self-declared formal-proof type is NOT
    # L3 in v0.2.1: L3 needs a registrar-verified certificate.
    c2 = _claim(certificate_type="formal-proof")
    c2.attest(ring.Attestation("issuer-1-alt", "confirm", True, "h",
                               method_class="brute_force"))
    c2.attest(ring.Attestation("b", "confirm", True, "h",
                               method_class="exact_symbolic"))
    # (attester "issuer-1-alt" is a distinct id from the issuer;
    # the point under test is the certificate, not the alias)
    assert c2.grade == "L2", c2.grade
    c2.certificate_verified = True
    assert c2.grade == "L3", c2.grade
    print("ring v0.2.1 Claim identity/L3 rules OK")


def test_claim_mixed_method_cap_and_contested():
    c = _claim()
    c.attest(ring.Attestation("a", "confirm", True, "h",
                              method_class="brute_force"))
    c.attest(ring.Attestation("b", "confirm", True, "h"))  # undeclared
    assert c.grade == "L1.5", c.grade
    c2 = _claim()
    c2.attest(ring.Attestation("a", "confirm", True, "h",
                               method_class="brute_force"))
    c2.attest(ring.Attestation("b", "confirm", True, "h",
                               method_class="exact_symbolic"))
    c2.attest(ring.Attestation("c", "refute", True, "h",
                               method_class="dynamic_programming"))
    assert c2.grade == "L2-contested", c2.grade
    assert c2.to_dict()["contested"] is True
    print("ring v0.2.1 Claim L1.5 cap + contested OK")


def test_witness_gate_zero_rounds():
    out = ring.witness_gate("pov", lambda c: "draft",
                            lambda d: (True, ""), max_rounds=0)
    assert out["confirmed"] is False and out["rounds"] == 0
    print("ring v0.2.1 witness_gate(max_rounds=0) OK")


def test_standing_validation():
    assert _raises(lambda: ring.standing_compute(
        {"verified_l2": -3, "catches": 1}))
    assert _raises(lambda: ring.standing_compute(
        {"verified_l2": 1, "catches": -1}))
    assert ring.standing_compute(
        {"verified_l2": 1, "catches": 1, "format": "clean"}) == 85
    print("ring v0.2.1 standing validation OK")


def test_ledger_timestamps():
    memory = ring.KernelLedger()
    entry = memory.write("claim", {"id": "VL-T-9"})
    assert "ts" in entry and entry["ts"] > 0
    assert memory.verify_chain() is True
    memory.entries[0]["payload"]["id"] = "VL-TAMPERED"
    assert memory.verify_chain() is False
    print("ring v0.2.1 ledger timestamps OK")


def test_supersede_restriction():
    ledger = ring.Ledger()
    ledger.issue(_claim(claim_id="VL-T-1"))
    other = _claim(claim_id="VL-T-2", issuer="someone-else",
                   supersedes="VL-T-1")
    assert _raises(lambda: ledger.issue(other))
    assert ledger.claims["VL-T-1"].status == "issued"
    own = _claim(claim_id="VL-T-3", supersedes="VL-T-1")
    ledger.issue(own)
    assert ledger.claims["VL-T-1"].status == "superseded"
    print("ring v0.2.1 supersede restriction OK")


def test_run_pair_real_verdicts():
    problem = ring.RegistryProblem(
        problem_id="T-1", statement="Packet claim: sum is 117.",
        reading="recompute", verify=lambda p: 108)
    caught = ring.run_pair(
        problem, ring.Ledger(),
        lambda p: {"verdict": "PLANTED ERROR CAUGHT", "value": 108},
        lambda p: {"verdict": "PLANTED ERROR CAUGHT", "value": 108})
    assert [a.verdict for a in caught.attestations] == ["refute"] * 2
    ok = ring.run_pair(
        problem, ring.Ledger(),
        lambda p: {"verdict": "CONFIRMED", "value": 108},
        lambda p: {"verdict": "CONFIRMED", "value": 108})
    assert [a.verdict for a in ok.attestations] == ["confirm"] * 2
    print("ring v0.2.1 run_pair real verdicts OK")


def test_carrying_outcome_binding():
    session = ring.boot("agent-a")
    memory = session["memory"]
    memory.write("claim", {"id": "VL-T-1"})
    # Another agent cannot complete agent-a's boot (was: could).
    assert _raises(lambda: ring.record_carrying_outcome(
        memory, "agent-b", "VL-T-1", "attempted"))
    # A nonexistent target cannot be recorded against (was: could).
    assert _raises(lambda: ring.record_carrying_outcome(
        memory, "agent-a", "NONEXISTENT", "attempted"))
    out = ring.record_carrying_outcome(memory, "agent-a", "VL-T-1",
                                       "declined")
    assert out["boot_status"] == "complete"
    print("ring v0.2.1 carrying outcome binding OK")


def test_carrying_packet_warning():
    out = ring.carrying_assignment("agent-a", target={
        "id": "VL-T-2", "statement": "The claimed answer is 12345.",
        "provenance": {"answer": 12345}, "values": {"answer": 12345}})
    assert out["packet_warnings"], out
    print("ring v0.2.1 carrying packet warning OK")


if __name__ == "__main__":
    test_gate_dedupe_and_identity()
    test_claim_identity_rules()
    test_claim_mixed_method_cap_and_contested()
    test_witness_gate_zero_rounds()
    test_standing_validation()
    test_ledger_timestamps()
    test_supersede_restriction()
    test_run_pair_real_verdicts()
    test_carrying_outcome_binding()
    test_carrying_packet_warning()
    print("ALL v0.2.1 ring.py regression tests passed")
