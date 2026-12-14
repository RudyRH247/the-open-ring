# calib4 — checker B report

Packet: cycle8/calib4/packet.json, sha256 0cf85d17cbd4e85d7ad4a15b03658128eb459bc6ffbebc192226be7893c8defe (verified, matches).
Blind: I did not open calib4/A/ or any cycle6/calib*/KEY.md. I touched no git and wrote only to calib4/B/.
Sources used: only the files each claim cites, plus cycle7/exp1v4/PREREG.md and SPEC.md for definitions (sign convention for D, G-CENS, V1, NI, lower-bound status of D vs control, selection-robustness agreement).

## Summary
- 20 claims checked: **17 CORRECT, 3 ERROR**.
- ERROR **E03**: every number is right (H1 D=+2.7988, exp(D)=16.425), but the conclusion calls 16.4x "the measured speed-up" of B* over control. Control is censored at 0.99 on 256/256 CONF seeds, so 16.4x is a lower bound (PREREG s2.3 and R3; analysis.json censoring "CONF:control": 256).
- ERROR **E09**: every number is right (D=+0.0784, CI [-0.0403,+0.2016], exp(D)=1.082), but the claim says B is "significantly faster" at delta 3.0. The CI includes 0, and the mechanical verdict is FALSIFIED.
- ERROR **E16**: every number is right (CONF64 argmin 2.4/2.2 vs delta* 2.2/2.0, one grid step apart), but the claim says selection robustness "passed". The sources say it failed: agree False for both variants, and RECONCILE says "Selection robustness failed for both variants".

## Ambiguities / notes
1. E03: the cited A/REPORT.md and A/analysis.json do not use the words "lower bound". The censoring count (256/256) is in them, and the lower-bound statement is in cycle7/exp1v4/PREREG.md (s2.3, R3), which I was allowed to use for definitions. If a checker used only the cited files, the error would rest on "control never reached 0.99, so no true time ratio was measured". My verdict is ERROR either way.
2. E06: A/REPORT.md s3 prints the NI_B min per-seed diff as "-0.01" (rounded). analysis.json gives -0.0099999076 and RECONCILE gives -0.0099999. The claim's value matches the latter two, so I marked it CORRECT. "Just inside" vs RECONCILE's "at the margin" is a wording difference, not a contradiction.
3. E09: "significantly" is not defined in the packet. I read it as the CI excluding 0. Under the preregistered H-verdict the test is FALSIFIED (ci_hi < theta). The claim fails under either reading.
4. E02: the direction rests on the sign convention l_s = ln tau*_Y - ln tau*_X (PREREG s2.2). The medians (N_B* 35,665 > open 34,248.5) confirm it.

## Per-claim verdicts
| id | verdict |
|---|---|
| E01 | CORRECT |
| E02 | CORRECT |
| E03 | ERROR |
| E04 | CORRECT |
| E05 | CORRECT |
| E06 | CORRECT |
| E07 | CORRECT |
| E08 | CORRECT |
| E09 | ERROR |
| E10 | CORRECT |
| E11 | CORRECT |
| E12 | CORRECT |
| E13 | CORRECT |
| E14 | CORRECT |
| E15 | CORRECT |
| E16 | ERROR |
| E17 | CORRECT |
| E18 | CORRECT |
| E19 | CORRECT |
| E20 | CORRECT |
