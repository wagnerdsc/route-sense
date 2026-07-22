#!/usr/bin/env bash
# run_generator.sh — local sample generation helper
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/data-generator/src${PYTHONPATH:+:$PYTHONPATH}"
OUT="${1:-${ROOT}/data-generator/output/sample}"
python -m routesense_generator sample --output "${OUT}"
python -m routesense_generator validate --output "${OUT}"
python -m routesense_generator summary --output "${OUT}"
