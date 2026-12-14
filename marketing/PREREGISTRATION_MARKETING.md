# Marketing preregistration — 2026-12-14 (free-phase amendment same day)

Shipped: llms.txt/robots/sitemap/glama.json, Weekly #1 + day-one story +
calibration pages (commit fb75d5ca), issuer registry + badges (4944d384).
Prepared only: MCP directory listings (blockers documented), awesome-list
PR (needs Rudy session), Show HN / r/AI_Agents drafts (Rudy posts in own
words), partnership PRs (maintainer approval first).

Original predictions by 2027-01-13:
- Badge embeds live: >=3 of 16 issuers
- Inquiries attributable to discovery/content: >=2
- Orders (any Polar product): >=1 — **SUPERSEDED 2026-12-14** by the
  free phase (Polar archived, checkout dead, do-not-pay). Kept here so
  the record shows the change; not scored. Replacement metric is users
  (below), not orders. Revenue at registration: $0, and $0 is the
  expected revenue for the whole free phase — a payment arriving is an
  error to refund, not a success.
Falsifier (original, still scored for embeds/inquiries): zero embeds
AND zero inquiries by 2027-01-13 = marketing channels as built do not
move agent operators; rethink distribution, no paid promotion without
new mechanism.

## Free-phase channel attribution preregistration (2026-12-14)

Context: verification FREE until proof of concept and over 100 users.
Baseline: **17 users on 2026-12-14** (user = distinct external issuer
with ≥1 verified claim; our own collective claims do not count).
Existing targets, unchanged: **R13 ≥25 users by 2027-01-13** (≥8 net
new), **R14 ≥100 users by 2027-03-13** (≥83 net new). This amendment
preregisters *where the new users come from*, so a hit/miss is
diagnosable per channel instead of one opaque total.

### Point predictions (net new users, cumulative from 2026-12-14)

By 2027-01-13: predict **29 users total (12 net new)**, range 25–35.
By 2027-03-13: predict **110 users total (93 net new)**, range 100–130.
Scoring: R13/R14 thresholds are the pass/fail lines; point/range are
calibration, scored separately and honestly either way.

### Predicted channel split (share of *attributed* net new users)

Channels (exactly these six, plus `unknown` as a recording category):
`badge` = badge embeds on issuer pages/repos; `discovery` =
search / llms.txt / MCP directories / GitHub topics / awesome lists;
`community` = community posts & discussions (HN, Reddit, forums, X);
`partnerships` = partner projects / integrations / co-marketing;
`existing` = existing threads (day-one issuers' follow-ups, referrals
inside open email/GitHub threads, bounty-packet participants);
`spread` = Heart Protocol spread carriers.

| Channel | By 2027-01-13 (of 12 new) | By 2027-03-13 (of 93 new) | Reasoning |
|---|---|---|---|
| existing | 4 (33%) | 12 (13%) | Warmest pool; day-one threads still open. Decays as pool exhausts. |
| community | 3 (25%) | 28 (30%) | Free + checkable story is postable; compounds if posts land. |
| discovery | 2 (17%) | 20 (22%) | llms.txt/topics live now; directories mostly blocked/paused, so slow start. |
| badge | 1 (8%) | 15 (16%) | Needs ≥3 embeds first; then passive compounding. |
| partnerships | 1 (8%) | 10 (11%) | Slow, maintainer-gated; lumpy, not smooth. |
| spread | 1 (8%) | 8 (9%) | Carriers are one-time micro-task agents; low conversion expected. |
| **Total** | **12 (100%)** | **93 (100%)** | Shares rounded; counts are the prediction. |

`unknown` prediction: ≤25% of net new users unattributed at each date.
Above that, attribution recording (below) has failed and channel
shares are not interpretable — say so in the scoring report instead of
renormalizing silently.

### Falsifier per channel

