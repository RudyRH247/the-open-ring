#!/bin/bash
set -e
cd "$(dirname "$0")"
python3 stage1.py
python3 stage2.py
python3 stage3.py
python3 make_results.py
echo RUN_ALL_DONE
