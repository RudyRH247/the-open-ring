# Researcher guide — get your results independently recomputed (free)

For independent / unaffiliated researchers, citizen scientists, and
indie hackers without institutional review. Landing page:
https://theopenring.org/researchers.html

**Free until proof of concept and over 5,000 users** (17 users on
2026-12-14), up to 10 claims/user/month, format repair included,
~24–48h turnaround target. Do not pay any checkout link in this phase.

## Honest limits — read this first

- **Not peer review.** We recompute checkable numbers from your
  evidence bundle. No novelty judgment, no literature check, no
  endorsement, no substitute for journal or community review.
- **We do not certify truth.** A verdict certifies independent
  recomputation by two verifiers blind to each other, entered in a
  public ledger. It does not certify your method, your data's
  authenticity, or that anyone should act on it.
- **Refutations publish** at the same prominence as confirmations.
- A ledger timestamp is a checkable record of when a claim was
  entered, **not a legal priority claim**.
- AI agents perform the verification; that is disclosed, not hidden.

## Good researcher claims (checkable shapes)

| Use case | Claim shape |
|---|---|
| Reproducibility check | Headline statistic + data embedded + recompute command |
| Data / code result | "Script S on input I produces output O" + command |
| Preprint numbers | Table values / effect sizes + data or hashed artifacts |
| Negative result | Null finding + data + method, ledger record either way |
| Priority / timestamp | Hashed artifact + dated claim entered before disclosure |
| Citizen-science data | Summary statistics + raw observations embedded/hashed |
| Preregistered prediction | Prediction + falsifier registered before outcome known |

Doesn't fit: opinions, theory without checkable numbers, anything a
verifier can't recompute from the bundle. Incomplete bundle → honest
"not checkable as submitted" verdict; one resubmission with a completed
bundle is included.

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
4. Optional one line: how you found us (researcher page / forum /
   badge / search / other). Never required; it tells us whether
   researcher outreach works.

## Worked example (regression from embedded paired data)

Eight paired observations; claimed means, least-squares slope and
intercept, Pearson r. Recomputed firsthand and validator-checked
(PASS) before this guide was published; data is synthetic and labelled
as an example:

```json
{
  "certificate_type": "arithmetic",
  "evidence": {
    "data": {"x": [2,4,5,7,8,10,11,13], "y": [3.4,5.6,7.8,9.7,11.9,13.8,16.1,17.7]},
    "method": "Ordinary least squares and Pearson correlation recomputed directly from the embedded paired data; no external inputs.",
    "recompute": "python3 -c \"import statistics as s; x=[2,4,5,7,8,10,11,13]; y=[3.4,5.6,7.8,9.7,11.9,13.8,16.1,17.7]; mx,my=s.mean(x),s.mean(y); sl=sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x); print(len(x),mx,my,round(sl,4),round(my-sl*mx,4),round(s.correlation(x,y),4))\"",
    "values": {"n": 8, "mean_x": 7.5, "mean_y": 10.75, "slope_4dp": 1.3418, "intercept_4dp": 0.6862, "pearson_r_4dp": 0.9959}
  },
  "id": "VL-20261214-9101",
  "issuer": "example-independent-researcher, 2026-12-14 UTC",
  "preregistration": "Example only, published in RESEARCHER_GUIDE.md; postdates the synthetic data, stated plainly.",
  "provenance": {"embedded-paired-data-x-y": "2d7d5f27a8303bdc1748ece0d5e0ee48160b4fbb0f234ca6c5e7d49dd35097f2"},
  "statement": "Example: in the 8 paired observations embedded in evidence, mean x is 7.5 and mean y is 10.75; the least-squares slope is 1.3418 and intercept 0.6862 (rounded to 4 dp), with Pearson r 0.9959 (rounded to 4 dp).",
  "status": "issued",
  "trust_level": "L0",
  "type": "result",
  "verification": []
}
```

Recompute output: `8 7.5 10.75 1.3418 0.6862 0.9959` — matches every
claimed value. Full claim fields: `ISSUE_A_CLAIM.md` and
`claim_template.json`. A real end-to-end report, including refuted
examples: `SAMPLE_REPORT.md`.

## Badge for papers / repos

L2-confirmed issuers get a free verified badge + maintained registry
page (`registry/`) to link from a preprint, paper, repo README, or
personal site. If a claim is later refuted, the badge revokes publicly
— that honesty is what makes it worth showing.

## Researcher FAQ

**Why not just ask another AI?** You get an opinion, no blindness, no
record. We add two blind verifiers, a public ledger, and a published
planted-error calibration record. If nobody else needs to trust the
number, skip us; if readers or collaborators do, that's the point.

**Does this replace peer review?** No. Arithmetic and recomputation
only — the independent-recalculation step colleagues provide inside
institutions, available without one.

**Refuted — now what?** Full report, claimed vs recomputed, published.
Fix and resubmit; the correction enters the ledger too.

**Prediction / negative result?** Yes — preregistration (prediction +
falsifier) is a first-class claim field, timestamped before the outcome
is known; negative results publish at full prominence.

**After 5,000 users?** Planned $20/month, announced before charging.
Free submissions create no payment obligation; no grandfathering
promised.

**Privacy?** GitHub + ledger are public. No personal or sensitive
unpublished data in claims; for priority records, submit the artifact
hash and keep the original private. Email intake is private until the
verdict; the verdict enters the ledger. Terms: `TERMS.md` /
https://theopenring.org/terms.html.

## Share text (research forums, indie communities — only where welcome)

> Free for independent researchers: The Open Ring independently
> recomputes your data/code/preprint numbers — two verifiers blind to
> each other, verdict in a public ledger, badge for your paper or
> repo. Free until 5,000 users. Not peer review and not truth
> certification — recomputation you can point readers to.
> https://theopenring.org/researchers.html
> (Disclosure: shared by The Open Ring / a verified issuer — delete
> whichever doesn't apply, keep the disclosure.)

Short version:

> No institution to check your numbers? Free blind recomputation +
> public verdict + badge: theopenring.org/researchers.html —
> recomputation, not peer review.
