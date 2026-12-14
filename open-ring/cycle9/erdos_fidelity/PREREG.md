# Erdős "open (Lean)" statement-fidelity pilot — PREREGISTRATION

Frozen: 2026-12-14, written between about 4:00 PM and 4:45 PM America/Chicago (box clock read 15:59 CST at the start of writing), by the pilot designer, before any auditor was started and before any auditor packet was built. No auditor has seen any of the 10 sampled statements through this project.
Normative procedures: SPEC.md (same folder). Where the two differ, SPEC governs procedures and this file governs hypotheses, verdict rules and decisions.
Labels: [VERIFIED] opened or computed this session from a named source; [LEAD] from a secondary source, a keyword scan, or an absence of search hits; [DESIGN] chosen here and fixed; [SPECULATION] belief, not established.
Constitution: CONSTITUTION-v2 Art. 2 (blind duplicates), Art. 6 (planted-error calibration), Art. 8 (this is a decision where a wrong path costs hours, so it is preregistered), Art. 10 (a FAITHFUL verdict certifies process and evidence, not that a proof or a theorem is true).
Owner go-ahead: Rudy, message pt31u (2026-12-14): "Start using the open ring to work on unverified problems that are out there in the research community". This preregistration is a design only. It is NOT a go-ahead for any public posting, and it is not pushed to GitHub by its designer.
Gate before any confirmation run: this folder (PREREG.md, SPEC.md, select_sample.py) must be committed and pushed by the coordinator first (standing rule: frozen and pushed before any confirmation run).

## 0. Designer disclosures (read first)

1. [VERIFIED] The designer read CONSTITUTION-v2.md, LEDGER-FORMAT.md, cycle8/exp1v5/PREREG.md (house style), SHORTLIST.md (candidate 2), and the third-party scratch copy of problems.yaml.
2. [VERIFIED] The designer did NOT read any formal-conjectures Lean statement for any of the 63 problems, and did not read any of the 10 sampled problems' page text. For the sampled problems the designer only computed hashes of the page statement, of the formal-conjectures file and of the linked Lean file. Exception: the designer read the page text of Erdős #3 (not sampled) while testing the page extractor.
3. [VERIFIED] BEFORE the seed was fixed, the designer had read existing public review material (s1): titles and first lines of formal-conjectures issues, including the titles of #5062 (Erdős 394, "lower_bound has the sides of ≫ swapped", closed), #3473 and #4386 (Erdős 522, closed), #4981 (Erdős 952, closed), #7642 (Erdős 3) and #7519 (Erdős 184). Erdős 394 is in the sample. The designer therefore knows that one sampled problem had a reported statement defect that was marked closed. The auditors must not.
4. [VERIFIED] The seed (20261214) is the date of the run, chosen before any hash of the eligible list was computed. The draw program was executed twice (an exploratory script, then the packaged select_sample.py, which reproduced the same ten IDs). No other seed, ordering or sample size was tried. [DESIGN] No alternative draws will be made.
5. [VERIFIED] The designer made no GitHub writes, posted nothing, and contacted nobody. Reads were made through the gh CLI (read-only API calls), curl and the web tools. The Zenodo record page returned HTTP 403 to curl and timed out in the web fetch tool (see s1.1).
6. Third-party material (problems.yaml, the formal-conjectures files, page snapshots, linked Lean files, issue dumps) is in cycle9/erdos_fidelity/work/ and cycle9/scouting/scratch/. It must never be committed (see s9).

## 1. Is the work already done? (step-1 findings; equal prominence for positives and negatives)

### 1.1 The OpenAI Zenodo audit "547 manuscripts" — [VERIFIED, with two mismatches]
- [VERIFIED] The Zenodo record doi:10.5281/zenodo.23422994 ("Independent audit of OpenAI's math release (openai/math): final report, all 547 manuscripts reviewed") could NOT be opened: curl got HTTP 403 ("restricted due to unusual traffic") from zenodo.org, doi.org and the API, and the web fetch timed out. Its content is therefore not verified.
- [VERIFIED] Its GitHub mirror, https://github.com/JJardine919/openai-math-audit (by "Lattice24", pushed 2026-10-28), was read. Its README says: "All 547 manuscripts WITHOUT a Lean formalization have been reviewed. 544 showed no gap. 2 have confirmed gaps." So that audit is a proof-gap review of natural-language manuscripts. It explicitly excludes the manuscripts that have Lean formalizations. It does not check whether any Lean statement says the right thing. [LEAD] that the mirror and the Zenodo "final report" are the same work: the README cites an archive at doi:10.5281/zenodo.23422995 while the search result names doi:10.5281/zenodo.23422994 (the DOIs differ by one digit; both values reported, unresolved).
- [VERIFIED] Bloom's own blog post "Erdős problems in the OpenAI proofs" (erdosproblems.com/forum/thread/blog:10, 8 Oct 2026, fetched) says he has not checked that the Lean formalisations compile or that "the statement in the challenge file accurately captures the problem". [LEAD, from the erdosproblems.ai wiki summary of the post] for Erdős #3 the comparator challenge file states only the divergent-reciprocals conjecture, and the Lean code appears to prove only a weaker bound than the PDF.
- Result for the design: the Zenodo audit does not cover this question. [VERIFIED for the mirror README]. The pilot is not a duplicate of it.

