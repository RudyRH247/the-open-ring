import tarfile, urllib.request, sys
url="https://codeload.github.com/leanprover-community/mathlib4/tar.gz/d13f23b723b8a846827a245b89c10fc7d3f11612"
req=urllib.request.Request(url, headers={"User-Agent":"audit-B"})
resp=urllib.request.urlopen(req, timeout=240)
tf=tarfile.open(fileobj=resp, mode="r|gz")
for m in tf:
    if not m.isfile() or not m.name.endswith(".lean"): continue
    f=tf.extractfile(m)
    data=f.read().decode("utf8","ignore")
    for ln,l in enumerate(data.splitlines(),1):
        if "≪" in l and ("notation" in l or "infix" in l or "macro" in l or "syntax" in l):
            print(m.name.split("/",1)[1], ln, l.strip()[:200])
