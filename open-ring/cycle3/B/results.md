# Results — Producer B, cycle 3 (Q-04, Q-06)
Run date: 2026-12-13 (America/Chicago). All Q-04 numbers are from this folder's code (oe.c, run.py); raw per-run data in raw_*.json, console output in run_output.txt. Choices were written to choices.md before the full runs.

## Q-04 Observer Engine re-simulation

### Process disclosure (not hidden)
- Before the full run I ran ONE smoke test (seed 1, T=30000, σ=0.3, control and δ=0.8) only to check the code executed. Result was control R=0.989, gate δ=0.8 R=1.000. No parameter was changed afterwards; choices.md is as originally written.
- Fixed choices (see choices.md): 1 step = 1 pairwise interaction, T=30,000; ω=0; σ=0.30; κ=0.25; reconcile is exact (noise-free); gate prediction = mu_ij + s_ij·ε, s0=σ, on fail mu_ij←θ_j and s_ij←max(0.01, 0.9 s_ij); control = both endpoints move κ toward a σ-noisy observation. 16 paired seeds (101–116; page used 24). Final-step R.
- Best gate for the verdict is taken over in-band δ ∈ {0.05,0.1,0.2,0.4,0.8,1.2,1.6}; δ=2.4 and 3.2 are exploratory (δ≥π means every pair passes, i.e. the gate is removed).

### Primary run (σ=0.30, T=30,000, 16 paired seeds)
| δ | mean final R | sd | seeds R≥0.9 | largest exact-agreeing comp (frac N) | pass rate |
|---|---|---|---|---|---|
| control | 0.9899 | 0.0016 | 16/16 | 0.017 | – |
| 0.05 | 0.6692 | 0.2826 | 5/16 | 0.126 | 0.301 |
| 0.1 | 0.8977 | 0.2106 | 12/16 | 0.514 | 0.479 |
| 0.2 | 0.9941 | 0.0167 | 16/16 | 0.874 | 0.683 |
| 0.4 | 0.9995 | 0.0014 | 16/16 | 0.886 | 0.842 |
| 0.8 | 1.0000 | 0.0000 | 16/16 | 0.995 | 0.953 |
| 1.2 | 1.0000 | 0.0000 | 16/16 | 1.000 | 0.983 |
| 1.6 | 1.0000 | 0.0000 | 16/16 | 1.000 | 0.992 |
| 2.4 (out-of-band, exploratory) | 1.0000 | 0.0000 | 16/16 | 1.000 | 0.998 |
| 3.2 (out-of-band, exploratory) | 0.9999 | 0.0003 | 16/16 | 0.974 | 1.000 |

