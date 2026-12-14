source /workspace/isp-audit/A/env.sh
cd $ROOT/formal-math/isp-hilbert-spaces
echo "== sorry warnings"; grep -n "sorry" $ROOT/logs/build.log
echo "== warnings/errors total"; grep -cE '^(warning|error)' $ROOT/logs/build.log; grep -E '^(warning|error)' $ROOT/logs/build.log | grep -v Challenge.lean | head
echo "== Q1.1b manifest"
python3 - <<'PY'
import json,subprocess
m=json.load(open('lake-manifest.json'))
ok=True
for p in m['packages']:
    d='.lake/packages/'+p['name']
    h=subprocess.run(['git','-C',d,'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()
    s=subprocess.run(['git','-C',d,'status','--porcelain'],capture_output=True,text=True).stdout.strip()
    good=(h==p['rev'] and s=='')
    ok&=good
    print(p['name'],p['rev'][:12],h[:12],'clean' if s=='' else 'DIRTY:'+s[:200],'OK' if good else 'MISMATCH')
print('manifest_ok',ok)
PY
echo "== Q1.2 PrintAxioms"; SECONDS=0; lake env lean scripts/PrintAxioms.lean > $ROOT/logs/axioms.log 2>&1; echo "exit=$? s=$SECONDS"; cat $ROOT/logs/axioms.log
echo "== AxiomsOwn"; lake env lean $ROOT/deliv/AxiomsOwn.lean > $ROOT/logs/axioms_own.log 2>&1; echo "exit=$?"; cat $ROOT/logs/axioms_own.log
echo "== Q15"; lake env lean $ROOT/deliv/Q15.lean > $ROOT/logs/q15.log 2>&1; echo "exit=$?"; grep -E 'NONLIB|library constants|error' $ROOT/logs/q15.log; wc -c $ROOT/logs/q15.log
echo "== Ref olean + Bridge"; mkdir -p $ROOT/refbuild; lake env lean -o $ROOT/refbuild/Ref.olean -i $ROOT/refbuild/Ref.ilean $ROOT/deliv/Ref.lean > $ROOT/logs/ref_olean.log 2>&1; echo "refolean exit=$?"; cat $ROOT/logs/ref_olean.log
lake env bash -c 'LEAN_PATH=/workspace/isp-audit/A/refbuild:$LEAN_PATH lean /workspace/isp-audit/A/deliv/Bridge.lean' > $ROOT/logs/bridge.log 2>&1; echo "bridge exit=$?"; cat $ROOT/logs/bridge.log
sha256sum $ROOT/deliv/Ref.lean
cd .. && git status --porcelain; echo porcelain-end
