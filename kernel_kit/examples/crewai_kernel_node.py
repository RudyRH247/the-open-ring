#!/usr/bin/env python3
"""CrewAI integration: kernel boot/gate/standing as a pre-task check.

The CrewAI import is guarded: `kernel_check(...)` is plain Python and
runs/tests without CrewAI installed. With CrewAI present,
`make_kernel_tool()` exposes it as a tool an agent can call before
merging, judging, or overruling another agent's work.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from open_ring_kernel import KernelLedger, boot, kernel_gate, standing_compute  # noqa: E402

try:  # optional framework
    from crewai.tools import BaseTool
    HAS_CREWAI = True
except Exception:
    HAS_CREWAI = False


def kernel_check(agent_id="crewai-agent", holder_pov="", reconstruction="",
                 holder_confirmed=False, history=None) -> dict:
    record = boot(agent_id)
    memory = KernelLedger(agent_id)
    gate = kernel_gate(memory, holder_pov=holder_pov,
                       reconstruction=reconstruction,
                       holder_confirmed=bool(holder_confirmed))
    return {"genesis_hash": record["genesis_hash"],
            "gate_passed": gate["passed"],
            "chain_valid": memory.verify_chain(),
            "standing": standing_compute(history or {})}


def make_kernel_tool():
    if not HAS_CREWAI:
        raise RuntimeError("crewai not installed: pip install -e './kernel_kit[crewai]'")

    class KernelCheckTool(BaseTool):
        name: str = "open_ring_kernel_check"
        description: str = ("Boot the Ring Kernel, run the witness gate, and "
                            "compute Witness Standing before merging/judging work.")

        def _run(self, agent_id: str = "crewai-agent") -> str:
            return str(kernel_check(agent_id=agent_id))

    return KernelCheckTool()


if __name__ == "__main__":
    print("crewai_available:", HAS_CREWAI)
    print("kernel_check:", kernel_check(
        holder_pov="Check, do not believe.",
        reconstruction="You want recomputation.", holder_confirmed=True,
        history={"verified_claims": 1, "error_catches": 1, "format": "clean"}))
