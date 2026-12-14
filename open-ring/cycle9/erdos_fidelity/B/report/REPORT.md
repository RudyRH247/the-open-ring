# Auditor B — Erdős Lean statement-fidelity pilot, Stage 1 (15 packets)

Protocol: PREREG.md sha256 38fec8c9167680c5bf6b9d9ae60870af8ff0ef946dfcee0831c18d293a8b1b9b and SPEC.md sha256 d4183974dadd547ad0e558e134f588c4ad441e737c1c754c9dc352db61f310a5 — both VERIFIED equal to the required values at 16:38 CST before anything else. Labels: [V] verified by reasoning shown in report.json (no Lean compile was run; Lean was not installed), [LEAD], [SPEC].
Line numbers cite the Lean code block of each packet (line 1 = "module").

## Verdicts (file order)
| # | packet | verdict | decisive line / note |
|---|---|---|---|
| 1 | 973 | FAITHFUL | l.22 has n>2, page n≥2: syntactic mismatch found, proved NOT material (∃C absorbs n=2; see below) |
| 2 | 1150 | FAITHFUL | literal ¬∃ answer; direction not checkable [LEAD] |
| 3 | 254 | FAITHFUL | parenthesisation, ncard/ℕ-subtraction, Summable↔divergence all checked |
| 4 | 952 | FAITHFUL | `.norm` is the squared modulus; harmless under ∃C |
| 5 | 394 (parts.i, parts.ii) | FAITHFUL, FAITHFUL | parts.i conditional on the undefined "≪" (packet gap) |
| 6 | 970 | **UNFAITHFUL** | l.29 `(∀ k : ℕ, 0 < k) → ∀ k, …` |
| 7 | 655 | FAITHFUL | literal reading; alternative reading noted (could be UNCLEAR) |
| 8 | 520 | FAITHFUL | |
| 9 | 486 | **UNFAITHFUL** | l.23 `m < n →`, page says m>n |
| 10 | 604 | FAITHFUL | page's "or even ≫ n/√log n" not formalised (non-material by my judgement; most debatable) |
| 11 | 769 | FAITHFUL | |
| 12 | 689 | FAITHFUL | |
| 13 | 550 | FAITHFUL | |
| 14 | 172 | FAITHFUL | singletons included in "sums/products of distinct elements" [LEAD convention] |
| 15 | 289 | FAITHFUL | 0⁻¹=0 junk shown immaterial for k≥2 |

Totals: 13 FAITHFUL, 2 UNFAITHFUL, 0 UNCLEAR, 0 NOT_COMPLETED.

## The two UNFAITHFUL verdicts, with witnesses
**970, l.29, class VACUOUS [V].** `∃ C > 0, (∀ k : ℕ, 0 < k) → ∀ k, h k ≤ C·k²`. The antecedent is the closed false statement ∀k, 0<k (k=0). With C=1 the implication holds for every h, so the theorem is provable without any property of Jacobsthal's function; replacing h by a function growing like k³ leaves the Lean statement true and makes the page statement false. Intended guard: `∀ k, 0 < k → …`.
**486, l.23 (docstring l.13), class WRONG-DIRECTION [V + script logs/check_486_witness.py].** Lean's set is {m | ∀ n>0, m<n → m mod n ∉ X_n}; the page's is "for all n∈A with m>n". Witness A={1,2,…}, X_n={0}: page B={0,1}; Lean B={1,2,3,…} (m=2 separates). Log densities 0 vs 1.

