#!/usr/bin/env python3
"""Blind implementation A -- Schur number S(4) = 44 (Proof Board Target 3).

Spec (PREREGISTRATION.md, Target 3): S(k) is the largest n such that
{1..n} splits into k sum-free sets (no x + y = z inside one part,
x = y allowed).  Claim to test, independently of the literature:
  (a) an explicit 4-colouring of {1..44} with no monochromatic x+y=z;
  (b) no such colouring of {1..45} -- exhaustive backtracking with
      symmetry breaking, node count reported.

The colouring in (a) is found by the search below, not copied from any
published partition, and is then checked by an independent direct
triple enumeration (`verify_colouring`) that shares no code with the
search's constraint machinery.

Method -- sequential backtracking with bitmask sum-sets
--------------------------------------------------------
Numbers are coloured in increasing order n = 1, 2, ..., N.  For each
colour c we maintain two Python-int bitmasks:

  masks[c] : bit x set  <=>  x already coloured c
  sums[c]  : bit s set  <=>  s = x + y for some x, y coloured c
             (x = y allowed, so bit 2x is included)

Invariant: when n is coloured c, the update
  sums[c] |= (masks[c] << n) | (1 << (2*n));  masks[c] |= 1 << n
adds exactly the new pairwise sums n+x (x previously in class c) and
2n, preserving the invariant.  Hence colour c is legal for n iff bit
n of sums[c] is clear: bit n set would mean x + y = n with x, y
already coloured c (both < n, since n is the smallest uncoloured
number, so every potential pair for z = n is already decided).
Conversely any monochromatic triple x + y = z is caught when z is
coloured, because x and y are coloured earlier.  So a completed
assignment is exactly a sum-free colouring.

Symmetry breaking (colour permutations): only colours already used,
plus the smallest unused colour, may be tried for n (first-occurrence
ordering).  Every colouring can be renamed by permuting colours so
that colours first appear in the order 0, 1, 2, 3; the search explores
exactly those canonical representatives, so no colouring is missed.

Forward-checking prune: once all k colours are in use, if some future
m (n < m <= N) has bit m set in sums[c] for *every* colour c, then m
can never be coloured -- sums only grow as more numbers are coloured
-- so the branch has no completion and is cut.  This removes only
branches that cannot lead to a colouring.

Exhaustiveness: at each n the search tries every legal candidate
colour subject to the symmetry rule, recursing depth-first.  If it
returns None for N = 45, every canonical colouring of a prefix has
been extended or soundly pruned, i.e. no 4-colouring of {1..45}
exists.  "Nodes" counts partial assignments tried (each legal
candidate colouring of the current n, including ones immediately
cut by the forward check; the empty root is not counted).

Self-tests: before the main runs, the same engine is checked against
the small known values S(1) = 1, S(2) = 4, S(3) = 13 from the
preregistration (colouring found at n = S(k), none at S(k) + 1).

Stdlib only.  Running this file performs (a) and (b), prints the
summary, and writes it to schur_a_result.txt next to this script.
Expected runtime: well under a minute (the N = 45 exhaustion is the
bulk of it).
"""

import sys
import time
from pathlib import Path

sys.setrecursionlimit(10000)


