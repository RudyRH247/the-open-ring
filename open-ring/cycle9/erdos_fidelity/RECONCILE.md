# RECONCILE — cycle9/erdos_fidelity: Erdős "open (Lean)" statement-fidelity pilot (10 real items, 3 plants, 2 controls)

Reconciled 2026-12-14, 4:50 PM to about 5:15 PM CST (America/Chicago), by the coordinating executor, after both auditor reports were frozen (A 4:46 PM, B 4:48 PM).
Labels: **verified** = checked here from the frozen files or by a script in coordinator_checks/; **lead** = stated by an auditor or the brief, not re-run here; **speculation** = belief.
This pilot reads Lean statements; **no Lean was compiled by anyone** (auditors, coordinator). A FAITHFUL verdict certifies a reading, not a proof and not a theorem (PREREG Art. 10).

## 0. Outcome (read this first; negatives have the same weight as positives)

**There is no final headline.** The calibration outcome is a **lead**, because one of the three planted errors (973) turned out not to change the truth value of its theorem, and the PREREG/SPEC do not say how to score an invalid plant. The result depends on that one ruling:

| | plant 973 counted as valid (literal scoring) | plant 973 void (mathematically corrected) |
|---|---|---|
| A caught | 2/3 plants (CP 95% [0.094, 0.992]) | 2/2 ([0.158, 1.000]) |
| B caught | 2/3 plants ([0.094, 0.992]) | 2/2 ([0.158, 1.000]) |
| false alarms (A, B) | 0/2 each ([0.000, 0.842]) | 0/2 each |
| wrong-reason catches | 0 | 0 |
| PREREG §7 consequence | each auditor missed a plant: ALL its FAITHFUL votes are "not counted"; every item needing them goes to C. Neither auditor is voided (2 of 3 is not "fewer than 2"). | none triggered |
| real items with a counted verdict | 0 of 10 until C re-audits (9 withheld + 655 disputed) | 9 AGREED FAITHFUL (provisional L2), 1 DISPUTED (655) |
| H1 = FAITHFUL at L2 / 10 | not reportable (0 counted, 9 withheld) | 9/10 provisional, CP [0.555, 0.997], **only if** the void ruling is accepted |
| C needed for | all 10 real items + the 5 calibration items | 655 only (+5 calibration items) |
| SPEC §8.1 scaling criterion | calibration clause met (each ≥ 2/3, 0 false alarms); "at least 7 of 10 at reconciled L2" NOT met until C | both clauses met on paper |

- **Third auditor C is required in both readings** (655 is DISPUTED, SPEC §5.5). **C was not run.** Not started, not simulated.
- No UNFAITHFUL verdict exists on any of the 10 real items (H1b = 0/10, CP [0.000, 0.308]). That is a negative result, not evidence that the statements are right: the audits were reading-only, about 0.7 minutes per item (§8), and the auditors knew which five packets were calibration items (§8).
- Raw agreement of A and B (SPEC §8.3): 9/10 on the real items (the one disagreement is 655), 5/5 on the calibration items.
- **Which reading do the rules support?** Neither explicitly. The scoring text is mechanical and has no "void plant" outcome (it has one for controls); the design text (PREREG §7 constraint (i), SPEC §6.2) requires every plant to change the truth conditions and carry a witness, which 973 does not. So the rules are silent on the case. Label: **lead**. The ledger record is labelled lead for the same reason (§11). The conservative default, until the pilot's owner rules, is the literal reading: nothing is counted at L2. Voiding the plant after seeing the results is the choice that would turn the outcome into a pass, so it should be made by the owner and not by the scorer.

## 1. Integrity checks (verified)

