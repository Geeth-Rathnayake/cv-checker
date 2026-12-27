$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location "$RepoRoot\backend"

.\.venv\Scripts\python.exe manage.py migrate --noinput