def verify_colouring(colours, n_max, k):
    """Direct check, independent of the search machinery.

    colours: list indexed 1..n_max (colours[0] unused) with values in
    range(k).  Enumerates every triple x <= y, x + y = z <= n_max and
    confirms none is monochromatic.  Returns (ok, triples_checked,
    first_bad_triple_or_None).
    """
    if len(colours) != n_max + 1:
        return False, 0, None
    if any(c not in range(k) for c in colours[1:]):
        return False, 0, None
    checked = 0
    for z in range(2, n_max + 1):
        for x in range(1, z // 2 + 1):
            y = z - x
            checked += 1
            if colours[x] == colours[y] == colours[z]:
                return False, checked, (x, y, z)
    return True, checked, None


def search(n_max, k):
    """Exhaustive sequential search for a k-colouring of {1..n_max}.

    Returns (colours_or_None, nodes, seconds).  colours is indexed
    1..n_max (colours[0] = -1).  None means the whole tree was
    exhausted: no such colouring exists.
    """
    nodes = 0
    solution = None
    colours = [-1] * (n_max + 1)
    # future[n] = bitmask of {n+1, ..., n_max}, for the forward check.
    future = [0] * (n_max + 2)
    for n in range(n_max + 1):
        mask = 0
        for m in range(n + 1, n_max + 1):
            mask |= 1 << m
        future[n] = mask
    start = time.perf_counter()

    def dfs(n, masks, sums, used):
        nonlocal nodes, solution
        if n > n_max:
            solution = colours[:]
            return True
        bit_n = 1 << n
        bit_2n = 1 << (2 * n)
        fut = future[n]
        # Candidates: colours 0..used-1 (in use) plus colour `used`
        # (smallest unused) if any colour is still unused.
        max_c = used if used < k else k - 1
        for c in range(max_c + 1):
            if sums[c] & bit_n:
                continue  # x + y = n already inside class c
            nodes += 1
            colours[n] = c
            new_masks = masks[:]
            new_sums = sums[:]
            new_masks[c] = masks[c] | bit_n
            new_sums[c] = sums[c] | (masks[c] << n) | bit_2n
            new_used = used + 1 if c == used else used
            prune = False
            if new_used == k and fut:
                # Some future m forbidden in every colour?
                if k == 4:
                    inter = new_sums[0] & new_sums[1] & new_sums[2] & new_sums[3]
                else:
                    inter = new_sums[0]
                    for s in new_sums[1:]:
                        inter &= s
                prune = bool(inter & fut)
            if not prune and dfs(n + 1, new_masks, new_sums, new_used):
                return True
            colours[n] = -1
        return False

    dfs(1, [0] * k, [0] * k, 0)
    return solution, nodes, time.perf_counter() - start


def main():
    lines = []

    def emit(text=""):
        print(text, flush=True)
        lines.append(text)

    emit("Schur S(4) = 44 -- blind implementation A")
    emit("Method: sequential backtracking, bitmask sum-sets,")
    emit("first-occurrence colour symmetry breaking, forward-check prune.")
    emit()

    # --- Self-tests against the small known values S(1..3) = 1, 4, 13.
    emit("Self-tests (engine vs known S(1)=1, S(2)=4, S(3)=13):")
    for k, s_k in ((1, 1), (2, 4), (3, 13)):
        sol, nodes, secs = search(s_k, k)
        ok, checked, bad = verify_colouring(sol, s_k, k) if sol else (False, 0, None)
        emit(f"  k={k} N={s_k}: colouring found={sol is not None}, "
             f"directly verified={ok} ({checked} triples), "
             f"nodes={nodes}, {secs:.3f}s")
        assert sol is not None and ok, f"self-test failed at k={k} N={s_k}"
        sol, nodes, secs = search(s_k + 1, k)
        emit(f"  k={k} N={s_k + 1}: colouring found={sol is not None} "
             f"(exhaustive), nodes={nodes}, {secs:.3f}s")
        assert sol is None, f"self-test failed at k={k} N={s_k + 1}"
    emit()

    # --- (a) Explicit 4-colouring of {1..44}, found by search.
    emit("(a) Search for a 4-colouring of {1..44}:")
    sol44, nodes44, secs44 = search(44, 4)
    assert sol44 is not None, "no 44-colouring found (falsifier!)"
    ok, checked, bad = verify_colouring(sol44, 44, 4)
    emit(f"  found after {nodes44} nodes in {secs44:.2f}s; "
         f"independent direct verification: ok={ok}, "
         f"{checked} triples x<=y, x+y=z<=44 checked, bad={bad}")
    assert ok
    emit(f"  colours of 1..44 (0-3): {sol44[1:]}")
    letters = "ABCD"
    emit(f"  colours of 1..44 (A-D): {''.join(letters[c] for c in sol44[1:])}")
    for c in range(4):
        members = [n for n in range(1, 45) if sol44[n] == c]
        emit(f"  class {letters[c]} ({len(members)} numbers): {members}")
    emit()

    # --- (b) Exhaustive proof that {1..45} has no 4-colouring.
    emit("(b) Exhaustive search for a 4-colouring of {1..45}:")
    sol45, nodes45, secs45 = search(45, 4)
    emit(f"  colouring found={sol45 is not None}; tree exhausted after "
         f"{nodes45} nodes in {secs45:.2f}s")
    if sol45 is not None:
        ok, checked, bad = verify_colouring(sol45, 45, 4)
        emit(f"  WARNING: 45-colouring claimed, direct verification "
             f"ok={ok}, bad={bad}, colours={sol45[1:]}")
    emit()

    if sol45 is None:
        emit("Conclusion: a sum-free 4-colouring of {1..44} exists (above,")
        emit("directly verified) and none exists for {1..45} (exhaustive")
        emit(f"search, {nodes45} nodes, {secs45:.2f}s).  Hence S(4) = 44,")
        emit("independently reproduced as preregistered.")
    else:
        emit("Conclusion: FALSIFIER -- a 45-colouring was found; S(4) >= 45")
        emit("would contradict the literature and needs third-check.")

    out_path = Path(__file__).resolve().with_name("schur_a_result.txt")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nSummary written to {out_path}")


if __name__ == "__main__":
    main()
