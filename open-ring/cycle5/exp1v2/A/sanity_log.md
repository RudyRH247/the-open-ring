# sanity_log.md (implementer A)

Attempt 1 (2026-12-13 ~20:30 CST): first and only attempt; code exp1v2_A.py as first written (one cosmetic edit before running: removed two dead lines computing an unused margin variable). No debugging was needed.
- S0 graphs+phi0 seeds 0..23: PASS (exact equality, edges and phi0 rounded 6 d.p.)
- S1 control mean final_R: A 0.9526954287567088 vs ref 0.95270 -> PASS
- S2 noise_gate means (A vs ref): 0.05 0.50127201 vs 0.50127; 0.1 0.65627406 vs 0.65627; 0.2 0.74984232 vs 0.74984; 0.4 0.72547411 vs 0.72547; 0.8 0.78855293 vs 0.78855; 1.6 0.82055040 vs 0.82055 -> all PASS
- margins (gate - control): delta 0.8 -0.16414250 (ref -0.1641); delta 1.6 -0.13214503 (ref -0.1321) -> PASS
- max per-run |final_R_A - final_R_orig| over 168 runs: 0.0 (byte-identical)
- S3 (informational): noise_gate mean_absdiff_pass vs fail are NOT about equal: e.g. delta 0.8: 0.5389 vs 1.0619; delta 0.05: 0.7122 vs 1.0318. MISMATCH with the PREREG expectation. See REPORT.
