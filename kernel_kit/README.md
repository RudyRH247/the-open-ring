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