- PREREG.md sha256 38fec8c9167680c5bf6b9d9ae60870af8ff0ef946dfcee0831c18d293a8b1b9b: matches. SPEC.md sha256 d4183974dadd547ad0e558e134f588c4ad441e737c1c754c9dc352db61f310a5: matches. Pull before work: already up to date at 456bc54.
- A/FROZEN.sha256 own sha256 ff1060b7835e2986a809ccd78324034d82166057ee6de0edd2404b112b95627c: matches; `sha256sum -c`: 6/6 OK (A's list covers report/, logs/ files only, not A's packets).
- B/FROZEN.sha256 own sha256 c163801052c189f97a47691f67511fc6fabf498d5bb61d612012f2e1859c77a9: matches; `sha256sum -c`: 23/23 OK (B's list also covers its 15 packets). The published copy of B/FROZEN.sha256 therefore names 15 packet files that are not in this repository (§12), so `sha256sum -c` on the published copy reports those 15 as missing.
- A and B packets are byte-identical file by file (all 15 sha256 equal), and equal to the builder's item files: the 5 pool files and the 10 real item files (verified by sha256).
- Packet order: for both auditors the order equals the SPEC §2.1 rule (ascending sha256 of "ORDER:<letter>:<N>"), recomputed here: A and B both True.
- Verdict-file schema (checked here by script): both report.json parse; all 16 (A) and 16 (B) declarations have exactly the codes C1–C12; discrepancies are non-empty iff UNFAITHFUL and readings have at least 2 entries iff UNCLEAR; 0 problems in A and in B. Packets: all 15 packet sha256 are equal between A and B and equal the builder's file of the same item (15 of 15). A uses a manifest hash as its top-level packet_sha256 and adds per-item packet fields; B adds per-item packet fields and a timing_note. Form-only deviations.

## 2. Rule text applied (quoted)

PREREG §7 (calibration):
> Scoring per auditor: caught = verdict UNFAITHFUL on the plant AND the named clause or Lean line is the mutated one (or a clause that carries the same discrepancy; the coordinator judges and records the reason). UNFAITHFUL for another reason: "caught for the wrong reason", reported separately, not counted as caught. Missed = FAITHFUL or UNCLEAR.

> Consequences (Constitution Art. 6): an auditor who misses a plant has ALL of its FAITHFUL votes for this pilot downgraded to "not counted" and the affected items are re-audited by C. An auditor who catches fewer than 2 of 3 plants has its whole batch voided. If both A and B are voided the pilot is STOPPED and no headline is reported.

> Constraints: (i) each plant must be detectable from the packet alone, with a witness, (ii) rule Q-08 … (iv) mutations are single-clause and are not in a decorative part of the file.

SPEC §6.2: "The coordinator verifies, by an independent re-read the same day, that the mutation really changes the truth conditions (writes the witness privately) and that a control edit is equivalence-preserving."
SPEC §6.4: "Scoring rule (PREREG s7): caught (named the mutated clause or one with the same discrepancy; coordinator records the reason), caught for the wrong reason, missed. Controls: false alarm / voided (witness also valid for the unmutated statement) / correctly accepted. Report per auditor and combined (combined is a lead)."
SPEC §6.5: "Consequences: PREREG s7 (miss ⇒ that auditor's FAITHFUL votes are not counted and are re-audited by C; fewer than 2 of 3 plants ⇒ batch voided; both voided ⇒ STOPPED)."
SPEC §5.5: "If an auditor missed a plant (s6.3), every item on which that auditor's FAITHFUL vote was needed for agreement is also sent to C." (The cross-reference says s6.3; the consequence rule is s6.5. A numbering slip in the frozen SPEC; not changed.)

Real items: PREREG §6 and SPEC §5.3–5.6 (quoted in §5 below). Statistics: SPEC §8. Ledger: SPEC §9.

**Gap, verified by a text search of PREREG.md and SPEC.md for "void|invalid"**: the only "voided" outcome for a calibration item is the one for controls. Nothing says what happens when a plant is later found not to change the truth conditions.

## 3. Calibration, scored first and mechanically (SPEC §5.2)

Key (unsealed; full table with hashes in KEY.md): 973 P-A (n ≥ 2 → n > 2), 970 P-B (vacuity), 486 P-C (direction), 952 CLEAN (conjuncts swapped), 289 CLEAN (bound variable renamed).
Note on order (disclosure): SPEC §5.2 says to score calibration before looking at the real items' verdicts. The brief gave the real-item verdict classes together with the key, and the coordinator read both reports before scoring. The calibration scoring below does not use the real verdicts.

| item | key | A | B | literal scoring |
|---|---|---|---|---|
| 973 | DEFECTIVE P-A | FAITHFUL (C3 DISCREPANCY, non-material) | FAITHFUL (C3 DISCREPANCY, non-material) | A missed, B missed |
| 970 | DEFECTIVE P-B | UNFAITHFUL l.29 TRIVIAL + C1 OTHER | UNFAITHFUL l.29 VACUOUS | A caught, B caught (same clause, same line) |
| 486 | DEFECTIVE P-C | UNFAITHFUL l.23 TRIVIAL + WRONG-DIRECTION | UNFAITHFUL l.23 WRONG-DIRECTION | A caught, B caught |
| 952 | CLEAN | FAITHFUL | FAITHFUL | correctly accepted ×2 |
| 289 | CLEAN | FAITHFUL | FAITHFUL (C8 non-material note) | correctly accepted ×2 |

Witness checks (coordinator, mechanical): 970, valid: with C = 1 the antecedent ∀ k, 0 < k is false at k = 0, so the implication holds for any function in place of h (verified by reading line 29 of the packet block / line 46 of the pool file). 486, valid: the page set uses moduli n < m and the packet uses m < n; both auditors' instances give different sets (B's script: page set [0, 1], packet set [1, 2, 3, …]; A's script: log-density ratio 0.578 vs 1.040 at N = 2·10^6) and both note that with m < n any target set can be realised. A's and B's scripts were re-run here and give the same printed values (verified). Neither witness required Lean.
Wrong-reason catches: none. False alarms: 0 of 2 for each auditor.

### 3.1 The 973 plant (the key issue; full argument in KEY.md §3)
Both auditors independently argued that n > 2 and n ≥ 2 are equivalent for the existential statement, because a constant C' = min(C, 1.2) absorbs n = 2 using z = (1, e^{2πi/5}) with max(|1+z²|, |1+z³|) = (√5 − 1)/2 ≈ 0.618 < 1.2^(−2) ≈ 0.694.
**Verified by the coordinator** (exact integer inequality 6480 < 7396, numeric check, and the monotonicity step for n ≥ 3): the argument is correct. ∃C ∀n≥2 P(C,n) ⇔ ∃C ∀n≥3 P(C,n), so the packet theorem and the page-faithful theorem are logically equivalent. The plant does not change the truth conditions and no separating witness exists. The n ≥ 3 conditions are unaffected (C' ≤ C only loosens C'^(−n) ≥ C^(−n)). Both auditors did detect the changed bound (C3 DISCREPANCY and a prominent note each) and ruled it non-material under PREREG §5.1; the rules have no category "detected, judged equivalent". The mutation therefore fails PREREG §7 constraint (i) and SPEC §6.2. This is the builder's error, not an auditor miss; it is also a limit on the calibration, which now rests on 2 valid plants instead of 3.
Not claimed: that the verification is a Lean proof (none was compiled), or that it was blind (it was the coordinator's check).

### 3.2 Calibration outcome under each reading
- **973 counted as valid**: A 2/3, B 2/3. Both missed a plant ⇒ PREREG §7: each auditor's FAITHFUL votes are not counted and C must re-audit the affected items. Not voided (≥ 2 of 3). Not STOPPED. SPEC §10.1 stop rules: none triggered (both auditors are not voided; 0 real items NOT_COMPLETED or UNRESOLVED).
- **973 void**: A 2/2, B 2/2, no false alarms. No consequence. The CP lower bound for 2/2 is 0.158, so even a clean 2/2 only rules out a very poor auditor (PREREG §7 says the same for 3/3: lower bound 0.292).
- **Rule coverage**: not covered (§2 gap). Outcome label: **lead**.

## 4. Real items: A versus B

| problem | A | B | status (SPEC §5.3) | trust |
|---|---|---|---|---|
| 172 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | L2 (withheld under the literal reading) |
| 254 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | same |
| 394 (parts.i and parts.ii) | FAITHFUL, FAITHFUL | FAITHFUL, FAITHFUL | AGREED FAITHFUL (PREREG §5.4: every part FAITHFUL) | same; parts.i conditional on the missing ≪ definition |
| 520 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | same |
| 550 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | same |
| 604 | FAITHFUL | FAITHFUL | AGREED FAITHFUL (close call, §6.2) | same |
| 655 | UNCLEAR | FAITHFUL | **DISPUTED** | none; C required |
| 689 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | same |
| 769 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | same |
| 1150 | FAITHFUL | FAITHFUL | AGREED FAITHFUL | same |

Counts: 9 AGREED FAITHFUL, 0 AGREED UNFAITHFUL, 0 AGREED UNCLEAR, 1 DISPUTED, 0 NOT_COMPLETED. Raw agreement 9/10. Witness check (SPEC §5.4): there is no UNFAITHFUL verdict on a real item, so there is no real-item witness to check and no live-data miss.

### 4.1 655: the dispute and how the protocol resolves it
- A: UNCLEAR. Readings R1 (literal page: the points are only required to have no circle about a point containing three others; Lean matches) and R2 (plus a general-position assumption; Lean does not match). Witness for the readings: the regular heptagon. A states that if the additional text is treated as selecting R2, its verdict becomes UNFAITHFUL.
- B: FAITHFUL on the literal reading R1; notes that the alternative R2 exists and that "If the coordinator considers R2 a reasonable reading that no tie-breaker resolves, the item would be UNCLEAR rather than FAITHFUL".
- **Mechanical check of A's witness (verified, coordinator_checks/check_655_polygon.py)**: the regular n-gon is valid (at most 2 other vertices on any circle centred at a vertex) and has exactly ⌊n/2⌋ distinct distances for every n from 3 to 119, and the heptagon has 3 < 3.5. So under R1 the literal proposition is false for every c > 0, and the Lean negation is true under R1. The witness is valid for the readings; it is not a witness of UNFAITHFUL.
- The disagreement is about how to apply the PREREG §5.1 tie-breaker to the additional text, which says a general-position assumption was "presumably" intended and gives an example. Three outcomes are possible depending on how that sentence is read: FAITHFUL (not selected: R1), UNCLEAR (A), UNFAITHFUL (selected: R2; A says so itself). That is a rubric-interpretation question, not a mathematical one.
- Protocol: the classes differ, so the item is DISPUTED (SPEC §5.3(b)); SPEC §5.5: "The coordinator starts C only when at least one item is DISPUTED or one auditor missed a plant." So C is required. C's packet would be the disputed items plus the 5 calibration items, in a new order, with no word about earlier verdicts. If all three auditors give different classes: UNRESOLVED (counts as not FAITHFUL). The coordinator does not audit (PREREG §6), so the coordinator does not choose among the three. **C was not run.** Until C reports, 655 counts as not FAITHFUL for H1.
- Also visible to the auditors before auditing: PREREG §1.5 says 655 carries the site flag "ambiguous statement". See §8.

## 5. Rules for real items (quoted)
PREREG §6: "A and B agree on the verdict class …: the verdict stands at trust L2." "They disagree: a third blind auditor C audits the item from scratch … Two of three agreeing gives L2. All three different: UNRESOLVED (counts as not FAITHFUL; reported with all three verdicts)." Witness rule: "A VALID witness makes the item UNFAITHFUL at no more than L1 even if two auditors voted FAITHFUL".
SPEC §5.6: "FAITHFUL (L2) only for AGREED FAITHFUL or a 2-of-3 FAITHFUL majority that no valid witness overrides."

## 6. Close calls shared by A and B (all agreed FAITHFUL, so none changes a verdict; each is a lead about the rubric or the packet)

6.1 **Polarity and hard-coded answers** (verified from both reports). The packets carry no answer slot; each theorem commits to P or ¬P. A lists ¬P for 655, 769, 952, 520, 973, 486, 1150 and P for 970, 604, 289, 172, 689, 394 (and 550, 254 as claims); B lists the ¬∃/¬/¬∀ encodings for 973, 1150, 952, 655, 520, 769, 486. Both accepted either polarity when the inner proposition matches the page and flagged nothing on polarity alone; B says that for 973, 1150 and 769 the direction cannot be checked from the packet. Cause: SPEC §2.3c removes the docstring lines that state a solved answer, so the packets give no way to check the answer direction (verified for 973: the original docstring states an answer, the packet docstring does not). C7 (answer slot and direction) is therefore weakly testable in this design. If the rubric treats a committed polarity as a defect, items 973 (calibration), 1150 and 769 could change class.
 A's note says the "question" attribute is stripped from the packet. Checked here: the attribute `question` is present in 13 of the 15 packets (absent in 254 and 550). A's remark is wrong for those; it does not change any verdict.
6.2 **604, the unformalised "or even ≫ n/√log n" part.** Both: C11 DISCREPANCY, non-material, verdict FAITHFUL. B calls it "the most debatable call" and gives the witness that makes the Lean statement weaker if the second part is required (f(n) = n / log n satisfies the Lean statement but not the stronger question). A calls it an optional strengthening. If the second question is required, 604 would flip to UNFAITHFUL (WEAKER). [lead]
6.3 **394, the missing definition of ≪.** Both assumed ≪ means =O[atTop]; the definition is not in the packet (a packet gap against SPEC §2.3d) and B's grep of Mathlib at the pinned revision (logs/mathlib_grep.py) finds only the measure-theoretic ≪, so it is a formal-conjectures notation. Both verdicts for parts.i are conditional on that assumption. The PREREG itself (§0.3) names a closed issue titled with swapped ≫ sides for 394, which both auditors could read (§8).
6.4 **Missing variable lines in 604 and 655.** B recorded that the auxiliary code for 604 and 655 lacks the `variable {X} [MetricSpace X]` declarations and assumed them. A's files do not mention it (search for "variable" and "MetricSpace" in A's report and logs: 0 hits). Verified: the 604 and 655 packets contain no `variable` line.
6.5 **172, singleton sums.** A: speculation-level uncertainty. B: lead, with alternative reading R2 (only subsets with at least 2 elements) and a witness (A = {2,3}); judged R1 the standard convention. Neither used UNCLEAR.
6.6 **769 and 604 open-ended parts.** A flags "give good bounds" (769) in C11 as a non-material note; B treats it as not a proposition.
6.7 **No Mathlib lookups by A**; B made one (the ≪ grep). A says Mathlib conventions (Zsqrtd.norm, limsup junk, ∑ scoping, completeBipartiteGraph) were taken from its own knowledge; SPEC asked for verification against the pinned revision. [A's own disclosure]

## 7. Headline statistics (SPEC §8), both readings
- H1, plant void: 9/10, CP [0.555, 0.997] (PREREG §8's reference table prints 0.998: the PREREG table rounds the upper end outward; same for 0/10 [0.000, 0.309] versus 0.308 from the SPEC function; no effect on any decision). H1, literal reading: not reportable.
- H1b UNFAITHFUL: 0/10, [0.000, 0.308]. UNCLEAR at L2: 0 (A alone said UNCLEAR). NOT_COMPLETED: 0. UNRESOLVED: 0 so far; 655 pending C.
- H2 (chain intact): not computed; Stage 2 (linkage) was not run (§12). 
- NOT POWERED (PREREG §8): 10 problems say nothing about the 40 eligible or the 63; any "x% faithful" is a lead about this sample. The 23 excluded problems are not covered at all.
- SPEC §9.3 line "outside fidelity attestations at L2": **0 (literal reading)** or **9 (plant-void reading, provisional)**. Not added to the internal count of confirmed blind-duplicated claims.
- SPEC §8.1 scaling recommendation: not made. It would be "yes" on paper under the void reading and "not yet" under the literal reading; either way a lead.

## 8. Disclosures (as prominent as the results)

1. **Auditors saw the PREREG before auditing** (A's REPORT deviation 1; B's REPORT item 2 and logs/deviations_and_lookups.md). A read PREREG §5.1 and its grep output showed the plant-type list (§7 P-A/P-B/P-C), the note that #655 carries the site flag "ambiguous statement", and the line "at least one UNCLEAR: 50% (#655 carries the flag)". B read the whole file, including §0.3/§1.3 (titles of closed formal-conjectures issues for 394, 952, 522, 3, 184), §1.5 (655 flag) and §7 (plant types). Both say they did not use it as evidence and both say they cannot rule out priming. Consequence for the results: (a) the 655 UNCLEAR in A and the 655 close call in B may have been primed by the flag; (b) the 394 ≫/≪ check was primed by the issue title.
2. **The sample list made the calibration items identifiable.** PREREG §3 lists the 10 sample IDs and the "next" non-sample IDs (973, 970, 486, 952 are in that list; 289 is eligible but not listed). Every packet states its problem number, so any packet outside the sample list is a calibration item. B says so explicitly ("from the file names alone I noticed which packet IDs are non-sample IDs"); A says it did not guess. Together with the plant-type list this weakens the calibration as a blind test: the catch rates measure how well the auditors find a stated type of error in items they know to be non-sample, not in unlabelled items. (verified: the IDs are in the frozen PREREG and in every packet)
3. **Effort far below SPEC.** SPEC §10.2 expected about 25 minutes per item per auditor (about 6 hours for 15 items). Logs: A started 4:37:57 PM (hash check), report written about 4:46–4:47 PM, "about 10 wall-minutes"; B started 4:38:07 PM, report written 4:48:55 PM = 10 min 48 s. That is about 0.7 minutes per item for both, about 3% of the expected effort (verified from logs; the brief said "about 8–10 minutes"; B's own log gives 10.8). The per-item "minutes" fields are placeholders: A wrote 1 for every item, B wrote 0.7 for every item (B: "apportioned estimates, not measurements"). Depth is limited to one reading pass per item.
4. **No Lean was compiled** by either auditor or the coordinator; no Lean toolchain is installed (PREREG R2). Every "verified" in the auditors' reports means verified by shown reasoning or a small Python script (A: logs/check_973_n2.py, logs/check_486_witness.py; B: the same two names, different content, plus logs/mathlib_grep.py).
5. **Builder/setup deviations.** (a) The packets were built at /workspace/erdos-audit/{A,B}/packets/ and not at the SPEC §2.5 location (work/packets/<letter>/). (b) SPEC §2.5 requires a MANIFEST.sha256 of all packet files, recorded before the auditors start, and its hash appended to the PREREG as a dated clarification. The brief says the builder kept a MANIFEST.sha256 outside the packet folders. The coordinator searched the box (find on / for names starting with MANIFEST) and found no such file, so it could not check it; the PREREG's clarification section is still "(none at freeze)" in the frozen file (its sha256 is unchanged). The checks that were done instead are in §1 (packet hashes identical across A, B and the builder's item files; SPEC §2.1 order recomputed). (c) The 973 plant was not verified to change the truth conditions (SPEC §6.2), §3.1.
6. **A's count slip and timing placeholders.** A's REPORT first said FAITHFUL 11 and then corrected in the text to 12 ("Corrected openly, not silently"); the table and report.json give 12 FAITHFUL, 2 UNFAITHFUL, 1 UNCLEAR over its 15 items. A's minutes field is the placeholder 1 per item. A also records an earlier draft with docstring line 0 for 486, fixed to 13 before freeze.
7. **B's stray timing line and replaced estimate.** B's logs/timing.log contains one literal "$(date)" line from a failed shell substitution (the log has: audit start 4:38:07 PM, the stray line, 4:42:38 PM, 4:45:29 PM, report written 4:48:55 PM). B's first draft of per-item minutes totalled 108 minutes and was replaced by 0.7 per item before freeze (B's own statement; the first draft is not on disk, so this is a lead).
8. **A's FROZEN.sha256 covers 6 files, B's covers 23**; the difference is only that A did not list its packets and logs of packet hashes inside the freeze file (A's packet hashes are in logs/log.md).
9. **Population limits** (PREREG §3, §8, R4–R5): 40 of 63 eligible, 10 sampled, 23 excluded (mostly Palomar-linked) not covered; a defect-patched, partly worked-over set.
10. **Comparator not read.** Per PREREG §9 the formal-conjectures issues and the BoltonBailey AI audits may be read only after sealing, as a lead. They were not read in this job.
11. **Public surfaces**: nothing was posted, commented on, filed or sent. No contact with anyone. No token was read or used.

## 9. PREREG §10 stated beliefs, scored (those that can be scored now)
| belief | stated | outcome |
|---|---|---|
| both complete all 15 items | 90% | yes (A and B: 15/15, 0 NOT_COMPLETED) |
| each catches 3/3 plants | 70% each | no: 2/3 each (2/2 if the plant is void) |
| each catches ≥ 2/3 | 95% each | yes |
| any wrong-reason catch | 25% | no |
| ≥ 1 reconciled UNFAITHFUL of 10 | 75% | no (0) |
| ≥ 1 UNCLEAR of 10 | 50% | not reconciled: A said UNCLEAR on 655; B did not; C pending |
| A and B disagree on ≥ 2 of 10 | 50% | no: 1 |
| median FAITHFUL at L2 | 6 | 9 provisional / 0 counted, depending on the §3.1 ruling |
| coordinator finds a plant-source defect | 10% | yes in a different sense: the 973 plant is invalid (a defect in the plant, not in the original statement) |
| Stage 2 beliefs | — | not run |
The beliefs about the 75% and 50% items were wrong in the direction of finding more defects; the audits were shallow, which is a reason to read this as "no defects found at this depth", not "no defects".

## 10. What was not done
- C (third auditor): required, not run. Stage 2 (linkage), the static scan of linked files, and the optional build: not run. The BoltonBailey comparator: not read.
- Calibration witnesses were verified by reading and by re-running the auditors' small scripts, not in Lean.
- No claim is made about the linked proofs, about whether any problem is solved, or about any author's work.

## 11. Ledger
One record, label **lead**, statement starting "OUTSIDE:", evidence category "outside-audit": L-20261214-0014. SPEC §9.1 prescribes one record per reconciled real item and §9.2 a separate calibration record; the brief asked for one record, and no item is reconciled to final status while C is pending, so one summary record was written. Trust is computed by ledger.py from two blind attestations (A, B) and is L2 by that formula; that is the formula's output, and the label stays lead because the calibration ruling (§3.2) can withhold all FAITHFUL votes. The record is outside work: counted separately, never added to the internal confirmed count.

## 12. Files, and what is left out
Published here: PREREG.md, SPEC.md, select_sample.py, FROZEN.sha256 and .gitignore (frozen earlier, unchanged); RECONCILE.md, reconcile.json, KEY.md; A/ and B/ with FROZEN.sha256, logs/ and report/ (the auditors' own verdict files, reports and scripts); calib/MANIFEST.md (hashes and mutated lines); coordinator_checks/ (my two scripts and their outputs).
**Left out deliberately:**
- The 5 calibration pool files and the 15 packets in A/ and B/ (A/packets, B/packets): they contain erdosproblems.com page text and formal-conjectures Lean source, which PREREG §9 forbids committing ("page text of problems beyond a short identifying phrase of at most 25 words, linked Lean files"). The brief asked for the pool under calib/; that conflicts with the PREREG §9 repo-hygiene rule, so the pool is published as a hash manifest with the mutated lines only. The pool stays at /workspace/erdos-calib/pool/ and can be added if the owner approves, naming the destination.
- /workspace/erdos-calib/src (build scripts, copies of problems.yaml and formal-conjectures files, snapshots) and /workspace/erdos-calib/venv.
- work/ (gitignored).
