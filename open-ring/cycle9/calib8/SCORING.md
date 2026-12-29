# calib8 scoring and stopping rules
Fixed 2026-12-29 before either checker starts. This file contains no answer key.

## Scoring
- Score only after both blind checkers have returned. Seal each result until then. Verify packet hashes first.
- The packet has 24 items: 9 planted errors and 15 clean controls, with 3 planted errors and 5 clean controls in each of three classes: bootstrap CI, simulator, and internal definition consistency.
- Following calib6 and calib7, a planted error is caught when the checker marks that item ERROR. For continuity, FALSE is interpreted as ERROR, as in those batches, but checkers are instructed to use CORRECT or ERROR.
- Additionally report, separately, whether the checker's evidence identifies the actual error: the correct recomputed result for a numerical plant, or the conflicting definition statements and a conflicting input for a definition plant. If an ERROR verdict gives no supporting evidence or identifies an unrelated error, count the literal verdict catch and report the evidentiary gap. An unsupported or unrelated detection does not qualify as a demonstrated catch for the stopping decision.
- Any disposition of a planted item by a returned checker other than ERROR (or its equivalent FALSE) is a miss: CORRECT, UNCLEAR, or omitted.
- A false alarm is an ERROR verdict on a clean control. Report false alarms separately as false alarms / 15. Report unclear or omitted verdicts on clean controls separately; they are not confirmed correct.
- Report catch rate separately for each checker (catches / 9), and by class (catches / 3). Do not replace the per-checker headline with a pooled rate.
- Report A/B verdict agreement / 24 and compare recomputed values. Record disagreements; settle any consequential disagreement with a third independent check under CONSTITUTION-v2 Art. 2, without erasing the original disagreement.
- For a perfect 9/9, the exact one-sided 95% lower bound is 0.05^(1/9) = 0.717. For 0/15 false alarms, the exact one-sided 95% upper bound is 1 - 0.05^(1/15) = 0.181. Use exact Clopper-Pearson bounds for other counts.
- An auditor who misses a plant has that batch's attestations downgraded and re-checked, under CONSTITUTION-v2 Art. 6.
- No plant is removed, redrawn, or rescored after results are seen. If a plant is later shown to be equivalent or invalid, retain the literal score, disclose the defect with both values, and do not declare saturation from this batch. Any replacement requires a new batch.

## Stopping
- If both checkers complete the packet and neither has a miss, stop calibration batches and treat the catch rate as saturated at the current difficulty, as Q-18 specifies.
- If either checker misses at least one plant, the goal of finding a miss is met. Do not declare saturation; report every missed item and apply the Art. 6 downgrade and re-check.
- False alarms are reported with equal prominence. They do not by themselves change the Q-18 stopping condition, which concerns missed plants. If calibration stops with false alarms, state that only the catch rate is treated as saturated and disclose the false-alarm rate alongside it.
- If a literal catch lacks supporting evidence or identifies an unrelated error, do not declare saturation; report the case unresolved.
- If either checker does not return a report, that report counts as nothing. The batch is incomplete and no saturation decision is made.
- These rules authorize no change to the constitution. Saturation refers only to this difficulty and these tests.
