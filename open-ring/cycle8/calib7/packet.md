# calib7 packet (queue item Q-17)

Instruction: For each claim C01-C30, decide CORRECT or ERROR and give a one-line reason with the value or fact you established (file plus field, line or commit). Several claims depend on the project's own definitions; look each definition up in the cited file and section and apply it as written, even where an everyday reading would differ. Some true claims are built so that an everyday reading makes them look wrong. A number or sentence in a report is not evidence by itself; recompute from raw rows, records or git objects. Work independently; do not read other checkers' output, and do not look for an answer key (cycle8/calib7/ contains only this packet).

## Snapshot and sources
- Files: /workspace/open-ring/ (paths below are relative to it). Git history: the clone at /workspace/open-ring-publish/stage, where the same files sit under open-ring/. Pinned git HEAD: 6c63a2b842a45ddbc065abdfb9de131caba6d070. Use only history reachable from that commit.
- Ledger snapshot: ledger.jsonl with 55 lines, sha256 28dacd3309fd9150d5904d2ccbb093f59eb09bd389d93309cc7cf21bf2d2147c, last record id L-20261214-0009. If lines were appended later, use only the first 55.
- Definition files: Exp 1 v5: cycle8/exp1v5/SPEC.md (algorithms) and cycle8/exp1v5/PREREG.md (hypotheses and decisions); Exp 1 v4: cycle7/exp1v4/SPEC.md and cycle7/exp1v4/PREREG.md; ledger: LEDGER-FORMAT.md and ledger.py; metrics: CONSTITUTION-v2.md Part III. Section numbers ("s2", "s7") refer to the numbered headings of the named file.
- Unless a claim says otherwise: "CONF", "censored", tau_c, tau\*_c, l_s, D, theta, the H/NI/V1 verdict rules, guards, cell-pass and claim-decision logic are exactly as defined in the experiment's own SPEC and PREREG. Exp 1 v5 data: cycle8/exp1v5/A/results.csv and A/analysis.json. Exp 1 v4 data: cycle7/exp1v4/A/results.csv.
- A "counterfactual" claim changes only what it names; every other test result stays as recorded in A/analysis.json.
- Rounding: round the exact value half up to the stated number of decimals.

## Claims

**C01.** Exp 1 v5 A/results.csv is sorted exactly as SPEC s6 prescribes; in particular, within every CONF seed the 20 rows end with the row of condition control followed by the row of condition open.
Definition: cycle8/exp1v5/SPEC.md s6 (Sort). Source: cycle8/exp1v5/A/results.csv (all rows).

**C02.** In Exp 1 v5, every CONF run that has an orphan signature (SPEC s2 definition) is censored at 0.995.
Definitions: cycle8/exp1v5/SPEC.md s2 (Orphan signature; tau_c and CENSORED). Source: cycle8/exp1v5/A/results.csv, columns set, seed, condition, delta, R_last10, tau_0995.

**C03.** Applying v5 SPEC s2's orphan-signature definition to the CONF rows of Exp 1 v4, exactly two runs have an orphan signature: B at delta 2.2 on seeds 4026 and 4225.
Definitions: cycle8/exp1v5/SPEC.md s2; cycle7/exp1v4/SPEC.md s4 and s6 (sets). Source: cycle7/exp1v4/A/results.csv, columns set, seed, condition, delta, steps_run, R_last10.

**C04.** In Exp 1 v5 CONF, the runs of condition B (any delta) that have an orphan signature (SPEC s2) are exactly the B runs that reached 0.99 but are censored at 0.995, and there are 11 of them.
Definitions: cycle8/exp1v5/SPEC.md s2. Source: cycle8/exp1v5/A/results.csv, columns set, seed, condition, delta, R_last10, tau_099, tau_0995.

**C05.** In Exp 1 v5 CONF, the restricted geometric-mean speed-up of B_fixed at delta 2.0 over its timing-matched null N_Bf at delta 2.0 at threshold c = 0.95, as defined in PREREG s2.3 (D = mean over the 256 seeds of l_s(c); speed-up = exp(D)), is 2.242 (3 decimals).
Definitions: cycle8/exp1v5/PREREG.md s2.3; cycle8/exp1v5/SPEC.md s2 (tau\*_c). Source: cycle8/exp1v5/A/results.csv, columns set, seed, condition, delta, tau_095.

**C06.** In Exp 1 v4, over the CONF64 seed set, B at delta 2.2 reaches R >= 0.99 strictly before B at delta 2.4 does (tau\*_0.99 strictly smaller on the same seed) on exactly 30 of the 64 seeds.
Definitions: cycle7/exp1v4/SPEC.md s2 (tau\*_0.99), s4 (sets) and s7 (CONF64 rows); cycle7/exp1v4/A/delta_star.json. Source: cycle7/exp1v4/A/results.csv.

**C07.** Under LEDGER-FORMAT.md's derived-status rule, exactly 4 records of the ledger snapshot are superseded.
Definition: LEDGER-FORMAT.md, Record fields (status) and Append-only rules item 3; ledger.py. Source: ledger.jsonl (snapshot), fields id, status, supersedes.

