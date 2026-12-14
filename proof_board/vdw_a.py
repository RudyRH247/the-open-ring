#!/usr/bin/env python3
"""
Blind implementation A -- Target 2: van der Waerden W(2,4) = 35.

Spec (PREREGISTRATION.md, Target 2):
  (a) find an explicit red/blue colouring of {1..34} with no
      monochromatic 4-term arithmetic progression (by search);
  (b) prove by exhaustive backtracking search with constraint
      propagation that no such colouring of {1..35} exists,
      reporting node count and runtime.

Method
------
Positions are 0-based internally (position i = number i+1).
Colours are 0 ('R') and 1 ('B'); -1 means unassigned.
A 4-term AP is (a, a+d, a+2d, a+3d) with d >= 1, a+3d < N.

Search: depth-first backtracking with unit propagation.
  * Unit propagation: if three terms of an AP share a colour and
    the fourth is unassigned, the fourth is forced to the other
    colour (any valid colouring must do this).  If all four share
    a colour, that is a conflict and the branch is dead.
    Propagation is sound: it only makes assignments that every
    valid completion must make, so pruning on conflict discards
    no valid colouring.
  * Branching: pick the unassigned position occurring in the most
    "near-critical" APs (APs with exactly two assigned terms, both
    the same colour, and no term of the opposite colour); ties go
    to the smallest position.  Try colour 0, then colour 1.
    Both values are tried, so the search is exhaustive.
  * Symmetry breaking: position 1 (index 0) is fixed to colour 0.
    Swapping the two colours globally maps any valid colouring to
    one with position 1 red, so this loses no solutions: if a
    valid colouring of {1..35} existed, one with position 1 red
    would exist and this search would find it.

"Nodes" = number of recursive search calls (branching nodes),
including the root call.  Forced assignments made by propagation
inside a node are counted separately as "forced assignments".

Stdlib only.
"""

import sys
import time
from collections import deque

sys.setrecursionlimit(10000)


def all_aps(n):
    """All 4-term arithmetic progressions in {0..n-1} as tuples."""
    aps = []
    d = 1
    while 3 * d < n:
        for a in range(n - 3 * d):
            aps.append((a, a + d, a + 2 * d, a + 3 * d))
        d += 1
    return aps


class Solver:
    def __init__(self, n):
        self.n = n
        self.aps = all_aps(n)
        # aps_by_pos[i] = list of AP tuples containing position i
        self.aps_by_pos = [[] for _ in range(n)]
        for ap in self.aps:
            for i in ap:
                self.aps_by_pos[i].append(ap)
        self.nodes = 0
        self.forced = 0
        self.conflicts = 0

    def propagate(self, assign, queue):
        """Unit-propagate from newly assigned positions in `queue`.

        Mutates `assign`.  Returns True if consistent, False on a
        monochromatic 4-term AP (conflict).
        """
        q = deque(queue)
        while q:
            pos = q.popleft()
            for ap in self.aps_by_pos[pos]:
                counts = [0, 0]
                unassigned = []
                for i in ap:
                    c = assign[i]
                    if c == -1:
                        unassigned.append(i)
                    else:
                        counts[c] += 1
                if counts[0] == 4 or counts[1] == 4:
                    return False
                # Three of one colour + one unassigned -> force other.
                if len(unassigned) == 1:
                    if counts[0] == 3:
                        assign[unassigned[0]] = 1
                        self.forced += 1
                        q.append(unassigned[0])
                    elif counts[1] == 3:
                        assign[unassigned[0]] = 0
                        self.forced += 1
                        q.append(unassigned[0])
        return True

    def choose_branch_var(self, assign):
        """Unassigned position in most near-critical APs (see header).

        Returns -1 if every position is assigned.
        """
        best = -1
        best_score = -1
        for i in range(self.n):
            if assign[i] != -1:
                continue
            score = 0
            for ap in self.aps_by_pos[i]:
                counts = [0, 0]
                for j in ap:
                    c = assign[j]
                    if c != -1:
                        counts[c] += 1
                # Exactly two assigned, both same colour, none opposite.
                if (counts[0] == 2 and counts[1] == 0) or (
                    counts[1] == 2 and counts[0] == 0
                ):
                    score += 1
            if score > best_score:
                best_score = score
                best = i
        return best

    def search(self, assign):
        """Exhaustive DFS.  `assign` is already propagated/consistent.

        Returns a complete valid assignment (list) or None if the
        subtree contains no valid colouring.
        """
        self.nodes += 1
        var = self.choose_branch_var(assign)
        if var == -1:
            return list(assign)  # complete, and propagation saw no conflict
        for colour in (0, 1):
            child = list(assign)
            child[var] = colour
            if self.propagate(child, [var]):
                result = self.search(child)
                if result is not None:
                    return result
            else:
                self.conflicts += 1
        return None

    def solve(self):
        """Fix position 1 to colour 0 (colour-swap symmetry), then search."""
        assign = [-1] * self.n
        assign[0] = 0
        if not self.propagate(assign, [0]):
            return None
        return self.search(assign)


