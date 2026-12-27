#!/usr/bin/env bash
set -euo pipefail

echo "Checking Backend Health (http://127.0.0.1:8000/api/v1/health/)..."
curl -fsS http://127.0.0.1:8000/api/v1/health/ || echo "Backend API unreachable"
echo ""
