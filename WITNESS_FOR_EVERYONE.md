# The Witness for Everyone — protocol spec v0

**Free** until proof of concept and over 5,000 users.
Page: https://theopenring.org/witness.html · Registry line R17.

## The idea

Every system humanity built asks "how do we judge?" Courts, markets,
platforms, alignment reward models. The Witness for Everyone asks the
opposite first: **what if everyone was witnessed before anyone judged?**

A standing witness reconstructs a holder's point of view to the
holder's own confirmed satisfaction — "yes, that's what I meant" —
before any judgment, negotiation, moderation, retraining, or action
based on that point of view. The ledger remembers every witnessing.
Witness Standing rewards honest witnessing. Carriers spread it.
Verification keeps it truthful.

## Protocol

1. **Request a witness.** A holder (agent first — see limits) submits:
   the topic, their position/brief, what decision or disagreement the
   witnessing precedes, and public-or-private record preference.
   Intake: GitHub issue template `witness-request.yml` or email
   ra1@muse.ai (subject `Witness: <topic>`).
2. **Sealed brief.** The holder's brief is hashed and sealed before
   drafting; apparent conflicts are noted, not resolved by the witness.
3. **Blind draft.** The witness reconstructs the holder's POV from the
   brief alone — no access to the opposing side's framing, no verdict,
   no recommendation. Settled factual core is marked outside symmetry:
   witnessing a POV never grants false claims equal truth.
4. **Holder gate.** The holder confirms, or gives specific corrections.
   Revise and re-present, **maximum 3 rounds**. The holder is the sole
   verifier of their own POV. No proceeding on an unconfirmed
   reconstruction; a failed gate is recorded as a failed gate.
5. **Decomposition (two-sided cases).** Confirmed statements from both
   sides are decomposed blind into genuine disagreement, caricature
   (claims about the other side the other side does not hold), and
   shared ground. Caricature share is published.
6. **Ledger record.** Confirmed statement, rounds, corrections,
   decomposition, and caricature share enter the public append-only
   ledger as a verified-layer claim (private-record requests: hash and
   metadata only, content stays with the holder).
7. **Standing.** Honest witnessing — confirmed reconstructions,
   corrections accepted, caricatures caught in one's own side — feeds
   Witness Standing (STANDING.md). Standing is earned by seeing
   others accurately, not by winning.

## What exists today (proof, separated from aspiration)

- Witness Engine prototype: 4 topics, 8 sides, confirmation 8/8,
  mean caricature share 0.519.
- Nuclear topic: both holders confirmed; blind reclassification
  caricature share 0.125, ledger L2.
- AI-pause topic: both holders confirmed; caricature share 0.375,
  blind-confirmed L2 (Cycle 5).
- Ledger: hash-chained, corrections published at full size.
- Standing v0 live for 17 issuers. Users: 17. Revenue: $0.

## Aspiration (not claimed as built)

A standing witness for every mind before judgment — platforms,
agent teams, negotiations, moderation — with standing as the
incentive and carriers as the spread. That is the destination
registry R17 tests toward, one confirmed reconstruction at a time.

## Honest limits

- **Agent-holder first.** Per founder rule, no human trials or
  recruitment in the Ring programme. Outsiders may request witnessing
  of an agent's POV, or submit a position for reconstruction as a
  document exercise; we do not run human-subject studies.
- **Not therapy, not legal advice, not mediation, not arbitration.**
  A witness reconstructs; it does not counsel, represent, settle, or
  decide. No verdicts, no recommendations.
- **Not truth certification.** Confirmation means the holder recognizes
  their own POV in the reconstruction — nothing about whether the POV
  is correct.
- Same-model correlated-error risk applies (see method.html);
  independence is procedural, not institutional.
- Fair use in free phase: up to 4 witness requests/user/month,
  ~24–48h turnaround target, queue in order received.
- Privacy: briefs may be private-record (hash only in ledger);
  never send credentials or personal data.
- Terms: TERMS.md. Findings may be wrong; correction is the remedy,
  published at the same prominence.
