import json
from typing import List
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from src.data.plano_contas import PLANO_DE_CONTAS
from src.data.audit_db import salvar_lancamento_auditoria

class ItemPartida(BaseModel):
    codigo_conta: str = Field(description="Código da conta no plano de contas (ex: '4.1.2').")
    valor: float = Field(description="Valor monetário positivo da partida.")

@tool
def consultar_plano_de_contas() -> str:
    """Consulta o plano de contas simplificado da empresa.
    Sempre use esta ferramenta antes de decidir quais contas debitar ou creditar."""
    return json.dumps(PLANO_DE_CONTAS, ensure_ascii=False, indent=2)

@tool
def registrar_lancamento_composto(
    debitos: List[ItemPartida],
    creditos: List[ItemPartida],
    historico: str,
    justificativa: str
) -> str:
    """Valida e registra um lançamento contábil simples ou composto (múltiplos débitos e créditos) em partidas dobradas."""
    erros = []

    if not debitos or not creditos:
        erros.append("É necessário informar ao menos um débito e um crédito.")

    total_debito = 0.0
    total_credito = 0.0
    debitos_detalhados = []
    creditos_detalhados = []

    for d in debitos:
        if d.codigo_conta not in PLANO_DE_CONTAS:
            erros.append(f"Conta de débito '{d.codigo_conta}' não existe no plano de contas.")
        if d.valor <= 0:
            erros.append(f"Valor de débito na conta '{d.codigo_conta}' deve ser maior que zero.")
        total_debito += d.valor
        if d.codigo_conta in PLANO_DE_CONTAS:
            debitos_detalhados.append({
                "codigo": d.codigo_conta,
                "conta": PLANO_DE_CONTAS[d.codigo_conta]["conta"],
                "valor": round(d.valor, 2)
            })

    for c in creditos:
        if c.codigo_conta not in PLANO_DE_CONTAS:
            erros.append(f"Conta de crédito '{c.codigo_conta}' não existe no plano de contas.")
        if c.valor <= 0:
            erros.append(f"Valor de crédito na conta '{c.codigo_conta}' deve ser maior que zero.")
        total_credito += c.valor
        if c.codigo_conta in PLANO_DE_CONTAS:
            creditos_detalhados.append({
                "codigo": c.codigo_conta,
                "conta": PLANO_DE_CONTAS[c.codigo_conta]["conta"],
                "valor": round(c.valor, 2)
            })

    if round(total_debito, 2) != round(total_credito, 2):
        erros.append(
            f"Partidas dobradas inválidas: total de débitos ({total_debito:.2f}) "
            f"difere do total de créditos ({total_credito:.2f})."
        )

    if erros:
        return json.dumps({"status": "ERRO", "detalhes": erros}, ensure_ascii=False)

    auditoria_id = salvar_lancamento_auditoria(
        historico=historico,
        justificativa=justificativa,
        debitos=debitos_detalhados,
        creditos=creditos_detalhados,
        total_debito=total_debito,
        total_credito=total_credito,
    )

    lancamento = {
        "status": "REGISTRADO",
        "auditoria_id": auditoria_id,
        "debitos": debitos_detalhados,
        "creditos": creditos_detalhados,
        "total_debito": round(total_debito, 2),
        "total_credito": round(total_credito, 2),
        "historico": historico,
        "justificativa": justificativa,
        "validacao_partidas_dobradas": "OK (Débito == Crédito)"
    }
    return json.dumps(lancamento, ensure_ascii=False, indent=2)