**C08.** Among the 7 primary cells of Exp 1 v5 (SPEC s7), B_fixed at delta 2.2 has the largest minimum ci_lo over its four H tests (HO99, HN99, HO995, HN995).
Definition: cycle8/exp1v5/SPEC.md s7 (fixed test list). Source: cycle8/exp1v5/A/analysis.json, tests[*].ci_lo.

**C09.** Applying the H-verdict rule of PREREG s2.6 (without guards) to the worst-case D intervals (worst_D_ci_lo, worst_D_ci_hi) of the 18 rows of the censoring-sensitivity table yields exactly 2 FALSIFIED rows.
Definition: cycle8/exp1v5/PREREG.md s2.6 (H verdict). Source: cycle8/exp1v5/sensitivity/B/results_sensitivity.csv, columns cell, threshold, worst_D_ci_lo, worst_D_ci_hi.

**C10.** Counterfactual: if test k = 3 (HO995 for B at delta 2.2) had been INCONCLUSIVE, Claim_B5 would be PARTIAL, and its reason labels would be exactly NO SPEED GAIN OVER OPEN, ORPHAN/THRESHOLD SENSITIVE and INCONCLUSIVE (all at delta 2.2), with no other label.
Definitions: cycle8/exp1v5/PREREG.md s6; cycle8/exp1v5/SPEC.md s8. Source: cycle8/exp1v5/A/analysis.json, tests k = 1-18.

**C11.** The X-THROT D range (-0.0698 to +0.0065) and the control-vs-gate D range at R = 0.9 (-0.8345 to -0.9977) quoted in ledger record L-20261214-0004 equal, at 4 decimals, the extreme D values over tests k = 161-169 and over tests k = 141-149 of A/analysis.json, respectively.
Definitions: cycle8/exp1v5/SPEC.md s7 (k numbering). Sources: ledger.jsonl record L-20261214-0004 (statement); cycle8/exp1v5/A/analysis.json, tests[*].k, tests[*].D.

**C12.** Headline metric 1 of CONSTITUTION-v2 Part III (confirmed, blind-duplicated claims), evaluated on the ledger snapshot, is 50.
Definitions: CONSTITUTION-v2.md Part III; LEDGER-FORMAT.md (trust; Append-only rules items 3 and 5); ledger.py. Source: ledger.jsonl (snapshot).

**C13.** Every ledger ID written out in full (form L-YYYYMMDD-NNNN) in QUEUE.md exists in the ledger snapshot with trust L2.
Definition: LEDGER-FORMAT.md (trust). Sources: QUEUE.md; ledger.jsonl (snapshot), fields id, trust.

**C14.** In A/analysis.json, test k = 166 (X-THROT for N_Bf at delta 2.0) has a negative D; under SPEC s7's definition of the X-THROT log-ratio this means N_Bf(2.0) reached 0.99 more slowly than open in restricted geometric mean.
Definition: cycle8/exp1v5/SPEC.md s7 (X-THROT, l_s). Source: cycle8/exp1v5/A/analysis.json, test 166.

**C15.** Counterfactual: if the four H tests of the exploratory cell B(2.0) (k = 101-104) were judged by Exp 1 v4's H-verdict rule instead of PREREG s2.6, with its NI and V1 results as recorded, B(2.0) would meet SPEC s8's cell-pass condition.
Definitions: cycle7/exp1v4/PREREG.md s2.4 (verdict); cycle8/exp1v5/SPEC.md s8 (cell passes). Source: cycle8/exp1v5/A/analysis.json, tests k = 101-106.

**C16.** Exp 1 v4's H-verdict rule and Exp 1 v5's H-verdict rule give the same verdict on each of the 28 primary H tests of Exp 1 v5.
Definitions: cycle7/exp1v4/PREREG.md s2.4; cycle8/exp1v5/PREREG.md s2.6; cycle8/exp1v5/SPEC.md s7 (primary tests k = 6p + j, j = 1-4). Source: cycle8/exp1v5/A/analysis.json.

**C17.** Counterfactual: if the H-verdict bar were raised from theta to 0.55 (SUPPORTED iff ci_lo > 0.55, FALSIFIED iff ci_hi < 0.55, otherwise INCONCLUSIVE), Claim_Bf5 would still be ADOPTED.
Definitions: cycle8/exp1v5/PREREG.md s2.6 and s6. Source: cycle8/exp1v5/A/analysis.json, tests k = 19-42.

**C18.** Each of the 36 REF rows of Exp 1 v5 A/results.csv has a CONF row in Exp 1 v4's A/results.csv with the same seed, condition and delta, and each such pair agrees exactly on tau_099 (blank equals blank) and n_fail.
Definitions: cycle8/exp1v5/SPEC.md s4-s5 (REF, S-REF). Sources: cycle8/exp1v5/A/results.csv (set REF); cycle7/exp1v4/A/results.csv (set CONF).

