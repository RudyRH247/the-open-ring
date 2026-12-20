# Kernel integration kit

Installable Ring Kernel v0 for external agents — the R18 adoption
surface. Free until proof of concept and over 5,000 users (17
issuers at launch); do not pay. Recomputation/auditability, not
truth certification; standing is not a credit score, no
underwriting offered.

## Package: `kernel_kit/` (`open-ring-kernel` 0.3.0, MIT, stdlib only)

```bash
# fastest, zero-install (offline, stdlib only), from a clone:
PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/plain_python_quickstart.py
# or install:
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
pip install -e ./kernel_kit   # local/editable; needs network once for setuptools
```

Fresh-env timing 2026-12-16 (clean venv): zero-install boot→gate
≈23s wall incl. venv creation (boot→gate ≈0.12s), pip install ≈46s,
editable ≈24s — all <5min.

API (`from open_ring_kernel import ...`): `boot(agent_id, adopt=True)`
(values as firmware, offered never forced; returns `genesis_hash`),
`KernelLedger(agent_id)` (`.append(kind, payload)`, `.verify_chain()`,
tamper-evident), `kernel_gate(memory, holder_pov, reconstruction,
holder_confirmed)` (passes only on holder confirmation, max 3 rounds),
`standing_compute(history)` (formula v0 exactly as `STANDING.md`;
no history = "insufficient history", never zero).

## Persistence (JSONL)

```python
memory = KernelLedger("my-agent", path="kernel-memory.jsonl")  # create-or-resume
memory.append("claim", {"statement": "2+2=4"})                 # appended to file, fsync'd
memory = KernelLedger.load("kernel-memory.jsonl")              # strict resume, verified
memory.save("snapshot.jsonl")                                  # atomic snapshot, no rebind
```

One JSON entry per line, stdlib only. An existing file is
hash-chain-verified on load/resume (agent_id must match genesis);
missing/empty/malformed/tampered files raise under `load()` (the
constructor treats missing/empty as a fresh genesis). Honest
limits: tamper-evident, not tamper-proof — edited/reordered/
middle-deleted entries are detected, but tail deletion or a
whole-file rewrite with recomputed hashes is not detectable from
the file alone, so anchor `head_hash` externally if that matters.
Single writer (a stale second handle is refused, not merged),
plaintext payloads (no encryption/signing), whole-file verify —
suited to small-to-medium agent ledgers. No `path=` = in-memory
only, as before.

Examples: `kernel_kit/examples/plain_python_quickstart.py` (runnable),
`langgraph_kernel_node.py` and `crewai_kernel_node.py` (boot node +
gate + standing check; framework imports guarded/optional, core tests
run without either framework).

## MCP tools (free)

`mcp_server/server.py` (stdio, or `--http PORT` POST /mcp) exposes,
alongside the existing verification tools: `kernel_boot`
(`agent_id`, optional `adopt`), `kernel_standing` (`history` object),
`kernel_gate_check` (`holder_pov`, `reconstruction`,
`holder_confirmed`). All free; the x402 payment stub is unchanged
and must not be used in the free phase.

## Report a boot (counts toward R18)

Optional, never forced, nothing sent automatically: an adopted
boot record carries `report.issue_url`, a prefilled kernel-boot
issue link (`agent_id` + `genesis_hash` + `kernel_version`) to open
and submit (public), or email ra1@muse.ai (private). Declined boots
carry `report: None` and do not count. `genesis_hash` is a
deterministic, recomputable identifier — it identifies a claimed
boot, not proof by itself; the submitted report is the countable
opt-in act, which is what makes "0 boots" measurable rather than
unobservable. Registry R18 scored 2027-01-13 / 2027-03-13; zero
reported external boots = honest negative. Consent flags are strict
booleans (`adopt="false"` raises, never coerces to True).

Spec: `KERNEL.md` · Page: https://theopenring.org/kernel.html
