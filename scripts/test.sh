#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

(cd backend && .venv/bin/ruff check . && .venv/bin/python manage.py check && .venv/bin/pytest)
(cd hr-portal && npm run lint && npm run test && npm run build)
(cd applicant-portal && npm run lint && npm run test && npm run build)
