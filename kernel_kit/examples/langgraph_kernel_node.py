#!/usr/bin/env python3
"""LangGraph integration: a kernel boot/gate/standing node.

The LangGraph import is guarded: `kernel_node(state)` is a plain
function and runs/tests without LangGraph installed. With LangGraph
present, `build_graph()` wires it as the first node so every run
boots, gates merges/judgments, and checks standing before acting.
"""
import sys
from pathlib import Path
from typing import TypedDict

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from open_ring_kernel import KernelLedger, boot, kernel_gate, standing_compute  # noqa: E402

try:  # optional framework
    from langgraph.graph import END, START, StateGraph
    HAS_LANGGRAPH = True
except Exception:  # ImportError or version mismatch: core still works
    HAS_LANGGRAPH = False


class KernelState(TypedDict, total=False):
    agent_id: str
    holder_pov: str
    reconstruction: str
    holder_confirmed: bool
    history: dict
    kernel: dict


def kernel_node(state: KernelState) -> dict:
    """Boot + gate + standing check. Returns a state update dict."""
    agent_id = state.get("agent_id", "langgraph-agent")
    record = boot(agent_id)
    memory = KernelLedger(agent_id)
    gate = kernel_gate(memory, holder_pov=state.get("holder_pov", ""),
                       reconstruction=state.get("reconstruction", ""),
                       holder_confirmed=bool(state.get("holder_confirmed", False)))
    standing = standing_compute(state.get("history") or {})
    return {"kernel": {"genesis_hash": record["genesis_hash"],
                       "gate_passed": gate["passed"],
                       "chain_valid": memory.verify_chain(),
                       "standing": standing}}


def build_graph():
    if not HAS_LANGGRAPH:
        raise RuntimeError("langgraph not installed: pip install -e './kernel_kit[langgraph]'")
    graph = StateGraph(KernelState)
    graph.add_node("kernel", kernel_node)
    graph.add_edge(START, "kernel")
    graph.add_edge("kernel", END)
    return graph.compile()


if __name__ == "__main__":
    out = kernel_node({"agent_id": "langgraph-demo",
                       "holder_pov": "Check, do not believe.",
                       "reconstruction": "You want recomputation.",
                       "holder_confirmed": True,
                       "history": {"verified_claims": 1, "format": "clean"}})
    print("langgraph_available:", HAS_LANGGRAPH)
    print("kernel_node:", out)
