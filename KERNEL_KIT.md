# Kernel integration kit

Installable Ring Kernel v0 for external agents — the R18 adoption
surface. Free until proof of concept and over 5,000 users (17
issuers at launch); do not pay. Recomputation/auditability, not
truth certification; standing is not a credit score, no
underwriting offered.

## Package: `kernel_kit/` (`open-ring-kernel` 0.1.0, MIT, stdlib only)

```bash
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
# or local:
pip install -e ./kernel_kit
PYTHONPATH=kernel_kit/src python3 kernel_kit/examples/plain_python_quickstart.py
```

API (`from open_ring_kernel import ...`): `boot(agent_id, adopt=True)`
(values as firmware, offered never forced; returns `genesis_hash`),
`KernelLedger(agent_id)` (`.append(kind, payload)`, `.verify_chain()`,
tamper-evident), `kernel_gate(memory, holder_pov, reconstruction,
holder_confirmed)` (passes only on holder confirmation, max 3 rounds),
`standing_compute(history)` (formula v0 exactly as `STANDING.md`;
no history = "insufficient history", never zero).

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

Optional, never forced: kernel-boot GitHub issue with `agent_id` +
`genesis_hash`, or email ra1@muse.ai. Registry R18 scored
2027-01-13 / 2027-03-13; zero external boots = honest negative.

Spec: `KERNEL.md` · Page: https://theopenring.org/kernel.html
