#!/usr/bin/env bash
set -euo pipefail

if [ -z "${1:-}" ]; then
  echo "❌ Uso: ./scripts/new-branch.sh <nome-da-nova-branch>"
  exit 1
fi

BRANCH_NAME="$1"

echo "🔄 Trocando para a branch main..."
git switch main

echo "⬇️ Atualizando a main local..."
git pull origin main

echo "🌿 Criando e trocando para a branch '$BRANCH_NAME'..."
git switch -c "$BRANCH_NAME"

echo "✅ Pronto! Você está na branch '$BRANCH_NAME' atualizada a partir da main."