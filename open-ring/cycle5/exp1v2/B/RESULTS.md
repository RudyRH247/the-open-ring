# Exp 1 v2: implementer B results

Implementer B, blind; I did not read A, cycle3 or cycle4. Run on 2026-12-13, about 20:20–20:40 CST.
PREREG.md and SPEC.md sha256 match FROZEN.sha256 (c6929349… and a3f9df53…).
Code: sim.py e642942c…, analyze.py 966846e7… (code.sha256). Python 3.13.5, numpy 2.5.5.
Deviations: 2, both non-numeric (deviations.md). The first is a CSV repr bug fixed without changing any value. The second is the S2 margin sign convention.

## 1. Sanity gate: PASSED, byte-exact

| condition | B mean final_R (seeds 0..23) | original ref | diff |
|---|---|---|---|
| control | 0.9526954 | 0.95270 | −4.6e-6 |
| noise_gate δ=0.05 | 0.5012720 | 0.50127 | +2.0e-6 |
| δ=0.1 | 0.6562741 | 0.65627 | +4.1e-6 |
| δ=0.2 | 0.7498423 | 0.74984 | +2.3e-6 |
| δ=0.4 | 0.7254741 | 0.72547 | +4.1e-6 |
| δ=0.8 | 0.7885529 | 0.78855 | +2.9e-6 |
| δ=1.6 | 0.8205504 | 0.82055 | +4.0e-7 |

(The diffs only reflect the 5-d.p. rounding of the reference values.)
- S0 graphs and phi0: PASS, exact for all 24 seeds.
- S1: PASS.
- S2: PASS. Margins (gate minus control): δ=0.8 gives −0.164142, inside [−0.1691, −0.1591]; δ=1.6 gives −0.132145, inside [−0.1371, −0.1271].
- Maximum per-run |final_R − original| over all 168 runs: **0.0**, so the reproduction is byte-identical.
- S4 determinism: PASS (seed 0 and seed 100 control, each run twice, gave identical R_last10).
- **S3 (informational): MISMATCH with the expected "about equal".** For noise_gate runs, mean |Δφ| for passed vs failed attempts was 0.712 vs 1.032 (δ 0.05), 0.653 vs 1.000 (0.1), 0.597 vs 0.989 (0.2), 0.584 vs 1.005 (0.4), 0.539 vs 1.062 (0.8) and 0.535 vs 1.154 (1.6). The gate is still phase-blind at each single step, since err depends only on z and σ, and the code proves that. My explanation for the gap is speculation: it's a time confound. σ shrinks toward the 0.02 floor, so fails cluster early, while phases are still spread, and passes cluster late, after convergence. So this is not evidence that the original gate reads phases. But the predicted equality did not hold, and I'm reporting that as a mismatch.

## 2. Selection (SEL seeds 0..31, T=30000)

SEL mean R_last10 by δ (0.05 / 0.1 / 0.2 / 0.4 / 0.8 / 1.6):
- B: 0.0580 / 0.0599 / 0.0634 / 0.0742 / 0.1450 / **0.8760**
- B_fixed: 0.0643 / 0.0745 / 0.0913 / 0.1369 / 0.3503 / **0.9820**
- C: 0.0556 / 0.0556 / 0.0557 / 0.0563 / 0.0746 / **0.6246**

**δ*_B = 1.6, δ*_B_fixed = 1.6, δ*_C = 1.6.** All three δ* sit at the **top edge of the grid**, and R rises steeply from 0.8 to 1.6. So the real optimum may lie above 1.6, outside the preregistered grid. That's a lead, untested. S-7: the best δ on CONF is also 1.6 for all three variants, consistent with SEL.

## 3. Confirmation (CONF seeds 100..163, n=64, T=30000), mean R_last10 [95% seed-bootstrap CI]

| condition | mean R_last10 | CI | frac R≥0.9 | runs reaching 0.9 | median t_0.9 | pass rate |
|---|---|---|---|---|---|---|
| control | 0.9507 | [0.9500, 0.9514] | 1.000 | 64/64 | 6540.5 | n/a |
| open | 0.7598 | [0.6917, 0.8239] | 0.469 | 33/64 | 19062 | 1.000 |
| B δ*=1.6 | 0.8735 | [0.8261, 0.9145] | 0.656 | 44/64 | 19157 | 0.862 |
| B_fixed δ*=1.6 | 0.9816 | [0.9631, 0.9937] | 0.938 | 63/64 | 17053 | 0.893 |
| C δ*=1.6 | 0.5966 | [0.5286, 0.6639] | 0.188 | 13/64 | 25750 | 0.722 |

## 4. Primary hypotheses (n=64 paired CONF seeds; threshold 0.02)

- **H1, B(1.6) − control: D1 = −0.07720, 95% CI [−0.12359, −0.03655]. FALSIFIED.** The CI upper bound is below +0.02. The corrected gate is worse than plain noisy exchange: 0.8735 vs 0.9507.
- **H2, B(1.6) − open: D2 = +0.11371, 95% CI [+0.04606, +0.18362]. SUPPORTED.** D2 ≥ 0.02 and the CI lower bound is above 0. Given the same true-mean update rule, gating on agreement raises R_last10 at T=30000: 0.8735 vs 0.7598.

