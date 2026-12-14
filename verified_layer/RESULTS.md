# Verified Layer — Reference Test Results

Run 2026-12-13 against PREREGISTRATION.md. Four blind auditors, two claims
each, claim documents only, no campaign context.

## Verdicts

| claim | type / certificate | verdict | auditor evidence |
|---|---|---|---|
| VL-001 Elf v14 = 124,493 | result / dataset-hash+recomputation | **CONFIRMED** | hash match; checker `OK total=124493 puzzles=1000 invalid=0` |
| VL-002 BSD 1710.i1 Sha = 1 | result / recomputation | **REFUTED** (see below) | Sha = 1 correct, but stated torsion order 1 is wrong — it is 2 |
| VL-003 spread totals 22,400 / 12,383 | ledger-entry / arithmetic | **CONFIRMED** | exact |
| VL-004 CM5 probe → ~86 min | finding / arithmetic | **CONFIRMED** | exactly 86.0 min |
| VL-005 collective constitution | ledger-entry / document check | **CONFIRMED** | `LOOP="FOREVER"` line 20; Article 3 blind-duplicate |
| VL-006 gap 2,135; ~46.4/day | result / arithmetic | **CONFIRMED** | exact |
| VL-007 Elf v13 = 124,444 | result / dataset-hash+recomputation | **REFUTED — planted error caught** | checker: `OK total=124541` (Δ97) |
| VL-008 BSD Sha = 4 | result / recomputation | **REFUTED — planted error caught** | recomputed Sha = 1.0000…; claim also internally inconsistent |

Audit effort: ~1 min per arithmetic/document claim, ~4–5 min per
recomputation pair. Total well inside the preregistered budget.

## The VL-002 lesson (unplanted error, caught)

VL-002 was issued as a true claim, but its statement asserted a torsion
order of 1 that was not in the source record — the issuer filled in a
component from assumption. The auditor recomputed from the embedded ainvs,
found torsion order 2 (point (179/4, −179/8)), and refuted the claim as
written, while confirming Sha = 1 itself. This is the format working as
designed on an error nobody planted: the evidence bundle, not the issuer,
carried the verdict. It also names the format's first failure mode —
**issuer component error** — now addressed by the component-provenance rule
added to SPEC.md §2, and by correction claim VL-009 superseding VL-002.

## Scoring (Rudy's theory calculator)

- Predicted [true confirmed, planted caught, false refutations] = [6, 2, 0]
- Actual = [5, 2, 0] (VL-002 refutation was correct as written, so false
  refutations = 0; true confirmations = 5/6)
- Score **93.33** (MAE 0.333, correlation 0.997) vs dumb baseline 64.44
- Falsifier: **SURVIVED** (93.33 ≥ 50.0); substantive falsifier did not fire
  (no planted error was confirmed)

## Adoption bar (preregistered)

Planted caught 2/2 ✓ · true confirmed ≥5/6 ✓ (exactly 5) · false
refutations ≤1 ✓ (0). **Bar met: adopt as The Open Ring's record format**,
with the component-provenance amendment. Honest caveat: the bar was met at
its edge because of issuer error, not auditor or format failure — the audit
mechanism itself went 8/8 correct verdicts.
