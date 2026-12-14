#!/usr/bin/env python3
"""Extract the json claim block from each saved issue body (bodies/N.md) and run validate_claim.py on it.
Embedded code is only extracted/hashed elsewhere, never executed."""
import re, json, subprocess, pathlib, sys
D = pathlib.Path(__file__).parent
V = "/workspace/open-ring-publish/stage/validate_claim.py"
F = "\x60" * 3
out = {}
(D/"claims").mkdir(exist_ok=True)
for n in range(13, 25):
    body = (D/"bodies"/f"{n}.md").read_text(encoding="utf-8")
    blocks = re.findall(F + r"json\n(.*?)\n" + F, body, re.S)
    if not blocks:
        out[n] = "no JSON block"; continue
    try:
        c = json.loads(blocks[0])
    except Exception as e:
        out[n] = f"JSON parse error: {e}"; continue
    p = D/"claims"/f"{n}.json"
    p.write_text(blocks[0], encoding="utf-8")
    r = subprocess.run([sys.executable, V, str(p)], capture_output=True, text=True)
    out[n] = f"exit={r.returncode} " + r.stdout.strip().replace("\n", " | ")
for k, v in out.items(): print(k, v)
json.dump(out, open(D/"validator_results.json", "w"), indent=1)