### 1.2 Existing AI statement audits of formal-conjectures — [VERIFIED tree, content unread]
- [VERIFIED] https://github.com/BoltonBailey/formal-conjectures-ai-review (HEAD 0e39d7c68f576ab171a13a5c31cd6c573740270b, 2026-11-20): per-declaration AI audit JSON files with severity scores, comparing formal-conjectures declarations with the erdosproblems.com text. 1,017 Erdős problems have at least one audit file. 58 of the 63 "open (Lean)" problems have at least one (counted from the file tree); the five without are 486, 524, 620, 1112, 1220. All 10 sampled problems have audit files (172: 1, 254: 3, 394: 9, 520: 1, 550: 1, 604: 5, 655: 2, 689: 1, 769: 2, 1150: 2 files).
- [VERIFIED] These are model audits, not human reviews. [DESIGN] The designer did not open any audit file's content. The coordinator may compare them with the Ring's reconciled verdicts only AFTER scoring (s9), as an outside comparator labelled lead.
- [VERIFIED] The formal-conjectures tracker issues #4896, #4923, #8013 (the "Ongoing AI Audit Tracker") and #8176 exist and list many suspected misformalisations. Their content was read only to the first lines.

### 1.3 formal-conjectures issues that name the 63 problems — [LEAD, regex match]
- [VERIFIED] 3,233 issues (not PRs) were downloaded (oldest 2025-05-13) and matched by regex to "Erdős N", "ErdosProblems/N.lean" or "erdos_N". 36 of the 63 matched at least one issue. Most are status-sync issues ("status mismatch (repo=formally solved, erdosproblems.com=open)", "mark solved and link a formal proof"), not fidelity reviews.
- [VERIFIED titles] Fidelity or linkage issues among the 63: #3473 and #4386 (Erdős 522, closed), #5062 (Erdős 394, closed), #4981 (Erdős 952, closed), #7642 (Erdős 3: the linked theorem is "equivalent to erdos_3 as written"; the issue says an equivalence proof exists elsewhere; closed), #7519 (Erdős 184: "the formal_proof link proves OpenAI's MainStatement, not erdos_184", open; the issue says a bridge exists and does not live in either repo). [LEAD, matched in the body only] #5606 ("Five research solved declarations depend on native_decide axioms", open) mentions Erdős 394. General, not specific to the 63: #10268 (an audit of formal_proof link validity: five dead repositories).
- [LEAD] Of the 10 sampled problems only #394 has a fidelity-type issue (#5062, closed) by title. Other sampled problems have only status-sync issues (172: #7126, 254: #4801, 655: #4298 and #3781, 689: #7249, 769: #4806, 1150: #4109 "prove textbook variant"). Absence for 520, 550, 604 is a regex negative, not proof of no review.

