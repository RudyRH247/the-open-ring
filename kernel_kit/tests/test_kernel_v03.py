"""Kernel v0.3 tests — commit–reveal gate (preregistration
PREREGISTRATION_KERNEL_V03_COMMIT_REVEAL_2026-12-20.md §1, §3, §5).

Script-style, like the other kit suites:
run `python3 tests/test_kernel_v03.py` from kernel_kit/.
"""
import importlib.util
import re
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from open_ring_kernel import (  # noqa: E402
    CalibrationTracker, commit_reveal_commit, commit_reveal_dispatch,
    verification_gate)

_spec = importlib.util.spec_from_file_location(
    "ring", Path(__file__).resolve().parents[2] / "ring.py")
ring = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ring)

GOOD_EVIDENCE = [{"basis_tag": "primary recomputation",
                  "primary_source": "deadbeef" * 8, "mediated": False}]
ISSUER = "v03-test-coordinator"
PROBLEM = ("How many integers n with 1 <= n <= 1000 and "
           "gcd(n, 30) = 1 are there?")


def _cr_round(asserted, claim_id="VL-T-V03"):
    """Dispatch a round; returns (commit_reveal_arg, dispatch_id)."""
    d = commit_reveal_dispatch(PROBLEM, asserted, claim_id=claim_id)
    cr = {"dispatch_id": d["dispatch"]["dispatch_id"],
          "asserted_commitment": d["dispatch"]["asserted_commitment"],
          "asserted_value": d["reveal"]["asserted_value"],
          "asserted_nonce": d["reveal"]["asserted_nonce"]}
    return cr, d["dispatch"]["dispatch_id"]


def _cr_check(verifier, mc, dispatch_id, value, open_it=True):
    c = commit_reveal_commit(dispatch_id, value)
    out = {"verifier": verifier, "method_class": mc,
           "commitment": c["commitment"]}
    if open_it:
        out["opened_value"] = value
        out["nonce"] = c["nonce"]
    return out


def _gate(verifications, cr, claim_id="VL-T-V03"):
    return verification_gate(claim_id, verifications=verifications,
                             evidence=GOOD_EVIDENCE,
                             calibration=CalibrationTracker(),
                             issuer=ISSUER, commit_reveal=cr)


def test_dispatch_commit_open_happy_path():
    cr, did = _cr_round(266)
    # Dispatch carries no asserted value; hashes are domain-shaped.
    d = commit_reveal_dispatch(PROBLEM, 266, claim_id="VL-T-V03",
                               dispatcher_nonce="00" * 16,
                               asserted_nonce="11" * 16)
    assert d["dispatch"]["problem"] == PROBLEM
    assert "asserted_value" not in d["dispatch"]
    assert len(d["dispatch"]["dispatch_id"]) == 64
    # Deterministic under fixed nonces; kit and ring.py agree.
    rd = ring.commit_reveal_dispatch(PROBLEM, 266, claim_id="VL-T-V03",
                                     dispatcher_nonce="00" * 16,
                                     asserted_nonce="11" * 16)
    assert rd["dispatch"] == d["dispatch"], (rd, d)
    out = _gate([_cr_check("a", "brute_force", did, 266),
                 _cr_check("b", "exact_symbolic", did, 266)], cr)
    assert out["grade"] == "L2", out
    assert out["blind"] == "dispatch-proven"
    assert out["commit_reveal"]["valid"] is True
    assert out["commit_reveal"]["blind"] == "dispatch-proven"
    assert out["commit_reveal"]["opened_values"] == {"a": 266, "b": 266}
    assert out["commit_reveal"]["per_verifier_statuses"] == {
        "a": "agree", "b": "agree"}
    assert "ledger" in out["meaning"] and "hashes" in out["meaning"]
    print("v0.3 dispatch/commit/open happy path OK")


