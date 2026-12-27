$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

Write-Host "Starting containerized infrastructure (PostgreSQL + pgvector, Redis, Celery worker)..." -ForegroundColor Cyan
if (Get-Command docker -ErrorAction SilentlyContinue) {
    docker compose up -d
} else {
    Write-Warning "Docker CLI not found. Start PostgreSQL (5432), Redis (6379), and Celery worker (WSL2/Linux) manually."
}

Write-Host "Starting Django backend on http://localhost:8000 ..." -ForegroundColor Cyan
Start-Process -FilePath "$RepoRoot\backend\.venv\Scripts\python.exe" -ArgumentList "manage.py runserver 127.0.0.1:8000" -WorkingDirectory "$RepoRoot\backend"

Write-Host "Starting HR Portal on http://localhost:5173 ..." -ForegroundColor Cyan
Start-Process -FilePath "cmd.exe" -ArgumentList "/c npm run dev" -WorkingDirectory "$RepoRoot\hr-portal"

Write-Host "Starting Applicant Portal on http://localhost:5174 ..." -ForegroundColor Cyan
Start-Process -FilePath "cmd.exe" -ArgumentList "/c npm run dev" -WorkingDirectory "$RepoRoot\applicant-portal"
