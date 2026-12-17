#!/usr/bin/env bash
set -euo pipefail
export FULL_TUNING_VS_ADAPTERS_CONFIG=${FULL_TUNING_VS_ADAPTERS_CONFIG:-config/development.toml}
PYTHONPATH=src exec python -m full_tuning_vs_adapters serve "$@"
