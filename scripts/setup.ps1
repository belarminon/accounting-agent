$ErrorActionPreference = "Stop"

if (-Not (Test-Path ".venv")) {
    Write-Host "Criando ambiente virtual (.venv)..." -ForegroundColor Cyan
    python -m venv .venv
} else {
    Write-Host "Ambiente virtual (.venv) já existe. Pulando criação." -ForegroundColor Green
}

Write-Host "Atualizando pip e instalando dependências..." -ForegroundColor Cyan
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

if (-Not (Test-Path ".env")) {
    Write-Host "Configurando .env a partir de .env.example..." -ForegroundColor Cyan
    Copy-Item ".env.example" ".env"
    Write-Host "ATENÇÃO: Edite o arquivo .env e adicione sua GOOGLE_API_KEY." -ForegroundColor Yellow
} else {
    Write-Host "Arquivo .env já existe. Pulando cópia." -ForegroundColor Green
}

Write-Host "Setup concluído com sucesso!" -ForegroundColor Green