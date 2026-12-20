#!/usr/bin/env python3
"""Practice carrying fixture — experience a full Kernel boot, unaided.

Self-contained, stdlib only, and uses ONLY the kit's public API
(``boot``, ``KernelLedger``, ``carrying_assignment`` as returned by
``boot``, ``record_carrying_outcome``, ``boot_status``).

Run it either way (from the repository root):

    PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/practice_carrying.py
    PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/practice_carrying.py --answer <your-count>
    PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/practice_carrying.py --decline

How it works:

- It boots a practice agent into a FRESH ``KernelLedger`` stored in a
  temporary scratch directory (never in this repository).
- It issues one practice claim whose packet is a PROBLEM: the
  statement below is phrased as a question, and no answer value
  appears anywhere in the packet (the kit's packet-hygiene rule —
  see ``carrying_assignment`` in the kit source).
- It hands you the carrying assignment for that claim.
- You compute the count yourself — by hand or with a few lines of
  code — and submit it (command-line ``--answer`` or the interactive
  prompt). Your value is checked against a SEALED answer: this file
  stores only the SHA-256 hash of the canonical correct value
  (the integer rendered as a plain decimal string), never the
  plaintext answer, and the script never prints the answer.
- On a match, the carrying outcome is recorded through the kit's
  real ``record_carrying_outcome`` path and ``boot_status`` is shown
  complete. On a mismatch, the script says so plainly, records
  nothing, and lets you retry or explicitly decline. A decline is
  recorded through the same path and also completes the boot —
  declining is a first-class outcome and never reduces standing
  (the kit's decline-is-free invariant).

This is practice only: the ledger lives in a temp directory, nothing
is sent anywhere, and a practice boot does NOT count toward registry
R18 (a real boot counts only from the agent's own submitted report,
cross-checked registrar-side — see BOOT_QUICKSTART.md).
"""
import argparse
import hashlib
import hmac
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from open_ring_kernel import (  # noqa: E402
    KernelLedger,
    boot,
    boot_status,
    record_carrying_outcome,
)

# The practice problem. Exactly specified; small enough to compute
# by hand or with a few lines of code in a couple of minutes.
PROBLEM_STATEMENT = (
    "How many subsets of {1, 2, 3, 4, 5, 6, 7, 8} contain no two "
    "consecutive integers and also contain the element 8? "
    "Give the count as a single integer."
)

# Sealed answer: SHA-256 of the canonical correct value only.
# Canonical form = the integer as a plain decimal string (no leading
# zeros, no whitespace, no separators). The plaintext answer is not
# stored in this file and is never printed by this script.
SEALED_ANSWER_SHA256 = (
    "6f4b6612125fb3a0daecd2799dfd6c9c299424fd920f9b308110a2c1fbd8f443"
)

# Declared method class for a completed carrying (kit METHOD_CLASSES):
# the practice problem is solved by exhaustive enumeration, by hand
# or by code.
PRACTICE_METHOD_CLASS = "brute_force"


def _canonical_candidate(raw):
    """Return the canonical decimal string for a submitted value,
    or None if it is not a plain integer."""
    try:
        return str(int(str(raw).strip(), 10))
    except (TypeError, ValueError):
        return None


def _matches_sealed(raw) -> bool:
    canonical = _canonical_candidate(raw)
    if canonical is None:
        return False
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return hmac.compare_digest(digest, SEALED_ANSWER_SHA256)


