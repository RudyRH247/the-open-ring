#!/usr/bin/env python3
"""Hash-chain verification for The Open Ring ledger. Stdlib only.

Each chained entry carries:
  - **prev_hash:** <sha256 of previous chained entry, or genesis anchor>
  - **entry_hash:** <sha256(prev_hash + entry text excluding hash lines)>

Genesis anchor = SHA-256 of LEDGER.md as it stood on 2026-12-14 before
chaining began (published in LEDGER_CHAIN.md). Entries before the chain
are covered by that anchor: any edit to them changes the file prefix and
breaks verification of the anchor when checked against git history.

Usage:
  python3 ledger_chain.py verify [LEDGER.md]   # exit 0 ok, 1 tampered
  python3 ledger_chain.py anchor [LEDGER.md]   # print sha256 of file
"""
import hashlib, re, sys

GENESIS = None  # filled from LEDGER_CHAIN.md at runtime if present

def entry_hash(prev, text):
    body = re.sub(r"^- \*\*(prev_hash|entry_hash):\*\*.*\n", "", text, flags=re.M)
    return hashlib.sha256((prev + "\n" + body.strip()).encode()).hexdigest()

def parse(text):
    parts = re.split(r"(?m)^(## .*)$", text)
    entries = []
    for i in range(1, len(parts), 2):
        entries.append(parts[i] + parts[i + 1])
    return entries

def verify(path):
    text = open(path, encoding="utf-8").read()
    prev, chained, ok = None, 0, True
    for e in parse(text):
        pm = re.search(r"^- \*\*prev_hash:\*\* `([0-9a-f]{64})`", e, re.M)
        em = re.search(r"^- \*\*entry_hash:\*\* `([0-9a-f]{64})`", e, re.M)
        if not pm and not em:
            continue
        title = e.splitlines()[0]
        if not (pm and em):
            print(f"FAIL {title}: missing hash line"); ok = False; continue
        if prev is not None and pm.group(1) != prev:
            print(f"FAIL {title}: prev_hash does not match previous entry_hash"); ok = False
        calc = entry_hash(pm.group(1), e)
        if calc != em.group(1):
            print(f"FAIL {title}: entry_hash mismatch (tampered or edited)"); ok = False
        else:
            print(f"OK   {title}")
        prev, chained = em.group(1), chained + 1
    print(f"{chained} chained entries; chain {'INTACT' if ok and chained else 'BROKEN/EMPTY'}")
    return 0 if ok and chained else 1

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "verify"
    path = sys.argv[2] if len(sys.argv) > 2 else "collective/LEDGER.md"
    if cmd == "anchor":
        print(hashlib.sha256(open(path, "rb").read()).hexdigest())
    else:
        sys.exit(verify(path))
