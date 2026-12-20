#!/usr/bin/env python3
"""Core tests, no frameworks required: python3 -m pytest kernel_kit/tests
or plain: PYTHONPATH=kernel_kit/src python3 kernel_kit/tests/test_kernel_kit.py"""
import json
import sys
import tempfile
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
    # Genesis is stable for a known id within a kernel version (report
    # matching). It hashes the kernel version, so the constant is
    # version-scoped: v0.1.0 was 7876b023fedf…, v0.2.0 is ac85f83cba9a…,
    # v0.2.1 is ee8449c6e62d… (v0.2.1 change disclosed in
    # PREREGISTRATION_KERNEL_V021_FIXES.md), v0.3.0 is
    # 42f4e4fffdb7… (v0.3.0 change disclosed in
    # PREREGISTRATION_KERNEL_V03_COMMIT_REVEAL_2026-12-20.md).
    assert boot("smoke-agent")["genesis_hash"].startswith("42f4e4fffdb7")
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


def test_persistence():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        # Roundtrip: bound path creates, appends hit disk, load resumes.
        path = d / "nested" / "memory.jsonl"
        m = KernelLedger("persist-agent", path=path)
        m.append("claim", {"statement": "2+2=4", "note": "héllo"})
        kernel_gate(m, "pov", "recon", True)
        assert len(path.read_text(encoding="utf-8").splitlines()) == len(m)
        loaded = KernelLedger.load(path)
        assert loaded.agent_id == "persist-agent"
        assert loaded.entries == m.entries and loaded.verify_chain()
        assert loaded.head_hash == m.head_hash
        # Appending after load continues the same chain on disk.
        entry = loaded.append("claim", {"statement": "3+3=6"})
        assert entry["index"] == len(m) and entry["prev_hash"] == m.head_hash
        assert len(KernelLedger.load(path)) == len(m) + 1
        # Constructor resumes an existing file (no second genesis),
        # but refuses a mismatched agent_id.
        assert len(KernelLedger("persist-agent", path=path)) == len(m) + 1
        assert _raises(lambda: KernelLedger("other-agent", path=path))
        assert _raises(lambda: KernelLedger.load(path, agent_id="other"))
        # Genesis-only roundtrip via save() snapshot; save does not
        # rebind, so later appends do not leak into the snapshot.
        snap = d / "snap.jsonl"
        solo = KernelLedger("solo-agent")
        assert solo.save(snap) == snap
        solo.append("claim", {"statement": "after snapshot"})
        assert len(KernelLedger.load(snap)) == 1
        # bind=False loads read-only-in-effect: appends stay in memory.
        detached = KernelLedger.load(snap, bind=False)
        detached.append("claim", {"statement": "memory only"})
        assert len(KernelLedger.load(snap)) == 1
        assert _raises(lambda: KernelLedger.load(snap, bind="false"))
        assert _raises(lambda: KernelLedger("a", path=123))
        assert _raises(lambda: KernelLedger("a", path="  "))

        # Empty: strict load raises; constructor treats empty as new.
        empty = d / "empty.jsonl"
        empty.write_text("", encoding="utf-8")
        assert _raises(lambda: KernelLedger.load(empty))
        fresh = KernelLedger("empty-agent", path=empty)
        assert len(fresh) == 1 and fresh.verify_chain()
        assert len(KernelLedger.load(empty)) == 1
        blank = d / "blank.jsonl"
        blank.write_text("\n  \n", encoding="utf-8")
        assert _raises(lambda: KernelLedger.load(blank))
        assert len(KernelLedger("blank-agent", path=blank)) == 1
        assert len(KernelLedger.load(blank)) == 1
        try:
            KernelLedger.load(d / "missing.jsonl")
            raise AssertionError("missing file must raise")
        except FileNotFoundError:
            pass

        # Tamper detection on load: edited payload, edited hash,
        # deleted middle entry, reordered entries, truncated line,
        # blank line, extra key.
        good = path.read_text(encoding="utf-8").splitlines()

        def tampered(name, lines):
            f = d / name
            f.write_text("\n".join(lines) + "\n", encoding="utf-8")
            assert _raises(lambda: KernelLedger.load(f)), name

        edited = list(good)
        edited[1] = edited[1].replace("2+2=4", "2+2=5")
        tampered("edited.jsonl", edited)
        bad_hash = [json.loads(x) for x in good]
        bad_hash[1]["hash"] = "0" * 64
        tampered("bad_hash.jsonl", [json.dumps(x) for x in bad_hash])
        tampered("deleted.jsonl", good[:1] + good[2:])
        tampered("reordered.jsonl", [good[0], good[2], good[1]] + good[3:])
        tampered("truncated.jsonl", good[:-1] + [good[-1][:20]])
        tampered("blank.jsonl", good[:1] + [""] + good[1:])
        extra = [json.loads(x) for x in good]
        extra[0]["smuggled"] = True
        tampered("extra.jsonl", [json.dumps(x) for x in extra])
        # A tampered file is also refused by the resuming constructor.
        assert _raises(lambda: KernelLedger("persist-agent",
                                            path=d / "edited.jsonl"))

        # Refusals keep disk and memory consistent: save() of a broken
        # chain writes nothing; append() on a bound ledger with
        # tampered in-memory entries writes nothing.
        broken = KernelLedger("broken-agent")
        broken.entries[0]["payload"] = {"agent_id": "forged"}
        target = d / "broken.jsonl"
        assert _raises(lambda: broken.save(target))
        assert not target.exists()
        bound = KernelLedger("bound-agent", path=d / "bound.jsonl")
        bound.append("claim", {"statement": "ok"})
        bound.entries[1]["payload"] = {"statement": "tampered"}
        assert _raises(lambda: bound.append("claim", {"statement": "x"}))
        assert len(KernelLedger.load(d / "bound.jsonl")) == 2
        # Another writer touching the file is detected, not merged:
        # a stale second handle is refused after the first appends.
        writer_a = KernelLedger.load(d / "bound.jsonl")
        writer_b = KernelLedger.load(d / "bound.jsonl")
        writer_a.append("claim", {"statement": "other writer"})
        assert _raises(lambda: writer_b.append("claim",
                                               {"statement": "stale"}))
        clean = KernelLedger("bound-agent", path=d / "bound.jsonl")
        with open(d / "bound.jsonl", "a", encoding="utf-8") as fh:
            fh.write("{}\n")
        assert _raises(lambda: clean.append("claim", {"statement": "x"}))
    print("kernel_kit persistence tests OK")



if __name__ == "__main__":
    test_all()
    test_edges()
    test_persistence()
