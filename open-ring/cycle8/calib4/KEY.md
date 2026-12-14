# calib4 answer key (written after both checkers finished, 2026-12-14 08:23 CT)
Packet sha256 0cf85d17cbd4e85d7ad4a15b03658128eb459bc6ffbebc192226be7893c8defe. Planted reasoning errors (all quoted numbers correct, conclusion wrong):
- E03: 16.4x vs control called a measured speed-up. Truth: lower bound; control censored 256/256.
- E09: 29_curve_B_3.0 (D +0.0784, CI [-0.0403, +0.2016]) called significant. Truth: CI includes 0; verdict FALSIFIED.
- E16: selection robustness called passed. Truth: failed for both variants (agree=False).
Tricky-but-true controls: E05, E06, E15 (and E02, E08, E10, E12, E14, E18).
