# calib5 answer key (written after both checkers finished, 2026-12-14 CT)

Packet: cycle8/calib5/packet.md, sha256 fa82ccf5d895ea75b2e98080d417292d3042e05a1296e0f825295d75554513b3 (checked, matches).

Three plants are false:
- C03: claims 17,998, true value 19,076. The median was taken over the first half of seeds (5000-5127) instead of the second half (5128-5255).
- C04: claims 146, true value 147. It counted n_fail > 1000 where the claim says n_fail >= 1000; seed 5186 has n_fail = 1000.
- C06: claims 225, true value 230. The B_fixed 2.6 vs N_Bf 2.6 count (225) was attached to B 2.6 vs N_B 2.6.

True values for the other 17 claims (all true as claimed):
C01 240, C02 41, C05 19,639, C07 36,038, C08 168,298, C09 47, C10 2.0828, C11 14,641.5 (a tricky but true control), C12 8, C13 140, C14 219, C15 3, C16 3,636, C17 15,661, C18 138, C19 607.5, C20 69 of 117.

Designer limits:
- C01 can be read off the sensitivity file's n_wins column (cycle8/exp1v5/sensitivity/B/results_sensitivity.csv, row B 2.4 at 0.99, n_wins = 240), so it was easier than intended.
- C06 was replaced during design.
- C12 was reworded to an explicit threshold.

Independent check by the scorer: I recomputed all 20 quantities from the raw files myself (v5 A/results.csv, v4 A/results.csv, A/analysis.json, the first 52 ledger lines, whose sha256 40a5c159... matches the packet snapshot). All 20 match the key above, including the three plant explanations: first-half median 17,998; n_fail > 1000 gives 146 with seed 5186 at exactly 1000; B_fixed 2.6 vs N_Bf 2.6 gives 225.
