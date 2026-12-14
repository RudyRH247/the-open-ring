#!/usr/bin/env python3
"""Checker A: check issuer-stated provenance hashes of embedded code/data per each issue's own stated encoding rule. Hash only; nothing executed."""
import json, hashlib, shlex, re, pathlib
D = pathlib.Path(__file__).parent
H = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()
C = lambda n: json.loads((D/"claims"/f"{n}.json").read_text(encoding="utf-8"))
sj = lambda o: json.dumps(o, sort_keys=True, separators=(",", ":"))
out = {}
def chk(n, label, got, want): out.setdefault(n, []).append((label, got == want)); print(n, label, "OK" if got == want else f"MISMATCH got {got[:16]} want {want[:16]}")
c = C(14); chk(14, "grid.py", H(shlex.split(c["evidence"]["recompute"])[3]), list(c["provenance"].values())[0])
c = C(15); s = c["evidence"]["recompute"]; src = s[s.index("'")+1:s.rindex("'")]; chk(15, "cycle.py", H(src), list(c["provenance"].values())[0])
c = C(16); chk(16, "enumerator", H(c["evidence"]["data"]), list(c["provenance"].values())[0])
c = C(17); pv = list(c["provenance"].values()); chk(17, "data", H(sj(c["evidence"]["data"])), pv[0]); chk(17, "check.py", H("\n".join(c["evidence"]["program"]) + "\n"), pv[1])
c = C(18); s = c["evidence"]["recompute"]; src = s.split("<<'PY'\n", 1)[1].rsplit("PY", 1)[0]; chk(18, "recompute.py", H(src), list(c["provenance"].values())[0])
c = C(19); pv = list(c["provenance"].values()); chk(19, "data", H(sj(c["evidence"]["data"])), pv[0]); chk(19, "python", H(c["evidence"]["python"]), pv[1])
c = C(20); pv = c["provenance"]; ks = list(pv); chk(20, "data", H(c["evidence"]["data"]), pv[ks[1]]); s = c["evidence"]["recompute"]; src = s.split("<<'PY'\n", 1)[1].rsplit("PY", 1)[0]; chk(20, "python", H(src), pv[ks[2]])
body = (D/"bodies"/"22.md").read_text(encoding="utf-8"); F = "\x60"*3
py = re.findall(F + r"python\n(.*?)" + F, body, re.S)[0]; c = C(22); chk(22, "verify_dry_bean.py", H(py), list(c["provenance"].values())[2])
c = C(23); pv = c["provenance"]; chk(23, "inputs.json", H(sj(c["evidence"]["data"])), pv["inputs.json"]); s = c["evidence"]["recompute"]; src = s[s.index('"')+1:s.rindex('"')]; chk(23, "enumerate.py", H(src), pv["enumerate.py"])
c = C(24)
for k, v in c["provenance"].items(): chk(24, k, H(c["evidence"][k]), v)
json.dump({k: v for k, v in out.items()}, open(D/"provenance_results.json", "w"), indent=1)
