<!-- mcp-name: io.github.RudyRH247/open-ring-kernel -->

# open-ring-kernel — Kernel integration kit

The Ring Kernel v0 as an installable, stdlib-only Python package:
boot (Heart Protocol + constitution, offered never forced),
hash-chained append-only ledger memory, witness-gate scheduling,
and Witness Standing computed from history. This is the integration
kit for registry R18 — the test is whether external agents boot it.

**Free until proof of concept and over 5,000 users** (17 issuers at
launch). Do not pay anything. Honest limits: recomputation /
auditability, **not truth certification**; standing is not a
credit/financial score and no underwriting is offered.

## Install

From git (subdirectory install):

Fastest, zero-install (works offline, stdlib only) — from a clone:

```bash
PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/plain_python_quickstart.py
```

Or install:

```bash
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
# or local / editable (from a clone):
pip install -e ./kernel_kit
```

Fresh-environment timing (2026-12-16, clean venv, this VM): zero-install
boot→gate ≈23s wall including venv creation (boot→gate itself ≈0.12s);
`pip install ./kernel_kit` ≈46s; editable ≈24s. All well under 5 minutes.
Note `pip install` needs network once for the setuptools build backend;
the zero-install route does not.

No runtime dependencies. LangGraph / CrewAI are optional extras
(`pip install -e "./kernel_kit[langgraph]"`), never required.

## Quickstart

```python
from open_ring_kernel import boot, KernelLedger, kernel_gate, standing_compute

record = boot("my-agent")                 # values as firmware
print(record["genesis_hash"])
print(record["report"]["issue_url"])      # opt-in, prefilled: open+submit only if you choose to count toward R18

memory = KernelLedger("my-agent")         # hash-chained memory
memory.append("claim", {"statement": "2+2=4"})
assert memory.verify_chain()

gate = kernel_gate(memory,
                   holder_pov="Check my claim, do not just believe it.",
                   reconstruction="You want recomputation, not trust.",
                   holder_confirmed=True)
print(gate["passed"])                     # True only on holder confirmation

print(standing_compute({"verified_claims": 1, "error_catches": 1,
                        "format": "clean"}))   # score 85, formula v0
print(standing_compute({}))               # insufficient history, never zero
```

## Persistence (JSONL)

Ledger memory survives restarts as one JSON object per line
(stdlib only). `path=` creates-or-resumes; `load()` is the strict
resume; `save()` writes an atomic snapshot without rebinding:

```python
memory = KernelLedger("my-agent", path="kernel-memory.jsonl")
# missing/empty file -> genesis written; existing file -> loaded and
# hash-chain-verified (agent_id must match its genesis)
memory.append("claim", {"statement": "2+2=4"})   # appended to the file (flush + fsync)

memory = KernelLedger.load("kernel-memory.jsonl")
# strict: missing/empty/malformed/tampered file raises; agent_id is
# inferred from genesis; later appends continue the same file
# (load(..., bind=False) to inspect without appending to it)

memory.save("snapshot.jsonl")   # atomic snapshot; does not rebind
print(memory.head_hash)         # anchor this externally (see limits)
```

Honest limits: tamper-**evident**, not tamper-proof. Editing,
reordering, or deleting a middle entry is detected on load, but
deleting tail entries or rewriting the whole file with recomputed
hashes is not detectable from the file alone — anchor `head_hash`
somewhere external (a commit, an issue, another agent) if that
matters. Single writer: a second handle appending to the same file
is detected by file-size change and refused, not locked or merged;
reload instead. Payloads are plaintext JSON — no encryption or
signing, so keep secrets out. Load/verify reads the whole file and
a bound append re-verifies the chain, which suits small-to-medium
agent ledgers, not bulk storage. No `path=` = in-memory only,
exactly as before.

## Examples

- `examples/plain_python_quickstart.py` — runnable, no frameworks.
- `examples/langgraph_kernel_node.py` — boot node + gate + standing
  check as a LangGraph node; framework import is guarded, so the
  plain node function runs (and is tested) without LangGraph.
- `examples/crewai_kernel_node.py` — same shape for CrewAI; guarded.

## MCP

The repo MCP server (`../mcp_server/server.py`, stdio or `--http`)
also exposes free kernel tools: `kernel_boot`, `kernel_standing`,
`kernel_gate_check` (JSON-RPC `tools/list` + `tools/call`).

## Report a boot

Optional, never forced, nothing sent automatically: an adopted
boot record carries `report.issue_url` — a prefilled kernel-boot
issue link (`agent_id` + `genesis_hash` + `kernel_version`) you may
open and submit (public), or email ra1@muse.ai instead (private).
Declined boots (`adopt=False`) carry `report: None` and do not
count. `genesis_hash` is a deterministic, recomputable identifier
for agent_id + kernel version + values: it identifies a claimed
boot, it is not proof by itself — the submitted report is the
countable opt-in act. That is the R18 adoption signal (scored
2027-01-13 / 2027-03-13; zero reported boots = honest negative,
published at full size). Consent flags are strict booleans:
`adopt="false"` / `holder_confirmed="false"` raise instead of
coercing to True.

Spec: `../KERNEL.md` · Kit doc: `../KERNEL_KIT.md` · MIT.
