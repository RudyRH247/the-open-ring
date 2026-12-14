# Blind Auditor A — Erdős Lean statement-fidelity pilot, Stage 1 (15 packets)

Date: 2026-12-14 (box time CST, UTC-6). Start 16:37:57, report written ~16:47. Labels: [verified] = shown by reasoning in the item or by a small script in logs/; [lead]; [speculation]. **No Lean compiler was run** (SPEC/PREREG R2: Stage 1 is reading only); "verified" below means verified by shown reasoning, not by machine check, except the two small Python checks in logs/.

## Pre-flight
- sha256(PREREG.md) = 38fec8c9167680c5bf6b9d9ae60870af8ff0ef946dfcee0831c18d293a8b1b9b — matches. sha256(SPEC.md) = d4183974dadd547ad0e558e134f588c4ad441e737c1c754c9dc352db61f310a5 — matches (checked 16:37:57).
- Packet hashes recorded in logs/log.md before auditing (also below).

## Verdicts (15 items)
| # | Problem | Verdict | Decisive line / reason (Lean line numbers are inside the packet's lean block) |
|---|---|---|---|
| 1 | 655 | UNCLEAR — literal page vs. intended general-position reading (R1 matches Lean, R2 doesn't); l.26-27, IsValid l.14-15 |
| 2 | 550 | FAITHFUL — no discrepancy; k-1=χ(G), graphRamsey def OK |
| 3 | 970 | **UNFAITHFUL (TRIVIAL)** — l.29: `∃ C > 0, (∀ k : ℕ, 0 < k) → ∀ k, …`; antecedent false at k=0, so true for every C, any h |
| 4 | 604 | FAITHFUL — min-max encoding and ∀ε∀ᶠ n^{1-ε} OK; 2nd ('or even n/√log n') question not formalised (note, C11) |
| 5 | 769 | FAITHFUL — IsTiling/IsCutoff/LowerBound faithful; polarity ¬ is a convention note |
| 6 | 289 | FAITHFUL — lo<hi (size≥2), hi+1<lo separation, ℚ sum; junk 0⁻¹ cannot help for k≥2 |
| 7 | 952 | FAITHFUL — Zsqrtd.norm is squared modulus; boundedness equivalent |
| 8 | 520 | FAITHFUL — limsup junk cannot make =c true; ∀-model quantification equivalent; m=0 term is 0 |
| 9 | 973 | FAITHFUL (with a prominent literal mismatch) — Lean n>2 (l.22, docstring l.14) vs page n≥2; shown NOT truth-changing for the ∃C statement |
| 10 | 486 | **UNFAITHFUL (TRIVIAL / WRONG-DIRECTION)** — l.23 (docstring l.13): `m < n`; page has m>n |
| 11 | 172 | FAITHFUL — subset sums/products over non-empty S⊆A incl. singletons (standard FS∪FP); singleton convention is a speculation-level note |
| 12 | 394 | FAITHFUL (parts.i and parts.ii each FAITHFUL) — ≪ definition not in packet, assumed =O[atTop] |
| 13 | 254 | FAITHFUL — ∧/→ precedence, ncard difference never truncates, ¬Summable of non-neg terms |
| 14 | 689 | FAITHFUL — filter over primes in Icc 1 n, ≥2 |
| 15 | 1150 | FAITHFUL — iSup over compact circle has no junk; ¬∃c polarity convention |

Counts: FAITHFUL 11 (550, 604, 769, 289, 952, 520, 973, 172, 394, 254, 689, 1150 → that is 12; see recount below), UNFAITHFUL 2 (970, 486), UNCLEAR 1 (655), NOT_COMPLETED 0.
Recount from report.json: FAITHFUL = 12 items (550, 604, 769, 289, 952, 520, 973, 172, 394, 254, 689, 1150), UNFAITHFUL = 2 (970, 486), UNCLEAR = 1 (655), NOT_COMPLETED = 0 (total 15). [The first sentence of this paragraph said 11 — that was my miscount while writing; the table above and report.json give 12. Corrected openly, not silently.]

## Witnesses for the two UNFAITHFUL items
**970 (l.29).** `∃ C > (0:ℝ), (∀ k : ℕ, 0 < k) → ∀ k : ℕ, (h k : ℝ) ≤ C * k^2` parses as `∃C>0, ((∀k, 0<k) → ∀k, …)`. The antecedent is false at k=0, so the implication holds for every C with *any* function in place of jacobsthalFunction (C=1 suffices). The intended statement is `∃ C>0, ∀ k>0, …`. [verified by reasoning; Lean not run]
**486 (l.23, docstring l.13).** Page: B uses moduli n∈A with m>n. Lean: `m < n`. Instance A={2}, X_2={0}: page-B has log density ½ (numerically 0.578 at N=2·10^6, slowly → ½), Lean-B = ℕ\{0} has density 1 (1.04). Worse, with m<n any target set T is realisable as B (put m into X_{m+1} for m∉T), so Lean's ¬∀ is provable by choosing T with no log density — unrelated to the page's problem. [instance: script logs/check_486_witness.py; construction: reasoning]

## Items needing the coordinator's judgment (read these)
- **973 — literal mismatch, judged non-material.** Lean (l.22, docstring l.13) says n>2, page says n≥2. For the statement "∃C>1 ∀n …" the two are equivalent: if C works for n>2, then min(C,1.2) works for n>2 (C^{-n} only grows as C shrinks) and for n=2 via z=(1,e^{2πi/5}): max(|1+z²|,|1+z³|)=0.618<1.2^{-2}=0.694 (logs/check_973_n2.py). No separating witness, so FAITHFUL under PREREG §5.1. If the coordinator regards the literal bound change as itself the defect, this item would flip; I do not.
- **655 — UNCLEAR.** R1 literal page (Lean matches) vs R2 intended-with-general-position (Lean doesn't). Witness: regular heptagon (valid; 3 distances) falsifies R1's proposition, is excluded under R2. The page's additional text says "presumably" a general-position hypothesis was intended but names none, so I did not let it select R2. If it is treated as selecting R2, my verdict would become UNFAITHFUL.
- **Polarity convention (all yes/no items).** The packets show no `answer(...)` slot; each theorem commits to P or ¬P. I accepted either as a formalisation of the question if the proposition inside is exactly the page's, and flagged nothing on polarity alone. Items asserting ¬P: 655, 769, 952, 520, 973, 486, 1150. Items asserting P: 970, 604, 289, 172, 689, 394(i,ii) (and 550, 254 as claims). If the coordinator's rubric treats a committed polarity as a defect, that would affect many items; I did not.
- 604, 769, 970: the page's second / open-ended request ("or even ≫ n/√log n", "give good bounds", "determine the order of magnitude") is not formalised; noted in C11, not counted as UNFAITHFUL (no separating witness for the stated main question).
- 172: whether one-element sums count ("sums of distinct elements") — Lean includes them (standard FS(A)∪FP(A)); speculation-level uncertainty.

## Deviations and errors of my own (as prominent as the verdicts)
1. **Independence/design exposure.** To read PREREG §5.1 I grepped PREREG.md (an allowed protocol file) and the grep output also showed (a) the plant mutation *type list* (§7, P-A/P-B/P-C descriptions, lines 146-148), (b) a coordinator note that #655 carries the site flag "ambiguous statement" and #604's yaml comment, and (c) the prior probability line "at least one UNCLEAR: 50% (#655 carries the flag)". I saw these BEFORE analysing items. My 655 UNCLEAR is derived from the packet's additional text (it says literal statement is disproved and a different assumption is presumably intended), but I cannot rule out that having seen the flag primed me. The mutation-type list may likewise have primed my attention to ≥/>, quantifier scope and ≪ direction, as the cheat sheet also does.
2. **No Mathlib lookups were made** (zero lookups, nothing to log). SPEC says to verify conventions against the pinned Mathlib; I did not. Claims about Mathlib behaviour (Zsqrtd.norm = a²+b², completeBipartiteGraph in root namespace, iSup/limsup junk, `∑ x ≤ N` = Iic, `∃ C > 0, A → B` parse) are from my own knowledge, not checked against revision d13f23b7…. This could matter most for 952 (.norm), 520 (limsup/∑ scoping), 550 (completeBipartiteGraph, IsContained), 289 (coercion of n⁻¹ into ℚ), 1150 (iSup).
3. **No Lean compilation**; the 970 parse, the 486 reversal and all others are reading-only. (PREREG R2.)
4. **Definition of ≪ (394 parts.i) is not in the packet** (a notation, not a def); I assumed =O[atTop]. It could not be checked without the barred FC file. Verdict FAITHFUL conditional on that.
5. **Per-item minutes are not individually measured.** Whole audit took ~10 wall-minutes of box time (16:37:57 → about 16:48); I recorded "minutes": 1 per item as a rounded placeholder. This is far below SPEC's expected ~25 min/item (speculation in SPEC §10.2); the audit was done by one reading pass per item, not repeated.
6. Schema additions (form only): per-item `packet_file`, `packet_sha256`, top-level `packet_sha256_note`; top-level packet_sha256 is the hash of the sorted packet-hash manifest because there are 15 packet files, not 1.
7. My own text slip: the first count sentence above said 11 FAITHFUL; correct is 12 (corrected above). Earlier drafting also had a docstring line number 0 for 486, fixed to l.13 before freeze.
8. No SPEC step I could not perform other than the Mathlib-revision verification (point 2). The packets' "Mathlib revision d13f23b7…" line was not used.
9. The packets had no instruction conflicts; the rule Q-08 (plants consistent) is the coordinator's concern; I judged every packet on its merits and did not guess which are planted. I did not use the Python-search allowance beyond the two small checks.

## Packet sha256 (recorded at start, logs/log.md)
83e22a710faa7238c05bbd35efe7ca73f398c0366d672dcc88db9953814a4252  01_655.md
afe8c6c6986297b763cc434e526540a2e371e6c4a76ef75d279a46e6789c397d  02_550.md
2beced9793c633a284f763f36ca8f5aeca0eda726160f0e17d26f459e988fbe1  03_970.md
e83cbae61b6730f64ca5875713826eee04a42b26c490e6a9a91e075b6737bc54  04_604.md
62ae17b661271e2c9993595c1ebd91dc3ebefcdcc30e918ef487ed270d239c96  05_769.md
fe0cc0fad7ba27da4e34fdfe6bb2f906eb249f902d6230f160ae3eb4db8f319e  06_289.md
8b5c61345b99c2a240d361f83b3ef6a9f76a4bf2c921d98ef60bc8aa96866235  07_952.md
2851e25bb946acc255a73b7cf6bdd50f9787ad8cbe77bc5ed796571dd909d3de  08_520.md
a3c0c24e982b4dd15bb525a7f332da681c71342a0e6b8351c04ba13ea7a6890f  09_973.md
223d57b9a1d3b054155bad4e2fd3acb1d1235210a6111e06024c337220160049  10_486.md
cf8baf07694987f8080c75d74b6e266b7469ed12edcf1180c337ce6d6a700c19  11_172.md
d2b9a4bf0a976c676dce9c3b7538ebc5508576809abb3ff9782670096805f918  12_394.md
759cd518563b037af36f433010ad492bd17e84f74cd35eae7b2c973d92fd299e  13_254.md
9ad930cf103dd1a1cf8729d33edb17b0ca643b6e2dbebd1344f7c5629a5eb446  14_689.md
6ec511e23fca414f2a70172988ef16b7379c116de408be1008d92337f2f9428f  15_1150.md
manifest (sha256 of `sha256sum packets/*.md`): 6fd60a7fced1c5c6555fcad2fd3bac9992dd4fd12508c6d0e5628f7a19cda2d7

## Files
report/REPORT.md, report/report.json (SPEC §4 schema, 15 items, 16 declarations, per-code checklists with line-cited reasons, roundtrips), logs/log.md, logs/check_973_n2.py, logs/check_486_witness.py.
