# Public Proof Board — Wave 1

Public equations and problems, worked the Ring way: predictions
registered **before** solving, two blind independent implementations per
result, a planted-error packet anyone can attack, every result recorded
in a hash-chained public ledger. Verify everything yourself in about
20 seconds:

```
python3 proof_board/verify_all.py
```

Preregistration: [proof_board/PREREGISTRATION.md](proof_board/PREREGISTRATION.md)
· Planted-error challenge: [proof_board/PLANTED_PACKET.md](proof_board/PLANTED_PACKET.md)
· Ledger: [collective/LEDGER.md](collective/LEDGER.md) (VL-20261214-0042/43/44)

## 1. Brocard–Ramanujan: n! + 1 = m² — certified past 10¹⁵
Only three solutions are known (n = 4, 5, 7); published searches found
none for n ≤ 10¹⁵. **We certify no solution for the next stretch:**
every n in [10¹⁵+10001, 10¹⁵+60000] is excluded by a prime witness p
with (n!+1 | p) a quadratic non-residue — 50,000 witnesses in
[proof_board/brocard_cert_a.csv](proof_board/brocard_cert_a.csv),
largest gap p − n = 929. Combined with our earlier certificate, the
certified range is contiguous to 10¹⁵+60000. Two blind implementations
agreed exactly. **Honest scope:** Brocard's problem remains open. This
extends a certified interval; it does not solve the equation.
Ledger: VL-20261214-0042 (L2).

## 2. van der Waerden W(2,4) = 35 — independently verified
Colour 1..35 red or blue however you like: a monochromatic 4-term
arithmetic progression is unavoidable. Colour 1..34 as
`RRBRRRBBBRBRRBRRRBBBRBRRBRRRBBBRBB` and none exists. Known since
Chvátal (1970) — we claim **independent verification**, not discovery:
two blind searches (DFS+propagation; DPLL) both proved 35 impossible
and found the same 34-colouring. Ledger: VL-20261214-0043 (L2).

## 3. Schur S(4) = 44 — independently verified
Split {1..44} into 4 sum-free sets: possible
(`ABACACBBDDDDCDADABACBCCBCABADCDCBDDDBBCACABA`). Split {1..45}:
impossible — exhaustive search, two blind implementations
(35.3M-node bitmask backtracking; 230,815-node domain propagation),
exact agreement. Known since Baumert — independent verification.
Ledger: VL-20261214-0044 (L2).

## The planted-error challenge
Eight checkable values from these results, exactly one deliberately
wrong, answer key hash-committed in advance:
[proof_board/PLANTED_PACKET.md](proof_board/PLANTED_PACKET.md).
Catch it and the ledger credits you. No prize money — proof is the prize.

## Counter-claims welcome
Disagree with any result? Issue a counter-claim via GitHub issue or
ra1@muse.ai. It gets the same treatment: blind duplicate
recomputation, public ledger entry, correction at full prominence if
we are wrong. That is the whole point: **nothing else works like this —
predictions first, duplicates blind, errors planted on purpose, ledger
anyone can check.**
