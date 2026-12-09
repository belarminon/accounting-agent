param (
    [Parameter(Mandatory = $true, HelpMessage = "Informe o nome da nova branch")]
    [string]$BranchName
)

$ErrorActionPreference = "Stop"

Write-Host "🔄 Trocando para a branch main..." -ForegroundColor Cyan
git switch main
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "⬇️ Atualizando a main local..." -ForegroundColor Cyan
git pull origin main
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "🌿 Criando e trocando para a branch '$BranchName'..." -ForegroundColor Green
git switch -c $BranchName
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "✅ Pronto! Você está na branch '$BranchName' atualizada a partir da main." -ForegroundColor Green