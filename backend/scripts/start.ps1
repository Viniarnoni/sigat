# SIGAT — iniciar backend (encerra instancias uvicorn anteriores)
$ErrorActionPreference = "SilentlyContinue"
Get-CimInstance Win32_Process -Filter "Name='python.exe'" |
    Where-Object { $_.CommandLine -like '*uvicorn*main:app*' } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force }

Start-Sleep -Seconds 2
Set-Location $PSScriptRoot\..
Write-Host "Iniciando SIGAT API v$(Get-Content VERSION) em http://localhost:8000"
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
