import json
from langchain_core.tools import tool
from src.data.plano_contas import PLANO_DE_CONTAS

@tool
def consultar_plano_de_contas() -> str:
    """Consulta o plano de contas simplificado da empresa. 
    Sempre use esta ferramenta antes de decidir quais contas debitar ou creditar."""
    return json.dumps(PLANO_DE_CONTAS, ensure_ascii=False, indent=2)

@tool
def registrar_lancamento(
    conta_debito: str,
    conta_credito: str,
    valor: float,
    historico: str,
    justificativa: str
) -> str:
    """Valida e registra um lançamento contábil em partidas dobradas."""
    erros = []

    if conta_debito not in PLANO_DE_CONTAS:
        erros.append(f"Conta de débito '{conta_debito}' não existe no plano de contas.")
    if conta_credito not in PLANO_DE_CONTAS:
        erros.append(f"Conta de crédito '{conta_credito}' não existe no plano de contas.")
    if conta_debito == conta_credito:
        erros.append("Conta de débito e crédito não podem ser iguais.")
    if valor <= 0:
        erros.append("O valor do lançamento deve ser maior que zero.")

    if erros:
        return json.dumps({"status": "ERRO", "detalhes": erros}, ensure_ascii=False)

    lancamento = {
        "status": "REGISTRADO",
        "debito": f"{conta_debito} - {PLANO_DE_CONTAS[conta_debito]['conta']}",
        "credito": f"{conta_credito} - {PLANO_DE_CONTAS[conta_credito]['conta']}",
        "valor": round(valor, 2),
        "historico": historico,
        "justificativa": justificativa,
        "validacao_partidas_dobradas": "OK (Débito == Crédito)"
    }
    return json.dumps(lancamento, ensure_ascii=False, indent=2)