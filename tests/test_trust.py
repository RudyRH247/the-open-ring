import importlib.util, pathlib
spec = importlib.util.spec_from_file_location("ring", pathlib.Path(__file__).parent.parent / "ring.py")
ring = importlib.util.module_from_spec(spec); spec.loader.exec_module(ring)
A, C = ring.Attestation, ring.Claim


def mk(issuer="issuer"):
    return C("X", "result", "s", issuer, {}, {})


def test_duplicate_attester_not_l2():
    c = mk(); c.attest(A("a", "confirm", True, "h")); c.attest(A("a", "confirm", True, "h"))
    assert c.trust_level == 1


def test_two_distinct_blind_matching_is_l2():
    c = mk(); c.attest(A("a", "confirm", True, "h")); c.attest(A("b", "confirm", True, "h"))
    assert c.trust_level == 2


def test_hash_mismatch_not_l2():
    c = mk(); c.attest(A("a", "confirm", True, "h1")); c.attest(A("b", "confirm", True, "h2"))
    assert c.trust_level == 1


def test_issuer_cannot_attest():
    c = mk("coord"); c.attest(A("coord", "confirm", True, "h")); c.attest(A("b", "confirm", True, "h"))
    assert c.trust_level == 1


def test_refutation_caps_trust():
    c = mk(); c.attest(A("a", "confirm", True, "h")); c.attest(A("b", "confirm", True, "h")); c.attest(A("c", "refute", True, "z"))
    assert c.trust_level == 0 and c.status == "challenged"


def test_demo_runs():
    ring.demo()
