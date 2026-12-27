$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

Write-Host "=== Backend Checks & Tests ===" -ForegroundColor Cyan
Push-Location "backend"
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\pytest.exe
Pop-Location

Write-Host "=== HR Portal Lint, Test & Build ===" -ForegroundColor Cyan
Push-Location "hr-portal"
cmd /c "npm run lint && npm run test && npm run build"
Pop-Location

Write-Host "=== Applicant Portal Lint, Test & Build ===" -ForegroundColor Cyan
Push-Location "applicant-portal"
cmd /c "npm run lint && npm run test && npm run build"
Pop-Location
