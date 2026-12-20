#!/usr/bin/env bash
set -euo pipefail
export MULTI_TASK_FINE_TUNING_CONFIG=${MULTI_TASK_FINE_TUNING_CONFIG:-config/development.toml}
PYTHONPATH=src exec python -m multi_task_fine_tuning serve "$@"