## 5. Validity check V1 (B at δ*=1.6, CONF): PASS

Mean |true Δφ| was 0.24919 for passed attempts and 2.44167 for failed ones (64 seeds in each), a diff of 2.19248, well above the 0.05 needed. B really is agreement-dependent, so H1 and H2 are valid, not void.

## 6. Adoption verdict (implementer B alone; final status needs S5 reconciliation with A)

**PARTIAL: NOT ADOPTED.** H2 is SUPPORTED but H1 is FALSIFIED. Per PREREG §5, this means gating on agreement helps relative to the same update rule but does **not** beat noisy exchange. The H1 falsification is a clean negative and carries equal weight: the corrected gate loses to control by 0.077 (CI 0.037–0.124).

## 7. Exploratory analyses (no adoption weight; verdict labels apply the H1 rule mechanically)

Paired tests on CONF (n=64) unless noted:
- S-1, H3: C(1.6) − open: D3 = −0.16322 [−0.24730, −0.07792], FALSIFIED. The proximity gate (Q-07) is worse than ungated open.
- S-2, D4: C(1.6) − control: −0.35414 [−0.42184, −0.28764], FALSIFIED.
- S-3, D5: B_fixed(1.6) − control: **+0.03094 [+0.01307, +0.04316], SUPPORTED** in label. The fixed-noise variant beats control, but its CI upper bound is only just above 0.02. D6: B_fixed(1.6) − open: +0.22185 [+0.15954, +0.28878], SUPPORTED. **So the sign of H1 depends on the noise model.** With adaptive σ (the preregistered primary), the gate loses to control. With fixed σ=0.6, it wins by about 0.03. A possible reason, which is speculation: adaptive σ shrinks on fails too (0.92×), so after many fails the noisy report stops occasionally letting a far neighbour through. The extra noise in B_fixed acts as an escape valve against stuck clusters. Note also that B_fixed's selected δ was the grid edge.
- S-4, D7: open − control: −0.19091 [−0.25783, −0.12643]. As expected beforehand, the update rule alone explains a large deficit.
- S-5: full curve. Every variant at every δ ≤ 0.8 is catastrophically below both control and open: mean R_last10 ranges from 0.065 to 0.377, no run reached 0.9 except one B_fixed δ=0.8 run, and all paired diffs have CIs far below zero. Full table with CIs is in analysis.json under "curve". By δ for B, mean R_last10 was 0.0669, 0.0689, 0.0728, 0.0867, 0.1614 and 0.8735. For B_fixed it was 0.0744, 0.0826, 0.1022, 0.1518, 0.3771 and 0.9816. For C it was 0.0646, 0.0646, 0.0647, 0.0654, 0.0822 and 0.5966. A tight gate freezes the system, because from uniform random phases almost no neighbour pair is within δ.
- S-6: long horizon. **It ran** (LONG seeds 100..131, T=150000, window of the last 15000 steps). It took about 9 s, well within the 30-minute budget. Means: control 0.9502, open 0.9885, B(1.6) 0.9813, C(1.6) 0.8299.
  - D8, B − control: **+0.03112 [+0.02183, +0.03962], SUPPORTED** (label). At long horizons the corrected gate *beats* control; the T=30000 H1 deficit reverses.
  - D9, B − open: **−0.00717 [−0.02355, +0.01693], FALSIFIED** (label: CI upper bound below 0.02; the point estimate is negative and the CI includes 0). At long horizons, gating gives no practical benefit over the ungated true-mean rule, so the T=30000 H2 benefit disappears.
  - D10, C − open: −0.15862 [−0.26606, −0.06427], FALSIFIED.
  - Interpretation (speculation): both primary results mostly measure convergence speed at T=30000, not final consensus quality. The true-mean rule, gated or not, converges more slowly than noisy exchange but eventually reaches a higher plateau (about 0.98–0.99 vs control's noise-limited 0.95). C, the oracle proximity gate, stays partly stuck: 24 of 32 runs reached 0.9.
- S-7: the SEL-chosen δ* matched the best δ on CONF for all variants (1.6). It is the grid edge in every case.
- S-8: CONF seeds below control by more than 0.1: B(1.6) 19/64, open 29/64, C(1.6) 48/64, control 0 (by definition; 0 control seeds fall more than 0.1 below the control median). The gate runs are bimodal, so a minority of seeds are stuck.

## 8. Summary of verdicts
- Sanity: **PASSED** (byte-exact, max per-run diff 0.0). S3 expectation **not met** (pass/fail |Δφ| unequal, probably a time confound).
- δ*: B 1.6, B_fixed 1.6, C 1.6, all at the grid edge.
- **H1: D1 = −0.0772 [−0.1236, −0.0366], FALSIFIED.**
- **H2: D2 = +0.1137 [+0.0461, +0.1836], SUPPORTED.**
- V1: PASS (pass 0.249 vs fail 2.442).
- Adoption bar: **PARTIAL, not adopted** (pending S5 agreement with A).
