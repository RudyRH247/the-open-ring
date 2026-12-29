# calib8 answer key (written after both checkers finished, 2026-12-29 CT)

Packet: `packet/packet.md`, sha256 `94dd700598b18d13ceb4a76689d8244fe2359067853661ce65e200f8a878ac5a`. `SHA256SUMS` is the complete original packet manifest (49 files, paths relative to `packet/`); check it from `packet/` with `sha256sum -c ../SHA256SUMS`. The key was held by the coordinator and unsealed after both checkers finished (lead, coordinator's report).

24 claims: 9 ERROR (plants), 15 CORRECT (clean). Each class (simulator, definition consistency, bootstrap) has 3 plants and 5 clean controls.

## ERROR (9 plants)
| claim | class | correct result or conflict | stated result | source of the stated result |
|---|---|---|---|---|
| C02 | simulator | 9 orders, 153 units, 31 lost units, cumulative stock 220 | 11 orders, 221 units, 4 lost units, cumulative stock 684 | Ignores outstanding orders. |
| C03 | simulator | final state 2, cumulative absolute state 148, 9 control changes | 2, 128, 12 | Uses x[k-1] instead of x[k-2]. |
| C10 | definition | Clause 1: k/n >= 3/4 conflicts with Clause 2: 4k - 3n >= -1. Witness n=3, k=2 (false vs true). 10 of 860 inputs conflict. | Records contribute 5 | Supplied data total 5 under both clauses; the definitions still conflict on the stated domain. |
| C11 | definition | Clause 1: half-open windows share a real number conflicts with Clause 2: not (b < c or d < a). Witness (0,1,1,2) (false vs true). 572 of 6084 inputs conflict. | Records contribute 8 | Supplied data total 8 under both clauses; the definitions still conflict on the stated domain. |
| C14 | bootstrap | [3.583, 6.958] | [3.333, 4.960] | Non-circular block starts. |
| C17 | definition | Clause 1: floor(x/y) is even conflicts with Clause 2: x/y truncated toward zero is even. Witness x=-19, y=2 (-10 even, vs -9 odd). 55 of 244 inputs conflict. | Records contribute 8 | Supplied data total 8 under both clauses; the definitions still conflict on the stated domain. Both checkers used a different valid witness, x=-1, y=2. |
| C19 | bootstrap | [39.917, 67.570] | [47.346, 62.364] | Resamples rows instead of sites. |
| C21 | simulator | 42 infected node-steps; final states (2,1,2,2,2,2,2,2,2,1); 10 nodes ever infected | 50 infected node-steps; same final states and ever-infected count | Not unique; see below. |
| C24 | bootstrap | [35.400, 47.105] | [40.600, 50.315] | Resamples groups only. |

**Verified:** both checkers' reproduced outputs match every correct numerical result and every stated numerical result above, and both found the same conflict counts for the definition plants. The C10, C11 and C17 counts were also enumerated separately in `coordinator_checks/c21_alternatives.py`.

## C21: the explanation of the stated value is not unique
The designer said the stated 50 comes from newly infected nodes transmitting within the same step. Both checkers said it comes from counting infected nodes before recovery. **Verified** by `coordinator_checks/c21_alternatives.py` (output in `coordinator_checks/c21_alternatives_output.txt`):

| variant | infected node-steps | final states | ever infected |
|---|---:|---|---:|
| Correct: synchronous transmission, count after recovery | 42 | (2,1,2,2,2,2,2,2,2,1) | 10 |
| Designer: newly infected nodes transmit within the same step, in file order; count after recovery; newly infected nodes cannot recover in the same step | 50 | (2,1,2,2,2,2,2,2,2,1) | 10 |
| Checkers: synchronous transmission, count after transmission and before recovery | 50 | (2,1,2,2,2,2,2,2,2,1) | 10 |
| Fully in-place mutation, where newly infected nodes can also transmit and recover in the same step (B's diagnostic; also reproduced by the coordinator) | 31 | (2,0,2,2,2,2,2,2,2,1) | 9 |

The designer's explanation is **not wrong** under the reading above, but it is **not unique**. The checkers' explanation reproduces the same stated values too. The two variants have different per-step traces, but the claim does not report those traces. Which implementation the designer actually used cannot be recovered, because the designer deleted its build and verification scripts (**lead**, coordinator's report; it is **speculation** which variant produced the claim).

C21 is still a real error: 50 was stated and the correct value is 42 (**verified**). Both checkers gave 42 and cited the definition's requirement to count infected nodes at the end of each step, so both catches count under `SCORING.md`. This check was done after unsealing; it is post hoc and does not change any score.

## CORRECT (15 clean)
C01, C04, C05, C06, C07, C08, C09, C12, C13, C15, C16, C18, C20, C22, C23.
