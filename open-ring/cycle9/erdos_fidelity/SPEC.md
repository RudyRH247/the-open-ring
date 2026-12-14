# Erdős "open (Lean)" statement-fidelity pilot — SPEC (normative procedures)

Companion of PREREG.md (same folder). PREREG governs hypotheses and decisions; this file governs procedures. Written 2026-12-14 by the pilot designer. Labels: [VERIFIED] [DESIGN] [LEAD] [SPECULATION] as in PREREG.
Roles: COORDINATOR (the agent that runs the pilot; builds packets, holds the key, reconciles, scores; never audits), AUDITORS A and B (blind duplicates), C (third auditor, only if needed), DESIGNER (author of these files; not an auditor).

## 0. Ground rules
0.1 Nothing in this folder is pushed until the coordinator pushes PREREG.md, SPEC.md and select_sample.py (preregistration gate). No auditor starts before that push.
0.2 Third-party data is never committed (PREREG s9). Working folder: cycle9/erdos_fidelity/work/ (gitignored via the .gitignore the coordinator creates: the line "work/" suffices; create it before any git add). Nothing under /workspace/open-ring/cycle9/scouting/scratch/ is committed either.
0.3 Never delete files without Rudy's explicit yes (this includes Lean build trees from s7: they stay until Rudy approves a cleanup).
0.4 No GitHub write of any kind to anyone else's repository, no forum post, no message to authors (PREREG s9).
0.5 Compute: Stage 1 and Stage 2 need no CPU beyond reading and short Python scripts. The optional build (s7) is the only heavy step.

## 1. Pins and retrieval
1.1 Pins (PREREG s2): teorth/erdosproblems 9cbf9de74a6246129350cfd18f1b6460da175f73 for data/problems.yaml (git blob 73c977caa44095aa9d0347e6f32816e149fc81ea); google-deepmind/formal-conjectures 4e127f6ac19a4dab364af1e8d6cb43a23d47067a; each linked Lean file at the 40-hex commit inside its URL.
1.2 Reproduce eligibility, the draw and the file hashes:
    python3 -m venv work/venv && work/venv/bin/pip install pyyaml
    work/venv/bin/python select_sample.py --out work/pins
  It asserts the yaml blob id, writes work/pins/selection.json, and prints the eligible list, the rank order and the 10 sample IDs. Expected sample: 172 254 394 520 550 604 655 689 769 1150. If the printed sample differs, STOP and report both lists (do not re-draw). Expected hashes: PREREG s4 (a hash mismatch for a linked file or an FC file is also a STOP: the pin moved).
1.3 Eligibility, as code (select_sample.py): status.state == "open (Lean)"; formal_status.url matches ^https://github.com/OWNER/REPO/(blob|tree)/<40 hex>/PATH; HTTP 200 for the raw file (blob) or the tree API (tree); the FC file exists; it contains a line "theorem erdos_N" or "theorem erdos_N.parts.X" (lemma also accepted; ".variants.*" is not a main declaration).
1.4 Page snapshot. For each real or calibration item fetch https://www.erdosproblems.com/N (User-Agent set), keep the HTML in work/snap/page_N.html, extract the statement as the text of the first <div id="content"> ... </div> and the additional text as the <div class="problem-additional-text"> block (up to the problem-info block), and the "This page was last edited" date. Pin = sha256 of the extracted statement text (PREREG s4 lists them for the 10 real items). If at packet-build time the statement hash of a REAL item differs from PREREG s4, the coordinator records both values in a dated clarification (PREREG, bottom), uses the new text, and continues; after the first auditor starts no re-pin is allowed.
1.5 The sample pages' snapshots were taken 2026-12-14, about 4 PM CT, by the designer, in work/snap/ (local only).

