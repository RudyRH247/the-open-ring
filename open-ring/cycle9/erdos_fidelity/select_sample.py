#!/usr/bin/env python3
"""select_sample.py -- Erdos fidelity pilot: deterministic eligibility + draw. Needs: python3, pyyaml, network.
Writes nothing into git-tracked paths; third-party bytes go to --out (default ./work/pins, gitignored).
Usage: python3 select_sample.py [--out DIR]
"""
import sys, re, json, hashlib, urllib.request, urllib.error, concurrent.futures as cf, os, yaml
TEORTH = "9cbf9de74a6246129350cfd18f1b6460da175f73"          # last commit touching data/problems.yaml (2026-12-14T21:37:19Z)
YAML_BLOB_SHA1 = "73c977caa44095aa9d0347e6f32816e149fc81ea"   # git blob id of data/problems.yaml at TEORTH (and at repo HEAD be615b2a...)
FC = "4e127f6ac19a4dab364af1e8d6cb43a23d47067a"              # google-deepmind/formal-conjectures main, 2026-12-14T20:58:43Z
SEED = "20261214"
K = 10
OUT = sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "work/pins"
os.makedirs(OUT, exist_ok=True)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r: return r.status, r.read()
    except urllib.error.HTTPError as e: return e.code, b""
    except Exception as e: return -1, str(e).encode()

st, ybytes = get(f"https://raw.githubusercontent.com/teorth/erdosproblems/{TEORTH}/data/problems.yaml")
assert st == 200, st
blob = hashlib.sha1(b"blob %d\0" % len(ybytes) + ybytes).hexdigest()
assert blob == YAML_BLOB_SHA1, ("yaml blob mismatch", blob)
open(f"{OUT}/problems.yaml", "wb").write(ybytes)
probs = yaml.safe_load(ybytes)
S = [p for p in probs if p["status"]["state"] == "open (Lean)"]
PIN = re.compile(r"^https://github\.com/([^/]+)/([^/]+)/(blob|tree)/([0-9a-f]{40})/([^#?]*)")

def check(p):
    n = int(p["number"]); url = p["formal_status"].get("url", ""); row = dict(n=n, prize=p["prize"], url=url)
    s, fc = get(f"https://raw.githubusercontent.com/google-deepmind/formal-conjectures/{FC}/FormalConjectures/ErdosProblems/{n}.lean")
    row["fc_http"] = s
    txt = fc.decode("utf8", "replace") if s == 200 else ""
    row["main_decls"] = sorted(set(re.findall(r"\n(?:theorem|lemma)\s+(erdos_%d(?:\.parts\.[A-Za-z0-9_]+)?)(?![\w.])" % n, txt)))
    row["fc_sha256"] = hashlib.sha256(fc).hexdigest() if s == 200 else None
    m = PIN.match(url)
    row["pinned_github"] = bool(m)
    row["link_http"] = None; row["link_sha256"] = None
    if m:
        if m.group(3) == "blob":
            ls, lb = get(f"https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}/{m.group(4)}/{m.group(5)}")
            row["link_http"] = ls; row["link_sha256"] = hashlib.sha256(lb).hexdigest() if ls == 200 else None
        else:
            ls, _ = get(f"https://api.github.com/repos/{m.group(1)}/{m.group(2)}/git/trees/{m.group(4)}"); row["link_http"] = ls
    if s == 200: open(f"{OUT}/fc_{n}.lean", "wb").write(fc)
    return row

with cf.ThreadPoolExecutor(6) as ex: rows = list(ex.map(check, S))
elig = sorted(r["n"] for r in rows if r["pinned_github"] and r["fc_http"] == 200 and r["link_http"] == 200 and r["main_decls"])
rank = sorted(elig, key=lambda i: hashlib.sha256(f"{SEED}:{i}".encode()).hexdigest())
sample = sorted(rank[:K])
print("open (Lean) rows:", len(S)); print("eligible:", len(elig), elig)
print("excluded:", {r["n"]: ("not-pinned-github" if not r["pinned_github"] else "fc/link/decl fail") for r in rows if r["n"] not in elig})
print("rank order (first 14):", rank[:14]); print("SAMPLE:", sample)
json.dump(dict(teorth=TEORTH, fc=FC, seed=SEED, eligible=elig, rank=rank, sample=sample, rows=rows), open(f"{OUT}/selection.json", "w"), indent=1)
for r in rows:
    if r["n"] in sample: print(r["n"], r["prize"], r["main_decls"], r["fc_sha256"][:16], (r["link_sha256"] or "tree")[:16], r["url"])
