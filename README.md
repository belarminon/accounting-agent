# AccountingAgent 0.4

Agente contábil autônomo desenvolvido para o **Desafio do Ciclo 1 (Planning e Execução)** do curso *Engenharia de Agentes em Produção* (12A2 Brasil — Série IA para Experts).

O agente recebe uma operação contábil em texto livre, gera um plano explícito de execução, consulta um plano de contas via *function calling*, valida as partidas dobradas de forma determinística e registra o lançamento.

## Estrutura do Projeto

```text
accounting-agent/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── data/
│   │   └── plano_contas.py
│   ├── tools/
│   │   └── accounting_tools.py
│   ├── agent/
│   │   └── loop.py
│   └── main.py
└── docs/
    └── relatorio_ciclo1.md
```