### 1.4 teorth/erdosproblems issues and PRs — [LEAD for absence]
- [VERIFIED] 638 items (107 issues, 531 PRs) were downloaded and scanned. None reviews the fidelity of one of the 63 Lean statements. Relevant policy items: #346 ("Recording undigested but formalized solutions": the maintainers record formalized-but-undigested results as `proved (Lean)`-style statuses) and #359 (a page-level wording issue for Erdős 265, which sets a precedent that wording problems are reported there).
- [VERIFIED] The yaml itself marks several of the 63 with "Not yet digested by a human reader" (e.g. #3).

### 1.5 erdosproblems.com forum — [LEAD]
- [VERIFIED] The forum thread pages of the 10 sampled problems were fetched and scanned for "Lean/formali*/faithful/statement". No thread contains a review of the formal-conjectures statement. #655 carries the site flag "ambiguous statement" (set by Bloom, 19 Jan 2026) [VERIFIED in the yaml comments field and the thread]. #604's yaml comment reads "pinned distance problem".
- [LEAD] The broader "AI Contributions" threads (632 and 95 posts) were not read.

### 1.6 Bottom line (the question was not already answered)
- [VERIFIED] No human review of these Lean statements was found in any source reachable by the designer. [LEAD] That is a negative search result, not a proof of absence.
- [VERIFIED] Machine (AI) statement audits exist for 58 of the 63, and several reviewers have already found real statement or linkage defects in other formal-conjectures entries. So the pilot cannot claim to be first. Its added value, if any, is (a) blind-duplicated, calibrated verdicts with a reproducible rubric, (b) a separate check that the linked proof proves the formal-conjectures statement (linkage), which several reported cases show is the weak point, and (c) an outside comparator for the AI audits.

## 2. Pinned sources [VERIFIED unless noted]

| Source | Pin |
|---|---|
| teorth/erdosproblems, data/problems.yaml | commit 9cbf9de74a6246129350cfd18f1b6460da175f73 (2026-12-14T21:37:19Z, the last commit touching the file). Repository HEAD at pin time: be615b2ad137a9cabfe5ec898df7cb89ebca1c98 (2026-12-14T21:37:49Z, derived fields only; the yaml blob is identical at both). git blob id of the file: 73c977caa44095aa9d0347e6f32816e149fc81ea; 509,562 bytes; sha256 bc907b6863fba38d9ec5c1660f9e938c6fbc88fc1e536ee78276751fbde7997a. The scout's scratch copy has the same blob id (checked with git hash-object). |
| google-deepmind/formal-conjectures | commit 4e127f6ac19a4dab364af1e8d6cb43a23d47067a (main, 2026-12-14T20:58:43Z). Statements: FormalConjectures/ErdosProblems/N.lean at that commit. |
| Linked Lean proofs | the full 40-hex commit inside each problem's formal_status.url (table in s4). |
| Page text | erdosproblems.com/N, fetched 2026-12-14 ~4 PM CT; the text inside the problem-statement block and the "additional text" block was snapshotted locally (not committed). Statement sha256 in s4. Pages can change; the hash is the pin (SPEC s1.4). |

Counts at the pin [VERIFIED by running select_sample.py]: 1,221 problems; 63 with status exactly "open (Lean)"; 506 with any "(Lean)" status. Other Lean-bearing statuses ("proved (Lean)" 260, "disproved (Lean)" 113, "solved (Lean)" 66, and 4 more) are out of scope for the pilot (the maintainers use them for digested and undigested results alike, see #346).

## 3. Eligibility and the sample [DESIGN; outputs VERIFIED]

Eligible = status.state is exactly "open (Lean)" AND formal_status.url is a GitHub blob or tree URL with a full 40-hex commit AND that URL returns HTTP 200 AND FormalConjectures/ErdosProblems/N.lean exists at the pinned formal-conjectures commit AND it declares a main theorem named erdos_N or erdos_N.parts.* (the variants.* declarations are out of scope).
- 63 candidates. 40 eligible. 23 excluded, all by the first rule: 20 link to a Palomar registry entry (the entry pages need JavaScript; one was opened and shows no source text; no pinned source was found), 1 links to a Zenodo record (HTTP 403 from this box), 2 link to un-pinned GitHub repository addresses (#1112 returns 404; #1220 is a bare repository link with no commit). [VERIFIED] Excluded IDs: 111, 156, 173, 252, 408, 524, 566, 569, 573, 620, 624, 643, 670, 725, 817, 881, 995, 1033, 1112, 1132, 1139, 1182, 1220.
- Consequence [VERIFIED count, SPECULATION on effect]: the pilot population is 40 of 63 problems (63.5%); it says nothing about the 23 excluded, which are 36.5% of the list and are mostly the newest Palomar-registered entries.
- Eligible IDs (40): 3, 130, 138, 172, 181, 184, 254, 260, 267, 289, 306, 341, 371, 390, 394, 424, 431, 486, 489, 520, 521, 522, 550, 604, 655, 689, 769, 796, 821, 824, 836, 952, 968, 970, 973, 1054, 1097, 1150, 1188, 1212.
- Rule: rank each eligible ID i by sha256 of the ASCII string "20261214:i" (lowercase hex, ascending); the sample is the 10 lowest ranks. No stratification (the prize problems #3, #138, #604 are 3 of 63; a stratified draw would over-represent the prize problems in the sample and would need weights). Seed: 20261214. The implementation is select_sample.py (sha256 below), which also checks the pins.
- SAMPLE (10), ascending ID [VERIFIED, reproduced by select_sample.py]: 172, 254, 394, 520, 550, 604, 655, 689, 769, 1150.
- Rank order of the draw (for later fixed-order choices): 520, 655, 172, 604, 550, 1150, 394, 689, 254, 769 | next: 973, 184, 130, 821, 371, 424, 1054, 970, 486, 952.
- [VERIFIED] Prize problems in the sample: #604 ($500). Problem #3 (the $5000 one) was eligible and was not drawn. The pilot therefore does not touch the best-known case. That is a consequence of the rule and is not corrected.

## 4. The sample, with links and pins [VERIFIED]

All Lean links point at a full commit. FC = formal-conjectures statement file at the pin; LINK = linked Lean file at its own commit. Hashes are of raw bytes.

| ID | page / prize / last-edited shown | main declaration(s) | linked Lean (hosting repo) | page-statement sha256 | FC file sha256 | LINK file sha256 |
|---|---|---|---|---|---|---|
| [172](https://www.erdosproblems.com/172) | prize no; edited 16 October 2026 | erdos_172 | [cadamcat/hindman-sums-products-lean4@3064cac5f9](https://github.com/cadamcat/hindman-sums-products-lean4/blob/3064cac5f9133a968482886ab1c7a1d69c16207f/audit/Erdos172.lean#L18) | ed818dabc4aa118e14ee1b849616a02f66488fce75156e6966f569c73171ce90 | 4b6cc6e3831efd110aef1060c90ff80634a719234fdef5bac3fd9815796a62b7 | 295e06970bf95d37297d3ca1989b8377b0e30d95860c17c7d9924dd6a2da1272 |
| [254](https://www.erdosproblems.com/254) | prize no; edited 12 December 2026 | erdos_254 | [williamjblair/lean-proofs@4f915a3234](https://github.com/williamjblair/lean-proofs/blob/4f915a323443bfb1709a6805a013812016dca88a/starfleet/erdos-254/Research/Basic.lean) | 843f76526aa9ceb0a5afe4e95411f9ff43dbb10ddbb109ee880d0c77de722689 | a3899e51dd0e9755812f451c08e06fdb64001839c2bc0c9ff8ebdb03d6f36650 | 9afa4ffd07a3a83454d5dfa931838ac966c8b603dce885b09eb5fe9482399e8b |
| [394](https://www.erdosproblems.com/394) | prize no; edited 12 December 2026 | erdos_394.parts.i, erdos_394.parts.ii | [williamjblair/lean-proofs@4f915a3234](https://github.com/williamjblair/lean-proofs/blob/4f915a323443bfb1709a6805a013812016dca88a/starfleet/erdos-394/Research/FirstQuestion.lean) | 477e2c98f587ca09fa567af7eb7f671153667b169cafb61bdda2ca6e11b09dbb | a97ef5f128a81e3e55f39a367bcff2f0c7fcbbb22f7418f085bf675815a6a0c7 | 9f11eac422d113c4aa87626e3f3dff7157531486ee6b268738fa2d94d9f3777e |
| [520](https://www.erdosproblems.com/520) | prize no; edited 13 December 2026 | erdos_520 | [plby/lean-proofs@8822f7ddef](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos520.lean#L24) | 602a9384c755269747dd916be0401233af075a8d302b50beff1541d290bb449b | 0fd2f91761d0141b22d829773ad3a6430bbd6831259b4894ee3b8603ad1ec152 | f0637fdad1c9ecef78ed46aad2eb69a2090db97fe52c373bc59703e55081017b |
| [550](https://www.erdosproblems.com/550) | prize no; edited n/a (not shown) | erdos_550 | [ericlisg/erdos550-lean@6624ede708](https://github.com/ericlisg/erdos550-lean/blob/6624ede70821f095eaee49865448af4e4f8c421c/RequestProject/Main.lean) | fb37c6311916a5c70b641e3d6cfdff70119a67139dbc1ecddc23dcc1947a995c | b625e717cdc5e4a7843e5e7437efd5c520a12d93a9f3a89da65bef167e24e52a | 563030b3e57455da48ab5b3f330cbb982dd1ede3bd0de432b961ebb78e9b3f0d |
| [604](https://www.erdosproblems.com/604) | prize $500; edited 23 March 2026; yaml comment "pinned distance problem" | erdos_604 | [MendozaLab/erdos-experiments@09f72c57ed](https://github.com/MendozaLab/erdos-experiments/blob/09f72c57ed2d98906b9cf03bff2091f6fe73807f/proofs/erdos604/Erdos604Proof/ExternalApplication.lean#L17) | 0a4b0ea75a93229a681dfd43217f85b96c42761129692c12d2f920ea711ef785 | 672fba034afaaa3a9af4f66cf5c9f3180f597a805e9fc75654f83f5d769dce8e | 50792ee4f31f743419e988f8e3ecb3d067568b744b5130e56341a2bc377bf68e |
| [655](https://www.erdosproblems.com/655) | prize no; edited n/a (not shown); yaml comment "ambiguous statement" | erdos_655 | [AlperTheKing/formal-conjectures@4aaaf544b6](https://github.com/AlperTheKing/formal-conjectures/blob/4aaaf544b6ed0ef22580787a8d8a19e85dc49556/FormalConjectures/ErdosProblems/655.lean) | d9ed60255e616940ef35e57a1ff899c7933c51c7246cc3c285bd87de377e1194 | 70b38690200b3deb9546e8428f1cd0626f51736a5412bf6a970d21b27b200721 | a1a879ef83001c8d578b209f9ace058d2109d51c7cc4c06a5576053dde082c3e |
| [689](https://www.erdosproblems.com/689) | prize no; edited 08 April 2026 | erdos_689 | [linrock/math-proofs@54f272582d](https://github.com/linrock/math-proofs/blob/54f272582dd71321ab9d458663d675edd3d0a463/erdos-689/Solution.lean#L18) | 07647ac5a91d7c826a6a704863f3cff095923e8211446bea91ec30199f069f25 | a376b5e60e060adc83253b39c1e4aa6ab2555d12c835cd5710088d8afc8ac74d | 4b82c5fd28949378fcf26fd7b6aea4ecdac0564d4ba4a8e8cc0bf0e72e7c929d |
| [769](https://www.erdosproblems.com/769) | prize no; edited 01 October 2025 | erdos_769 | [williamjblair/lean-proofs@4f915a3234](https://github.com/williamjblair/lean-proofs/blob/4f915a323443bfb1709a6805a013812016dca88a/starfleet/erdos-769/Research/Solution.lean) | f785ce2cbe128efff76f5678cd5cd5f13c20acd03ce461acf8c4c7f9c4d1a03d | 0ba7ba6dd738091685882da61317fdf066c7dc322481e9ba02803da89c9a013d | 977fc2fa5e476ed113e7bf48e26f5d4fa40b2249280f5705956681b6c90bf6e3 |
| [1150](https://www.erdosproblems.com/1150) | prize no; edited 23 January 2026 | erdos_1150 | [openai/math@adc7f1241b](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Analysis/Littlewood/Main.lean#L187) | 4f695fe8411e2bbe7069d093f50d5eee2572723a16a25daa525fa8a007ed2da1 | e76f8056eb01fe25e1cf79975650e6bb50438d1e1f533a9614212b9f93410e2b | 7c7d54dd82a881bf5df78d9ea15973142066a60135031ad47b8d37d7fb5ebe96 |

Notes [VERIFIED]: #655's link is a fork of formal-conjectures (AlperTheKing), so its "proof" file is a copy of the FC file; #550, #172 and #604 link small standalone repositories; #1150's link is in OpenAI's openai/math (the audit in s1.1 excludes it). #394 has two main declarations (parts i and ii); its item verdict combines both (s5.4).

## 5. Hypotheses, questions and verdict rules [DESIGN]

Unit of analysis: a problem (10 units). Reference text: the problem statement block on the erdosproblems.com page, read together with the page's additional-text block, as snapshotted at the pin. Not the formal-conjectures docstring (it is a copy and can itself be wrong), not cited papers, not the forum.

### 5.1 Primary question (Stage 1), per problem
Does the formal-conjectures Lean statement F (the main declarations erdos_N, or erdos_N.parts.*, at the pin, with its definitions) faithfully formalize the problem as stated on the page at the pin?
Auditors fill the checklist C1–C12 (definitions in SPEC s3). A checklist line is mandatory for every item; "no discrepancy" needs a one-line reason, not a tick.

Checklist headings (full text in SPEC):
- C1 quantifiers and their order (including the placement of the answer parameter and of fixed parameters such as k, r, c).
- C2 domain and typing: ℕ vs ℤ vs ℝ vs ℚ vs Fin; whether 0 or 1 is the first index; Finset.range vs Finset.Icc; casts; sets vs finsets vs multisets; Nat/Set cardinality choices.
- C3 strict vs non-strict inequalities, and ≤ vs <, including boundary values (n = 0, 1, 2; k = 0).
- C4 asymptotic notation (o, O, Θ, ~, ≪, ≫, limsup, liminf, "for some constant c") and how each is encoded; the direction of ≪ and ≫.
- C5 "infinitely many" vs "all sufficiently large" vs "for all", i.e. ∃ᶠ vs ∀ᶠ vs ∀; limsup vs liminf.
- C6 trivially true, vacuous, weaker or stronger than the page (the Lean statement implies the page statement, or the reverse, or neither).
- C7 the answer slot and direction: answer(sorry), a filled-in literal, an answer that is copied from the target by rfl, answer arity, and whether yes/no matches the way the page poses the question.
- C8 Mathlib junk values and partial functions: x/0 = 0, ℕ subtraction truncating, ℕ division flooring, Real.log 0, Real.sqrt of a negative, limsup/sSup/iSup/sInf on unbounded real sets, tsum of a non-summable family, sums over infinite types, Nat.card or Set.ncard of an infinite set being 0, Finset.sum over an empty set.
- C9 missing or extra hypotheses and degenerate parameter values (a missing 0 < a i, a missing k ≥ 3, an unused hypothesis, a shadowed binder).
- C10 faithfulness of custom definitions (bodies of every def and abbrev that the main statement unfolds to).
- C11 completeness: all parts or questions of the page are covered, or a missing part is stated.
- C12 universe, instance and implicit-argument issues that change meaning (for example a statement over all Fintype V in every universe, a default measure or volume argument).

Verdicts per problem (and per declaration, combined by s5.4):
- FAITHFUL: C1–C12 each has a reason, and the auditor wrote a round-trip paragraph (the Lean statement re-read as English, then compared sentence by sentence with the page) with no material discrepancy.
- UNFAITHFUL: at least one MATERIAL discrepancy, class in {STRONGER, WEAKER, INCOMPARABLE, TRIVIAL, VACUOUS, WRONG-DIRECTION, OTHER}, with the Lean line(s) and a witness. A discrepancy is MATERIAL iff there is a concrete witness: either an instance (a set, a sequence, a value of a parameter) that satisfies one statement and not the other, or a short derivation (at most 15 lines) that the Lean statement is provable or refutable by a degenerate choice (empty set, zero, junk value, self-answer by rfl). Purely cosmetic or provably equivalent differences are not material and go in a notes field.
- UNCLEAR: the page text itself is ambiguous. Requires two or more explicit readings R1, R2 of the page, each reasonable, that differ in truth conditions (shown with a witness instance), AND the Lean statement matches at least one reading but not all. Tie-breakers, applied in this order: the page's additional-text block, the site definitions page, the yaml "comments" field. If a tie-breaker selects one reading, the verdict is decided under that reading. If the Lean statement matches NO reasonable reading the verdict is UNFAITHFUL, not UNCLEAR.
- Page-as-stated rule: an unwritten convention is accepted only if the page text or the site's own definitions say it. Otherwise it is a discrepancy of class OTHER (counted UNFAITHFUL only if a witness exists; with no witness it is recorded as a note and the verdict is FAITHFUL).

### 5.2 Secondary question A, per problem (Stage 2, linkage) — [DESIGN]
Does the theorem T proved at the linked anchor (or the file's final main theorem if the link has no line anchor) prove F? Verdicts: LINK-IDENTICAL (same up to names and namespaces), LINK-IMPLIES (T implies F by a derivation of at most one page; T may be stronger), LINK-GAP (T does not imply F, or the implication is not shown within one page, or T answers a different question), LINK-UNLOCATABLE. Plus a mechanical static scan by the coordinator of the linked file for sorry, axiom, native_decide, opaque, unsafe, implemented_by, extern (SPEC s6). Reported, not used in H1.
Why this exists: [VERIFIED] issues #7519 and #7642 show linked proofs whose statement differs from erdos_N; a faithful F proven by nobody would still leave a problem "open (Lean)" for the wrong reason.

### 5.3 Secondary question B, per problem (does the proof build?) — OPTIONAL, ≤ 3 problems
[DESIGN] Not required for any verdict. Specified in SPEC s7: at most 3 problems, in the fixed rank order of s3 restricted to LINK-IDENTICAL or LINK-IMPLIES items; at most 90 minutes of wall time and 12 GB of new disk per problem, 6 hours and 30 GB in total (the box shows 61 GB free [VERIFIED]); outcome BUILDS-STANDARD-AXIOMS (exit 0, no sorry, #print axioms limited to propext, Classical.choice, Quot.sound), BUILDS-OTHER-AXIOMS (names the extra axioms, e.g. Lean.ofReduceBool from native_decide), FAILS, or NOT-ATTEMPTED (no matching toolchain obtainable, budget reached, or the box owner has not approved installing the Lean toolchain; [VERIFIED] no Lean or lake is installed now). A build result never changes a Stage-1 verdict.

### 5.4 Combining declarations
An item with several main declarations (only #394: parts i and ii) is FAITHFUL iff every declaration is FAITHFUL; UNFAITHFUL if any is UNFAITHFUL; otherwise UNCLEAR. The per-declaration verdicts are reported as well.

## 6. Auditors, blinding and reconciliation [DESIGN]

- Two blind duplicate auditors, A and B: independent agents that never see each other's work, in separate working folders, each with the same packet content (in a different, coordinator-randomised order and with different item codes).
- Packet (Stage 1): for each item, the page statement and additional text, and the formal-conjectures declarations with their definitions, stripped by SPEC s2.3 of anything that reveals a proof, the "solved" status, a link, an issue number or an audit. Nothing else.
- Barred sources for auditors [DESIGN]: formal-conjectures issues, PRs and the AI review repository, the teorth repository's issues, the erdosproblems forum, Palomar, any source file of formal-conjectures other than the packet (a diff against the original would expose the plants), any proof or paper of the problem, any other auditor or earlier verdict file of this project. Allowed: Mathlib documentation and the packet's cheat sheet (SPEC Appendix B), plain mathematics, and their own scripts for small instance searches.
- No Lean toolchain is used in Stage 1 (none is installed; reading is the method). Per-item cap: 40 minutes of agent time.
- Reconciliation (per item; SPEC s5 has the full algorithm):
  1. A and B agree on the verdict class (FAITHFUL, UNFAITHFUL or UNCLEAR): the verdict stands at trust L2. For UNFAITHFUL the two discrepancy classes and Lean lines must also name the same clause; if they name different valid clauses, the verdict stands and both clauses are recorded.
  2. They disagree: a third blind auditor C audits the item from scratch (not told what A or B said, and not told which items were in dispute: C's packet contains the disputed items plus the same calibration items). Two of three agreeing gives L2. All three different: UNRESOLVED (counts as not FAITHFUL; reported with all three verdicts).
  3. Witness check: any UNFAITHFUL verdict carries a witness. The coordinator verifies witnesses mechanically by reading, within 30 minutes. A VALID witness makes the item UNFAITHFUL at no more than L1 even if two auditors voted FAITHFUL (a verified witness cannot be outvoted). It reaches L2 only if a second blind auditor independently reports a discrepancy of the same class on the same clause. The FAITHFUL votes that it overrides are recorded as misses in the auditor's record (live-data misses, reported next to the planted-error catch rate). An INVALID witness is recorded as a false alarm of that auditor; that auditor's vote on that item is treated as "no verdict" and the item goes to C.
  4. A and B with a missing or malformed verdict file for an item: no verdict, the item is "not completed" and counts as nothing (Art. 3).
- The coordinator does not audit. Its own checks are labelled "mechanical" and never counted as a blind attestation.

## 7. Calibration (planted errors) [DESIGN]

Each of A and B receives, besides the 10 real items, 3 planted mis-formalised items and 2 clean control items (15 items). The same 5 calibration items go to both auditors (and to C), in a different order. The key (which items, which mutation, where) is held only in the coordinator's task notes until A and B (and C, if run) have finished; it is written to KEY.md only after scoring. Nothing about plants is written to disk before then: the plants' packets necessarily exist, but nothing that marks them as plants.
- Sources: the next non-sample IDs in the rank order of s3 (973, 184, 130, 821, 371, 424, ...). The first three whose statement admits the assigned mutation type become the plants, in the order A, B, C below; the next two become the controls. Skips are recorded with the reason.
- Types (one each):
  - P-A "surface" mutation: change one of: strict ↔ non-strict, the start index (0/1), a bound k ≥ 3 → k ≥ 2, ∀ᶠ ↔ ∃ᶠ, ≤ ↔ <, ℕ ↔ ℤ for a variable.
  - P-B "degenerate or junk-value" mutation: delete a positivity or non-emptiness hypothesis so that the statement becomes vacuous or trivially provable through a Mathlib junk value or an empty case; or move an outer quantifier so that it scopes over the implication (the known vacuity pattern); or make the answer a self-answer.
  - P-C "direction or notation" mutation: swap ≪ and ≫ or the two sides of an inequality; flip an answer(True) ↔ answer(False) literal in a way that contradicts the page; change = O to = o, or ~ to =O.
- Constraints: (i) each plant must be detectable from the packet alone, with a witness, (ii) rule Q-08: nothing else in the packet (a docstring, a comment, the page text) may contradict the planted error, so the mutation is applied consistently to docstrings or the docstring text of that clause is removed, (iii) the page text of a plant is the true page text of that problem, (iv) mutations are single-clause and are not in a decorative part of the file.
- Controls: the true formal-conjectures statement of a non-sample problem, rewritten by an equivalence-preserving edit (alpha-renaming, reordering hypotheses, 0 < n ↔ 1 ≤ n, ∃ N, ∀ n ≥ N ↔ ∀ᶠ). Ground truth for a control is the coordinator's own reading (a lead, not a verified label). An UNFAITHFUL verdict on a control is reviewed by the coordinator: if the witness is valid for the ORIGINAL statement too, the control is voided (it exposed a real defect: reported, not counted as a false alarm); otherwise it is a false alarm.
- Scoring per auditor: caught = verdict UNFAITHFUL on the plant AND the named clause or Lean line is the mutated one (or a clause that carries the same discrepancy; the coordinator judges and records the reason). UNFAITHFUL for another reason: "caught for the wrong reason", reported separately, not counted as caught. Missed = FAITHFUL or UNCLEAR. Report caught/3 and false alarms/(valid controls), each with an exact Clopper-Pearson 95% interval; the interval for 3/3 is [0.292, 1.000] [VERIFIED computation], so calibration with three plants can rule out only a very poor auditor. It is not pooled with calib5-7 results (different tasks).
- Consequences (Constitution Art. 6): an auditor who misses a plant has ALL of its FAITHFUL votes for this pilot downgraded to "not counted" and the affected items are re-audited by C. An auditor who catches fewer than 2 of 3 plants has its whole batch voided. If both A and B are voided the pilot is STOPPED and no headline is reported.
- Reporting: planted-error catch rate, false-alarm rate, wrong-reason catches, and the number of live-data misses (the witness override of s6) are reported in the same table as the headline.

## 8. Headline metrics [DESIGN]

- H1 (primary headline): p_F = (number of items reconciled FAITHFUL at L2) / 10, with the exact two-sided 95% Clopper-Pearson interval (SPEC s8 has the function). The denominator is always 10. Items that are UNRESOLVED, not completed, UNCLEAR or UNFAITHFUL are not in the numerator. The counts of FAITHFUL, UNFAITHFUL, UNCLEAR, UNRESOLVED and not completed are reported with it. Reference intervals for the denominator 10 [VERIFIED computation]: k=0: [0.000, 0.309]; 1: [0.003, 0.445]; 2: [0.025, 0.556]; 3: [0.067, 0.653]; 4: [0.122, 0.738]; 5: [0.187, 0.813]; 6: [0.262, 0.878]; 7: [0.348, 0.933]; 8: [0.444, 0.975]; 9: [0.555, 0.998]; 10: [0.692, 1.000].
- H1b (reported with H1): UNFAITHFUL at L2 or L1 (witness-verified) count, with its interval. If an UNFAITHFUL verdict exists, its witness is described in the coordinator's private memo (s10), not on a public surface.
- H2 (lead): chain-intact = items reconciled FAITHFUL at L2 AND with a Stage-2 verdict LINK-IDENTICAL or LINK-IMPLIES at L2, over 10.
- The interval ignores that the draw is 10 of 40 without replacement (finite-population correction) and ignores the 23 excluded problems. It is therefore wider than a finite-population interval for the 40, and it does not apply to the 23. [VERIFIED statement about the method]
- NOT POWERED: 10 problems cannot support a claim about the population of 63 or of 40. Any statement of the form "x% of the Lean statements are faithful" is a lead about this sample. The pilot's purpose is to test the rubric, the blindness protocol and the audit effort, and to produce a decision about scaling (s8.1). The headline is never presented as a population estimate.

### 8.1 Decision about scaling (a recommendation, not a result)
Recommend scaling to all 40 eligible problems (a new preregistration) iff: calibration valid (each of A and B caught at least 2 of 3 plants and A and B together raised at most 1 valid false alarm on the controls), AND at least 7 of 10 items reached a reconciled L2 verdict (FAITHFUL, UNFAITHFUL or UNCLEAR). Otherwise: revise the rubric first, and say what failed. Either way the recommendation is a lead.

## 9. Outside-claim rules [DESIGN]

- Counted separately: every verdict about someone else's statement is an OUTSIDE audit result. Ledger records carry the prefix "OUTSIDE-AUDIT" in the statement and `outside_audit:true` in the evidence object. They are counted in a separate line "outside fidelity attestations at L2" and NEVER added to the internal count of confirmed blind-duplicated claims. A planted-error batch of this pilot is internal (calibration) and is counted separately from both.
- What a verdict says: "under the pinned page text and the pinned formal-conjectures file, under this rubric, two blind auditors (A, B) judged the statement of erdos_N faithful / unfaithful". It never says the linked proof is correct, that the problem is solved, or that anyone made a mistake. FAITHFUL is a statement about a formalization, not about the truth of a theorem (Art. 10).
- Public surfaces are off limits to the pilot: no comment, issue, PR, review or reaction on teorth/erdosproblems, google-deepmind/formal-conjectures, BoltonBailey/formal-conjectures-ai-review, any linked Lean repository, the erdosproblems forum, or Zenodo, and no message to any author, maintainer or Thomas Bloom. [Rudy's standing rule]
- A reconciled UNFAITHFUL or LINK-GAP finding goes first to Rudy in a private memo (problem, Lean lines, witness in the coordinator's own words, the audit trail). Reporting it publicly needs Rudy's explicit approval naming the destination and the text. Duplicates of an existing public report are noted as such (the BoltonBailey audits and formal-conjectures issues are read by the coordinator only after scoring).
- Repo hygiene [Rudy's standing rule]: only these may be pushed to the Ring repository: PREREG.md, SPEC.md, select_sample.py, the verdict JSON files of the auditors (own work), the reconciliation file, the scoring file, KEY.md (after scoring), the ledger lines and the report. NEVER: problems.yaml, formal-conjectures files, page snapshots or text of problems beyond a short identifying phrase of at most 25 words, linked Lean files, issue dumps, the work/ folder or any virtual environment. A .gitignore in this folder lists work/. No unreconciled result is pushed.
- The comparator: after both auditors and the reconciliation are sealed, the coordinator may read the BoltonBailey audits and the formal-conjectures issues for the 10 problems and report agreement or disagreement as a LEAD in a separate table, with the exact count of items compared.

## 10. Stated beliefs before running (all [SPECULATION]; scored afterwards; none enters a rule)

- Both A and B complete all 15 Stage-1 items: 90%.
- Each of A and B catches 3/3 plants: 70% each; at least 2/3: 95% each. Any wrong-reason catch: 25%.
- Of 10 items: at least one reconciled UNFAITHFUL (L1 or L2): 75%; at least 3: 30%; none: 25%. At least one UNCLEAR: 50% (#655 carries the site's "ambiguous statement" flag). Median number reconciled FAITHFUL at L2: 6.
- A and B disagree on the verdict class for at least 2 of the 10 items: 50%.
- Stage 2: at least 3 of 10 are LINK-GAP or LINK-UNLOCATABLE: 40% (the openai/math link for #1150 and the fork link for #655 are the likeliest).
- The coordinator finds at least one real defect on the control or plant sources (a plant source whose original is itself unfaithful): 10%.
- The pilot satisfies the scaling criterion of s8.1: 50%.

## 11. Known risks, stated plainly

R1. The auditors are language-model agents. They can be wrong in the same direction (a shared reading of a Mathlib convention). Planted errors catch only the kinds of error the coordinator thinks of. The checklist and the cheat sheet (SPEC Appendix B) are designed to reduce that and cannot remove it.
R2. No Lean compiler is used in Stage 1. A FAITHFUL verdict from reading is not a machine-checked claim about the formal statement (a subtle elaboration issue, such as a coercion inserted at an unexpected place, could escape both readers). [SPECULATION on how often]
R3. The page text is mutable. Three sampled pages were edited on 12 or 13 December 2026 (#254, #394, #520) [VERIFIED from the "last edited" lines], so a page could change again before the audit. The hash and the local snapshot are the pin.
R4. [VERIFIED] 58 of the 63 have AI audits and several statement defects have already been reported and fixed for others. The designer expects that many obvious defects were found and patched before the pin. The pilot is a test of a method on a partly worked-over set, not a hunt in untouched territory.
R5. The population restriction (s3) leaves out 23 problems, mostly Palomar-registered.
R6. The sample is small: with 10 units the interval for any proportion is at least 0.31 wide, and 3 plants and 2 controls measure auditor quality very coarsely.
R7. Reading and judging statements about named people's work: wording must stay about statements and links, not about authors.

## 12. Files and hashes
select_sample.py (reproduces s3 and the pins), SPEC.md (procedures), this file. Their sha256 are printed by the designer in the hand-off; the hash of this file cannot be inside itself.
select_sample.py sha256: fe62f2d03c083438c606b0f9499e1834a1817457ca7ca7675d6c036c907f4143

## Clarifications (dated, appended later by the designer or coordinator; the text above is never rewritten)
(none at freeze)
