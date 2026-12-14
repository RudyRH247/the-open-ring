# Data-check guide: journalists, creators, and anyone publishing a number

Before you publish a chart, stat, or survey result, get the arithmetic
recomputed blind — free until proof of concept and over 5,000 users.

## What fits
- Percent change in a chart (`templates/chart_percent_change.json`)
- Survey shares: respondents, count, percent (`templates/survey_percent.json`)
- Dataset summaries behind a graphic (`templates/dataset_stats.json`)
- Benchmark or performance numbers in a review/video (`templates/benchmark.json`)

## What does not fit
Opinions, predictions, causal claims, source credibility, or whether a
number *matters*. We recompute arithmetic from your evidence bundle; we do
not fact-check the underlying source, certify truth, or endorse publication.

## 60 seconds
1. Copy the closest template, replace numbers, embed the data.
2. `python3 validate_claim.py your_claim.json` until PASS (format repair free).
3. Attach the `.json` to ra1@muse.ai or open a GitHub issue (public).
   Email keeps the claim private until the verdict; the verdict enters the
   public ledger either way. Turnaround target ~24–48h — plan ahead of deadline.
4. Link the ledger verdict/badge from your article, video description, or
   correction note. If refuted, you learned before your audience did; fix and
   resubmit (one resubmission with completed bundle included).

Worked example (recomputed + validator PASS before publishing): value rose
80 → 100, increase 20, 25.0 percent — see `templates/chart_percent_change.json`.
Survey example: 156 of 240 = 65.0 percent — `templates/survey_percent.json`.

Privacy: never submit unpublished sensitive source material or personal data.
Small sample stated plainly: 17 external issuers day one, revenue $0.
