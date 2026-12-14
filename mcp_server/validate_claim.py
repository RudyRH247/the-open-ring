#!/usr/bin/env python3
"""Validate an external verified-layer claim (JSON) for The Open Ring.

Stdlib only. Usage: python3 validate_claim.py claim.json
Exit 0 = PASS (schema-valid; enters ledger at L0 pending blind check),
exit 1 = FAIL with reasons. PASS proves auditability, not truth.
Spec: verified_layer/SPEC.md v0.1. Trust is computed, never asserted:
an issuer-supplied trust_level above L0 without attestations fails.
"""
import json, re, sys

TYPES = {"result","ledger-entry","decomposition","finding",
         "trial-outcome","correction","challenge"}
CERTS = {"recomputation","formal-proof","dataset-hash",
         "witness-confirmation","arithmetic"}
REQUIRED = ["id","type","statement","issuer","provenance","evidence",
            "certificate_type"]
SHA = re.compile(r"^[0-9a-f]{64}$")
IDRE = re.compile(r"^VL-\d{8}-\d{4}$")
NUM = re.compile(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?(?:[eE][+-]?\d+)?")

def numbers_in(obj):
    """All numeric values (and numeric strings) in a JSON structure."""
    out = set()
    if isinstance(obj, bool):
        pass
    elif isinstance(obj, (int, float)):
        out.add(float(obj))
    elif isinstance(obj, str):
        for m in NUM.findall(obj):
            try: out.add(float(m.replace(",", "")))
            except ValueError: pass
    elif isinstance(obj, dict):
        for v in obj.values(): out |= numbers_in(v)
    elif isinstance(obj, list):
        for v in obj: out |= numbers_in(v)
    return out

def validate(c):
    errs, warns = [], []
    if not isinstance(c, dict):
        return ["claim is not a JSON object"], warns
    for f in REQUIRED:
        if f not in c or c[f] in (None, "", {}, []):
            errs.append(f"missing/empty required field: {f}")
    if errs:
        return errs, warns
    if not IDRE.match(str(c["id"])):
        errs.append("id must match VL-YYYYMMDD-NNNN (registrar may reassign on intake)")
    if c["type"] not in TYPES:
        errs.append(f"type '{c['type']}' not in {sorted(TYPES)}")
    if c["certificate_type"] not in CERTS:
        errs.append(f"certificate_type '{c['certificate_type']}' not in {sorted(CERTS)}")
    stmt = str(c["statement"])
    if len(stmt) < 20:
        errs.append("statement too short to be falsifiable")
    if not NUM.search(stmt) and c["type"] in ("result","finding","trial-outcome"):
        warns.append("statement carries no number; falsifiability is weak")
    # provenance: dict of source -> sha256, hashes well-formed
    prov = c["provenance"]
    if not isinstance(prov, dict):
        errs.append("provenance must be an object mapping source -> sha256")
    else:
        for src, h in prov.items():
            if not SHA.match(str(h)):
                errs.append(f"provenance['{src}'] is not a SHA-256 hex digest")
    # evidence bundle present and self-contained enough to check
    ev = c["evidence"]
    if not isinstance(ev, dict):
        errs.append("evidence must be an object (the bundle an auditor needs)")
    else:
        if not any(k in ev for k in ("recompute","command","method","data","values")):
            errs.append("evidence needs at least one of: recompute/command/method/data/values")
    # component-provenance: every number asserted in the statement must
    # trace to evidence or provenance (VL-002 rule). Small integers that
    # are structural (dates, counts of fields) still must trace; issuers
    # embed them in evidence.values. Tolerance for float formatting.
    if isinstance(ev, dict):
        traceable = numbers_in(ev)
        for m in NUM.findall(stmt):
            try: v = float(m.replace(",", ""))
            except ValueError: continue
            if not any(abs(v - t) <= max(1e-9, abs(v) * 1e-9) for t in traceable):
                errs.append(f"component-provenance: number {m} in statement "
                            f"does not trace to evidence bundle")
    # trust computed, never asserted
    tl = str(c.get("trust_level", "L0")).upper()
    atts = c.get("verification") or []
    confirms = [a for a in atts if isinstance(a, dict)
                and a.get("verdict") == "confirm"]
    computed = "L2" if len(confirms) >= 2 else "L1" if confirms else "L0"
    if tl not in ("L0","L1","L2","L3"):
        errs.append(f"trust_level '{tl}' invalid")
    elif tl > computed and not (tl == "L3" and computed == "L2"
                                and c["certificate_type"] in
                                ("formal-proof","recomputation")):
        errs.append(f"trust_level {tl} asserted but attestations support "
                    f"only {computed}; trust is computed, never asserted")
    if c["type"] in ("correction","challenge") and not (
            c.get("supersedes") or c.get("challenges")):
        errs.append(f"{c['type']} claim must name supersedes/challenges target")
    return errs, warns

def main(argv):
    if len(argv) != 2:
        print(__doc__); return 2
    try:
        claim = json.load(open(argv[1]))
    except Exception as e:
        print(f"FAIL: cannot read JSON: {e}"); return 1
    errs, warns = validate(claim)
    for w in warns: print(f"WARN: {w}")
    if errs:
        print("FAIL:")
        for e in errs: print(f"  - {e}")
        return 1
    print(f"PASS: {claim['id']} is schema-valid and auditable. "
          f"Enters at L0; trust rises only via blind attestation.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
