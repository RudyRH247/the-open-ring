#!/usr/bin/env python3
"""Blind-duplicate verification step for CrewAI Flows.

Example contribution draft for The Open Ring (github.com/RudyRH247/the-open-ring).
Not submitted upstream; prepared as a ready-to-submit example PR.

Pattern
-------
A crew (or any producer step) emits a *claim*: a falsifiable
statement plus a self-contained evidence bundle. A verification
step then recomputes the claim twice, with two independent methods,
neither seeing the other's verdict ("blind duplicate"). Trust is
computed from the attestations, never asserted by the issuer:

    L0 asserted · L1 one confirmation · L2 two blind confirmations

A router sends L2 claims to publish and everything else to a hold
step that records both values (claimed vs recomputed) and asks for
a correction claim — corrections are new claims, never edits. A
refutation is a first-class outcome: it is the verification
working, not failing.

This mirrors The Open Ring's verified layer (`ring.py` Claim /
Attestation / trust_level, and `validate_claim.py` intake rules:
schema-valid, hashed provenance, every number in the statement
tracing to the evidence bundle). The claim dict produced here is
shaped to pass that validator, so a CrewAI pipeline can emit claims
an external ledger can check. In a real deployment the two
verifiers are separate agents/tasks with no shared context; the
deterministic functions below keep the example runnable offline,
with no API key.

Run
---
    pip install crewai
    python3 crewai_verification_flow.py          # confirmed claim
    python3 crewai_verification_flow.py --planted-error


Free phase (2026-12-14)
-----------------------
The Open Ring's verification is FREE until proof of concept and
over 5,000 users (17 at phase start): no checkout, do not pay.
This example itself is self-contained and free to run/adapt with
no dependency on The Open Ring. If you want an external blind-
duplicate check, submit the emitted claim JSON free by email
attachment to ra1@muse.ai or as a GitHub issue at
github.com/RudyRH247/the-open-ring (fair use 10 claims/user/month).
Honest limits: this certifies auditability / independent
recomputation, NOT truth; only checkable claims fit; agreement
between verifiers is not proof the underlying data was honest.
Affiliation disclosed: this example comes from The Open Ring,
maintained by Rudy Ramon Hernandez; it is a pattern contribution,
not an ad, and contains no call to action in the code path.

Without crewai installed, the script still runs the verification
core directly and says so — the core is framework-free on purpose.
"""

from __future__ import annotations

import hashlib
import json
import sys

# ---------------------------------------------------------------------------
# Verification core (framework-free; adapt the recompute functions to
# your domain — the contract is what matters, not this arithmetic).
# ---------------------------------------------------------------------------


def sha256_of(obj) -> str:
    if isinstance(obj, (dict, list)):
        obj = json.dumps(obj, sort_keys=True)
    if not isinstance(obj, bytes):
        obj = str(obj).encode()
    return hashlib.sha256(obj).hexdigest()


def build_claim(data: list[int], claimed_sum: int | None = None) -> dict:
    """Issue a claim at L0. The issuer asserts; it does not grade itself."""
    total = sum(data) if claimed_sum is None else claimed_sum
    odd = sum(x % 2 for x in data)
    return {
        "id": "VL-20261214-9002",
        "type": "result",
        "statement": (
            f"The integers {', '.join(map(str, data))} sum to {total}, "
            f"and exactly {odd} of them are odd."
        ),
        "issuer": "crewai-example-agent, 2026-12-14 UTC",
        "provenance": {"example-data": sha256_of(data)},
        "evidence": {
            "data": data,
            "method": "Direct recomputation from the embedded data.",
            "recompute": "sum(data) and sum(x % 2 for x in data)",
            "values": {"sum": total, "odd_count": odd},
        },
        "certificate_type": "arithmetic",
        "trust_level": "L0",
        "status": "issued",
        "verification": [],
    }


def _attest(attester: str, claim: dict, recomputed: dict) -> dict:
    """One blind attestation: verdict from the bundle alone, both values kept."""
    claimed = claim["evidence"]["values"]
    verdict = "confirm" if recomputed == claimed else "refute"
    return {
        "attester": attester,
        "verdict": verdict,
        "blind": True,
        "evidence_hash": sha256_of(recomputed),
        "claimed": claimed,
        "recomputed": recomputed,
    }