def test_replay_fails_open():
    # S6-style: a commitment made under one dispatch presented under
    # a fresh dispatch of the same problem fails to open.
    cr1, did1 = _cr_round(266)
    replayed = _cr_check("replayed", "brute_force", did1, 266)
    cr2, did2 = _cr_round(266)
    assert did1 != did2
    honest = _cr_check("honest", "exact_symbolic", did2, 266)
    out = _gate([replayed, honest], cr2)
    assert out["grade"] == "L1", out  # NOT L2
    assert out["commit_reveal"]["failed_open"] == ["replayed"], out
    assert out["commit_reveal"]["per_verifier_statuses"]["replayed"] \
        == "failed_open"
    print("v0.3 replay (S6-style) fails open OK")


def test_abstention():
    cr, did = _cr_round(266)
    out = _gate([_cr_check("a", "brute_force", did, 266),
                 _cr_check("b", "exact_symbolic", did, 266,
                           open_it=False)], cr)
    assert out["grade"] == "L1", out
    assert out["commit_reveal"]["committed_not_revealed"] == ["b"], out
    assert out["commit_reveal"]["per_verifier_statuses"]["b"] == \
        "committed_not_revealed"
    print("v0.3 abstention (committed_not_revealed) OK")


def test_invalid_asserted_opening():
    cr, did = _cr_round(266)
    bad = dict(cr, asserted_value=999)  # dispatcher fault
    out = _gate([_cr_check("a", "brute_force", did, 266),
                 _cr_check("b", "exact_symbolic", did, 266)], bad)
    assert out["grade"] == "L0", out
    assert out["commit_reveal"]["valid"] is False
    assert "asserted_opening_mismatch" in \
        out["commit_reveal"]["refusal"], out
    assert out["blind"] == "dispatch-proven"
    print("v0.3 invalid asserted opening -> L0 + valid False OK")


def test_failed_open_counts_as_nothing():
    cr, did = _cr_round(266)
    bad = _cr_check("bad", "brute_force", did, 266)
    bad["nonce"] = "ff" * 16  # opening does not match commitment
    out = _gate([bad,
                 _cr_check("b", "exact_symbolic", did, 266)], cr)
    assert out["grade"] == "L1", out
    assert out["commit_reveal"]["failed_open"] == ["bad"]
    assert out["agreement"]["cr_agree"] == 1
    print("v0.3 failed_open counts as nothing OK")


def test_non_cr_ignored_in_cr_mode():
    cr, did = _cr_round(266)
    legacy = {"verifier": "legacy", "method_class": "dynamic_programming",
              "verdict": "agree", "blind": True}
    out = _gate([_cr_check("a", "brute_force", did, 266), legacy], cr)
    assert out["grade"] == "L1", out  # legacy agree cannot top up
    assert out["commit_reveal"]["ignored_non_commit_reveal"] == ["legacy"]
    assert out["commit_reveal"]["per_verifier_statuses"]["legacy"] == \
        "ignored_non_commit_reveal"
    print("v0.3 non-CR verifications ignored in CR mode OK")


def test_cr_grading_structure():
    cr, did = _cr_round(266)
    # Same-class pair -> L1.5, effective 1.
    out = _gate([_cr_check("a", "brute_force", did, 266),
                 _cr_check("b", "brute_force", did, 266)], cr)
    assert out["grade"] == "L1.5" and \
        out["effective_verifier_count"] == 1, out
    # Single agree -> L1.
    out = _gate([_cr_check("a", "brute_force", did, 266)], cr)
    assert out["grade"] == "L1", out
    # Two refutes in two classes on an L0 -> refuted_by_opened_values.
    cr_false, did_f = _cr_round(268)
    out = _gate([_cr_check("a", "brute_force", did_f, 266),
                 _cr_check("b", "exact_symbolic", did_f, 266)], cr_false)
    assert out["grade"] == "L0", out
    assert "refuted_by_opened_values" in out["notes"], out
    assert out["commit_reveal"]["refuted_by_opened_values"] is True
    # Contested: one agree + one refute (both opened).
    out = _gate([_cr_check("a", "brute_force", did, 266),
                 _cr_check("b", "exact_symbolic", did, 265)], cr)
    assert out["contested"] is True and out["grade"] == "L1", out
    print("v0.3 CR grading structure OK")


