$ErrorActionPreference = "Stop"

Write-Host "Checking Backend Health (http://127.0.0.1:8000/api/v1/health/)..." -ForegroundColor Cyan
try {
    $resp = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/health/" -TimeoutSec 5
    $resp | ConvertTo-Json -Compress
} catch {
    Write-Warning "Backend API unreachable on port 8000: $_"
}

foreach ($svc in @(
    @{Name="HR Portal"; Port=5173},
    @{Name="Applicant Portal"; Port=5174},
    @{Name="PostgreSQL"; Port=5432},
    @{Name="Redis"; Port=6379}
)) {
    $ok = Test-NetConnection -ComputerName "127.0.0.1" -Port $svc.Port -InformationLevel Quiet -WarningAction SilentlyContinue
    Write-Host ("{0} (127.0.0.1:{1}): {2}" -f $svc.Name, $svc.Port, ($(if ($ok) { "LISTENING" } else { "STOPPED" })))
}