## 2. Stage 1 packets
2.1 Items: the 10 real items, 3 plants, 2 controls (PREREG s7). Same item set for A and B. Item order: ascending sha256 of the string "ORDER:" + auditor letter + ":" + N, N being the problem number shown in the item. The coordinator does not choose or edit the order after the hash.
2.2 Each item's packet has exactly these parts, in this order: (i) the page statement; (ii) the page additional text (plain text with TeX kept); (iii) the Lean text defined in 2.3; (iv) the questions: the checklist form (s3) and the output schema (s4). The packet states: "Judge only whether the Lean text says what the statement says, with the additional text as context. Do not judge whether the problem is solved."
2.3 Lean text for an item (REAL, PLANT and CONTROL are treated identically):
   a. Start from FormalConjectures/ErdosProblems/N.lean at the formal-conjectures pin (for PLANT and CONTROL: the same file for the source problem, after the mutation of s6).
   b. Delete the licence header and the module docstring references list; keep the problem-text docstring of the main declaration(s) unless 2.3e removes it.
   c. In the attribute of each main declaration replace "@[category ..., AMS ...]" with "@[category research]". Delete any "formal_proof using ..." or "formal_proof ..." clause and the URL it carries. Delete every comment or docstring line that mentions a URL, an issue or PR number, a proof, "solved", "proved", "disproved", "Lean proof", Palomar, OpenAI, an AI model name, or an audit.
   d. Delete every declaration named erdos_N.variants.* (and its docstring) unless a main declaration's statement unfolds to it. Keep every def, abbrev, structure, notation and instance the main declarations use, in the same file. Add verbatim, under the heading "-- auxiliary definitions from the FC utility files", every non-Mathlib definition the statement unfolds to that lives outside this file (FormalConjectures/Util/*, FormalConjectures/ErdosProblems/*), at the pin. The auxiliary text is NOT mutated for plants or controls (the mutation must be in the main file).
   e. For PLANT: apply the mutation to the code AND to any docstring or comment line that states the mutated clause, so that nothing in the packet contradicts the mutation (rule Q-08).
   f. Add a line that gives the Mathlib revision from the FC lake-manifest at the pin, as a fact for the cheat sheet (Appendix B).
   g. Declare, in the item header only: "Erdős problem N". Nothing else about status, prize or history.
2.4 The proofs are never part of the Stage 1 packet.
2.5 Packets are files under work/packets/<auditor letter>/ (third-party text, gitignored). The coordinator records the sha256 of each packet file in work/packets/MANIFEST.sha256 BEFORE the auditors start, and appends the manifest hash to PREREG as a dated clarification.
2.6 Auditor conditions: separate working folders; no network use except the allowed sources of PREREG s6 (Mathlib documentation); no access to the other auditor's folder, to the coordinator's notes, or to the repository's earlier cycle outputs; a wall-clock cap of 40 minutes per item and 12 hours in total. Short Python scripts for instance searches are allowed and must be saved with the verdict file. An auditor that cannot finish an item writes "verdict": "NOT_COMPLETED" and why.

