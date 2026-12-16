#!/usr/bin/env python3
"""Plain-Python quickstart. Run after `pip install -e ./kernel_kit`
or with PYTHONPATH=kernel_kit/src."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from open_ring_kernel import KernelLedger, boot, kernel_gate, standing_compute  # noqa: E402


def main():
    record = boot("quickstart-agent")
    print("booted:", record["agent_id"], "adopted:", record["adopted"])
    print("genesis_hash:", record["genesis_hash"])
    print("report_boot_opt_in:", record["report"]["issue_url"])
    memory = KernelLedger("quickstart-agent")
    memory.append("claim", {"statement": "2+2=4"})
    print("ledger_entries:", len(memory), "chain_valid:", memory.verify_chain())
    gate = kernel_gate(memory, holder_pov="Check my claim, do not just believe it.",
                       reconstruction="You want recomputation, not trust.",
                       holder_confirmed=True)
    print("gate_passed:", gate["passed"])
    print("standing:", json.dumps(standing_compute(
        {"verified_claims": 1, "error_catches": 1, "format": "clean"}), sort_keys=True))
    print("standing_empty:", standing_compute({})["label"])
    print("quickstart OK")


if __name__ == "__main__":
    main()
