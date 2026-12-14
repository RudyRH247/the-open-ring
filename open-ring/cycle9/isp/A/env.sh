export X=A
export ROOT=/workspace/isp-audit/A ELAN_HOME=/workspace/isp-audit/A/elan XDG_CACHE_HOME=/workspace/isp-audit/A/xdg-cache TOOLS_DIR=/workspace/isp-audit/A/tools
export PATH=$ELAN_HOME/bin:$PATH
mkdir -p $ROOT/home $ROOT/logs && export HOME=$ROOT/home
for v in $(env | cut -d= -f1 | grep -iE 'token|key|secret|credential|password|passwd|auth|keyring|^GIT_CONFIG'); do unset $v; done
unset GH_TOKEN GITHUB_TOKEN GH_ENTERPRISE_TOKEN
