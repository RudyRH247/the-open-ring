set -x
source /workspace/isp-audit/A/env.sh
cd $ROOT
echo "start $(date)"
env | cut -d= -f1 | grep -iE 'token|key|secret' || echo "no token-like vars remain"
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh && sha256sum elan-init.sh
bash elan-init.sh -y --no-modify-path --default-toolchain none
elan --version
git clone https://github.com/anthropics/formal-math.git && cd formal-math && git checkout --detach 6bb031d7ecd6f25331359cd20e5d4333f389da9b
git rev-parse HEAD; git status --porcelain; echo "porcelain-end"
git fetch -q origin main && echo "origin/main HEAD: $(git rev-parse origin/main)"
cd isp-hilbert-spaces && lean --version && lake --version
sha256sum "$(lean --print-prefix)/bin/lean"
git ls-files . ../.github | xargs sha256sum > $ROOT/target_files.sha256; sha256sum $ROOT/target_files.sha256; wc -l $ROOT/target_files.sha256
SECONDS=0; lake exe cache get > $ROOT/logs/cache.log 2>&1; echo "exit=$? cache_s=$SECONDS"
echo "end $(date)"
df -h /workspace
