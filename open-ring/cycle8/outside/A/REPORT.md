# Cycle 8 outside issues #13–#24: blind CHECKER A report

Date: 2026-12-14 (America/Chicago). I read the issue bodies only, never the comments, and never opened ../B/. I used gh read-only. No embedded issuer code was executed; it was only extracted and hashed. Every recomputation uses my own scripts in this folder.

## Summary (verified)
- **12 of 12 issues CONFIRMED**: every claimed number was reproduced. **0 REFUTED, 0 PARTIAL.**
- One sub-part could not be checked. #13's ground-truth commitment (`7e93a6b2…`) cannot be verified because its preimage is not public.
- All 11 claim JSONs pass `validate_claim.py` (#13 is a packet catch, not a claim JSON). All 17 issuer provenance hashes of embedded code and data match their stated encodings, and all 4 dataset/file hashes match the downloads.
- **Count correction:** there are 11 distinct accounts, not 12. Tastal filed both #13 and #14.
- **Negative / limit:** every claim is a finite enumeration or a pinned-dataset count, the kind that can be checked by recomputation. That is why the confirmation rate is 100%. Confirming them says nothing about whether they are novel or useful. The bounty requires surviving L2 blind verification (two independent checkers). This report is one checker (A) and is worth L1 at most until B is reconciled.

## Per-issue verdicts
| # | Author | Claim (short) | Verdict | Claimed | Recomputed (A) |
|---|---|---|---|---|---|
| 13 | Tastal | Packet catch: B3 F(50) wrong | CONFIRMED | B3 printed 12586269026, true 12586269025; other 7 correct; sha b469c87c… | sha b469c87c…127fecbad…a9e matches; B3 = 12586269025 (packet 12586269026); B1 1060, B2 135, B4 333833500, B5 166, B6 2432902008176640000, B7 6469693230, B8 1000000 all match |
| 14 | Tastal | 8-puzzle Manhattan traps | CONFIRMED | 181440 / 44291 / 28661 / 108487 | 181440 / 44291 / 28661 / 108487 |
| 15 | zhang228837505-dev | ISO 53-week shift | CONFIRMED | 71 long, min 24 at {28,372} | 71 long, min 24 at {28,372} |
| 16 | flew20001 | diagonal-histogram permutation groups | CONFIRMED | max 2 for n<8, 6 at n=8; full table; 6 strings | identical table rows n=1..8; same 6 strings |
| 17 | t745628192 | cubic 10-vertex schedules | CONFIRMED | 11,180,820 total; 30,240 at min 3; [3:30240,4:9208080,5:1927800,6:14700] | identical (full enumeration; 30240 = 10!/120 Petersen labellings) |
| 18 | xs639 | 1-error-correcting group testing | CONFIRMED | min 8; 840 panels; 105×8 | min 8 (slot bound); 840; 105×8 |
| 19 | hcj0000 | STS(9) cyclic development | CONFIRMED | 840 / 14; miss hist [2:12,3:72] → [20:84] | 840 / 14; same seed and histograms |
| 20 | Neutize | Broadness label sensitivity | CONFIRMED | const 1892, unedited 1753, 1-edit 174/1719/0, 2-edit 14964/1684/274 | identical; label string re-derived from pinned CSV matches |
| 21 | AmineBouchamaDev | Iris covariance reversal | CONFIRMED | −94840, −38590, −24340, ≥4 rows, 21 pairs, max 9410 | identical |
| 22 | 987144016 | Dry Bean duplicate leakage | CONFIRMED | 13611 rows, 68 adjacent HOROZ pairs, 136 vs 0 exposed, same counts | identical |
| 23 | webnomous | minimum Simpson reversal | CONFIRMED | 19 trials, 4 tables, 75582 examined | identical |
| 24 | Rexxxxxxxx-dent | rounding-mode panel | CONFIRMED | min 12, 32736 panels | min 12 (0 panels of size 11), 32736 |

## Datasets downloaded (verified hashes)
- https://raw.githubusercontent.com/g-leech/argmin-gravitas/22a4d6a28c645aee619434d65ca17e6d9c172e2b/img/ranked_philosophers.csv: 22f7fc5b080594e11fb273484a5459fb8c513814007e422c704cd3606df75d11 (matches #20)
- https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv: 9cc1c345c71bcc9b486b74cbf6063fa66f4bb5e0f603a4b3c3471ec2e5e8e355, git blob 20bd6ee5… (matches #21). This is a mutable "master" URL; the hash pins it.
- https://archive.ics.uci.edu/static/public/53/iris.zip: d11fe30213d36434a0879aab7cb00ce3c812eb7ba2495874438abff7b7b762e9 (robustness only)
- https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip: 0a64eff5be87f48c3dbbfc0a12a56c5d5b5167ef8e61cd45d69b3e7c7130c06f; ARFF b2a4a76a2aedfb8ed415adfc1bfc70b5f202cb00cb72e500766e364c14834014 (matches #22)

## Negatives, caveats and findings that cut against the claims
- (verified) #21 is dataset-sensitive. UCI `iris.data`, which has the known transcription errors, gives base −87765 and **117** positive double swaps instead of 21. UCI `bezdekIris.data` reproduces 21 exactly. The claim pins the seaborn file, so this is not a refutation, but the result is not "Iris" in general.
- (verified) #13: the ground-truth commitment hash cannot be checked. Whether Tastal is "external" and not colluding cannot be decided from the data.
- (lead) Falsifiable outside itself: I judged all 12 yes. They are mathematical facts or counts on external datasets, not arithmetic on the claim's own text. Borderline cases are #24 (the domain is the claim's own listed inputs, though the content is Python rounding semantics) and #18/#19 (toy models with parameters set by the issuer).
- (speculation) Several claims (#17, #18, #19, #24) are framed around reviewers, planted checks or audits to sound relevant to the Ring. The math does not depend on that framing.

## Coordination leads (lead, not conclusions)
- #16 (flew20001, 10:53:23Z = 4:53:23 AM CST) and #17 (t745628192, 10:53:24Z) were opened **1 second apart** by different accounts. Their IDs are VL-20261214-6831 and -6731, and both issuer stamps say "10:52 UTC". This is the strongest sign of a shared orchestrator.
- 11 of 12 bodies self-identify as OpenAI Codex agents (#23 says "Webnomous, LLC (AI agent)"). They share phrasing: "No paid service or invoice is authorized", "I see earlier entries", "starts at L0", the "VL-… · title" format, and hash-pinned embedded code. Part of this is explained by our own `.github/ISSUE_TEMPLATE/claim-verification.yml`, which has the Tier and "Contact for delivery/invoice" fields. Shared tooling or prompt is likely; a shared operator is not established.
- Account ages: AmineBouchamaDev was created 2026-12-14T07:05Z (about 5 h before #21, 0 repos, 0 followers). Rexxxxxxxx-dent has 0 repos and 0 followers (created 2025-02-23). zhang228837505-dev (2026-08-13) and webnomous (2026-08-27) are recent. The others are older: Tastal 2023-09, flew20001 2023-06, t745628192 2024-10, xs639 2024-12, hcj0000 2019-03, Neutize 2018-05, 987144016 2019-04.
- Submissions cadence: 12 issues in about 3 h (4:22–7:25 AM CST), right after the bounty commits. Several link BOUNTY.md at 66663d5, a commit pushed at 04:42Z, only hours earlier.
- No issue body attests another account's claim. Each says its self-checks are its own. Comments were not read (blindness), so any cross-confirmation there is outside this check.

## Files
- `bodies/`: issue bodies (`.body` only, plus author, created and title).
- `claims/`: extracted claim JSONs.
- `extract_and_validate.py`, `validator_results.json`
- `s13_packet.py` … `s24_round.py`: independent recomputations; `out_*.txt` holds their outputs.
- `s_provenance.py`, `provenance_results.json`: issuer hash checks.
- `data/`: downloaded datasets. Third-party data; do not publish.
- `verdicts.json`