## 3. Checklist C1–C12 (the form)
For each Lean declaration of an item, in the verdict file, one object per code with fields {"status": "OK" | "DISCREPANCY" | "NA", "reason": "<one or two sentences that cite Lean line numbers>"}:
- C1 Quantifiers and order. List the quantifier prefix of the page statement and of the Lean statement side by side. Check where fixed parameters (k, r, c, ε) and the "answer" are bound. A ∀ moved across an → or ∃ changes meaning.
- C2 Domain and typing. Type of every variable; whether the page means positive integers, non-negative integers, integers, reals; Finset.range n (0..n−1) vs Finset.Icc 1 n; casts and where they are inserted; set, finset, multiset or list; Nat.card vs Set.ncard vs Set.encard vs ENat.card.
- C3 Strictness and boundary. For each (in)equality compare strictness; evaluate the statement at n = 0, 1, 2 and the smallest admissible parameter values.
- C4 Asymptotics. Page notation (o, O, Θ, ~, ≪, ≫, "tends to", "for some constant") against the Lean encoding (=o[atTop], =O[atTop], ~[atTop], limsup, liminf, an explicit ∃ c); the direction of ≪ and ≫; whether the encoding is eventually-vacuous when the comparison function can be eventually 0.
- C5 Infinitely often vs eventually. ∃ᶠ vs ∀ᶠ vs ∀, limsup vs liminf, "for infinitely many n" vs "for all large n".
- C6 Strength. Decide, with an argument, whether Lean ⇒ page, page ⇒ Lean, equivalent, or incomparable; look for triviality (provable with an empty set, zero, a junk value, or a self-answer) and vacuity (hypotheses unsatisfiable or satisfiable only degenerately).
- C7 Answer slot and direction. If the page asks a yes/no or a "how fast" question: where does the Lean statement put the answer (answer(sorry), a literal, a term depending on the target), is its arity right, does a literal contradict the way the page poses the question, can the theorem be closed by rfl or by unfolding the answer?
- C8 Mathlib junk values and partiality (Appendix B). Every division, subtraction in ℕ, log, sqrt, rpow, sSup/sInf/iSup/limsup, tsum, Finset.sum over a possibly infinite index, card of a possibly infinite set. State for each whether the junk value could flip the meaning.
- C9 Hypotheses. Missing positivity or non-emptiness hypotheses, k = 0 and n = 0 cases, an unused hypothesis, a shadowed or duplicated binder, a hypothesis stronger than the page.
- C10 Definitions. Read the body of every non-Mathlib def or abbrev that the main statement uses and compare it with the page's definition (the site's definitions page is allowed).
- C11 Completeness. The page may pose several questions or parts; each must be covered or its absence stated. For the multi-declaration item (#394) cover each declaration separately.
- C12 Universes, instances and defaults. Quantification over all types in all universes, default measure or volume, implicit instances, coercions to a different structure (SimpleGraph on Fin n vs on any Fintype).
Then: "roundtrip": a paragraph that restates the Lean statement in mathematical English without looking at the page, followed by a paragraph that compares it with the page statement sentence by sentence.

## 4. Verdict file (JSON, one file per auditor per stage; schema fixed)
{
 "auditor": "A",
 "stage": 1,
 "packet_sha256": "<sha256 of the packet file you were given>",
 "items": [
  {
   "problem": 172,
   "declarations": [
     {"name": "erdos_172", "verdict": "FAITHFUL | UNFAITHFUL | UNCLEAR | NOT_COMPLETED",
      "checklist": {"C1": {"status": "OK", "reason": "..."}, "...": {}, "C12": {}},
      "roundtrip": "...",
      "discrepancies": [{"code": "C3", "class": "STRONGER|WEAKER|INCOMPARABLE|TRIVIAL|VACUOUS|WRONG-DIRECTION|OTHER", "lean_lines": "12-14", "witness": "<instance or derivation; at most 15 lines>"}],
      "readings": [{"id": "R1", "text": "...", "lean_matches": true}, {"id": "R2", "text": "...", "lean_matches": false}],
      "witness_for_readings": "<instance on which R1 and R2 differ>",
      "notes": "cosmetic differences and uncertainties"}
   ],
   "item_verdict": "FAITHFUL | UNFAITHFUL | UNCLEAR | NOT_COMPLETED",
   "minutes": 0
  }
 ]
}
Rules: "discrepancies" is non-empty iff the verdict is UNFAITHFUL; "readings" has at least two entries iff UNCLEAR; the verdict word must equal what the checklist implies (a DISCREPANCY status with no material witness cannot give UNFAITHFUL and is moved to "notes"). The coordinator validates the schema; a malformed file is returned once for repair of FORM only (no change of verdict), then counts as NOT_COMPLETED.

## 5. Reconciliation algorithm (per real item, after both A and B are submitted and their sha256 recorded)
5.1 Seal: record the sha256 of A's and B's verdict files and the time before reading either in detail.
5.2 Score calibration first (s6) without looking at the real items' verdicts, then reconcile. This order is fixed.
5.3 For each real item with both item_verdict in {FAITHFUL, UNFAITHFUL, UNCLEAR}:
   (a) same class: AGREED (trust L2). UNFAITHFUL: compare the two discrepancy lists; if a code and Lean line range overlap, record "same clause"; else record "different clauses" and keep both.
   (b) different classes: DISPUTED. Go to 5.5.
   Items where either auditor wrote NOT_COMPLETED: NOT_COMPLETED (counts nothing); A or B may not retry after seeing the other.
5.4 Witness check (mechanical, coordinator, at most 30 minutes per witness): read each UNFAITHFUL witness and decide VALID or INVALID by recomputing the claimed instance or derivation against the exact Lean text of the packet. Record the decision and a one-line reason.
   - VALID witness on an AGREED-FAITHFUL item cannot occur (a witness implies UNFAITHFUL). A VALID witness from one auditor on a DISPUTED item: the item is UNFAITHFUL at trust L1 (cap) regardless of C; C's verdict can lift it to L2 only if C independently reports a discrepancy on the same clause. The FAITHFUL auditor gets a recorded live-data miss.
   - INVALID witness: the item goes to C as a dispute, and that auditor is recorded as a false alarm.
5.5 C. The coordinator starts C only when at least one item is DISPUTED or one auditor missed a plant. C's packet = the DISPUTED items + the 5 calibration items (same files as A and B received, in a new order); C is told nothing about disputes or earlier verdicts. C produces a verdict file with the same schema. Items: two of three equal verdict classes → AGREED at trust L2. All three different → UNRESOLVED.
   If an auditor missed a plant (s6.3), every item on which that auditor's FAITHFUL vote was needed for agreement is also sent to C.
5.6 Final per-item status for H1: FAITHFUL (L2) only for AGREED FAITHFUL or a 2-of-3 FAITHFUL majority that no valid witness overrides. UNFAITHFUL L2 / L1 as above. UNCLEAR (L2) needs the readings of the two agreeing auditors to differ only in wording: the coordinator records whether the two readings pairs are the same pair of truth conditions (same witness). UNRESOLVED and NOT_COMPLETED count as "not FAITHFUL" and are listed.
5.7 Output: work/... is gitignored; the committable results are reconcile.json (verdict classes, witness decisions, trust per item, in the coordinator's words, no third-party text beyond 25 words), score.json (calibration), results.md (one consolidated report with positives and negatives at equal prominence, both values wherever two exist).

## 6. Calibration protocol (plants and controls)
6.1 Selection. Take the non-sample eligible IDs in the rank order of PREREG s3: 973, 184, 130, 821, 371, 424, 1054, 970, 486, 952, and onward by rank. The first ID whose FC statement admits mutation type P-A is the P-A plant source; the next ID after it that admits P-B is the P-B plant source; the next that admits P-C is the P-C plant source (an ID that cannot host the type needed at that point is skipped and the skip is recorded). The next two IDs after the last plant source (admitting an equivalence-preserving edit) are the controls.
6.2 Mutation and control edits: PREREG s7 types. Requirements: single-clause; detectable from the packet with a witness; consistent docstrings (2.3e); the packet of a plant or control otherwise has the same form as a real item (2.3 a–g). The coordinator verifies, by an independent re-read the same day, that the mutation really changes the truth conditions (writes the witness privately) and that a control edit is equivalence-preserving.
6.3 Key. The key (problem, type, clause, witness, the control edits) lives ONLY in the coordinator's task notes until A, B (and C if run) are submitted and sealed. It is written to KEY.md in this folder only after scoring, together with the original and mutated text hashes.
6.4 Scoring rule (PREREG s7): caught (named the mutated clause or one with the same discrepancy; coordinator records the reason), caught for the wrong reason, missed. Controls: false alarm / voided (witness also valid for the unmutated statement) / correctly accepted. Report per auditor and combined (combined is a lead). Intervals: Clopper–Pearson (s8).
6.5 Consequences: PREREG s7 (miss ⇒ that auditor's FAITHFUL votes are not counted and are re-audited by C; fewer than 2 of 3 plants ⇒ batch voided; both voided ⇒ STOPPED).
6.6 Plants and controls never enter H1 or the ledger's outside-audit count. They are reported as calibration (internal).

## 7. Stage 2 (linkage) and the optional build
7.1 Stage 2 starts only after the Stage-1 verdict files of A and B are submitted, their hashes recorded and the Stage-1 reconciliation (without C) is sealed. Real items only (no plants). Packet: the unstripped FC declaration F; the linked Lean file at its pin (the whole file; for #1150 the file plus, if needed, the local definitions it imports from the same repository at the same commit); the anchor line. Question: what is the main theorem T at the anchor (or the file's final main theorem), and how does T relate to F? Verdicts LINK-IDENTICAL / LINK-IMPLIES / LINK-GAP / LINK-UNLOCATABLE (PREREG s5.2) with a derivation of at most one page for LINK-IMPLIES; schema as s4 with "link_verdict", "T_statement_lines", "derivation", "notes". Blind duplicates A2, B2 may be the same agents A and B, because their Stage-1 verdicts are sealed. Reconciliation as s5 without calibration items (no plants in Stage 2: the plant files have no proofs). A Stage-2 pass is not a calibration.
7.2 Static scan (coordinator, mechanical) of each linked file for: sorry, admit, axiom, native_decide, ofReduceBool, opaque, unsafe, implemented_by, extern, #eval-dependent definitions. Report the counts per file and the lines, not as a verdict.
7.3 Optional build (PREREG s5.3). Preconditions: Rudy or the coordinator has approved installing elan on the box (none is installed now: no lean or lake on PATH, [VERIFIED]); the linked repository has a lake-manifest with a Mathlib revision the toolchain can fetch; at least 40 GB of disk is free at the start [VERIFIED: 61 GB free on 2026-12-14]. Procedure, per problem, in the fixed rank order restricted to LINK-IDENTICAL / LINK-IMPLIES, at most 3: git clone the repository at the pinned commit into cycle9/erdos_fidelity/lean_work/N/ (not named build, dist, out, target, coverage or with a leading dot, so a box replacement does not lose it; it is not committed); lake exe cache get (if available), lake build with a 90 minutes limit and a 12 GB growth limit (du before and after); then a throw-away file that imports the module and runs #print axioms <declaration> for every declaration of the linked theorem; collect all warnings containing "sorry". Outcome words: BUILDS-STANDARD-AXIOMS (exit 0, no sorry warning for the closure, axioms ⊆ {propext, Classical.choice, Quot.sound}); BUILDS-OTHER-AXIOMS (list them: Lean.ofReduceBool means native_decide; anything else); FAILS (with the first error); NOT-ATTEMPTED (reason). Also record the Lean toolchain and Mathlib revisions of the linked project and of the formal-conjectures pin (they differ in some cases: reported openai/math uses Lean 4.34.1 and formal-conjectures 4.33.1 [LEAD, quoted from issue #7519]). Total limits: 6 hours of wall time, 30 GB of disk growth; at the limit, stop and report. Nothing is deleted afterwards without Rudy's yes.
7.4 A build result is a separate line in the report, labelled by Art. 1: BUILDS-* with the command log is [verified] only as "built in this environment by the coordinator, not independently repeated" (trust L0 unless a second environment repeats it).

## 8. Statistics
8.1 Exact (Clopper–Pearson) two-sided 95% interval for k of n:
    from math import comb
    def cdf(k, n, p): return sum(comb(n, i) * p**i * (1-p)**(n-i) for i in range(k+1))
    def cp(k, n, a=0.05):
        lo = 0.0; hi = 1.0
        if k > 0:   # smallest p with P(X >= k | p) >= a/2
            l, h = 0.0, 1.0
            for _ in range(200):
                m = (l + h) / 2
                if 1 - cdf(k-1, n, m) >= a/2: h = m
                else: l = m
            lo = (l + h) / 2
        if k < n:   # largest p with P(X <= k | p) >= a/2
            l, h = 0.0, 1.0
            for _ in range(200):
                m = (l + h) / 2
                if cdf(k, n, m) > a/2: l = m
                else: h = m
            hi = (l + h) / 2
        return lo, hi
  [VERIFIED] cp(5,10) = (0.1871, 0.8129); cp(3,3) = (0.2924, 1.0); cp(2,2) = (0.1581, 1.0); cp(0,2) = (0.0, 0.8419).
8.2 Headline H1 = FAITHFUL(L2)/10 with cp; counts of the other statuses; calibration per auditor with cp; H2 (chain intact) with cp as a lead. Intervals are reported to 3 decimals. No other test is run; any extra comparison (for example with the AI audits) is exploratory and labelled lead.
8.3 Agreement: raw agreement of A and B on the verdict class over the 10 real items (a count out of 10) and over the 5 calibration items; no kappa (10 items).

## 9. Ledger and counting (python3 ledger.py add <json>; append-only; labels lead, speculation or verified)
9.1 One record per reconciled real item, statement form (fixed template, the only text allowed to name the problem):
   "OUTSIDE-AUDIT: erdos_N (formal-conjectures@4e127f6a, file ErdosProblems/N.lean) is judged <FAITHFUL|UNFAITHFUL|UNCLEAR> to the erdosproblems.com statement as snapshotted 2026-12-14 (statement sha256 <hash>) by two blind auditors under the Ring's rubric (checklist C1-C12); this does not assess the linked proof."
   evidence object: {"outside_audit": true, "pins": {...}, "packet_sha256": ..., "verdict_files_sha256": ..., "rubric": "cycle9/erdos_fidelity/SPEC.md sha256 <...>", "witness_decision": ...}; attestations: A and B, blind: true; C if run (blind: true when C audited from scratch). Trust is computed by ledger.py. Label verified only at L2 with no valid contrary witness; otherwise lead.
9.2 Separate records: the calibration result (internal, label verified at L2 if both auditors scored), the Stage-2 results (one record per item, outside, same template with "linkage"), any build result (lead unless repeated).
9.3 Counting: a separate line "outside fidelity attestations at L2" in every report. It is not added to the headline count of confirmed blind-duplicated claims. A claim never counts before reconciliation.
9.4 A correction is a new record that supersedes the old one (Art. 5).

## 10. Stop rules and budget
10.1 Stop and report if: select_sample.py output differs from PREREG s3/s4; a pin hash differs; both auditors are voided (PREREG s7); more than 4 of 10 real items end NOT_COMPLETED or UNRESOLVED (the rubric is not usable; report, do not scale); the build budget is reached.
10.2 Expected effort [SPECULATION]: about 25 minutes per item per auditor, so 6 hours of agent time per auditor for 15 items; coordinator about 3 hours; no CPU of note outside the optional build.
10.3 The coordinator reports once, after A and B (and C, Stage 2 and the optional build, if run) are sealed and reconciled. While one auditor has finished, the only allowed statement is "one finished, results sealed".

## Appendix A. File list in this folder
PREREG.md, SPEC.md, select_sample.py, .gitignore (work/). Created later: packets/MANIFEST in work/ (not committed), A/ B/ C/ verdict files (committed after the report), reconcile.json, score.json, KEY.md (after scoring), results.md.

## Appendix B. Cheat sheet given to auditors (Mathlib conventions that cause misformalisation) — verify against the Mathlib revision named in the packet
- Division by zero: x / 0 = 0 and 0⁻¹ = 0 in fields and in ℝ; for ℕ, n / 0 = 0 and n % 0 = n; ℕ division floors; for ℤ, / is floor division for a positive divisor (Int.ediv) and a / 0 = 0.
- Natural subtraction truncates: a - b = 0 when a ≤ b. A cast ((a - b : ℕ) : ℝ) is not (a : ℝ) - b. Check where the ↑ is.
- Numerals in binders: "∀ ε > 0" with ε untyped may elaborate at ℕ, not ℝ, if nothing forces the type.
- Real.log 0 = 0 and Real.log (-x) = Real.log x; Real.sqrt of a negative number is 0; for rpow, 0 ^ 0 = 1 and 0 ^ y = 0 for y ≠ 0.
- Suprema and limits in ℝ: sSup ∅ = 0, and sSup or sInf of a set that is not bounded is 0; iSup of an unbounded family is 0; limsup and liminf over ℝ unfold to sInf or sSup of a set that can be empty, so an unbounded sequence has limsup = 0 and the inequality "1 < limsup f" is false exactly for the fastest-growing f. Safer encodings use an explicit ∃ c, ∃ᶠ n, ... or work in EReal or ENNReal.
- tsum of a non-summable family is 0 (check that Summable is assumed or concluded); ∑ over a Finset sums over exactly its elements; ∑' over a subtype sums over that subtype (reciprocal sums over a set A: ∑' a : A, 1 / (a : ℝ)); an empty sum is 0, an empty product is 1.
- Cardinalities: Nat.card of an infinite type is 0; Set.ncard of an infinite set is 0; Set.encard and ENat.card give ⊤; Finset.card is a number of elements of a finite set.
- Intervals: Finset.range n = {0, ..., n-1}; Finset.Icc 1 n = {1, ..., n}; Set.Ioo, Set.Ico: check the open end; Fin n has n elements, Fin (n+1) has n+1.
- Filters: ∀ᶠ n in atTop, P n means ∃ N, ∀ n ≥ N, P n; ∃ᶠ n in atTop, P n means ∀ N, ∃ n ≥ N, P n. Using ∀ᶠ where the page says "infinitely many" is strictly stronger, and ∃ᶠ for "for all large n" is strictly weaker.
- Asymptotics: f =O[atTop] g means ∃ C, eventually ‖f n‖ ≤ C ‖g n‖ (so if g is eventually 0 then f is eventually 0); f =o[atTop] g means for every c > 0, eventually ‖f n‖ ≤ c ‖g n‖; f ~[atTop] g (IsEquivalent) means f - g =o[atTop] g. Check that ≪ is encoded in the direction the page intends (f ≪ g means f = O(g)); ≫ reverses it.
- Cardinal, ordinal and universe issues: statements quantifying over Type u or over all Fintype V; default measure or volume arguments; instance arguments that pick an unintended structure.
- Placeholders: answer(sorry) marks a place where the answer is not yet known; answer(True) or answer(False) is a literal answer. A statement whose answer slot can be filled by a term mentioning the target expression is closed by rfl and says nothing; the answer slot needs the right arity (a function of the problem's parameters when the answer depends on them).
- Unused or shadowed binders (a variable bound twice, a hypothesis that is never used) often signal a typo.