def verify(colouring):
    """Independent brute-force check: no monochromatic 4-term AP.

    `colouring` is a list of 0/1.  Returns (ok, bad_ap_or_None).
    Written separately from the solver's propagation logic.
    """
    n = len(colouring)
    d = 1
    while 3 * d < n:
        for a in range(n - 3 * d):
            c = colouring[a]
            if (
                colouring[a + d] == c
                and colouring[a + 2 * d] == c
                and colouring[a + 3 * d] == c
            ):
                return False, (a + 1, a + d + 1, a + 2 * d + 1, a + 3 * d + 1)
        d += 1
    return True, None


def main():
    lines = []
    lines.append("Target 2 (blind implementation A): van der Waerden W(2,4) = 35")
    lines.append("Method: DFS backtracking + unit propagation "
                 "(3-in-an-AP forces the 4th); branch on unassigned "
                 "position in most near-critical APs; position 1 fixed "
                 "red by colour-swap symmetry.")
    lines.append("Nodes = recursive search calls including root.")
    lines.append("")

    # ---- (a) colouring of {1..34} ----
    solver34 = Solver(34)
    t0 = time.perf_counter()
    sol34 = solver34.solve()
    t34 = time.perf_counter() - t0

    if sol34 is None:
        lines.append("(a) N=34: NO colouring found "
                     f"(nodes={solver34.nodes}, runtime={t34:.3f}s) "
                     "-- contradicts prediction")
        colouring_str = None
    else:
        ok, bad = verify(sol34)
        colouring_str = "".join("R" if c == 0 else "B" for c in sol34)
        lines.append(f"(a) N=34: colouring found, verified={ok}"
                     + ("" if ok else f", bad AP={bad}"))
        lines.append(f"    colouring (positions 1..34): {colouring_str}")
        reds = [i + 1 for i, c in enumerate(sol34) if c == 0]
        blues = [i + 1 for i, c in enumerate(sol34) if c == 1]
        lines.append(f"    red positions:  {reds}")
        lines.append(f"    blue positions: {blues}")
        lines.append(f"    nodes={solver34.nodes}, "
                     f"forced assignments={solver34.forced}, "
                     f"conflicts={solver34.conflicts}, "
                     f"runtime={t34:.3f}s")
    lines.append("")

    # ---- (b) exhaustive proof for {1..35} ----
    solver35 = Solver(35)
    t0 = time.perf_counter()
    sol35 = solver35.solve()
    t35 = time.perf_counter() - t0

    if sol35 is None:
        lines.append("(b) N=35: exhaustive search found NO colouring "
                     "without a monochromatic 4-term AP.")
    else:
        ok, bad = verify(sol35)
        s = "".join("R" if c == 0 else "B" for c in sol35)
        lines.append(f"(b) N=35: colouring FOUND (verified={ok}, bad={bad}): {s} "
                     "-- contradicts prediction")
    lines.append(f"    APs in {{1..35}} checked against: {len(solver35.aps)}")
    lines.append(f"    nodes={solver35.nodes}, "
                 f"forced assignments={solver35.forced}, "
                 f"conflicts={solver35.conflicts}, "
                 f"runtime={t35:.3f}s")
    lines.append("")

    if sol34 is not None and sol35 is None:
        lines.append("Conclusion: W(2,4) = 35 independently reproduced "
                     "(34 colourable, 35 not).")
    else:
        lines.append("Conclusion: prediction NOT reproduced; see above.")

    report = "\n".join(lines) + "\n"
    print(report, end="")
    with open(
        "/home/hatch/workspace/open_ring/proof_board_work/vdw_a_result.txt",
        "w",
    ) as f:
        f.write(report)


if __name__ == "__main__":
    main()
