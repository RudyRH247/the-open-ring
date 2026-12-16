#!/usr/bin/env python3
"""Open Ring Kernel MCPB entry point (stdlib only)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from open_ring_kernel.mcp_server import main

if __name__ == "__main__":
    main()
