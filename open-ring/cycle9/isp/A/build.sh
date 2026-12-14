source /workspace/isp-audit/A/env.sh
cd $ROOT/formal-math/isp-hilbert-spaces
echo "build start $(date)"
SECONDS=0; taskset -c 0-3 lake build > $ROOT/logs/build.log 2>&1; echo "exit=$? build_s=$SECONDS"
echo "build end $(date)"
df -h /workspace | tail -1
