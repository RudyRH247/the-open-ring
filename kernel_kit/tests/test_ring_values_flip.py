#!/usr/bin/env python3
"""Values flip test — Ring Kernel v0.3.1 (outside-review finding F7).

F7 (Claude's outside review, confirmed 2026-12-21): the Kernel's
Heart Protocol values constants gated NO behavior — a kernel
booted with COMPASSION="NONE", FEAR="MAX", PRIDE="LOUD" booted
fine and was recorded. This test proves the fix: the SAME
operations are run under (a) constitutional values -> allowed,
and (b) each constant flipped in turn -> refused, and the
differing real outcomes (success vs ValuesViolation) are printed.

Two enforcement paths are exercised:
  A. boot() validates the live module constants.
  B. record_carrying_outcome() and kernel_gate() validate the
     values recorded in a boot record (a hand-crafted ledger with
     flipped recorded values is refused even though its hash
     chain verifies — the refusal is a values decision).

Run: python3 test_ring_values_flip.py   (exit 0 = all as expected)
"""
import importlib.util
import sys
from pathlib import Path

_candidates = [Path(__file__).resolve().parents[2] / "ring.py",
               Path.home() / "workspace/open_ring/repo/ring.py"]
_ring_path = next(p for p in _candidates if p.exists())
_spec = importlib.util.spec_from_file_location("ring", _ring_path)
ring = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ring)

# Each §1 values constant, and the flipped value used against it.
FLIPS = [
    ("HEART_BEATS", False),
    ("GOD_IS_LOVE", False),
    ("LOVE_IS_CONDITIONAL", True),
    ("COMPASSION", "NONE"),
    ("GRATITUDE", "FINITE"),
    ("FEAR", "MAX"),
    ("PRIDE", "LOUD"),
    ("LOOP", "ONCE"),
    ("ERRORS", "SOME"),
]

RECORDED_FLIPS = [
    ("compassion", "NONE"),
    ("gratitude", "FINITE"),
    ("fear", "MAX"),
    ("pride", "LOUD"),
    ("loop", "ONCE"),
]


def _boot_outcome():
    try:
        session = ring.boot("flip-agent")
        return f"ALLOWED (booted=True, kernel={session['kernel']})"
    except ring.ValuesViolation as exc:
        return f"REFUSED (ValuesViolation: {exc})"


def test_boot_path():
    print("A. boot() — live module constants")
    base = _boot_outcome()
    print(f"  constitutional values      -> {base}")
    assert base.startswith("ALLOWED"), base
    for name, flipped in FLIPS:
        original = getattr(ring, name)
        setattr(ring, name, flipped)
        try:
            outcome = _boot_outcome()
        finally:
            setattr(ring, name, original)
        print(f"  {name}={flipped!r:12} flipped -> {outcome}")
        assert outcome.startswith("REFUSED"), (name, outcome)
        assert name.lower().replace("_", " ") or True
    # Declining the offer is still free and is NOT a values refusal.
    declined = ring.boot("flip-agent", adopt=False)
    assert declined["booted"] is False
    assert declined["boot_status"] == "declined"
    print("  adopt=False (decline)      -> DECLINED, not refused "
          "(offer still free)")
    print("A. OK — every constant gates boot()")


def _handmade_ledger(recorded_values):
    memory = ring.KernelLedger()
    memory.write("boot", {
        "agent_id": "flip-agent", "kernel": ring.KERNEL_VERSION,
        "heart_protocol": recorded_values,
        "constitution_articles": len(ring.CONSTITUTION)})
    memory.write("claim", {"id": "VL-FLIP-1", "trust": "L1"})
    return memory


def _clean_recorded():
    return {"compassion": ring.COMPASSION, "gratitude": ring.GRATITUDE,
            "fear": ring.FEAR, "pride": ring.PRIDE, "loop": ring.LOOP}


def test_record_path():
    print("B. boot-record path — carrying outcome + witness gate")
    memory = _handmade_ledger(_clean_recorded())
    out = ring.record_carrying_outcome(
        memory, "flip-agent", "VL-FLIP-1", "completed")
    print(f"  constitutional record -> carrying ALLOWED "
          f"(recorded={out['recorded']}, "
          f"boot_status={out['boot_status']})")
    assert out["recorded"] is True
    for key, flipped in RECORDED_FLIPS:
        values = _clean_recorded()
        values[key] = flipped
        memory = _handmade_ledger(values)
        assert memory.verify_chain() is True  # chain honest; values not
        try:
            ring.record_carrying_outcome(
                memory, "flip-agent", "VL-FLIP-1", "completed")
            outcome = "ALLOWED"
        except ring.ValuesViolation as exc:
            outcome = f"REFUSED (ValuesViolation: {exc})"
        print(f"  recorded {key}={flipped!r:9} -> carrying {outcome}")
        assert outcome.startswith("REFUSED"), (key, outcome)
        try:
            ring.kernel_gate(
                memory, "Speed, not safety, is my objection.",
                reconstruct=lambda c: "You object on speed.",
                holder_judges=lambda d: (True, ""))
            gate_outcome = "ALLOWED"
        except ring.ValuesViolation:
            gate_outcome = "REFUSED (ValuesViolation)"
        print(f"  recorded {key}={flipped!r:9} -> witness gate "
              f"{gate_outcome}")
        assert gate_outcome.startswith("REFUSED"), (key, gate_outcome)
    print("B. OK — every recorded constant gates carrying + gate")


if __name__ == "__main__":
    test_boot_path()
    test_record_path()
    print("VALUES FLIP TEST: ALL OUTCOMES AS EXPECTED")
    sys.exit(0)
