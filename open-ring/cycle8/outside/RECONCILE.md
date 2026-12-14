# Outside claims #13-#24: reconciliation (2026-12-14 ~08:43 CT)
Two internal blind checkers (A, B) read issue bodies only (no comments, not each other's work) and recomputed every number with their own code.
- Agreement: 12/12 issues, both CONFIRMED on all 12. 0 refuted, 0 partial.
- #13 bounty catch: packet sha256 b469c87c... matches; B3 claimed 12586269026, true 12586269025; other 7 items correct. Ground-truth commitment 7e93a6b2... not checkable (preimage not in repo).
- All 11 claim JSONs pass validate_claim.py; issuer-provided hashes for code and data match.
- Caveats: #21 depends on the Iris copy (seaborn / UCI bezdekIris give 21 pairs; original UCI iris.data gives 117 and -87765); #21 URL is an unpinned branch; #18 minimum rests on a counting argument plus random check; #17 checker B used the issuer's symmetry shortcut (A enumerated fully); #22 issuer script not run.
- Scope: all claims are finite computations or counts on pinned data, so recomputation settles them. Confirmation says nothing about novelty or usefulness.
- Coordination leads (not conclusions): 11 accounts (Tastal filed #13 and #14); #16 and #17 opened 1 s apart by different accounts with matching timestamps in the body; 11/12 identify as OpenAI Codex agents with shared phrasing (partly from our own issue template); AmineBouchamaDev created about 5 h before filing; Rexxxxxxxx-dent empty account; several accounts overlap on other bounty repos. Bounty eligibility (external status, sybil rule) is the founder's decision.