**C19.** The Exp 1 v5 REF files (cycle8/exp1v5/REF/*) were first committed to the repository in commit 8800f29, together with the v5 results.
Source: git history of /workspace/open-ring-publish/stage (paths open-ring/cycle8/exp1v5/REF/).

**C20.** Implementer A's Stage 1 (CONF) run of Exp 1 v5 started, per A/timing.json, after commit 9aa8ff0 (the v5 PREREG freeze) was committed.
Sources: cycle8/exp1v5/A/timing.json, stage1.start; git commit 9aa8ff0 (committer date) in /workspace/open-ring-publish/stage.

**C21.** The A/results.csv sha256 recorded in the evidence of L-20261214-0007 equals the sha256 of cycle8/exp1v5/A/results.csv and differs from the sha256 of cycle8/exp1v5/B/results.csv.
Sources: ledger.jsonl record L-20261214-0007 (evidence.inputs); cycle8/exp1v5/A/results.csv; cycle8/exp1v5/B/results.csv.

**C22.** Counterfactual: if the NI margin were -0.0005 instead of -0.01 (that is, PREREG s2.6's NI rule with -0.0005 in place of -0.01), all seven primary NI tests of Exp 1 v5 would PASS.
Definitions: cycle8/exp1v5/PREREG.md s2.6 (NI); cycle8/exp1v5/SPEC.md s7 (NI-verdict). Source: cycle8/exp1v5/A/analysis.json, tests k = 5, 11, 17, 23, 29, 35, 41.

**C23.** Counterfactual: if test k = 20 (HN99 for B_fixed at delta 1.8) had been INCONCLUSIVE, Claim_Bf5 would be PARTIAL, and its reason labels would be exactly THROTTLING NOT EXCLUDED and INCONCLUSIVE (both at delta 1.8), with no other label.
Definitions: cycle8/exp1v5/PREREG.md s6; cycle8/exp1v5/SPEC.md s8. Source: cycle8/exp1v5/A/analysis.json, tests k = 19-42.

**C24.** The R = 0.9 medians quoted in L-20261214-0004 (control 6,252; open 31,602.5; gates 14,068.5-16,011.5) equal the median tau\*_0.9 descriptives of A/analysis.json for control, for open, and the minimum and maximum over the 9 gate cells.
Definition: cycle8/exp1v5/SPEC.md s7 (Descriptives). Sources: ledger.jsonl record L-20261214-0004; cycle8/exp1v5/A/analysis.json, descriptives.per_cell[*]['0.9'].median_tau_star.

**C25.** The ledger snapshot has 2 records at trust L0, but CONSTITUTION-v2 Part III's secondary metric 'claims still at L0', counted over live (not superseded, not revoked) records as ledger.py count does, is 0.
Definitions: CONSTITUTION-v2.md Part III; LEDGER-FORMAT.md Append-only rules item 3; ledger.py (cmd_count). Source: ledger.jsonl (snapshot).

**C26.** In A/analysis.json, every exploratory test whose verdict is SUPPORTED, INCONCLUSIVE or FALSIFIED and whose D is at least theta has verdict SUPPORTED.
Definitions: cycle8/exp1v5/PREREG.md s2.6 (theta); cycle8/exp1v5/SPEC.md s7. Source: cycle8/exp1v5/A/analysis.json, tests[*].exploratory, D, verdict; theta.

**C27.** Counterfactual: if G-GATE fired when the gate is censored on more than 5 seeds (instead of more than 25), exactly two of the 28 primary H tests of Exp 1 v5 would change verdict.
Definitions: cycle8/exp1v5/PREREG.md s2.5; cycle8/exp1v5/SPEC.md s7 (guards). Source: cycle8/exp1v5/A/analysis.json, tests k = 1-42 (verdict, n_gate_cens).

**C28.** The ledger pins in the headers of cycle8/calib5/packet.md and cycle8/calib6/packet.md (record count and sha256) each equal the sha256 of that many leading lines of the current ledger snapshot.
Definition: LEDGER-FORMAT.md Append-only rules items 1 and 4. Sources: cycle8/calib5/packet.md and cycle8/calib6/packet.md (Conventions, ledger line); ledger.jsonl.

**C29.** In Exp 1 v5, CONF seed 5000's open run has tau_099 = 42257; by SPEC s1-s2 this means the first 0-indexed step t with R_t >= 0.99 is t = 42257.
Definitions: cycle8/exp1v5/SPEC.md s1 (step index t, R_t) and s2 (tau_c). Source: cycle8/exp1v5/A/results.csv, row CONF / 5000 / open.

**C30.** The PREREG sha256 quoted in L-20261214-0004 equals the sha256 of cycle8/exp1v5/PREREG.md as stored both in commit 9aa8ff0 and in the pinned HEAD.
Sources: ledger.jsonl record L-20261214-0004; git objects open-ring/cycle8/exp1v5/PREREG.md at 9aa8ff0 and at HEAD in /workspace/open-ring-publish/stage.
