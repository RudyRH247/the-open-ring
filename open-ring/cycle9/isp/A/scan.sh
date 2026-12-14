cd /workspace/isp-audit/A/formal-math/isp-hilbert-spaces
pats=('sorry' 'admit' 'native_decide' 'decide := true' 'implemented_by' 'extern' '^\s*(private\s+|protected\s+)?axiom\b' 'unsafe' 'partial def' 'opaque' 'set_option' 'debug\.' 'skipKernelTC' 'maxRecDepth' 'maxHeartbeats' '#eval' 'run_cmd' 'run_tac' 'run_elab' 'initialize' 'builtin_initialize' 'elab\b' 'macro\b' 'syntax\b' 'macro_rules' 'notation' 'infix' 'prefix' 'postfix' 'local instance' 'scoped instance' 'instance\b' 'attribute \[' '@\[reducible' '@\[irreducible' 'ofReduceBool' 'trustCompiler' 'addDecl' 'Environment' 'Lean\.Elab' 'import Lean' '#print')
files="$(git ls-files '*.lean') lakefile.toml"
for p in "${pats[@]}"; do n=$(grep -PnH -- "$p" $files | wc -l); echo "PATTERN [$p] count=$n"; grep -PnH -- "$p" $files | cut -c1-200 | sed 's/^/   /'; done
echo "== lakefile/manifest checks"
grep -nE 'moreLeanArgs|moreServerArgs|weakLeanArgs|precompileModules|-D' lakefile.toml lake-manifest.json || echo "none of moreLeanArgs/moreServerArgs/weakLeanArgs/precompileModules/-D"
grep -n '"url"' lake-manifest.json