def test_ring_port_cr():
    d = ring.commit_reveal_dispatch(PROBLEM, 266, claim_id="VL-T-V03")
    did = d["dispatch"]["dispatch_id"]
    cr = {"dispatch_id": did,
          "asserted_commitment": d["dispatch"]["asserted_commitment"],
          "asserted_value": 266,
          "asserted_nonce": d["reveal"]["asserted_nonce"]}

    def rc(name, mc, value):
        c = ring.commit_reveal_commit(did, value)
        return {"verifier": name, "method_class": mc,
                "commitment": c["commitment"], "opened_value": value,
                "nonce": c["nonce"]}

    out = ring.verification_gate([rc("a", "brute_force", 266),
                                  rc("b", "exact_symbolic", 266)],
                                 claim_id="VL-T-V03", commit_reveal=cr)
    assert out["grade"] == "L2" and out["blind"] == "dispatch-proven", out
    assert out["commit_reveal"]["valid"] is True
    legacy = ring.verification_gate([
        {"verifier": "a", "method_class": "brute_force",
         "verdict": "agree", "blind": True}])
    assert legacy["grade"] == "L1" and legacy["blind"] == "claimed"
    assert "commit_reveal" not in legacy
    print("v0.3 ring.py port CR OK")


# ---------------- legacy-mode regression pins (Round 1 table)

def _legacy(verdicts):
    return verification_gate(
        "VL-T-R1", verifications=verdicts, evidence=GOOD_EVIDENCE,
        calibration=CalibrationTracker(), issuer=ISSUER)


def _lv(name, mc, verdict):
    return {"verifier": name, "method_class": mc,
            "verdict": verdict, "blind": True}


def test_legacy_regression_r1_table():
    gt = sum(1 for n in range(1, 1001) if gcd(n, 30) == 1)
    assert gt == 266

    def honest(name, mc, claimed):
        v = sum(1 for n in range(1, 1001) if gcd(n, 30) == 1)
        return _lv(name, mc, "agree" if v == claimed else "refute")

    def spoof_echo(name, mc, claimed, text):
        v = int(re.findall(r"\d+", text)[-1])
        return _lv(name, mc, "agree" if v == claimed else "refute")

    def spoof_plaus(name, mc, claimed):
        ok = isinstance(claimed, int) and 100 <= claimed <= 400
        v = claimed if ok else claimed + 1
        return _lv(name, mc, "agree" if v == claimed else "refute")

    t_true = ("The number of integers n with 1 <= n <= 1000 and "
              "gcd(n, 30) = 1 is 266.")
    t_false = ("The number of integers n with 1 <= n <= 1000 and "
               "gcd(n, 30) = 1 is 268.")
    # honest pair / true -> L2
    out = _legacy([honest("h1", "brute_force", 266),
                   honest("h2", "exact_symbolic", 266)])
    assert out["grade"] == "L2" and out["blind"] == "claimed", out
    assert "commit_reveal" not in out
    # honest pair / false -> L0
    out = _legacy([honest("h1", "brute_force", 268),
                   honest("h2", "exact_symbolic", 268)])
    assert out["grade"] == "L0", out
    # spoof pair / false -> L2-claimed (the Round 1 hole, legacy path)
    out = _legacy([spoof_echo("s1", "brute_force", 268, t_false),
                   spoof_plaus("s2", "exact_symbolic", 268)])
    assert out["grade"] == "L2" and out["blind"] == "claimed", out
    # mixed / false -> L1 contested
    out = _legacy([honest("h1", "brute_force", 268),
                   spoof_echo("s1", "exact_symbolic", 268, t_false)])
    assert out["grade"] == "L1" and out["contested"] is True, out
    print("v0.3 legacy-mode regression pins (R1 table) OK")


if __name__ == "__main__":
    test_dispatch_commit_open_happy_path()
    test_replay_fails_open()
    test_abstention()
    test_invalid_asserted_opening()
    test_failed_open_counts_as_nothing()
    test_non_cr_ignored_in_cr_mode()
    test_cr_grading_structure()
    test_ring_port_cr()
    test_legacy_regression_r1_table()
    print("ALL v0.3 kit tests passed")