- Control R = **0.9899**. Best in-band gate = δ=1.2, R = **1.0000** (δ=0.8: 1.0000; δ=1.6: 1.0000).
- Margin (control − best gate) = **-0.0101** (negative: the gate is at least as good as control). Required: > +0.02.
- **Verdict: DOES NOT REPRODUCE.** (verified-as-computed for THIS model; the model is my reconstruction, so it is not a test of the page's code.)

### Side by side with the page (page numbers are quoted, not recomputed)
| quantity | page | this re-simulation |
|---|---|---|
| control mean R | 0.953 (sd 0.006) | 0.990 (sd 0.002) |
| best gate R | 0.789 at δ=0.8 | 1.000 at δ=1.2 (δ=0.8: 1.000) |
| δ=1.6 gate R | 0.821 | 1.000 |
| margin | −0.164 | -0.010 |
| δ=0.05 seeds with R≥0.9 | 2/24 | 5/16 |
| control seeds with R≥0.9 | 24/24 | 16/16 |
| largest exact comp, control | 0.069 | 0.017 (my 0.01-rad threshold; page's threshold unknown) |
| largest exact comp, δ=0.4 | 0.414 | 0.886 |
| largest exact comp, δ=1.6 | 0.650 | 1.000 |

Mismatch statement: the qualitative direction of the page's headline (gate worse than control) is **opposite** to mine. Only the page's "strictness costs" pattern is qualitatively matched: R at δ=0.05 is poor and bimodal in my model (0.669, sd 0.283, 5/16 seeds ≥0.9), and the exact-agreement component is larger under the gate than the control (control 0.017 vs δ=0.4 0.886), also matching direction. Absolute numbers do not match, as expected.

### Sensitivity (declared in advance): σ = 0.80 (control noise and s0), all else fixed
| δ | mean final R | sd | seeds R≥0.9 | largest exact-agreeing comp (frac N) | pass rate |
|---|---|---|---|---|---|
| control | 0.9294 | 0.0103 | 16/16 | 0.012 | – |
| 0.05 | 0.6377 | 0.2299 | 3/16 | 0.014 | 0.209 |
| 0.1 | 0.8981 | 0.2027 | 12/16 | 0.143 | 0.347 |
| 0.2 | 0.9534 | 0.1280 | 14/16 | 0.550 | 0.504 |
| 0.4 | 0.9996 | 0.0010 | 16/16 | 0.842 | 0.679 |
| 0.8 | 0.9998 | 0.0007 | 16/16 | 0.940 | 0.832 |
| 1.2 | 1.0000 | 0.0000 | 16/16 | 1.000 | 0.910 |
| 1.6 | 0.9998 | 0.0009 | 16/16 | 0.942 | 0.956 |
| 2.4 (out-of-band, exploratory) | 1.0000 | 0.0000 | 16/16 | 1.000 | 0.992 |
| 3.2 (out-of-band, exploratory) | 0.9999 | 0.0003 | 16/16 | 0.974 | 1.000 |

- Control R = 0.9294; best in-band gate δ=1.2, R = 1.0000; margin = -0.0706. Verdict: **DOES NOT REPRODUCE**. **The verdict did not flip** (DOES NOT REPRODUCE → DOES NOT REPRODUCE). Raising noise lowered control R (0.990 → 0.929) and widened the gate's advantage (0.010 → 0.071), the opposite of what would be needed to reproduce.

### Exploratory (NOT the declared sensitivity; not used for any claim of verdict)
- σ=0.05, T=30,000: control 0.9667 (sd 0.1321, 15/16 ≥0.9), best gate δ=1.2 R=1.0000, margin -0.0333, DOES NOT REPRODUCE.
- σ=0.30, T=300,000: control 0.9903, every gate δ (even 0.05) reaches R=1.0000 (16/16); best in-band δ=0.05 margin -0.0097, DOES NOT REPRODUCE. So in my model the gate's frozen/plural states at small δ are a finite-time effect (δ=0.05 at 30k steps: R=0.669), not permanent defects. The page's claim of defects "the exact dynamics cannot anneal away" is not reproduced here.

### Caveats (honest limits)
- The page does not specify the model; my gate has exact noise-free reconcile, ω=0, and a prediction that is learned exactly from corrections. In this design nothing frustrates the gate, so near-perfect order is the natural outcome once δ is not tiny. The page's lower gate R (0.79–0.82) probably comes from a feature I did not include (e.g. natural frequencies/drift, noisy corrections, different step definition, different update rule). That is speculation; untested.
- 16 seeds, final-step R only. Control R sd is small, so the verdict margin (−0.010 for σ=0.3) is not close to the +0.02 threshold in the "reproduces" direction: control would need to exceed best gate by >0.02 and it is lower.
- Best-gate margin −0.010 (primary) is small in absolute terms: both are ≥0.989. The verdict "DOES NOT REPRODUCE" is robust, the claim "gate beats control" is weak at σ=0.3 (gate 1.0000 vs 0.9899) and clearer at σ=0.8.
- Not independently re-run by a second implementation (this is one producer's run; Producer A is a separate producer).

## Q-06 Literature status: Alpöge Lean proof of the Riemann hypothesis
Method: web search + direct fetch of each page, 2026-12-13. I read the pages' text; I did NOT compile or kernel-check the Lean code myself (no check run on this box). Verdict wording rests on third-party reports of checks; the primary check reports are linked.

**Verdict: FORMALLY-CHECKED-NOT-REFEREED.**
- Formal proof public: **yes** (verified by fetch: repo pages exist; Alpöge's note links the archive).
- Independently machine-checked: **yes, per primary-source reports** (Lean FRO/Mathlib joint statement 2026-11-21; Sutherland's MIT page with kernel, nanoda, con-leche, lean4lean, Comparator "Your solution is okay!"; statement matched to Mathlib's RiemannHypothesis). Verified that these reports exist and say this; not re-run by me.
- Refereed: **no evidence found**. No journal submission/acceptance found in my searches. Wikipedia (2026-12-10): "As of December 2026, a complete human-readable account of the proof has not been published in an academic journal." Sernau's repo (as quoted at riemann.wiki, secondary): "No mathematician has read it through, and no paper comes with it." Clay (2026-12-04) says it will monitor the path "to the required state of rigorous human understanding". Absence of evidence is not proof of non-submission.
- Authored paper: Alpöge released only a 4-page note and Lean code, no paper. The arXiv papers are third-party expositions/analyses (not refereed acceptance, not by Alpöge): 2612.09198 (Banks, expository), 2612.00887 (Askianakis), plus others listed by Lozano-Robledo.

### Primary sources (author / formal-check / institution)
- Alpöge, 4-page note (2026-11-20; links Lean archive parts): https://alpo.ge/remark.pdf (archive: https://alpo.ge/lean.tar.gz.part01 … part14, as footnoted in the note)
- Lean FRO + Mathlib Initiative joint certification (2026-11-21): https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Sutherland (MIT) verification files (all checks finished; page updated 2026-11-27 UTC): https://math.mit.edu/~drew/grh/
- Lean community repo (main = Sernau's shorter rewrite since 2026-11-25; branch alpoge / original preserve the 17M-line version): https://github.com/leanprover-community/riemann-hypothesis
- Sernau's shorter Lean proof: https://github.com/lsernau/grh-lean
- Original-as-published copy with build cache/Comparator: https://github.com/homeowmorphism/riemann-hypothesis-original
- Clay Mathematics Institute statement (2026-12-04): https://www.claymath.org/news/millennium-prize-problems-update/
- Terence Tao blog (2026-11-20): https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/
- Harvard Society of Fellows note: https://socfell.fas.harvard.edu/news/2026/12/former-jf-levent-alpoge-develops-proof-riemann-hypothesis-using-claude
- arXiv (third-party): https://arxiv.org/abs/2612.09198 , https://arxiv.org/abs/2612.00887

### Secondary sources
- Wikipedia: https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis
- Science Media Centre expert comments (2026-11-24): https://www.sciencemediacentre.org/experts-comment-on-announcement-from-levant-alpoge-that-he-has-solved-the-riemann-hypothesis-with-the-help-of-claude/
- Scientific American: https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/
- BBC: https://www.bbc.com/news/articles/c6pqr2g7w059o ; IEEE Spectrum: https://spectrum.ieee.org/riemann-ai-proof
- Aggregators: https://riemann.wiki/reactions , https://mathandcobb.org/rh-claims/ (Lozano-Robledo link list)

### Named experts (quotes as published; lean on the primary page for each)
- Terence Tao (UCLA), 2026-11-20 blog: "enormous Lean-only proof"; from initial analysis "appears to use the full power of modern developments on the Langlands program and arithmetic geometry"; "digestion process will take some time".
- Andrew Sutherland (MIT): ran and documented the full multi-kernel checks (his page above).
- James Maynard (Oxford), SMC 2026-11-24: "I suspect that the proof will turn out to be correct, although even checking the lean verification will take some time"; unreadable for now, confident it will be understood later.
- James Davenport (Bath), SMC: caution at that time ("at the moment it is just a claim") until compilation and statement match are checked; this was written before the Nov 21+ checks, so it is dated.
- Thomas Prellberg (QMUL), SMC: "Is it likely to be correct? My personal judgement is yes."
- Michael Rubinstein (Waterloo): audited modules, running independent checks, and wrote human-readable guides (https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/index.html, per riemann.wiki).
- Clay Mathematics Institute (institution, unsigned): "moment of enormous historic significance"; prize requires rigorous human understanding.
- Peter Sarnak: per Wikipedia (secondary), called it a victory of human–AI collaboration, stressed human understanding.

### Mismatches / negatives
- The task prompt said "Reports dated November–December 2026"; matches. The prompt says "about 17 million lines": primary check page gives 175,187 files, 17,374,215 lines (15,531,759 non-blank). The main branch now is a ~300,000-line readable / ~76,000-line compact rewrite by Sernau — so "17M lines" describes only the original release.
- "Lean-certified" is true for formal checking (Lean kernel + other checkers); it is not peer-review certification, and the Lean statement-match to Mathlib is a statement-level check by the community tools, not human refereeing.
- Alpöge himself said the Lean is "full of garbage", per Wikipedia (secondary; I did not locate the original post).

## Files
choices.md, oe.c, oe (binary), run.py, run_output.txt, summary.json, raw_primary.json, raw_sens_sigma0.8.json, raw_expl_sigma0.05.json, raw_expl_T300k.json, results.md