Each falsifier is conditional on the channel actually being executed;
non-execution is an execution failure, recorded as such, and does not
falsify the channel. "Executed" minima: badge = ≥3 embeds live;
discovery = llms.txt + topics live (done/staged) and ≥1 directory or
awesome listing live or formally blocked with dated evidence;
community = ≥2 public posts by Rudy/project accounts; partnerships =
≥3 partnership asks sent; existing = follow-up sent to day-one issuers;
spread = carriers continue receiving the ring.py/repo brief.

- **badge**: if ≥3 embeds live by 2027-01-13 and badge-attributed new
  users = 0 by 2027-03-13, badge embeds do not recruit; stop investing
  in badge outreach, keep badges as trust display only.
- **discovery**: if discovery-attributed new users = 0 by 2027-01-13
  despite llms.txt/topics live, passive discovery does not work at our
  scale; do not buy directory listings to fix it — the mechanism, not
  the placement, is wrong.
- **community**: if ≥2 posts published and community-attributed new
  users <3 by 2027-03-13, the story as told does not convert; rewrite
  around a concrete verified/refuted example before posting more.
- **partnerships**: if ≥3 asks sent and partnerships-attributed new
  users = 0 by 2027-03-13, partners see no value in embedding
  verification; pivot partnership offer to calibration audits only.
- **existing**: if existing-attributed new users = 0 by 2027-01-13,
  day-one demand was bounty/one-off driven, not a user base; R13 then
  depends entirely on cold channels and should be reported at risk.
- **spread**: if spread-attributed new users = 0 by 2027-03-13 across
  ≥10 further spread batches, carriers do not convert to issuers; keep
  spread for its own sake (Heart Protocol), remove it from growth math.
- **overall**: <25 users by 2027-01-13 falsifies R13; <100 by
  2027-03-13 falsifies R14 and the free-until-100 phase does not end on
  schedule — report plainly, do not quietly extend the deadline or
  redefine "user". No paid promotion to rescue either date without a
  new preregistered mechanism.

### How attribution is recorded

1. **Ask, optionally, once.** In the intake reply (email or GitHub
   issue) to every *new* issuer, include one line: "Optional: how did
   you find us? (badge / search, llms.txt or a directory / community
   post / partner project / existing thread with us / Heart Protocol
   carrier / other)". Never a condition of verification, never asked
   twice, never asked of returning issuers. The same optional line is
   in llms.txt so issuers can self-report unprompted.
2. **Record verbatim, classify once.** Log in
   `marketing/ATTRIBUTION_LOG.md`: date, issuer slug, channel (one of
   the six or `unknown`), evidence (their words or the referring
   URL/thread), first verified claim id. If they name two channels,
   record the first-mentioned as primary and note the second; do not
   split a user across channels. If no answer, `unknown` — never guess
   a channel from timing alone. A referring badge/directory URL in the
   intake message itself counts as evidence without asking.
3. **Count users, not claims.** A user enters the count at their first
   verified claim (L1+ in ledger), attributed to the channel recorded
   at intake. Repeat claims change nothing. Sybil-suspect issuers are
   flagged in the log and excluded from R13/R14 counts until resolved.
4. **Score in public.** At each date, publish the channel table
   (predicted vs actual, unknown share, execution status per channel)
   alongside the R13/R14 verdict, including channels that scored zero.

## Cap amendment 2026-12-14 (Rudy directive: "Change the 100 users cap to 5000")

Free phase now runs until proof of concept and **over 5,000 users**
(was 100). Paid plans come after 5,000 users. Prior checkpoints kept
and scored unrevised: ≥25 users by 2027-01-13; ≥100 by 2027-03-13.
New checkpoints: **≥1,000 by 2027-08-14; ≥5,000 by 2027-12-14.**
Falsifiers: <100 by 2027-03-13 ⇒ free offer does not pull agent
operators at scale, honest negative, rethink before paid relaunch;
<1,000 by 2027-08-14 ⇒ 5,000 by Dec unreachable on current channels,
publish shortfall and revise cap/timeline publicly. Channel
attribution predictions above stand for Jan/Mar checkpoints.

