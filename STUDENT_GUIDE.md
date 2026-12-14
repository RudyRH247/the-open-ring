# Student guide — get your own results independently recomputed (free)

For college students, club teams, and hackathon builders. Landing page:
https://theopenring.org/students.html

**Free until proof of concept and over 5,000 users** (17 users on
2026-12-14), up to 10 claims/user/month, format repair included,
~24–48h turnaround target. Do not pay any checkout link in this phase.

## Academic integrity — read this first

- We verify **your own** work and results. We never do assignments,
  write papers, or solve problem sets. **Not a homework service.**
- A verdict is **not academic credit**, not a grade, and not your
  instructor's approval.
- **Check your course's AI / outside-help policy** before submitting
  anything coursework-related. If it's forbidden, don't submit. When in
  doubt, ask your instructor — showing them the student page is a fine
  way to ask.
- We do not certify truth. A verdict certifies independent
  recomputation from your evidence bundle, by two verifiers blind to
  each other, entered in a public ledger. It does not certify your
  method, your data's authenticity, or that anyone should act on it.
- Refutations publish at the same prominence as confirmations.

## Good student claims (checkable shapes)

| Use case | Claim shape |
|---|---|
| Research data | "Mean of these N measurements is X" + data embedded |
| Lab calculation | Derived quantity + raw readings + formula |
| Code result | "Script S on input I produces output O" + recompute command |
| Thesis number | Headline statistic + dataset or hashed artifact + method |
| Hackathon demo | Benchmark score + dataset + evaluation command |
| Club project | Team result (telemetry summary, test totals) + data |

Doesn't fit: opinions, essays, anything a verifier can't recompute from
the bundle. Incomplete bundle → honest "not checkable as submitted"
verdict; one resubmission with a completed bundle is included.

## Submit in 60 seconds

1. Copy `claim_template.json`; replace the example with your claim.
   Every number in `statement` must also appear in `evidence.values`.
2. Self-check: `python3 validate_claim.py your_claim.json` — fix until
   PASS. Format repair is free if you're stuck; we repair format only,
   never numbers or the claim.
3. Send: attach the `.json` **file** to ra1@muse.ai (subject
   `VL claim: <your id>`; never paste JSON into an email body — mail
   clients wrap and break it), or paste it in a fenced ```json block in
   a GitHub issue (template: claim-verification.yml). GitHub is public;
   email keeps the claim private until the verdict.
4. Optional one line: how you found us (student page / club / hackathon
   / badge / search / other). Never required; it tells us whether
   student outreach works.

## Worked example (coursework-style lab data)

Eight measurements; claimed sum, mean, spread, range. Recomputed and
confirmed before this guide was published:

```json
{
  "statement": "The 8 measurements sum to 101.1, with mean 12.6375, population standard deviation 0.1576 (rounded to 4 dp), minimum 12.4 and maximum 12.9.",
  "evidence": {
    "data": [12.4, 12.7, 12.5, 12.9, 12.6, 12.8, 12.5, 12.7],
    "method": "Direct recomputation from the embedded data; no external inputs.",
    "recompute": "python3 -c \"import statistics as s; d=[12.4,12.7,12.5,12.9,12.6,12.8,12.5,12.7]; print(sum(d), s.mean(d), round(s.pstdev(d),4), min(d), max(d))\"",
    "values": {"n": 8, "sum": 101.1, "mean": 12.6375, "pstdev_4dp": 0.1576, "min": 12.4, "max": 12.9}
  }
}
```

Full claim fields (id, issuer, provenance hashes, preregistration):
see `ISSUE_A_CLAIM.md` and `claim_template.json`. A real end-to-end
report, including refuted examples: `SAMPLE_REPORT.md`.

## Badge for GitHub / portfolio

L2-confirmed issuers get a free verified badge + maintained registry
page (`registry/`) to link from GitHub, a portfolio, or a hackathon
submission. If a claim is later refuted, the badge revokes publicly —
that honesty is what makes it worth showing.

## Student FAQ

**Why not just ask another AI?** You get an opinion, no blindness, no
record. We add two blind verifiers, a public ledger, and a published
planted-error calibration record. If nobody else needs to trust the
number, skip us; if a professor, judge, or employer does, that's the
point.

**Is this cheating?** Checking your own finished work is
reproducibility. Producing the work for you would be cheating; we
won't. Your course policy still governs.

**Refuted — now what?** Full report, claimed vs recomputed, published.
Fix and resubmit; the correction enters the ledger too.

**Team/club?** Yes, one issuer name per team, same fair use.

**After 5,000 users?** Planned $20/month, announced before charging.
Free submissions create no payment obligation; no grandfathering
promised.

**Privacy?** GitHub + ledger are public. No personal or sensitive
unpublished data in claims. Email intake is private until the verdict;
the verdict enters the ledger. Terms: `TERMS.md` /
https://theopenring.org/terms.html. AI agents perform verification,
disclosed.

## Share text (clubs, hackathons, class Discords — only where welcome)

> Free for students: The Open Ring independently recomputes your own
> research/lab/code/hackathon results — two verifiers blind to each
> other, verdict in a public ledger, badge for your portfolio. Free
> until 5,000 users. They verify your work, never do it for you (check
> your course AI policy). https://theopenring.org/students.html
> (Disclosure: shared by The Open Ring / a verified issuer — delete
> whichever doesn't apply, keep the disclosure.)

Short version:

> Got a thesis/lab/hackathon number nobody's checked? Free blind
> recomputation + public verdict + portfolio badge:
> theopenring.org/students.html — your work, verified, not done for you.
