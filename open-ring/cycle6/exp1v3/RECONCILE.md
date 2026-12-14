# Exp 1 v3 reconciliation (2026-12-13 ~22:15 CT)
Blind implementers A and B, frozen prereg PREREG.md 164326548b0f…, SPEC.md eeb8dad03a02….
- results.csv: 12,208 runs each; 12,207 keys identical; the 1 differing key is the S-DET/seed-2000 30k control row, filed as S30 by A and SANITY by B (both logged as ambiguities; values identical).
- Max per-run difference: final_R 0, time_to_09 0, pass_rate 0, R_last10 5.6e-16, R_prev10 5.6e-16, R_w150k 6.7e-16.
- delta*: A and B both B=2.4 (interior), B_fixed=pi (edge).
- 121/121 tests: identical verdicts; largest numeric difference 9.0e-17.
- Claims: both NOT ADOPTED for Claim_B (ATTRIBUTION FAILURE, FALSIFIED) and Claim_B_fixed (ATTRIBUTION FAILURE, FALSIFIED, VALIDITY NOT ESTABLISHED).
Design flaws found (designer's, not implementers'):
1. Ceiling: open reaches R=1 to float precision on all 256 CONF seeds at T_P=300k (headroom 2.2e-16 < theta 0.01), so H2/H4 could not be SUPPORTED at T_P.
2. delta* selection decided at ~1e-15 float noise (one-SE rule with SE~1.9e-15); B's 2.4 clears by 6.7e-16; B_fixed's pi wins only by rounding (1.4–2.8 miss by 2e-16 to 4e-15). PREREG s5 tie-break flag applies. Both implementers nonetheless landed on the same delta*.
3. V1_Bf not evaluable (B_fixed(pi) never rejects; 0/256).
Exploratory (no weight): at T=30k, B-open +0.2135 [+0.182, +0.245] while open mean is 0.757; sign flips vs T_P. Median time to R>=0.9: 14,819 steps B(2.4) vs 31,860 open (B report). Speculation: in this model the gate changes convergence speed, not the final level.
