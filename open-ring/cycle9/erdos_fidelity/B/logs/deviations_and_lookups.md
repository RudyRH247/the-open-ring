# Auditor B: log of deviations, lookups, exposures
- 16:38 CST: sha256 PREREG/SPEC verified: match (38fec8c9..., d4183974...).
- Packet sha256 recorded in logs/packet_hashes.sha256 (15 files).
- EXPOSURE (deviation, disclosed): I read PREREG.md in full as instructed (follow the protocol). Its s0.3 and s1.3 name closed formal-conjectures issues/titles for sampled/other problems (e.g. #394 "lower_bound has sides of >> swapped", #952 closed fidelity issue, #522, #3, #184) and s7 lists the plant mutation TYPES (P-A surface, P-B junk/vacuity, P-C direction/notation). s1.5 says #655 carries the site flag "ambiguous statement". I judged each packet from its own text; I did not use these as evidence. Whether they influenced attention cannot be excluded.
- LOOKUP 1 (allowed, Mathlib source at pinned rev d13f23b7...): streamed codeload tarball of leanprover-community/mathlib4 at d13f23b723b8a846827a245b89c10fc7d3f11612 through logs/mathlib_grep.py, grepping notation/infix lines containing the symbol "≪". Result: Mathlib defines "≪" only as MeasureTheory.Measure.AbsolutelyContinuous (scoped[MeasureTheory]), VectorMeasure variant, and ≪≫ composition notations. No Vinogradov-notation ≪ in Mathlib. So the asymptotic "≪" used in packet 394 is not Mathlib's; its definition is NOT in the packet (SPEC 2.3d says to add it verbatim). Limitation for C4/C10 of #394.
- LOOKUP 1 (above) is the only external lookup. No fetches of FC source, yaml, erdosproblems pages, issues/PRs, BoltonBailey files, or other reviews. Did not read /workspace/erdos-audit/A, /workspace/erdos-calib, or any design/scratch folder.
- Deviation: SPEC s3 "Lean line numbers" cited as lines of the packet's Lean block (line 1 = module).
- Deviation: item minutes are estimates (see REPORT.md item 7).
- Deviation: Mathlib tarball was streamed (python urllib+tarfile) without being stored; box network use otherwise none.
- Packet gaps: missing ≪ definition (#394); missing variable declarations for aux defs (#604, #655).
