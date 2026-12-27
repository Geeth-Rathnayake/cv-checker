#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

# Never pass -v: persistent database volumes must be preserved.
if command -v docker >/dev/null 2>&1; then
  docker compose stop
fi

for port in 8000 5173 5174; do
  if command -v fuser >/dev/null 2>&1; then
    fuser -k "${port}/tcp" 2>/dev/null || true
  fi
done