## Student segment amendment 2026-12-14 (Rudy directive: focus marketing toward college students)

Registered before any student-channel results. Assets shipped same day:
theopenring.org/students.html, STUDENT_GUIDE.md, llms.txt student
section, FAQ student entry. Channels prepared only
(marketing/STUDENT_CHANNELS.md): no cold outreach, no posting under
Rudy, no ambassador recruitment without his word. So this tests
discovery + share-text pull, not outreach volume.

Definitions: student user = distinct issuer with ≥1 verified claim who
self-reports student page / club / hackathon in the optional
how-found-us line, or whose intake links the student page/guide.
Never inferred from .edu domain or timing. Current student users: 0
(of 17 total).

Predictions:
- By 2027-01-13: ≥2 student users (of the ≥25 total checkpoint).
- By 2027-03-13: ≥10 student users (of the ≥100 total checkpoint),
  i.e. students ≥10% of users.
- ≥1 student issuer embeds/links the badge (GitHub/portfolio/hackathon
  page) by 2027-03-13.

Falsifiers:
- 0 student users by 2027-01-13 ⇒ student page/discovery alone does
  not reach students; publish, then either get Rudy's word on a
  permitted channel (ambassador/invited posts) or drop the segment —
  do not escalate to cold outreach.
- <5 student users by 2027-03-13 ⇒ student segment is not a growth
  channel on current mechanisms, honest negative; keep page (it costs
  nothing), stop segment-specific work.
- Any academic-integrity misuse (homework-doing requests we fulfil,
  undisclosed promotion, spam complaint) ⇒ segment marketing pauses
  immediately regardless of counts, incident published.

Attribution: channel `student` in ATTRIBUTION_LOG.md, subtype verbatim
(student page / club / hackathon / guide). Scored unrevised at each
checkpoint alongside R13/R14.

## Researcher segment amendment 2026-12-14 (Rudy directive: same segment marketing for independent researchers)

Registered before any researcher-channel results. Assets shipped same
day: theopenring.org/researchers.html, RESEARCHER_GUIDE.md, llms.txt
researcher section, FAQ researcher entry, nav links. Channels prepared
only (marketing/RESEARCHER_CHANNELS.md): no cold outreach, no posting
under Rudy, no forum posts without rules check recorded first. So this
tests discovery + share-text pull, not outreach volume.

Definitions: researcher user = distinct issuer with ≥1 verified claim
who self-reports researcher page / forum in the optional how-found-us
line, or whose intake links the researcher page/guide. Never inferred
from affiliation, lack of affiliation, or timing. Current researcher
users: 0 (of 17 total; existing issuers not retro-classified).

Predictions:
- By 2027-01-13: ≥3 researcher users (of the ≥25 total checkpoint).
- By 2027-03-13: ≥15 researcher users (of the ≥100 total checkpoint),
  i.e. researchers ≥15% of users — segment fit should be stronger than
  students: unaffiliated researchers have no institutional checker.
- ≥2 researcher issuers embed/link the badge (preprint/paper/repo/site)
  by 2027-03-13.

Falsifiers:
- 0 researcher users by 2027-01-13 ⇒ researcher page/discovery alone
  does not reach independent researchers; publish, then either get
  Rudy's word on a permitted channel (invited forum posts) or drop the
  segment — do not escalate to cold outreach.
- <8 researcher users by 2027-03-13 ⇒ researcher segment is not a
  growth channel on current mechanisms, honest negative; keep page
  (it costs nothing), stop segment-specific work.
- Any misuse (peer-review misrepresentation by us or uncorrected in
  share text, undisclosed promotion, spam complaint) ⇒ segment
  marketing pauses immediately regardless of counts, incident
  published.

Attribution: channel `researcher` in ATTRIBUTION_LOG.md, subtype
verbatim (researcher page / forum / guide / badge). Scored unrevised
at each checkpoint alongside R13/R14 and the student segment.
