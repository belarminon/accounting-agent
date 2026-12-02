#!/usr/bin/env bash
set -e

echo "Criando ambiente virtual (.venv)..."
python3 -m venv .venv

echo "Ativando ambiente virtual..."
source .venv/bin/activate

echo "Instalando dependências..."
pip install --upgrade pip
pip install -r requirements.txt

if [ ! -f .env ]; then
    echo "Configurando .env a partir de .env.example..."
    cp .env.example .env
    echo "ATENÇÃO: Edite o arquivo .env e adicione sua GOOGLE_API_KEY."
else
    echo "Arquivo .env já existe. Pulando cópia."
fi

echo "Setup concluído com sucesso!"