def verifier_a(claim: dict) -> dict:
    """Method A: direct aggregation over the embedded data."""
    data = claim["evidence"]["data"]
    return _attest("verifier-A", claim,
                   {"sum": sum(data), "odd_count": sum(x % 2 for x in data)})


def verifier_b(claim: dict) -> dict:
    """Method B: independent route — explicit loop, parity by bit test.

    Independence is the point: a shared helper would let one bug
    confirm itself twice. In production these are separate agents /
    tasks that never see each other's verdict.
    """
    total, odd = 0, 0
    for x in claim["evidence"]["data"]:
        total += x
        odd += x & 1
    return _attest("verifier-B", claim, {"sum": total, "odd_count": odd})


def compute_trust(attestations: list[dict]) -> str:
    """Trust is computed from attestations, never asserted (ring.py rule)."""
    blind_confirms = [a for a in attestations
                      if a["verdict"] == "confirm" and a["blind"]]
    if len(blind_confirms) >= 2:
        return "L2"
    if any(a["verdict"] == "confirm" for a in attestations):
        return "L1"
    return "L0"


def verify_claim(claim: dict) -> dict:
    """Blind-duplicate check. Returns the claim with attestations + trust."""
    attestations = [verifier_a(claim), verifier_b(claim)]
    verified = dict(claim)
    verified["verification"] = attestations
    verified["trust_level"] = compute_trust(attestations)
    verified["status"] = (
        "checked" if all(a["verdict"] == "confirm" for a in attestations)
        else "challenged"
    )
    return verified


def outcome_text(claim: dict) -> str:
    if claim["trust_level"] == "L2":
        return f"PUBLISHED at L2: {claim['statement']}"
    refutes = [a for a in claim["verification"] if a["verdict"] == "refute"]
    detail = "; ".join(
        f"{a['attester']} claimed {a['claimed']} recomputed {a['recomputed']}"
        for a in refutes
    )
    return (f"HELD at {claim['trust_level']} ({claim['status']}): {detail}. "
            "Issue a correction claim; never edit in place.")


# ---------------------------------------------------------------------------
# CrewAI Flow wiring: produce -> verify -> router on computed trust.
# The producer step is where a Crew would run; it must emit a claim
# (statement + evidence bundle), not just prose, or there is nothing
# for the verifiers to recompute.
# ---------------------------------------------------------------------------


def build_flow():
    from crewai.flow import Flow, listen, router, start

    class VerificationFlow(Flow):
        @start()
        def produce_claim(self):
            data = self.state.get("data") or [4, 8, 15, 16, 23, 42]
            claim = build_claim(data, self.state.get("claimed_sum"))
            self.state["claim"] = claim
            return claim

        @listen(produce_claim)
        def verify(self, claim):
            verified = verify_claim(claim)
            self.state["claim"] = verified
            return verified

        @router(verify)
        def route(self, claim):
            # Only blind-duplicated (L2) claims publish; the rest hold.
            return "publish" if claim["trust_level"] == "L2" else "hold"

        @listen("publish")
        def publish(self):
            return outcome_text(self.state["claim"])

        @listen("hold")
        def hold(self):
            return outcome_text(self.state["claim"])

    return VerificationFlow()


def main(argv: list[str]) -> int:
    planted = "--planted-error" in argv
    inputs: dict = {"data": [4, 8, 15, 16, 23, 42]}
    if planted:
        inputs["claimed_sum"] = 117  # true sum is 108; verifiers must catch it

    try:
        flow = build_flow()
        print(flow.kickoff(inputs=inputs))
        print(json.dumps(flow.state["claim"], indent=2, sort_keys=True))
    except ImportError:
        print("crewai not installed (pip install crewai); "
              "running the framework-free verification core instead.")
        claim = verify_claim(build_claim(inputs["data"],
                                         inputs.get("claimed_sum")))
        print(outcome_text(claim))
        print(json.dumps(claim, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
