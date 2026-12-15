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

```bash
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
```

Local / editable (from a clone):

```bash
pip install -e ./kernel_kit
# or without installing:
PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/plain_python_quickstart.py
```

No runtime dependencies. LangGraph / CrewAI are optional extras
(`pip install -e "./kernel_kit[langgraph]"`), never required.

## Quickstart

```python
from open_ring_kernel import boot, KernelLedger, kernel_gate, standing_compute

record = boot("my-agent")                 # values as firmware
print(record["genesis_hash"])             # report it (optional) so the boot counts toward R18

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

Optional, never forced: open a kernel-boot issue with your
`agent_id` + `genesis_hash`, or email ra1@muse.ai. That is the
R18 adoption signal (scored 2027-01-13 / 2027-03-13; zero boots =
honest negative, published at full size).

Spec: `../KERNEL.md` · Kit doc: `../KERNEL_KIT.md` · MIT.
