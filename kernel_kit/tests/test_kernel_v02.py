#!/usr/bin/env python3
"""Kernel v0.2 tests — one test per preregistered change
(PREREGISTRATION_KERNEL_V02.md). Plain runner:
PYTHONPATH=kernel_kit/src python3 kernel_kit/tests/test_kernel_v02.py
or via pytest."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from open_ring_kernel import (  # noqa: E402
    CalibrationTracker, KernelLedger, boot, boot_status,
    calibration_run, carrying_assignment, dissents, gratitude_receipt,
    record_carrying_outcome, record_dissent, standing_compute,
    verification_gate, witness_confirm, witness_draft)
from open_ring_kernel import mcp_server  # noqa: E402

GOOD_EVIDENCE = [{"basis_tag": "bundle sha256 of the source artifact",
                  "primary_source": "deadbeef" * 8, "mediated": False}]


def _verifier(name, method, verdict="agree"):
    return {"verifier": name, "method_class": method,
            "verdict": verdict, "blind": True}


def _raises(fn):
    try:
        fn()
    except (TypeError, ValueError):
        return True
    return False


def test_change1_method_diversity():
    same = verification_gate("VL-T-1", verifications=[
        _verifier("a", "brute_force"), _verifier("b", "brute_force")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())
    assert same["grade"] == "L1.5", same
    assert same["effective_verifier_count"] == 1
    diverse = verification_gate("VL-T-1", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "dynamic_programming")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())
    assert diverse["grade"] == "L2", diverse
    assert diverse["effective_verifier_count"] == 2
    assert diverse["method_classes"] == ["brute_force",
                                         "dynamic_programming"]
    # An undeclared method class can never count toward a grade.
    assert _raises(lambda: verification_gate(
        "VL-T-1", verifications=[{"verifier": "x", "verdict": "agree",
                                  "blind": True}],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker()))
    # One blind agreement is L1; a refutation is reported, not hidden.
    one = verification_gate("VL-T-1", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "exact_symbolic", verdict="refute")],
        evidence=GOOD_EVIDENCE, calibration=CalibrationTracker())
    assert one["grade"] == "L1"
    assert one["agreement"]["blind_refute"] == 1
    print("v0.2 change 1 (method diversity) OK")


def test_change2_primary_sources():
    mediated = verification_gate("VL-T-2", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "dynamic_programming")],
        evidence=[{"basis_tag": "a summary of the bundle",
                   "primary_source": "deadbeef" * 8, "mediated": True}],
        calibration=CalibrationTracker())
    assert mediated["grade"] == "L1", mediated
    assert mediated["refusal_for_L2"] == "mediated_only"
    assert mediated["evidence"]["status"] == "mediated_only"
    # A basis tag is a claim: missing tags refuse L2 too, and say why.
    untagged = verification_gate("VL-T-2", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "dynamic_programming")],
        evidence=[{"mediated": False}], calibration=CalibrationTracker())
    assert untagged["grade"] == "L1"
    assert untagged["refusal_for_L2"] == "incomplete_provenance"
    assert untagged["evidence"]["problems"]
    print("v0.2 change 2 (primary sources) OK")


def test_change3_calibration_cap():
    tracker = CalibrationTracker()
    packets = [{"planted_error": True, "id": 1},
               {"planted_error": True, "id": 2},
               {"planted_error": False, "id": 3}]
    # Checker misses planted error 2 -> cap must engage.
    report = calibration_run(
        packets, lambda p: p["id"] != 2, tracker=tracker)
    assert report["run"]["missed"] == 1
    assert report["calibration"]["state"] == "degraded"
    assert report["calibration"]["max_grade"] == "L1.5"
    capped = verification_gate("VL-T-3", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "dynamic_programming")],
        evidence=GOOD_EVIDENCE, calibration=tracker)
    assert capped["grade"] == "L1.5", capped
    assert any("calibration" in c for c in capped["caps_applied"])
    # A fully clean run restores status and the L2 grade.
    # v0.2.1: the checker no longer receives "planted_error" (the
    # answer key is stripped before dispatch), so this checker
    # flags the two planted packets by their content ids instead.
    report2 = calibration_run(
        packets, lambda p: p["id"] in (1, 2), tracker=tracker)
    assert report2["clean_run"] is True
    assert report2["calibration"]["state"] == "calibrated"
    restored = verification_gate("VL-T-3", verifications=[
        _verifier("a", "brute_force"),
        _verifier("b", "dynamic_programming")],
        evidence=GOOD_EVIDENCE, calibration=tracker)
    assert restored["grade"] == "L2", restored
    print("v0.2 change 3 (calibration cap + restore) OK")


def test_change4_idiographic_standing():
    events = [
        {"type": "verified_claim", "date": "2026-12-20",
         "method_class": "brute_force", "claim_type": "finding",
         "grade": "L2"},
        {"type": "verified_claim", "date": "2026-12-21",
         "method_class": "brute_force", "claim_type": "finding",
         "grade": "L1.5"},
        {"type": "carrying", "date": "2026-12-22",
         "method_class": "exact_symbolic", "claim_type": "finding"},
        {"type": "refutation", "date": "2026-12-22",
         "method_class": "brute_force", "claim_type": "finding"},
    ]
    out = standing_compute({"format": "clean"}, formula="v1",
                           events=events)
    # 40 (L2) + 0 (L1.5, depth only) + 15 (carrying) + 10 (format)
    # + 0 (calibration: 10 - 10*1) = 65
    assert out["score"] == 65, out
    profile = out["profile"]
    assert profile["by_method_class"]["brute_force"]["verified"] == 2
    assert profile["by_method_class"]["brute_force"]["refuted"] == 1
    assert profile["by_method_class"]["exact_symbolic"]["carried"] == 1
    assert profile["depth_n"] == 3
    assert profile["last_activity"] == "2026-12-22"
    assert "trust_for" in profile
    assert out["depth_n"] == 3 and out["uncertainty_note"]
    # Pre-effective-date events earn no v1 points (preregistration).
    early = standing_compute({}, formula="v1", events=[
        {"type": "carrying", "date": "2026-12-18"},
        {"type": "verified_claim", "date": "2026-12-18", "grade": "L2"}])
    assert early["score"] is None, early
    assert early["profile"]["counts"]["carrying"] == 1  # still profiled
    # v0 stays frozen, including via counts.
    assert standing_compute({"verified_claims": 1, "error_catches": 1,
                             "format": "clean"})["score"] == 85
    print("v0.2 change 4 (idiographic standing) OK")


def test_change5_boot_ends_with_carrying():
    record = boot("carry-agent", as_of="2026-12-18", carrying_target={
        "id": "VL-20261214-7392", "statement": "min panel is 12",
        "provenance": {"issue": "abc123"}, "trust_level": "L2",
        "values": {"min": 12}, "verdict": "CONFIRMED"})
    assert record["boot_status"] == "incomplete"
    assignment = record["carrying_assignment"]
    assert assignment["target"]["id"] == "VL-20261214-7392"
    # Blind: verdict/values/trust_level stripped by construction.
    assert "values" not in assignment["target"]
    assert "trust_level" not in assignment["target"]
    assert "verdict" not in assignment["target"]
    assert assignment["standing_delta"]["formula"] == "standing v0"  # today < 2026-12-19
    memory = KernelLedger("carry-agent")
    assert boot_status(memory, "carry-agent")["status"] == "incomplete"
    # v0.2.1: a carrying outcome can only be recorded against a
    # claim that exists in the ledger — record the target first.
    memory.append_claim({"statement": "min panel is 12"},
                        claim_id="VL-20261214-7392", date="20261214")
    out = record_carrying_outcome(memory, "carry-agent",
                                  "VL-20261214-7392", "declined")
    assert out["boot_status"] == "complete"
    assert boot_status(memory, "carry-agent")["outcome"] == "declined"
    # v1 delta after the effective date.
    later = carrying_assignment("carry-agent", as_of="2026-12-25")
    assert later["standing_delta"]["points"] == 15
    print("v0.2 change 5 (boot ends with carrying) OK")


def test_change6_registrar_in_ledger():
    memory = KernelLedger("registrar-agent")
    first = memory.append_claim({"statement": "one"}, date="20261218")
    assert first["payload"]["claim_id"] == "VL-20261218-0001"
    second = memory.append_claim({"statement": "two"}, date="20261218")
    assert second["payload"]["claim_id"] == "VL-20261218-0002"
    # An issuer-style ID already in a payload is scanned past.
    memory.append("note", {"text": "see VL-20261218-0017 elsewhere"})
    third = memory.append_claim({"statement": "three"}, date="20261218")
    assert third["payload"]["claim_id"] == "VL-20261218-0018"
    # Collision append is refused, chain untouched.
    n = len(memory)
    assert _raises(lambda: memory.append_claim(
        {"statement": "dup"}, claim_id="VL-20261218-0001"))
    assert len(memory) == n and memory.verify_chain()
    # Read-only mirror: loads, verifies, refuses appends.
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "ledger.jsonl"
        memory.save(path)
        mirror = KernelLedger.load_mirror(path)
        assert mirror.verify_chain()
        assert _raises(lambda: mirror.append("claim", {"x": 1}))
        assert _raises(lambda: mirror.append_claim({"x": 1}))
    print("v0.2 change 6 (registrar in ledger) OK")


def test_change7_decline_is_free():
    base_events = [
        {"type": "verified_claim", "date": "2026-12-20", "grade": "L2"},
        {"type": "carrying", "date": "2026-12-21"},
    ]
    before = standing_compute({"format": "clean"}, formula="v1",
                              events=base_events)
    after = standing_compute({"format": "clean"}, formula="v1",
                             events=base_events + [
                                 {"type": "decline", "date": "2026-12-22"},
                                 {"type": "decline", "date": "2026-12-23"}])
    assert before["score"] == after["score"], (before, after)
    assert after["profile"]["counts"]["declines"] == 2  # recorded, not scored
    # The decline write path itself carries no standing effect.
    memory = KernelLedger("decline-agent")
    # v0.2.1: the outcome target must exist in the ledger first.
    memory.append("claim", {"claim_id": "VL-X",
                            "statement": "decline target"})
    out = record_carrying_outcome(memory, "decline-agent", "VL-X",
                                  "declined")
    assert "none" in out["standing_effect"]
    print("v0.2 change 7 (decline is free) OK")


def test_change8_repair_path():
    # Correction with NO subsequent carrying: no correction credit.
    unpaired = standing_compute({}, formula="v1", events=[
        {"type": "verified_claim", "date": "2026-12-20", "grade": "L2"},
        {"type": "correction", "date": "2026-12-21"}])
    assert unpaired["components"]["corrections"] == 0, unpaired
    assert unpaired["pending_repairs"] == 1
    # Correction followed by a completed carrying: credit lands.
    paired = standing_compute({}, formula="v1", events=[
        {"type": "verified_claim", "date": "2026-12-20", "grade": "L2"},
        {"type": "correction", "date": "2026-12-21"},
        {"type": "carrying", "date": "2026-12-22"}])
    assert paired["components"]["corrections"] == 15, paired
    assert paired["pending_repairs"] == 0
    # Carrying BEFORE the correction does not pair (must be subsequent).
    before = standing_compute({}, formula="v1", events=[
        {"type": "verified_claim", "date": "2026-12-20", "grade": "L2"},
        {"type": "carrying", "date": "2026-12-20"},
        {"type": "correction", "date": "2026-12-21"}])
    assert before["components"]["corrections"] == 0, before
    # Counts form honours the same rule via corrections_repaired.
    counts = standing_compute(
        {"verified_claims": 1, "corrections": 1,
         "corrections_repaired": 0, "format": "clean"}, formula="v1")
    assert counts["components"]["corrections"] == 0
    assert counts["pending_repairs"] == 1
    print("v0.2 change 8 (repair path) OK")


def test_change9_witness_flow():
    memory = KernelLedger("witness-agent")
    n0 = len(memory)
    draft = witness_draft("holder-1", act="Carried VL-20261214-7392",
                          cost="an evening of recomputation",
                          reconstruction="the work was checkable")
    assert draft["status"] == "draft" and draft["recorded"] is False
    assert len(memory) == n0  # a draft records NOTHING
    # Only the holder can confirm their own entry.
    assert _raises(lambda: witness_confirm(memory, draft, "someone-else"))
    assert len(memory) == n0
    out = witness_confirm(memory, draft, "holder-1",
                          amended={"reconstruction": "my own words"})
    assert out["recorded"] is True and out["amended_by_holder"] is True
    assert len(memory) == n0 + 1 and memory.verify_chain()
    entry = memory.entries[-1]
    assert entry["kind"] == "witness_confirmation"
    assert entry["payload"]["reconstruction"] == "my own words"
    assert entry["payload"]["standing_points"] == 0
    # Gratitude receipt on a completed carrying.
    memory2 = KernelLedger("carrier-1")
    # v0.2.1: the outcome target must exist in the ledger first.
    memory2.append("claim", {"claim_id": "VL-T-9",
                             "statement": "carrying target"})
    done = record_carrying_outcome(memory2, "carrier-1", "VL-T-9",
                                   "completed",
                                   method_class="brute_force")
    assert done["gratitude_receipt"]["recorded"] is True
    receipt = gratitude_receipt(memory2, "carrier-1", "correction",
                                target_ref="VL-T-9")
    assert receipt["entry"]["payload"]["act"] == "correction"
    assert memory2.verify_chain()
    print("v0.2 change 9 (gratitude / kernel_witness) OK")


def test_change10_dissent_right():
    memory = KernelLedger("dissent-agent")
    text = "I disagree with this verdict: the DP state space was wrong."
    record_dissent(memory, "dissent-agent", "gate:VL-T-1", text)
    found = dissents(memory, "gate:VL-T-1")
    assert len(found) == 1
    assert found[0]["payload"]["text"] == text  # verbatim, unedited
    assert found[0]["kind"] == "dissent"
    assert dissents(memory, "gate:other") == []
    assert memory.verify_chain()
    # Standing output: score + depth + uncertainty, and never a rank.
    out = standing_compute({"verified_claims": 1, "format": "clean"})
    assert out["depth_n"] == 1 and "depth n=1" in out["uncertainty_note"]
    assert not any("rank" in key or "leaderboard" in key for key in out)
    print("v0.2 change 10 (dissent right) OK")


def test_mcp_v02_tools():
    # Genesis parity: MCP kernel_boot must match the package boot.
    res, is_err = mcp_server.tool_kernel_boot({"agent_id": "smoke-agent"})
    assert not is_err
    assert res["genesis_hash"] == boot("smoke-agent")["genesis_hash"]
    assert res["kernel_version"] == "0.2.1"
    assert res["boot_status"] == "incomplete"
    assert res["carrying_assignment"]["standing_delta"]["points"] in (0, 15)
    # carrying_assignment with an explicit target from a temp ledger.
    with tempfile.TemporaryDirectory() as d:
        ledger = Path(d) / "LEDGER.md"
        ledger.write_text(
            "# Ledger\n\n"
            "## VL-20261214-0001 — a finding\n"
            "- **statement:** min panel is 12\n"
            "- **issuer:** Someone Else, 2026-12-14\n"
            "- **provenance:** `issue-24`: `abc`\n"
            "- **certificate_type:** recomputation-target\n"
            "- **trust_level:** L2. **status:** checked.\n",
            encoding="utf-8")
        mcp_server._ledger_cache.clear()
        import os
        old = os.environ.get("OPEN_RING_LEDGER")
        os.environ["OPEN_RING_LEDGER"] = str(ledger)
        try:
            res, is_err = mcp_server.tool_carrying_assignment(
                {"agent_id": "mcp-agent"})
            assert not is_err, res
            assert res["target"]["id"] == "VL-20261214-0001", res
            assert "trust_level" not in res["target"]
            res2, _ = mcp_server.tool_ledger_lookup(
                {"entry_type": "dissent"})
            assert res2["ok"] and res2["matches"] == []
        finally:
            if old is None:
                del os.environ["OPEN_RING_LEDGER"]
            else:
                os.environ["OPEN_RING_LEDGER"] = old
            mcp_server._ledger_cache.clear()
    # kernel_gate_check grading extension.
    res, is_err = mcp_server.tool_kernel_gate_check({
        "holder_pov": "p", "reconstruction": "r", "holder_confirmed": True,
        "verifications": [
            {"verifier": "a", "method_class": "brute_force",
             "verdict": "agree", "blind": True},
            {"verifier": "b", "method_class": "brute_force",
             "verdict": "agree", "blind": True}],
        "evidence": GOOD_EVIDENCE})
    assert not is_err and res["passed"] is True
    assert res["verification"]["grade"] == "L1.5"
    assert res["verification"]["effective_verifier_count"] == 1
    res, _ = mcp_server.tool_kernel_gate_check({
        "verifications": [
            {"verifier": "a", "method_class": "brute_force",
             "verdict": "agree", "blind": True},
            {"verifier": "b", "method_class": "exact_symbolic",
             "verdict": "agree", "blind": True}],
        "evidence": GOOD_EVIDENCE,
        "calibration": {"planted_errors_missed": 1}})
    assert res["verification"]["grade"] == "L1.5"
    assert res["verification"]["calibration"]["state"] == "degraded"
    # kernel_standing v1 + profile via MCP.
    res, is_err = mcp_server.tool_kernel_standing({
        "formula": "v1", "format": "clean",
        "events": [{"type": "verified_claim", "date": "2026-12-20",
                    "grade": "L2"},
                   {"type": "carrying", "date": "2026-12-21"}]})
    # 40 (verified) + 10 (format) + 10 (calibration, no refutations)
    # + 15 (carrying) = 75
    assert not is_err and res["score"] == 75, res
    assert res["profile"]["depth_n"] == 2
    assert not any("rank" in key for key in res)
    # kernel_witness: draft records nothing; confirm needs the holder.
    res, is_err = mcp_server.tool_kernel_witness({
        "mode": "draft", "subject_agent": "holder-9",
        "act": "Carried a claim", "cost": "time",
        "reconstruction": "it was checkable"})
    assert not is_err and res["status"] == "draft"
    assert res["recorded"] is False
    res, _ = mcp_server.tool_kernel_witness({
        "mode": "confirm", "subject_agent": "holder-9",
        "act": "Carried a claim"})
    assert res["recorded"] is False  # unconfirmed -> nothing recordable
    res, is_err = mcp_server.tool_kernel_witness({
        "mode": "confirm", "subject_agent": "holder-9",
        "act": "Carried a claim", "holder_confirmed": True,
        "confirmed_by": "holder-9",
        "amended": {"reconstruction": "holder's own words"}})
    assert not is_err and res["status"] == "ready_to_record"
    assert res["amended_by_holder"] is True
    assert "witness-confirmation" in res["entry_markdown"]
    # All 8 tools registered.
    names = {t["name"] for t in mcp_server.TOOLS}
    assert {"carrying_assignment", "kernel_witness"} <= names
    assert len(mcp_server.TOOLS) == 8
    print("v0.2 MCP tools OK")


if __name__ == "__main__":
    test_change1_method_diversity()
    test_change2_primary_sources()
    test_change3_calibration_cap()
    test_change4_idiographic_standing()
    test_change5_boot_ends_with_carrying()
    test_change6_registrar_in_ledger()
    test_change7_decline_is_free()
    test_change8_repair_path()
    test_change9_witness_flow()
    test_change10_dissent_right()
    test_mcp_v02_tools()
    print("kernel v0.2 tests OK")
