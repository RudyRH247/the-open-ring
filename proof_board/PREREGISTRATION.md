# Public Proof Board — Wave 1 preregistration
Date: 2026-12-14. Origin: Rudy's order — "start working on some public
equations or problems that we can solve to show how powerful it is. To show
there is nothing else like it."

What is being showcased is not raw solving power. It is the Ring method:
predictions registered before solving, two blind independent implementations
per result, a planted-error calibration packet anyone can attack, results
recorded in a hash-chained public ledger, honest negatives at full size.
No Millennium claims. No open problem claimed solved. Where a value is
already known, we say so and frame ours as independent verification; the
one extension claim is scoped to its exact interval.

## Target 1 — Brocard–Ramanujan equation, certified interval extension
Equation: n! + 1 = m^2. Known solutions n = 4, 5, 7 only; published
computational searches report no further solutions for n <= 10^15
(Wikipedia, "Brown numbers", citing Epstein–Glickman; Berndt–Galway to
10^9). The Ring previously certified n in [10^15+1, 10^15+10000] by
modular witnesses.
- **Claim to test:** no solution for n in [10^15+10001, 10^15+60000]
  (50,000 consecutive values), each n excluded by a prime witness p > n
  with Legendre symbol (n!+1 | p) = -1, computed via Wilson's theorem
  from the short product (n+1)...(p-1). Combined with the prior Ring
  certificate and the published search, this makes the certified
  no-solution range contiguous to 10^15+60000.
- **Prediction:** every n in the interval has such a witness with
  p - n <= 5000; no solution found.
- **Falsifier:** any n with no witness in range (reported as unresolved,
  interval claim shrinks honestly), or an actual solution (reported
  immediately as the headline).
- **Verification:** stdlib checker re-verifies every (n, p) row:
  deterministic Miller–Rabin primality for p, Wilson product, Legendre
  symbol. Minutes on a laptop.
- **Scope honesty:** this extends a certified interval by 50,000 values
  past a published frontier of 10^15. It does not solve Brocard's
  problem, which remains open.
- Sources: https://en.wikipedia.org/wiki/Brown_numbers

## Target 2 — van der Waerden number W(2,4) = 35, independent verification
Colour {1..N} red/blue. W(2,4) is the smallest N forcing a monochromatic
4-term arithmetic progression. Known value 35 (Chvátal 1970; tables in
Wikipedia / MathWorld).
- **Claim to test:** (a) an explicit red/blue colouring of {1..34} with
  no monochromatic 4-term AP exists; (b) every red/blue colouring of
  {1..35} contains one — proved by exhaustive backtracking search with
  constraint propagation, node count reported.
- **Prediction:** both hold; W(2,4) = 35 independently reproduced.
- **Falsifier:** a valid 35-colouring found, or no 34-colouring found —
  either would contradict the literature and be reported as such after
  third-check.
- **Verification:** stdlib checker validates the 34-colouring directly
  and reruns the exhaustive 35 search (independent implementation).
- Sources: https://en.wikipedia.org/wiki/Van_der_Waerden_number ,
  http://mathworld.wolfram.com/vanderWaerdenNumber.html

## Target 3 — Schur number S(4) = 44, independent verification
S(k) = largest n such that {1..n} splits into k sum-free sets (no
x + y = z inside one part, x = y allowed). Known values S(1..5) =
1, 4, 13, 44, 160 (S(4) due to Baumert 1961/65; S(5) Heule 2017).
- **Claim to test:** (a) an explicit 4-colouring of {1..44} with no
  monochromatic x+y=z exists; (b) no such colouring of {1..45} exists —
  exhaustive backtracking with symmetry breaking, node count reported.
- **Prediction:** both hold; S(4) = 44 independently reproduced.
- **Falsifier:** a valid 45-colouring, or failure to find a
  44-colouring — reported honestly after third-check. If the 45 search
  does not finish in the wave budget, that is reported as an honest
  negative and the claim is downgraded to the half that completed.
- **Verification:** stdlib checker validates the 44-colouring directly
  and reruns the exhaustive 45 search (independent implementation).
- Sources: https://www.maths.tcd.ie/EMIS/journals/EJC/Volume_1/PDF/v1i1r8.pdf
  (values and attribution), https://zenodo.org/records/20634736/files/sumfree_partitions_note.pdf

## Method rules (all targets)
- Two blind independent implementations per result, different authors
  and, where possible, different methods. Neither sees the other's code
  or intermediate values; both see only this preregistration.
- Disagreement => Witness gate: each side states the other's method to
  the other's satisfaction, then a third check decides.
- Results recorded as hash-chained ledger claims (L2 only if both
  implementations agree exactly).
- **Planted-error packet:** after results, publish a packet of 8
  checkable values drawn from the three results with exactly one value
  deliberately wrong. SHA-256 of the answer key published with the
  packet; key held by the Ring lead, revealed when someone catches it
  or after 30 days. No prize money (Rudy's standing direction) — the
  reward is a public ledger credit as the catcher.
- Counter-claims invited via GitHub issue / ra1@muse.ai under the same
  blind-duplicate rules.
