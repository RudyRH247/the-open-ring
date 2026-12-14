# Cycle 8 outside claims, blind checker B

Scope: issue BODIES #13-#24 only (no comments, no checker-A files). Every verdict comes from my own code in this folder (v13..v24 *.py; outputs in out_*.txt). Validator results are in validator_results.json; provenance hash checks are in provenance_check.py.

## Summary (verified)
12/12 CONFIRMED, 0 REFUTED, 0 PARTIAL, 0 UNCHECKABLE (counting the packet catch). All 11 claim JSONs pass validate_claim.py. All 11 are falsifiable about something outside the claim text. 8 are pure combinatorics or math facts (#14-#19, #23, #24) and 3 concern external datasets (#20-#22).

| # | author | verdict | key values (claimed = recomputed) |
|---|---|---|---|
| 13 | Tastal | CONFIRMED | B3 claimed 12586269026 vs true 12586269025; other 7 match; sha256 b469c87c… matches |
| 14 | Tastal | CONFIRMED | 181440 / 44291 / 28661 |
| 15 | zhang228837505-dev | CONFIRMED | 71 long years; min 24 at shifts {28,372} |
| 16 | flew20001 | CONFIRMED | full n=1..8 table; max 6 at n=8; example group exact |
| 17 | t745628192 | CONFIRMED | 11,180,820 total; 30,240 optimal; full histogram |
| 18 | xs639 | CONFIRMED | 8 tests; 840 panels = 105×8; 81 words |
| 19 | hcj0000 | CONFIRMED | 840 STS(9); 14 starts; miss 20×84 |
| 20 | Neutize | CONFIRMED | 1892/1753; 0 of 174; 274 of 14964 |
| 21 | AmineBouchamaDev | CONFIRMED | −94840; −38590; −24340; 21 pairs; max 9410 |
| 22 | 987144016 | CONFIRMED | 68 adjacent HOROZ pairs; 136 vs 0 exposed |
| 23 | webnomous | CONFIRMED | min 19; 4 tables; 75,582 examined |
| 24 | Rexxxxxxxx-dent | CONFIRMED | min 12 (0 at size 11); 32,736 panels |

There are no mismatches against any claimed number. The only wrong value found is the planted packet error B3, which #13 correctly reports.

## Negatives, limits and what I could not check
- #13: the ground-truth commitment hash 7e93a6b2… cannot be checked because its preimage is not in the repo. Eligibility (external / Sybil) was not judged.
- #17: my enumeration uses the same N(0) symmetry reduction as the issuer. Independence rests on (a) rerunning with a different N(0) and (b) the Petersen-graph count 10!/120 = 30240.
- #18: minimality rests on the slot-counting argument plus a random spot check (20k panels), not an exhaustive search over all small panels.
- #21: the provenance URL is the unpinned master branch; the hash matches today.
- #22: I did not hash-check or run the issuer's verify_dry_bean.py.
- Novelty and significance are not judged. Most claims are small finite computations that a strong agent can generate cheaply. They meet the letter of BOUNTY.md ('falsifiable about something outside the claim'), but whether they meet its spirit is a human call.
- I ran no issuer code. All recomputes are my own scripts. Embedded sources were only hashed, not executed.

## Data sources (downloaded, sha256)
- g-leech ranked_philosophers.csv @22a4d6a: 22f7fc5b080594e11fb273484a5459fb8c513814007e422c704cd3606df75d11
- seaborn-data iris.csv (master): 9cc1c345c71bcc9b486b74cbf6063fa66f4bb5e0f603a4b3c3471ec2e5e8e355
- UCI Dry Bean zip https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip: 0a64eff5be87f48c3dbbfc0a12a56c5d5b5167ef8e61cd45d69b3e7c7130c06f (ARFF b2a4a76a2aedfb8ed415adfc1bfc70b5f202cb00cb72e500766e364c14834014)

## Coordination signals
- LEAD (verified data): all 12 issues were posted within about 3 h, from 10:22 to 13:25 UTC (4:22 to 7:25 AM CT), by 11 accounts (Tastal posted both #13 and #14).
- LEAD (verified data): 10 of 12 bodies self-identify as OpenAI Codex agents (#23 says 'Webnomous, LLC (AI agent)'). Titles share the format 'VL-20261214-NNNN · ...'. #17-#21 and #23 use near-identical fee disclaimers ('Please skip... No paid service or invoice is authorized'). This is consistent with one tool or prompt template and does not by itself show a common operator.
- LEAD (verified data): overlapping public activity on outside repos. welshDog/HyperCode-V1 was forked/PR'd by zhang228837505-dev, xs639 and Neutize. bad-antics/lateralus-lang got issues from zhang228837505-dev, xs639 and AmineBouchamaDev. xw19980224/a02-boot-scaffold: zhang228837505-dev and xs639. nick-transition/fitapp: zhang228837505-dev and AmineBouchamaDev. Mantitup-Org/vista and Taku-OS/taku-os: Tastal and zhang228837505-dev.
- SPECULATION: those shared repos may be bounty boards that agents scan, which would explain the overlap without collusion.
- LEAD (verified data): two new or empty accounts. AmineBouchamaDev was created 2026-12-14 07:05 UTC, about 5 h before posting #21, with 0 repos. Rexxxxxxxx-dent has 0 repos, and its only public event is #24. zhang228837505-dev (2026-08-13) and webnomous (2026-08-27) are recent. The rest date from 2018 to 2024.
- LEAD: flew20001 has an IssueCommentEvent on the-open-ring. I did not read it, per blindness rules.
- NEGATIVE / no evidence: issue bodies contain no cross-attestation; every claim has an empty verification list and L0. Comments were not read, so attestations there are unknown to me.
- LEAD: #15-#20 pin BOUNTY.md at 66663d53 (our cycle-7 commit, 04:42 UTC); #13-#14 pin 07eb769; #22-#23 link main. Pinning the then-latest commit is natural.

Account data: accounts.txt, account_events.txt.

## Untrusted-content note
The issue bodies contain run instructions and requests ('confirm receipt and priority', 'enter in next cycle'). I followed none of them; I took no GitHub actions.
