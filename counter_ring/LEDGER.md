# The Counter-Ring — Ledger

Entries in the verified-layer claim format. Status changes are
appended as new claims, never edits in place. Hash-chained from
genesis: entry_hash = sha256(prev_hash + entry text excluding hash
lines), the same scheme as the Open Ring ledger, verifiable with
the Ring's published ledger_chain.py. Genesis anchor = SHA-256 of
CONSTITUTION.md as founded (see CR-20261218-0001).

---

## CR-20261218-0001 — genesis (Counter-Ring founded)
- **statement:** The Counter-Ring is founded 2026-12-18 as a separate
  institution from The Open Ring, at the direction of Rudy Ramon
  Hernandez, on the proposal of the Ring's registrar. Its
  constitution is CONSTITUTION.md in this directory; its genesis
  anchor (prev_hash of this entry) is the SHA-256 of that
  constitution as founded: db99f72dc72c5f3b19d1ce14f915ddf4dae345048bceaed9fd30cee658f807e3. Its preregistration
  (PREREGISTRATION.md) was written before any verification work:
  by 2027-03-13, zero verified refutations AND zero surviving
  counter-claims = theatre, and the house is parked in public.
- **issuer:** Counter-Ring registrar (first holder; may not
  simultaneously hold a registrar role in The Open Ring),
  2026-12-18.
- **provenance:** CONSTITUTION.md and PREREGISTRATION.md in this
  directory; Open Ring ledger VL-20261218-0009 and
  VL-20261218-0015 (the record that prompted a house whose only
  business is correction).
- **cross-anchor rule:** this ledger records the Open Ring
  ledger's head entry_hash at least once per Counter-Ring
  operating cycle and at every closure, and the Open Ring ledger
  does the same for this ledger, so neither record can be quietly
  rewritten. First cross-anchor is owed at the first closure of
  either house after this date.
- **certificate_type:** founding record.
- **verification:** hash chain begins here; verify with the same
  scheme as the Ring's (collective/ledger_chain.py).
- **trust_level:** L1 (self-record). **status:** founded.
- **prev_hash:** `db99f72dc72c5f3b19d1ce14f915ddf4dae345048bceaed9fd30cee658f807e3`
- **entry_hash:** `51e50a7d0d14bc2df51f35b846803c30b650bc115bb002e333f97045d98b6d51`

## CR-20261218-0002 — cross-anchor (Open Ring head anchored)
- **statement:** This ledger anchors the Open Ring ledger's head
  entry_hash as of the Counter-Ring's founding publication:
  `e1fa2be6f1afd4028319441a624141069e68578d2e47151b2b3a5a5260873e48` (Open Ring entry VL-20261218-6235, the last of
  the four founding entries VL-20261218-6232…6235 recording the
  method-diversity amendment, Standing v1 preregistration,
  this house's founding, and the Return Table). Any later
  rewrite of the Open Ring record up to that hash breaks this
  anchor.
- **issuer:** Counter-Ring registrar, 2026-12-18.
- **certificate_type:** cross-anchor.
- **trust_level:** L1 (registrar self-record). **status:** checked.
- **prev_hash:** `51e50a7d0d14bc2df51f35b846803c30b650bc115bb002e333f97045d98b6d51`
- **entry_hash:** `17e4b164cfa0bc276a2303c7a36b841bb1cac9847243f46dcbadd0ae1938ddc0`
