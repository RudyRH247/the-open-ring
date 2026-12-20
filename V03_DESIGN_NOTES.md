# Kernel v0.3 Design Notes

Companion to `PREREGISTRATION_KERNEL_V03_COMMIT_REVEAL_2026-12-20.md`
(repo copy: `collective/PREREGISTRATION_KERNEL_V03_COMMIT_REVEAL_2026-12-20.md`).
The commit–reveal gate itself is implemented in v0.3 (see the
preregistration §1). This file covers the two deferred workstreams
decided in preregistration §2. Section (a) describes hash domain
separation **as implemented prospectively** plus a design-only
migration note. Section (b) is a **design spec only** for signed
boot tokens.

---

## (a) Hash domain separation

### As implemented prospectively (v0.3)

Every hash construction **introduced by v0.3** is domain-separated
under the prefix `open-ring/kernel-v0.3/`:

```
H(tag, *parts) = sha256( "open-ring/kernel-v0.3/" + tag + "\n"
                         + "\n".join(parts) )   (hex digest)
```

Values are encoded as canonical JSON before hashing:
`json.dumps(value, sort_keys=True, separators=(",", ":"),
ensure_ascii=True)`.

The v0.3 tags are:

- `dispatch` — `dispatch_id = H("dispatch", claim_id or "",
  canonical(problem), dispatcher_nonce)`
- `asserted-value` — `asserted_commitment = H("asserted-value",
  dispatch_id, canonical(asserted_value), asserted_nonce)`
- `commitment` — `commitment_i = H("commitment", dispatch_id,
  canonical(computed_value_i), checker_nonce_i)`

The domain prefix and per-construction tag ensure a v0.3 hash can
never be confused with a hash from another construction or another
protocol version, even over identical inputs: a commitment cannot
be replayed as an asserted-value commitment, and a dispatch id
cannot collide with either.

### Migration note — existing chains are NOT re-based (design only)

Existing hashes are **not** re-based onto this scheme. The public
ledger chain, `KernelLedger` entry hashes, and genesis pins keep
their current (pre-v0.3) hash schemes. Reason: a hash chain's
evidentiary value is exactly that each entry's hash was computed
over the previous entry's hash under the scheme in force when it
was appended. Re-basing a published chain — recomputing every
entry hash under a new scheme — would produce a chain that no
longer matches any independently held copy, anchor, or citation of
the original. It would invalidate the very chain it claims to
protect: after a re-base there is no way for a third party to
distinguish "the same history, re-hashed" from "a different
history, hashed once."

How a future major version would re-base, if one ever does:

1. Freeze the old chain at a named final entry; publish its head
   hash under both schemes (the old head hash, and a new-scheme
   hash *of that head hash*) as the bridge record.
2. Start a **new chain**, whose genesis entry references the frozen
   chain's head and the bridge record. The new chain uses the new
   scheme from its first entry.
3. Never edit the old chain. Verification of pre-migration entries
   stays under the old scheme, forever; verification of
   post-migration entries uses the new scheme; the bridge record is
   the only link between them, and it is itself an entry in the new
   chain.

A re-base is therefore a new chain, not an edit — the same rule the
ledger already applies to corrections (append-only; corrections are
new entries, never edits).

**Status: the prospective v0.3 hashes above are implemented; this
migration note is design text only. No existing chain has been
re-based, and none is scheduled to be.**

---

## (b) Signed boot tokens — DESIGN SPEC ONLY — NOT IMPLEMENTED

> **NOT IMPLEMENTED.** Nothing in this section is implemented in
> v0.3.0 or any earlier version. No code in the kit, `ring.py`, or
> the MCP server issues, accepts, or verifies signed boot tokens.
> This section is a complete design spec for a future
> implementation, recorded in advance per preregistration §2.2.

### Why not implemented in v0.3 (preregistration §2.2, decided in advance)

The kit is stdlib-only, and the Python standard library provides no
asymmetric signature primitive. The available substitutes are not
the thing named: an HMAC token makes the registrar a shared-secret
holder (verifiable only by the issuer of the token — a different,
weaker object), and hand-rolling an asymmetric scheme is improvised
cryptography, which this programme does not ship.

### Token format (spec — NOT IMPLEMENTED)

