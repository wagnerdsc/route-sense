#!/usr/bin/env bash
# bootstrap_dev.sh
# Purpose: One-shot local workspace prep (stub — expand in Phase 1).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "RouteSense bootstrap (scaffold)"
echo "Root: ${ROOT}"

if [[ ! -f "${ROOT}/.env" ]]; then
  cp "${ROOT}/.env.example" "${ROOT}/.env"
  echo "Created .env from .env.example"
else
  echo ".env already exists — skipping"
fi

echo "Next: install backend and frontend dependencies (see root README)."
