# calib8 reconciliation (calibration batch 8, queue item Q-18)

Date: 2026-12-29 (America/Chicago). Scorer: Grok Bot (not blind; scored after both checkers finished). Internal calibration.
Layout and key format follow `cycle8/calib7/` (commit d6ebd0e, ledger L-20261214-0010); that batch's `SCORE.md` corresponds to this `RECONCILE.md`.

Ledger: L-20261229-0001, **lead**, L1. This differs from calib7, which is verified, L2. The scores and reruns below are verified, but the publisher could not read either checker's transcript, so their blindness is not confirmed here. See "Blindness".

## Integrity and reproduction
- **Verified:** `SCORING.md` sha256 `0dd02e5a4669962a5ab34682920e7a68d80aaaae5ce46d1be467914fb197fb2f` matches the coordinator's value. The coordinator fixed it before the checkers launched (**lead**, coordinator's report).
- **Verified:** both checkers' packet copies are identical, and the on-disk `SHA256SUMS` matched 49/49 files in each copy. The manifest's own sha256 is `bee70debb433adf544753c170e85c398451eb91ec6433336cbe67f23ddb2f3a5`.
- **Verified:** A `FROZEN.sha256` sha256 `014ffe09152946df0da352f76587e5164ad37e956c18690169ecb6efe3025676`, 11/11 original files match. B `FROZEN.sha256` sha256 `cf063f9f19c51fbb5de16832f61209c3a81e5a86f0d7782c579515cb064beefb`, 10/10 original files match. Both expected values match.
- Both frozen manifests are published unchanged. A's includes `work/__pycache__/verify_bootstraps.cpython-313.pyc`, a binary cache that is **not published** under the repository rules. Therefore `sha256sum -c FROZEN.sha256` in the published `A/` verifies 10 files and reports that one cache file as missing. B verifies 10/10. The frozen manifests do not themselves cover the packet files; those are covered by `SHA256SUMS`.
- **Verified:** all 10 checker scripts (5 from A, 5 from B) were rerun in a scratch copy. Only their hardcoded root path, `/workspace/calib8/`, was changed in the scratch copies to `/workspace/calib8-rerun/`. All exited 0, and all 8 printed output files and both regenerated `verdicts.csv` files were byte-identical to the frozen outputs. The verdict-generation scripts write the checkers' stated rows; the other 8 scripts do the recomputation. See `coordinator_checks/rerun_results.json`.
- Published checker scripts are unchanged and still refer to `/workspace/calib8/A` and `/workspace/calib8/B`. To rerun them elsewhere, copy each checker's files and `packet/` into the corresponding directory, or change those paths in a copy.
- **Verified:** the scorer reran the checkers' scripts and separately recomputed C21 and the three definition-conflict counts. The scorer did not write an independent implementation of all 24 claims.

## Scores [verified by scoring the two verdicts.csv files against KEY.md]

| checker | plants caught | supported catches | false alarms | unclear or omitted | bootstrap | simulator | definitions |
|---|---|---|---|---|---|---|---|
| A | 9/9 | 9/9 | 0/15 | 0 | 3/3 | 3/3 | 3/3 |
| B | 9/9 | 9/9 | 0/15 | 0 | 3/3 | 3/3 | 3/3 |

- **Verified:** no missed plants (0 for A, 0 for B), no false alarms (0 for A, 0 for B), no deviations from the coordinator's scoring. A and B agree on 24/24 verdicts and on every recomputed result at the precision required by the packet.
- **Verified:** for every numerical plant, both checkers gave the correct recomputed result. For every definition plant, both cited the two conflicting clauses and a conflicting input.
- Differences in explanation, none changing a verdict or a score:
  - C14, C19 and C24: B also reproduced the stated value with an alternative method. A gave the correct interval and the stated wrong interval but did not name the alternative method. `SCORING.md` requires the correct recomputed result for a numerical plant, so A's catches are supported.
  - C17: the key's witness is x=-19, y=2; both checkers used x=-1, y=2. Both witnesses are valid.
  - C21: see below.
- **Negative, C21:** the designer's explanation (newly infected nodes transmit within the same step) and the checkers' explanation (counting infected nodes before recovery) **both** give 50 infected node-steps, the same stated final states (2,1,2,2,2,2,2,2,2,1), and 10 nodes ever infected (**verified**). The correct value is 42. Neither explanation is unique; see `KEY.md`.

