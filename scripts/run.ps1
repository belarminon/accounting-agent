$ErrorActionPreference = "Stop"

if (Test-Path ".\.venv\Scripts\python.exe") {
    .\.venv\Scripts\python.exe -m src.main
} else {
    Write-Host "Ambiente .venv não encontrado. Executando com o Python global..." -ForegroundColor Yellow
    python -m src.main
}