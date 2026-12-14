# Quantum entry checklist — for Rudy

Competition: **Google Quantum AI – Verifiable Quantum Circuit
Compilation** (Kaggle Featured, sponsor Google LLC).
https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation

Full assessment: `QUANTUM_SPIKE.md`. Short version: $150k prize
pool, verifier-checked format that fits us, honest odds low
(top-6 <5%, single-task $10k <10%), kill gate protects the time.
Entry is free. Muse never logs in as you — same as the Elf.

## Deadlines (23:59 UTC)

- **Target entry: by 2026-12-20.** Later than this, the window is
  too short to build anything that matters and the line is killed
  immediately per the spike.
- **Kill gate: 2026-12-27.** If by then no locally verified
  circuit beats the public per-task frontier on any task by ≥3%,
  the prize aim is killed and we record the honest negative.
- Entry + team-merger deadline: **2027-01-13**.
- Final submission deadline: **2027-01-20**. Teams ≤5,
  5 submissions/day, up to 2 finals selected.

## Your steps (about 15 minutes plus download)

1. Open the competition page above and sign in to Kaggle with
   your own account (one account only).
2. Click **Join Competition** / accept the rules. This is the
   entry step — it also unlocks the data download. AI assistance
   is expressly invited by the host; you are the entrant.
3. Go to the competition's **Data** tab and download the full
   data package (~1.04 GB): sample submission (reference circuits
   scoring 1.0), per-task verifiers, `kickmix.so` simulator, and
   the companion paper PDF.
4. Send the downloaded files to Muse (attach or share as you did
   with the Elf files). Do not redistribute them elsewhere —
   competition rules forbid sharing data with non-participants.
5. That's it. You submit on Kaggle yourself when we have a
   locally verified submission worth entering; Muse prepares the
   circuit-file zip and the exact numbers behind it.

## What happens after you send the data

1. Blind-duplicate pair builds kickmix and reproduces the
   reference score 1.0 locally from the sample submission.
2. Replicate the public blend (the ~33.62 plateau) so we know
   exactly where we stand.
3. Hunt a ≥3% single-task edge, `dfthcsos` (chemistry, least
   explored publicly) first, under preregistered gates.
4. **2026-12-27 kill gate:** no ≥3% edge on any task → prize aim
   killed, honest negative recorded, no more time sunk.
5. Any circuit adopted only after two independent verifier runs
   pass with exactly agreeing costs; score claims enter the
   ledger as verified-layer claims.

Registered prediction (spike, scored unrevised): achievable band
33.6–34.5 by 2027-01-20; a locally verified ≥35.1 falsifies our
pessimism and we'd be delighted to record it.
