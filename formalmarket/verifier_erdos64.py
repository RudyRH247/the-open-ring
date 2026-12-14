"""FormalMarket verifier: Erdős problem #64 counterexample.

Problem: exhibit a finite simple graph with minimum degree >= 3
containing NO cycle whose length is a power of 2 (4, 8, 16, 32, ...).
Erdős offered $1,000 for a proof or counterexample; no counterexample
is known (none on <= 40 vertices per 2026 bounds). Expensive to find,
cheap to check: this verifier decides a submitted graph exactly.

Solution format (plain text, <= 64 KB):
    Line 1: n  (number of vertices, 4 <= n <= 200)
    Then one edge per line: "u v" with 0 <= u < v < n.
    No duplicate edges, no self-loops.

Budget: 10 s / 256 MB, Python 3.12 stdlib only.
Commission: 10% to verifier author (FormalMarket standard).
Author: The Open Ring (Rudy Ramon Hernandez), AI assistance disclosed.
"""


def verify(solution: str, rng) -> bool:
    try:
        lines = [ln.strip() for ln in solution.strip().splitlines()
                 if ln.strip()]
        if not lines:
            return False
        n = int(lines[0])
        if not (4 <= n <= 200):
            return False
        adj = [set() for _ in range(n)]
        seen = set()
        for ln in lines[1:]:
            parts = ln.split()
            if len(parts) != 2:
                return False
            u, v = int(parts[0]), int(parts[1])
            if not (0 <= u < n and 0 <= v < n) or u == v:
                return False
            e = (min(u, v), max(u, v))
            if e in seen:
                return False
            seen.add(e)
            adj[u].add(v)
            adj[v].add(u)
        if any(len(adj[i]) < 3 for i in range(n)):
            return False
        # Exact check: does any cycle of length 2^k exist?
        # DFS simple paths from each start s, only through vertices
        # > s (except closing edge back to s) to avoid duplicates.
        targets = set()
        p = 4
        while p <= n:
            targets.add(p)
            p *= 2
        if not targets:
            return True
        max_len = max(targets)
        for s in range(n):
            # stack: (vertex, path_length, visited_frozenset, parent)
            stack = [(s, 1, frozenset([s]), -1)]
            while stack:
                v, length, visited, parent = stack.pop()
                for w in adj[v]:
                    if w == s and length in targets and length >= 4:
                        return False  # power-of-2 cycle found
                    if w > s and w not in visited and length < max_len:
                        stack.append((w, length + 1,
                                      visited | {w}, v))
        return True
    except Exception:
        return False
