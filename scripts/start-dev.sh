#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if command -v docker >/dev/null 2>&1; then
  docker compose up -d
fi

(cd backend && .venv/bin/python manage.py runserver 127.0.0.1:8000) &
(cd hr-portal && npm run dev) &
(cd applicant-portal && npm run dev) &

wait
