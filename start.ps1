# Inicia el servidor web y el procesador de ausencias en Windows.
# Uso: .\start.cmd  (o: powershell -ExecutionPolicy Bypass -File .\start.ps1 [-Port 8000])
param([int]$Port = 8000)

$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
$pythonPath = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

if (-not (Test-Path -LiteralPath $pythonPath)) {
    Write-Host "No se encontró el entorno virtual (.venv). Ejecuta primero:" -ForegroundColor Yellow
    Write-Host "  python -m venv .venv"
    Write-Host "  .\.venv\Scripts\python -m pip install -r requirements-dev.txt"
    exit 1
}

$listener = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if ($listener) {
    Write-Host "El puerto $Port ya está en uso. Cierra el otro servidor o usa: .\start.cmd -Port 8001" -ForegroundColor Yellow
    exit 1
}

# Aplica migraciones pendientes; no hace nada si la base ya está al día.
& $pythonPath manage.py migrate --noinput
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$worker = Start-Process -FilePath $pythonPath -ArgumentList @("manage.py", "process_no_shows", "--watch") -WorkingDirectory $PSScriptRoot -WindowStyle Hidden -PassThru
Write-Host "Procesador de ausencias iniciado. Abre http://127.0.0.1:$Port (Ctrl+C para detener)." -ForegroundColor Green
try {
    & $pythonPath manage.py runserver "127.0.0.1:$Port"
} finally {
    if (-not $worker.HasExited) { & taskkill /PID $worker.Id /T /F | Out-Null }
}
