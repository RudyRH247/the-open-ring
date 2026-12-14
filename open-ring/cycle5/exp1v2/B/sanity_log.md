# Sanity log — implementer B

Attempt 1 (2026-12-13 ~20:20 CST), sim.py first version, no edits before or after:
- S0 graphs+phi0 seeds 0..23: PASS (exact).
- S1 control mean final_R 0.9526954287567088 vs ref 0.95270 (diff -4.6e-6): PASS.
- S2 every delta within 0.005 (largest |diff| 4.1e-6); margins gate-control: delta 0.8 -0.16414249674853487 (ref -0.1641), delta 1.6 -0.13214502787671745 (ref -0.1321): PASS.
- Max per-run |final_R - original| over all 168 runs: 0.0 (byte-identical).
- S4 determinism (seed 0 control twice): PASS.
- S3 (informational): noise_gate mean_absdiff_pass vs fail are NOT about equal: e.g. delta 1.6: 0.535 vs 1.154; delta 0.05: 0.712 vs 1.032. See RESULTS.md for the mismatch note.
No debugging iterations were needed.
