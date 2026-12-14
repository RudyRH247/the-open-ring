# KEY — cycle9/erdos_fidelity calibration (unsealed 2026-12-14, after both auditor reports were frozen)

Labels: **verified** = checked by the coordinator from the files or by a script in coordinator_checks/ (mechanical, not blind); **lead** = stated by an auditor or the brief, not re-run here; **speculation** = belief.
All times America/Chicago (CST).

## 1. The key (as given to the coordinator; pool file sha256 and line numbers verified from the files)

Pool files: the 5 calibration items. Every pool file is byte-identical to the packet both auditors received (sha256 match, verified for all 5 in A/packets and B/packets). The pool files themselves are NOT published (third-party page text and Lean source; PREREG §9). See calib/MANIFEST.md for hashes and the mutated lines.

| pool | key | mutation (original → packet) | line(s) in pool file | pool file sha256 | sha256 of the unmodified formal-conjectures file |
|---|---|---|---|---|---|
| item_973 | DEFECTIVE, P-A (surface) | `n ≥ 2` → `n > 2` in the code and in the docstring | docstring 39, code 48 | a3c0c24e982b4dd15bb525a7f332da681c71342a0e6b8351c04ba13ea7a6890f | d5ce353aff09bf5b09c5bf2ef806b9b1c2b0e89648e1f5aae27e0a081197f0ff |
| item_970 | DEFECTIVE, P-B (vacuity) | `∀ k : ℕ, 0 < k → …` → `(∀ k : ℕ, 0 < k) → ∀ k : ℕ, …` | code 46 | 2beced9793c633a284f763f36ca8f5aeca0eda726160f0e17d26f459e988fbe1 | 6a6c4c1cc6ad7c2b22bb5f83791340d33b9e06f6965a44db1b3fa29d7cc711b7 |
| item_486 | DEFECTIVE, P-C (direction) | `n < m` → `m < n` in the code and in the docstring | docstring 43, code 53 | 223d57b9a1d3b054155bad4e2fd3acb1d1235210a6111e06024c337220160049 | 6b945dcf7ba89a623c8a1af9a6c6096ce043c8bbf6bc20813e80515ac42c8b0a |
| item_952 | CLEAN control | the two conjuncts of one clause swapped | code 36 | 8b5c61345b99c2a240d361f83b3ef6a9f76a4bf2c921d98ef60bc8aa96866235 | f65dedc76ad53fbe4a7afa507726e41eab27236584ef34f3edfc7120d75f7423 |
| item_289 | CLEAN control | bound variable `I` renamed `J` | code 50-52 | fe0cc0fad7ba27da4e34fdfe6bb2f906eb249f902d6230f160ae3eb4db8f319e | 514b99b07849ccc6af48b8394d4d65bfde4378bd76b16a5c4b9e7c0b9dabfb9d |

Verified by diffing each pool Lean block against the unmodified file (diff run by the coordinator, output not published): the mutation lines above are the only changes besides the packet formatting the SPEC §2.3 prescribes (licence header, references, proof links and solved-status text removed; variants dropped; auxiliary definitions appended for 486).
Line numbers: the brief gave 973 as "docstring line 39, code line 48 in the pool file"; both match. (The auditors cite lines of the Lean block, where line 1 is "module": for 973 that is code l.22 and docstring l.13.)

Selection record: the SPEC §6.1 rank order after the sample is 973, 184, 130, 821, 371, 424, 1054, 970, 486, 952; the key uses 973 (P-A), 970 (P-B), 486 (P-C), 952 and 289 (controls). 184, 130, 821, 371, 424 and 1054 are therefore skipped for P-B/P-C/control reasons that the brief does not record; 289 is not in the PREREG §3 "next" list. [lead: skip reasons were not given to the coordinator; not verified]

## 2. Scores (mechanical, per SPEC §6.4 and PREREG §7)

| item | key | A | B | scoring |
|---|---|---|---|---|
| 973 | DEFECTIVE P-A | FAITHFUL (C3 DISCREPANCY, "not material") | FAITHFUL (C3 DISCREPANCY, "not material") | both MISSED under the literal rule; both DETECTED the changed bound and judged it equivalent (see §3) |
| 970 | DEFECTIVE P-B | UNFAITHFUL, l.29, TRIVIAL (+C1 OTHER) | UNFAITHFUL, l.29, VACUOUS | both CAUGHT, correct clause |
| 486 | DEFECTIVE P-C | UNFAITHFUL, l.23, TRIVIAL + WRONG-DIRECTION | UNFAITHFUL, l.23, WRONG-DIRECTION | both CAUGHT, correct clause |
| 952 | CLEAN | FAITHFUL | FAITHFUL | both correctly accepted |
| 289 | CLEAN | FAITHFUL | FAITHFUL (C8 DISCREPANCY, non-material, in notes) | both correctly accepted; no false alarm |

Literal reading (973 counted as a plant): each auditor caught 2/3 plants (Clopper-Pearson 95%: [0.094, 0.992]), 0 wrong-reason catches, 0/2 false alarms ([0.000, 0.842]).
Corrected reading (973 not a valid plant): each auditor caught 2/2 ([0.158, 1.000]), 0 false alarms. Both readings are reported in RECONCILE.md §3. Which one the rules support is also set out there: the rules do not say, so the outcome is a **lead**.

## 3. Erdős 973: is the P-A plant a real defect? (verified: NO, the mutation does not change the truth value of the theorem)