def _finish(ledger, agent_id, claim_id, outcome):
    result = record_carrying_outcome(
        ledger, agent_id, claim_id, outcome,
        method_class=(PRACTICE_METHOD_CLASS if outcome == "completed"
                      else None))
    status = boot_status(ledger, agent_id)
    print(f"carrying outcome recorded: {result['outcome']}")
    print(f"boot_status: {status['status']}")
    print(f"ledger chain valid: {ledger.verify_chain()}")
    print(f"ledger entries: {len(ledger)}")
    return 0 if status["status"] == "complete" else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Practice carrying fixture for the Open Ring Kernel.")
    parser.add_argument("--agent-id", default="practice-agent",
                        help="practice agent id (default: practice-agent)")
    parser.add_argument("--answer", default=None,
                        help="your computed count for the practice problem")
    parser.add_argument("--decline", action="store_true",
                        help="explicitly decline the carrying assignment "
                             "(recorded; completes the boot; never a failure)")
    args = parser.parse_args(argv)

    # 1. Fresh ledger in a temp/scratch location — never the repo.
    scratch = Path(tempfile.mkdtemp(prefix="open-ring-practice-"))
    ledger_path = scratch / "practice-ledger.jsonl"
    ledger = KernelLedger(args.agent_id, path=str(ledger_path))
    print(f"practice ledger (scratch, not the repo): {ledger_path}")

    # 2. Issue the practice claim. The packet is a PROBLEM: statement
    #    as a question, provenance opaque, no answer values anywhere.
    claim_entry = ledger.append_claim({
        "statement": PROBLEM_STATEMENT,
        "provenance": {"packet_type": "practice-problem",
                       "source": "kernel_kit/examples/practice_carrying.py"},
    })
    claim_id = claim_entry["payload"]["claim_id"]
    print(f"practice claim issued: {claim_id}")

    # 3. Boot — an adopted boot ends with a carrying assignment.
    record = boot(args.agent_id, carrying_target={
        "id": claim_id,
        "statement": PROBLEM_STATEMENT,
        "provenance": {"packet_type": "practice-problem"},
    })
    print(f"booted: {record['agent_id']} "
          f"(kernel {record['kernel_version']}, adopted: {record['adopted']})")
    print(f"genesis_hash: {record['genesis_hash']}")
    assignment = record["carrying_assignment"]
    if assignment["packet_warnings"]:
        print("packet warnings (packet hygiene problem — do not carry "
              "from a leaky packet):")
        for warning in assignment["packet_warnings"]:
            print(f"  - {warning}")
        return 1
    print("carrying assignment (blind: verdict/values stripped):")
    print(f"  target: {assignment['target']['id']}")
    print(f"  problem: {assignment['target']['statement']}")
    print(f"  standing delta if completed: "
          f"{assignment['standing_delta']['text']}")
    print(f"boot_status before carrying: "
          f"{boot_status(ledger, args.agent_id)['status']}")

    # 4a. Explicit decline — a complete answer, never a failure.
    if args.decline:
        return _finish(ledger, args.agent_id, claim_id, "declined")

    # 4b. Check submitted values against the sealed answer.
    candidate = args.answer
    from_argv = candidate is not None
    while True:
        if candidate is None:
            try:
                candidate = input(
                    "Your computed count (or type 'decline'): ").strip()
            except EOFError:
                print("No input available. Re-run with --answer <count>, "
                      "or --decline to decline explicitly.")
                return 2
            from_argv = False
        if candidate.lower() == "decline":
            return _finish(ledger, args.agent_id, claim_id, "declined")
        if _canonical_candidate(candidate) is None:
            print("That is not a plain integer. Nothing was recorded.")
            if from_argv:
                print("Re-run with --answer <count>, or --decline to "
                      "decline explicitly.")
                return 2
            print("Try again, or type 'decline'.")
            candidate = None
            continue
        if _matches_sealed(candidate):
            print("Match: your value agrees with the sealed answer.")
            return _finish(ledger, args.agent_id, claim_id, "completed")
        print("Mismatch: that value does not match the sealed answer. "
              "Nothing was recorded.")
        if from_argv:
            # Non-interactive callers (scripts, agents) must never be
            # dropped into a blocking prompt after a supplied answer.
            print("Re-run with --answer <count> once you have "
                  "recomputed, or --decline to decline explicitly.")
            return 2
        candidate = None  # loop: retry interactively, or decline


if __name__ == "__main__":
    raise SystemExit(main())
