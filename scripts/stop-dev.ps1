$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

Write-Host "Stopping development containers (preserving persistent volumes)..." -ForegroundColor Cyan
if (Get-Command docker -ErrorAction SilentlyContinue) {
    docker compose stop
} else {
    Write-Host "Docker CLI not installed; nothing to stop via Compose."
}

Write-Host "Stopping local dev servers listening on 8000, 5173, 5174 (if any)..." -ForegroundColor Cyan
$ports = @(8000, 5173, 5174)
$conns = Get-NetTCPConnection -State Listen -ErrorAction SilentlyContinue | Where-Object { $_.LocalPort -in $ports }
foreach ($c in $conns) {
    Stop-Process -Id $c.OwningProcess -Force -ErrorAction SilentlyContinue
}
