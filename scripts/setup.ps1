$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

Write-Host "=== ATS Phase 01+ Environment Setup (Windows) ===" -ForegroundColor Cyan

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env from .env.example. Update secrets in .env before starting services!" -ForegroundColor Yellow
}

$py312 = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
if (-not (Test-Path $py312)) {
    throw "Python 3.12 not found at $py312. Install Python 3.12 first."
}

if (-not (Test-Path "backend\.venv")) {
    & $py312 -m venv backend\.venv
}
backend\.venv\Scripts\pip.exe install --no-cache-dir -r backend\requirements.txt

if (-not (Test-Path "ai-engine\.venv")) {
    & $py312 -m venv ai-engine\.venv
}
if (Test-Path "ai-engine\requirements.txt") {
    ai-engine\.venv\Scripts\pip.exe install --no-cache-dir -r ai-engine\requirements.txt
} else {
    ai-engine\.venv\Scripts\pip.exe install --no-cache-dir -e .\ai-engine --extra-index-url https://download.pytorch.org/whl/cpu
}

foreach ($portal in @("hr-portal", "applicant-portal")) {
    Push-Location $portal
    cmd /c "npm ci"
    Pop-Location
}

Write-Host "Setup complete." -ForegroundColor Green
