#!/usr/bin/env python3
"""Witness Standing v0 — recompute scores from standing.json. Stdlib only.
Formula (2026-12-14): verified L2 claims 40 first +10 each extra (cap 60);
verified error catch +25 (cap 25); correction contribution +15 (cap 15);
recorded clean validator format +10 (repaired/unrecorded +5 neutral); no refuted claims +10
(-10 per refutation, floor 0). Cap 100. No verified claim/catch = insufficient
history (null), not zero. Carrying (verifying others) reserved, 0 in v0."""
import json, pathlib
def score(d):
    v,c,corr,fmt,ref=d["verified_l2"],d["catches"],d["corrections"],d["format_clean"],d["refuted"]
    if v==0 and c==0: return None
    s=(min(40+10*(v-1),60) if v else 0)+min(25*c,25)+min(15*corr,15)
    s+=10 if fmt is True else 5  # repaired or unrecorded format: neutral 5, no credit for unrecorded
    s+=10 if ref==0 else max(0,10-10*ref)
    return min(s,100)
if __name__=="__main__":
    data=json.loads((pathlib.Path(__file__).parent/"standing.json").read_text())
    for d in data["issuers"]:
        got=score(d); assert got==d["standing_v0"],(d,got)
        print(f"{d['issuer']:28} {got if got is not None else 'insufficient history'}")
    print("OK: all scores recompute exactly")
