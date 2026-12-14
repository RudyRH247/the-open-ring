source /workspace/isp-audit/A/env.sh
cd $ROOT/formal-math/isp-hilbert-spaces
echo "comparator start $(date)"; which jq go cargo
SECONDS=0; TOOLS_DIR=$TOOLS_DIR taskset -c 0-3 bash ../.github/scripts/comparator-check.sh > $ROOT/logs/comparator.log 2>&1; echo "exit=$? comparator_s=$SECONDS"
echo "comparator end $(date)"; df -h /workspace | tail -1