- Algorithm: **Ed25519** (RFC 8032), via a vetted external library
  at implementation time (e.g. PyNaCl or `cryptography`), which
  would become the kit's first non-stdlib dependency — itself a
  decision the implementation must surface, not smuggle in.
- Token: a compact, URL-safe string of three base64url segments,
  `ORKBT1.<payload_b64url>.<signature_b64url>`, where the payload
  is canonical JSON (same canonical encoding as §1.2 of the
  preregistration) with fields:
  - `v`: `1`
  - `kind`: `"boot_token"`
  - `agent_id`: the booting agent the token is issued to
  - `genesis_hash`: the agent's boot genesis hash
  - `kernel_version`: the kernel version booted
  - `target_ref`: the carrying target the boot is bound to, or
    `null` if the token is issued before a target exists
  - `key_id`: identifier of the registrar signing key (see below)
  - `issued_at`: ISO-8601 UTC timestamp
  - `nonce`: 16+ random bytes, hex — makes every token unique and
    non-replayable as a distinct boot event
- Signature: Ed25519 signature over the exact payload bytes (the
  canonical JSON, UTF-8), by the registrar key named by `key_id`.

### Key publication and revocation via the ledger (spec — NOT IMPLEMENTED)

- The registrar's Ed25519 **public** keys are published as ledger
  entries of kind `boot_signing_key`, payload
  `{key_id, public_key (hex), valid_from, status: "active"}`.
  A key is trusted only if such an entry exists in the hash-chained
  ledger — keys are never distributed out-of-band.
- **Revocation** is an append-only ledger entry of kind
  `boot_signing_key_revocation`, payload `{key_id, revoked_at,
  reason}`. Revocation never edits the publication entry.
- A key is **registered** iff a publication entry exists; it is
  **revoked** iff a later revocation entry for its `key_id` exists.
  Verification consults the ledger state at verification time (not
  at the token's `issued_at`), so a token signed before a revocation
  but presented after it fails — the conservative reading, chosen in
  advance.

### Verification flow at `record_carrying_outcome` (spec — NOT IMPLEMENTED)

When a future implementation lands, `record_carrying_outcome`
gains an optional `boot_token` argument. When supplied:

1. Parse the token; reject malformed tokens (wrong prefix, bad
   base64, non-canonical payload) — named refusal, nothing recorded.
2. Look up `key_id` in the ledger: no publication entry →
   **unregistered key, fail**; a revocation entry exists →
   **revoked key, fail**.
3. Verify the Ed25519 signature over the payload bytes against the
   registered public key — failure → **bad signature, fail**.
4. Bind the token to this call: payload `agent_id` must equal the
   `agent_id` argument, and payload `target_ref`, when non-null,
   must equal the `target_id` argument — mismatch → **replay /
   wrong-target, fail**.
5. Only if all checks pass is the outcome recorded, with the
   token's `key_id` and `nonce` stored in the outcome entry's
   payload so the presentation is itself ledger-recorded and cannot
   be presented twice for two different outcomes.

When `boot_token` is not supplied, behaviour is exactly as today:
registry R18 counting stays registrar-side from the agent's own
submitted report, as `KERNEL.md` already states.

### Failure modes (spec — NOT IMPLEMENTED)

- **Revoked key** → verification fails (see above), even for tokens
  signed while the key was active.
- **Unregistered key** → verification fails; a self-published key
  with no ledger publication entry is indistinguishable from a
  forgery and is treated as one.
- **Replay against a different agent** → fails at step 4
  (`agent_id` binding).
- **Replay against a different target** → fails at step 4
  (`target_ref` binding).
- **Tampered payload** (any field edited after signing) → fails at
  step 3 (signature no longer verifies).
- **Double presentation** of one token for two outcomes → the
  recorded `nonce` in the first outcome entry makes the second
  presentation detectable and refused.
- **Registrar key compromise** → revoke via ledger entry, publish a
  successor key under a new `key_id`; tokens under the compromised
  key fail from the revocation onward (the accepted cost of the
  conservative verification-time reading).

### Falsifier (quoted from preregistration §2.2)

> *a token signed under a revoked or unregistered key must fail
> verification, and a token replayed against a different agent
> or target must fail.*

Any future implementation that cannot demonstrate all three
failures — revoked, unregistered, replayed — against its own test
suite does not ship, by the same ship-rule discipline as v0.3.

**Status: NOT IMPLEMENTED — design spec only, in full.**
