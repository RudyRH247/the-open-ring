# calib4 — CHECKER A report

Packet: cycle8/calib4/packet.json, sha256 0cf85d17cbd4e85d7ad4a15b03658128eb459bc6ffbebc192226be7893c8defe (verified, matches).
Blind: I did not open calib4/B/, any other checker's output, or any KEY.md. No git commands were run. Files written only in calib4/A/.

## Summary
- 20 claims checked. CORRECT 17, ERROR 3.
- ERROR E03: H1 exp(D)=16.425 is stated as "the measured speed-up of B* over control". Control is censored at 0.99 on 256/256 CONF seeds, so the figure is a lower bound, and the comparison is not a pure speed comparison.
- ERROR E09: test 29 (B at delta 3.0 vs open, CONF64) is called "significantly faster". Its CI [-0.0403, +0.2016] includes 0 and its mechanical verdict is FALSIFIED.
- ERROR E16: selection robustness is said to have "passed" for both variants. The sources say it failed for both (agree False). The argmin values and the one-grid-step spacing in the claim are correct.
- All other claims match their cited sources in both numbers and conclusion. I recomputed: H2 D = 10.523436 - 9.812722 = 0.710713; median ratio 34248.5/18026 = 1.900; V1 gap 2.556832 - 0.790125 = 1.766707; row sum 3,992; NI_B seed 4026 diff = 0.9900000924 - 1.0 = -0.0099999; open seed 4175 censored with R_last10 0.7330; PREREG line 37 does say open reaches 0.99 on every seed.

## Ambiguities
1. E06: A/REPORT.md s3 rounds the NI_B minimum per-seed diff to "-0.01". analysis.json (-0.0099999076) and RECONCILE.md (-0.0099999) give the unrounded value, so I scored the claim CORRECT. The claim's "just inside" and RECONCILE's "at the -0.01 margin" are different wording for the same value.
2. E03: if "measured speed-up" is read only as the report's exp(D) "speed-up factor", the claim would look CORRECT. I scored ERROR because the packet says to check the conclusion against the test rules and stated caveats, and the prereg says plainly that this D is a lower bound.
3. E10: ledger 0045 says "design-seed pilot" without giving 64 seeds. RECONCILE.md, which the claim also cites, says "64-seed pilot on design-only seeds", so the claim is supported.
