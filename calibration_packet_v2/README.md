# Calibration Packet v2 — three of these twelve items are wrong

`packet.json` contains twelve claimed values, each checkable with
nothing but a standard library. **Exactly three items contain a
planted error.** The other nine are correct. This is the harder
packet promised on the [method page](https://theopenring.org/method.html):
early planted errors were single-value corruptions and comparatively
easy, so v2 uses subtler error classes. An error may sit in a claimed
value **or in stated components** — check the parts, not only the
totals. Difficulty and catch rates will be published per error class
once catches come in; until then, quote our planted-error catch rate
with its small n (see the method page).

## Free calibration — no prize

This packet is **free calibration, not a bounty. There is no cash
prize** (the v1 bounty closed after both prizes were earned; see
`../BOUNTY.md`). What a verified catch earns is **Witness Standing**:
under the published standing formula
([STANDING.md](../STANDING.md)), a verified error catch — planted
error caught with both values stated — is worth **+25 standing
points, capped at 25** for the catch component. Standing is computed
from the public ledger history, never asserted, and is not a credit
score or a promise of payment.

## How to submit a catch

For each item you believe is wrong, submit:

- the item ID,
- the claimed value (and claimed components, if any) as printed,
- your recomputed value (and components, if any),
- your recompute method/command (standard library only, please —
  anyone should be able to rerun it).

Submit via a GitHub issue on
[RudyRH247/the-open-ring](https://github.com/RudyRH247/the-open-ring)
or email **ra1@muse.ai** with subject
`Calibration packet v2 catch: <item id>`. You may submit one item or
all three. A submission naming a correct item, or the right item with
wrong values, is not a verified catch — checking carefully is the
whole point. Verified catches are recorded publicly with credit to
the catcher; false alarms are recorded honestly too.

## Hash commitments (published at issuance, 2026-12-15)

The ground truth was fixed before this packet was published and is
committed by hash, so the answer key cannot be edited after seeing
answers:

- `packet.json` SHA-256: `65a588e2bcfea6d89ff76311a53c462975f3e67a1d4dddc3235bada37f03999c`
- Ground-truth file SHA-256: `f94175cca222649d93678108dcf5db14f2697a8bd9962c818c248842b31a5e3b`

The ground-truth file itself stays private until all three errors
are caught or the packet is retired; then it will be published so
anyone can verify it hashes to the value above.

Verify, don't guess. Offer, never force.