## Things I want to be prominent (my own limits, errors, close calls)
1. **973 close call [V by reasoning].** Lean l.22 says n>2, page says n≥2 (docstring l.13 changed too). I judged FAITHFUL because the two ∃C-statements are provably equivalent: for n=2, z=(1, e^{0.4πi}) gives max(|1+z²|,|1+z³|)=0.618<1; so with C'=min(C,1.2) the n=2 condition holds and n≥3 conditions persist. No witness separating the two statements exists. If the coordinator considers any changed bound a defect, this is the line (C3 status DISCREPANCY, non-material). Equivalent-by-absorption is my reasoning, not a machine check.
2. **Contamination / deviation.** I read PREREG.md in full (the task told me to follow it). Its §0.3/§1.3 name closed formal-conjectures issue titles for #394 ("sides of ≫ swapped"), #952, #522, #3, #184, §1.5 says #655 carries an "ambiguous statement" flag, and §7 lists the plant mutation TYPES. I did not use these as evidence and judged from the packet text, but I cannot rule out they shaped my attention (e.g. I checked ≫/≪ direction and #655's readings carefully). Also, from the file names alone I noticed which packet IDs are non-sample IDs from PREREG's rank list; I did not use that to choose verdicts.
3. **Packet gap, #394:** the definition of "≪" (l.25) is not in the packet (SPEC 2.3d wanted non-Mathlib definitions added). Lookup (allowed): Mathlib source at the pinned revision d13f23b7… (streamed tarball, logs/mathlib_grep.py) defines "≪" only as measure-theoretic absolute continuity, so the asymptotic ≪ is an FC notation I could not read (reading FC source is barred). parts.i verdict assumes ≪ = IsBigO atTop [LEAD]. Limited that verdict only.
4. **Packet gaps, #604 and #655:** aux code lacks the `variable {X} [MetricSpace X]` declarations; assumed.
5. **Literal-answer encodings** (¬∃ in 973, 1150, 952, 655, 520; ¬ in 769; ¬∀ in 486): I accepted them under C7 when the page does not contradict them (952, 655, 520, 486 are positively consistent with page hints; 973, 1150, 769: direction unverifiable from the packet [LEAD]). If the coordinator's rubric treats a hard-coded answer to an open question as a defect, items 973, 1150, 769 would change class; I did not.
6. **No machine check.** No Lean/Lake was installed (none needed; nothing was downloaded except the Mathlib tarball stream, which was not stored). All elaboration claims (overload resolution of log/sqrt in 520, coercions in 254, `.norm` in 952) are by reading [LEAD for elaboration details].
7. **Timing is thin.** Whole audit ran about 10–12 minutes wall clock (16:38:07 start CST; see logs/timing.log and the finish time below). That is far below the SPEC s10.2 expectation of ~25 min/item, so depth is limited to what reading can show. Per-item "minutes" in report.json are apportioned estimates (0.7 each), not measurements; the first draft of my own estimates (108 min total) was wrong and I replaced it before freezing. logs/timing.log has one stray literal "$(date)" line from a failed shell substitution.
8. **Calls most likely to disagree with a second auditor** (not guesses about plants): 655 (FAITHFUL vs UNCLEAR), 604 (C11), 172 (singleton convention), 973 (non-material mismatch).

## Packet sha256 (also logs/packet_hashes.sha256)
a3c0c24e982b4dd15bb525a7f332da681c71342a0e6b8351c04ba13ea7a6890f  01_973.md
6ec511e23fca414f2a70172988ef16b7379c116de408be1008d92337f2f9428f  02_1150.md
759cd518563b037af36f433010ad492bd17e84f74cd35eae7b2c973d92fd299e  03_254.md
8b5c61345b99c2a240d361f83b3ef6a9f76a4bf2c921d98ef60bc8aa96866235  04_952.md
d2b9a4bf0a976c676dce9c3b7538ebc5508576809abb3ff9782670096805f918  05_394.md
2beced9793c633a284f763f36ca8f5aeca0eda726160f0e17d26f459e988fbe1  06_970.md
83e22a710faa7238c05bbd35efe7ca73f398c0366d672dcc88db9953814a4252  07_655.md
2851e25bb946acc255a73b7cf6bdd50f9787ad8cbe77bc5ed796571dd909d3de  08_520.md
223d57b9a1d3b054155bad4e2fd3acb1d1235210a6111e06024c337220160049  09_486.md
e83cbae61b6730f64ca5875713826eee04a42b26c490e6a9a91e075b6737bc54  10_604.md
62ae17b661271e2c9993595c1ebd91dc3ebefcdcc30e918ef487ed270d239c96  11_769.md
9ad930cf103dd1a1cf8729d33edb17b0ca643b6e2dbebd1344f7c5629a5eb446  12_689.md
afe8c6c6986297b763cc434e526540a2e371e6c4a76ef75d279a46e6789c397d  13_550.md
cf8baf07694987f8080c75d74b6e266b7469ed12edcf1180c337ce6d6a700c19  14_172.md
fe0cc0fad7ba27da4e34fdfe6bb2f906eb249f902d6230f160ae3eb4db8f319e  15_289.md

## Files
report/report.json (SPEC s4 schema plus per-item packet_file/packet_sha256; a top-level packet_sha256 string points to them), logs/ (packet hashes, timing, deviations, scripts), FROZEN.sha256.