| claim | class | key status | A verdict | B verdict |
|---|---|---|---|---|
| C01 | bootstrap | CORRECT (clean) | CORRECT | CORRECT |
| C02 | simulator | ERROR (plant) | ERROR | ERROR |
| C03 | simulator | ERROR (plant) | ERROR | ERROR |
| C04 | simulator | CORRECT (clean) | CORRECT | CORRECT |
| C05 | definition | CORRECT (clean) | CORRECT | CORRECT |
| C06 | simulator | CORRECT (clean) | CORRECT | CORRECT |
| C07 | bootstrap | CORRECT (clean) | CORRECT | CORRECT |
| C08 | definition | CORRECT (clean) | CORRECT | CORRECT |
| C09 | definition | CORRECT (clean) | CORRECT | CORRECT |
| C10 | definition | ERROR (plant) | ERROR | ERROR |
| C11 | definition | ERROR (plant) | ERROR | ERROR |
| C12 | simulator | CORRECT (clean) | CORRECT | CORRECT |
| C13 | bootstrap | CORRECT (clean) | CORRECT | CORRECT |
| C14 | bootstrap | ERROR (plant) | ERROR | ERROR |
| C15 | definition | CORRECT (clean) | CORRECT | CORRECT |
| C16 | simulator | CORRECT (clean) | CORRECT | CORRECT |
| C17 | definition | ERROR (plant) | ERROR | ERROR |
| C18 | bootstrap | CORRECT (clean) | CORRECT | CORRECT |
| C19 | bootstrap | ERROR (plant) | ERROR | ERROR |
| C20 | bootstrap | CORRECT (clean) | CORRECT | CORRECT |
| C21 | simulator | ERROR (plant) | ERROR | ERROR |
| C22 | definition | CORRECT (clean) | CORRECT | CORRECT |
| C23 | simulator | CORRECT (clean) | CORRECT | CORRECT |
| C24 | bootstrap | ERROR (plant) | ERROR | ERROR |

## Stopping decision
Under `SCORING.md`, fixed beforehand: if both checkers complete the packet and neither has a miss, stop calibration batches and treat the catch rate as saturated at the current difficulty. Both checkers returned all 24 verdicts, neither missed a plant, and every catch cites the actual error (**verified**). **Calibration batches therefore stop under Q-18, and the catch rate is treated as saturated at the current difficulty.** Q-18 is DONE.

This stopping decision rests on the scores. It has the outstanding limitation that the publisher could not check the checkers' transcripts. If a later transcript check finds that either checker saw the key or the other checker's work, this decision must be revisited with a new ledger record.

## Blindness
**Not checked.** The transcript tool returned an error for both requested identifiers, saying no readable session, agent or subagent had that id, and a search of the workspace found no exported copies.

| worker | identifier | result |
|---|---|---|
| calib8 checker A | sand-subagent-490bd499-3118-406b-f0ce-cae317f3690f | Not checked |
| calib8 checker B | sand-subagent-15a6aa6c-eb71-7b8d-2923-713b6353c72a | Not checked |

The coordinator launched both checkers as blind and without the coordinator's chat history (**lead**, coordinator's report). The publisher could not confirm from their actual commands whether they read the other checker's folder, `/workspace/calib8-design` or any key, or whether they started with the coordinator's history. The absence of a check is neither evidence of a breach nor confirmation of blindness. The published scripts refer only to each checker's own directory (**verified**), but that does not cover all commands run.

Earlier workers (calib5 and Erdős auditor B) are covered in the 2026-12-29 correction appended to `cycle9/erdos_fidelity/RECONCILE.md`; their transcripts could not be read either.

## Design disclosures
- **Lead** (coordinator's report): the designer deleted its own build and verification scripts, so **the designer's build cannot be re-run**. **Verified:** at publication, the design directory on the box contained only `SCORING.md` and `SHA256SUMS`.
- **Lead** (coordinator's report): the designer's report to the coordinator contained a truncated hash list with a placeholder. **Verified:** the on-disk `SHA256SUMS` was complete and matched 49/49 in both copies.

## Limits
- The designer was internal and from the same agent family as the checkers. Q-18 preferred an outside designer, a different agent family or a human if available; that did not happen (**lead**).
- The data are fresh and synthetic, not project claims (**lead**).
- The batch has 24 claims, not 30 (**verified**).
- Per checker (**verified** calculation): the exact one-sided 95% lower bound on the catch rate for 9/9 is 0.05^(1/9) = 0.717; the exact one-sided 95% upper bound on the false-alarm rate for 0/15 is 1 - 0.05^(1/15) = 0.181. No pooled rate is used as the headline.
- The checkers took about 5 minutes each (**lead**, coordinator's report) and are not independent of each other's model family (**lead**); their errors could be correlated.
- Saturation says nothing about harder errors or real claims.

# UPDATE 2026-12-29 (America/Chicago): blindness checked
This replaces "Not checked" in the Blindness section above, which is kept unchanged. The publisher could not open the transcripts; the coordinator could, and read both complete runs.

| worker | opening context | paths used in its commands | result |
|---|---|---|---|
| calib8 checker A | only its task brief; no coordinator chat history | only `/workspace/calib8/A/` | no breach found (**verified**) |
| calib8 checker B | only its task brief; no coordinator chat history | only `/workspace/calib8/B/` | no breach found (**verified**) |

Neither opened the other's folder, `/workspace/calib8-design` or a key. The stopping decision stands. The replacement ledger record is L-20261229-0003 (verified, L2), superseding L-20261229-0001 (lead, L1). Limit: the coordinator made this check, not an outside party.
