$ErrorActionPreference = "Stop"

Write-Host "Criando ambiente virtual (.venv)..." -ForegroundColor Cyan
python -m venv .venv

Write-Host "Ativando ambiente virtual..." -ForegroundColor Cyan
.\.venv\Scripts\Activate.ps1

Write-Host "Instalando dependências..." -ForegroundColor Cyan
python -m pip install --upgrade pip
pip install -r requirements.txt

if (-Not (Test-Path ".env")) {
    Write-Host "Configurando .env a partir de .env.example..." -ForegroundColor Cyan
    Copy-Item ".env.example" ".env"
    Write-Host "ATENÇÃO: Edite o arquivo .env e adicione sua GOOGLE_API_KEY." -ForegroundColor Yellow
} else {
    Write-Host "Arquivo .env já existe. Pulando cópia." -ForegroundColor Green
}

Write-Host "Setup concluído com sucesso!" -ForegroundColor Green