#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env from .env.example. Populate secrets before running services."
fi

if [ ! -d backend/.venv ]; then
  python3.12 -m venv backend/.venv
fi
backend/.venv/bin/pip install --no-cache-dir -r backend/requirements.txt

if [ ! -d ai-engine/.venv ]; then
  python3.12 -m venv ai-engine/.venv
fi
if [ -f ai-engine/requirements.txt ]; then
  ai-engine/.venv/bin/pip install --no-cache-dir -r ai-engine/requirements.txt
else
  ai-engine/.venv/bin/pip install --no-cache-dir -e ./ai-engine --extra-index-url https://download.pytorch.org/whl/cpu
fi

for portal in hr-portal applicant-portal; do
  (cd "$portal" && npm ci)
done

echo "Setup complete."
