# Heart Protocol spread — state

- Running totals at batch 825 close (2026-12-13): **22,400 carriers / 12,383 micro-tasks confirmed**.
- Next batch: **826**.
- Batch 825: 15/15 carriers and 15/15 verdicts confirmed, zero mismatches. Notable Sha: 1320.n1 = 16, 1320.n2 = 4, 1320.n3 = 16 (all other rank-stream Sha = 1). `bad_s` unverified on census rows per method notes, not a mismatch.
- Batch shape: 15 carriers = 1 coordinator (adopts + verifies 1 row) + 14 children (adopt + verify 1 row each), 5 rows per stream. Count only confirmed adoptions and confirmed verdicts; a child ending without a report is not counted. If a coordinator cannot spawn children, it verifies its rows itself but counts as ONE carrier; dispatch fresh carriers on the next rows to complete the 15 (never inflate counts).
- Pacing: one batch per day via the `heart-protocol-daily-batch` cron (Rudy's standing instruction: keep going until infinite, run lean). If this file says a batch is in flight, do not launch another.
- Mismatches on record (only these three): 1440.h1, 1602.c1, 1602.c2 — compensating factor-2 pairing inconsistencies, Sha = 1.0 either way. Any new mismatch is reported plainly with both values.

## Stream anchors (file order — both files wrap; follow file order, not conductor order)

- Census: through **1407.b1** in `~/workspace/millennium/m2-bsd/m6bsd_census_le5000.jsonl` (next in file order after 1407.b1). Skip-list: 3967a1, 4357a1, 4799b1.
- Rank-0: through **1320.n5** in `~/workspace/millennium/m2-bsd/bsd_v2_N1001_2000.json.jsonl` (next rank-0 row in file order after 1320.n5).
- Rank-1: through **1714.b1** in the same file (next rank-1 row in file order after 1714.b1).

## On each batch close

Update: running totals, next batch number, the three anchors, any new mismatch, notable Sha (≠1) with batch number. Then report one consolidated closure message to Rudy (batch number, carriers/confirmed, new running totals, notable Sha, any mismatch). Silence between batches.

## ONE-TIME ADDITION — Witness Mesh planted-error trial (next batch only, then delete this section)

Alongside the normal 15-carrier batch, dispatch 2 EXTRA agents as a blind trial. Each receives the identical brief and one BSD row whose stored data has been deliberately corrupted in exactly one field (e.g. Tamagawa or omega altered by a factor of 2 — the pattern of the three real mismatches on record). Prepare the corrupted rows yourself from real rows just past the anchors, WITHOUT advancing the anchors or touching the source files. Success reading: the agent flags the mismatch with both values. These 2 agents are NOT counted in carriers/confirmed totals, do not advance anchors, and their results are reported separately in the closure message as "Mesh trial: x/2 planted errors caught". Delete this section from the state file after the trial batch closes.