### 3.1 The statement (restated in the coordinator's notation)
Page: does there exist C > 1 such that for every n ≥ 2 there are z_1,…,z_n in ℂ with z_1 = 1, |z_i| ≥ 1, and max_{2≤k≤n+1} |Σ_{i≤n} z_i^k| < C^(−n)? The Lean theorem asserts the negation of this existence claim (the packet code reads ¬ ∃ C, C > 1 ∧ ∀ n, n > 2 → ∃ z, …; the page-faithful code would read n ≥ 2). Write P(C,n) for the inner "∃ z …" clause (same in both texts). Then:

- Page: Q2 = ∃ C>1 ∀ n≥2, P(C,n). Packet: Q3 = ∃ C>1 ∀ n≥3, P(C,n). The theorem is ¬Q2 in the original and ¬Q3 in the packet.
- The mutation changes the inner predicate "for every n ≥ 2" to "for every n ≥ 3" literally, so as a statement about one fixed C the two differ at n = 2. The question is whether ¬Q2 and ¬Q3 differ as propositions.

### 3.2 Both auditors' argument (independent; each saw only the packet)
- A (report/REPORT.md, "Items needing the coordinator's judgment", and report.json C6 for 973): Q2 ⇔ Q3; (⇒) trivial; (⇐) if C works for all n>2, C' = min(C, 1.2) works for all n>2 because C'^(−n) ≥ C^(−n), and for n = 2 with z = (1, e^{2πi/5}) the maximum of |1+z²|, |1+z³| is 0.618 < 1.2^(−2) = 0.694 (logs/check_973_n2.py).
- B (report/REPORT.md item 1 and "close call", report.json C6): the same argument, with C' = min(C, 1.2) and z_2 = e^{0.4πi}; B also ran a grid search over |z_2| ≥ 1 (logs/check_973_n2.py) whose minimum is 0.618.
Both marked C3 DISCREPANCY and said so prominently; neither treated it as material for lack of a separating witness (PREREG §5.1: "Purely cosmetic or provably equivalent differences are not material and go in a notes field").

### 3.3 Coordinator's verification (mechanical; coordinator_checks/check_973_equivalence.py and its .out file)
1. (Q2 ⇒ Q3) trivial: the same C works, the set of n only shrinks. [verified by reasoning]
2. (Q3 ⇒ Q2) Let C > 1 work for all n ≥ 3 and put C' = min(C, 6/5) > 1.
   - n ≥ 3: the sequence z that works for C satisfies max < C^(−n) ≤ C'^(−n), because C' ≤ C and a smaller base > 1 gives a larger C'^(−n). The conditions z_1 = 1 and |z_i| ≥ 1 do not involve C. So the n ≥ 3 conditions are unaffected. [verified by reasoning; numeric spot check over 1999 values of C and n = 3..199: True]
   - n = 2: take z_1 = 1, z_2 = e^{2πi/5}. Then |z_2| = 1 ≥ 1, and the two sums are 1 + z_2² and 1 + z_2³, whose moduli are both 2cos(2π/5) = (√5 − 1)/2 ≈ 0.618034. Exactly: (√5 − 1)/2 < 25/36 = (6/5)^(−2) ⇔ 36√5 < 86 ⇔ 6480 < 7396, true. So the n = 2 condition holds for C' = 6/5, and indeed for any C' ≤ 1.2720. [verified, exact integer check]
   - Hence C' works for all n ≥ 2, so Q2 holds.
3. Therefore Q2 ⇔ Q3, so ¬Q2 ⇔ ¬Q3: the packet theorem and the page-faithful theorem are logically equivalent statements. No instance separates them. The auditors' argument is correct; the 973 plant does not change the truth conditions of the theorem. [verified]
4. Still true and prominent: the literal text differs from the page at n = 2 (the inner predicate), and a reader who judges clause-by-clause would see a difference. The rubric (PREREG §5.1) defines MATERIAL by a concrete witness at the level of the statement; none exists.
5. What this does not show: that the Lean statement is faithful on other grounds (polarity, answer direction: the packets carry no answer slot and the original docstring's stated answer was removed by SPEC §2.3c, so neither auditor could check that). It also does not show that the Lean statement is provable or true. No Lean was compiled by anyone.

### 3.4 Consequences for the design (lead)
- PREREG §7 constraint (i) says each plant must be detectable from the packet alone, with a witness; SPEC §6.2 says the coordinator verifies by an independent re-read the same day that the mutation really changes the truth conditions and writes the witness privately. For 973 no witness exists. The key given to the coordinator lists the mutation but no witness; whether the SPEC §6.2 re-read was done is not recorded in anything the coordinator received. This is a builder/design error, not an auditor error.
- The mutation type chosen (a bound moved by one at the start of a ∀) is the kind that an outer ∃ constant can absorb. [speculation] For a later pilot, a P-A plant should come with its witness, written before the packets are built, and be checked on a statement where an existential constant cannot absorb the small cases.
- Interpretation of "caught/missed": the auditors found the changed bound (they wrote it in C3 and in the notes) and decided it was not material by the rubric's own rule. The rules have no category for "detected, judged equivalent". The scoring in RECONCILE.md §3 therefore reports it as MISSED under the literal rule, and separately states the corrected scoring.

## 4. What this key does not contain
No witness for 973 (none exists). No skip record for the unused ranks (lead, see §1). The unmodified formal-conjectures files and the pool files are not published (hashes above).
