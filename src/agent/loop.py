import os
import logging
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from src.tools.accounting_tools import consultar_plano_de_contas, registrar_lancamento_composto

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("AccountingAgent")

class PlanoExecucao(BaseModel):
    etapas: List[str] = Field(description="Lista ordenada de etapas para resolver a operação contábil.")

def executar_agente(operacao: str, max_iterations: int = 8):
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    llm = ChatGoogleGenerativeAI(model=model_name, temperature=0)
    tools = [consultar_plano_de_contas, registrar_lancamento_composto]
    tools_map = {t.name: t for t in tools}

    # 1. PLANNING EXPLÍCITO ANTES DE AGIR
    logger.info("=== FASE 1: PLANNING ===")
    planner_llm = llm.with_structured_output(PlanoExecucao)
    plano = planner_llm.invoke([
        SystemMessage(content="Você é um agente contábil. Crie um plano objetivo em etapas ordenadas para registrar a operação usando ferramentas."),
        HumanMessage(content=f"Operação: {operacao}")
    ])
    for idx, etapa in enumerate(plano.etapas, 1):
        logger.info(f"Etapa {idx}: {etapa}")

    # 2. EXECUÇÃO EM AGENT LOOP
    logger.info("=== FASE 2: AGENT LOOP ===")
    llm_with_tools = llm.bind_tools(tools)
    messages = [
        SystemMessage(content=(
            "Você é o AccountingAgent 0.4. Siga o plano abaixo para registrar a operação contábil.\n"
            f"Plano: {plano.etapas}\n"
            "Regras: Consulte o plano de contas via tool antes de lançar. "
            "Use registrar_lancamento_composto para lançar (suporta 1 ou múltiplos débitos/créditos). "
            "Se uma tool retornar ERRO, corrija os parâmetros e tente novamente. "
            "Encerre apenas após o lançamento ser REGISTRADO com sucesso."
        )),
        HumanMessage(content=operacao)
    ]

    for iteracao in range(1, max_iterations + 1):
        logger.info(f"--- Iteração {iteracao}/{max_iterations} ---")
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            logger.info("=== RESULTADO FINAL ===")
            logger.info(response.content)
            return response.content

        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            logger.info(f"Chamando tool: {tool_name} | Args: {tool_args}")

            try:
                tool_fn = tools_map[tool_name]
                resultado = tool_fn.invoke(tool_args)
            except Exception as e:
                resultado = f"Erro na execução da ferramenta: {str(e)}"
                logger.error(resultado)

            logger.info(f"Retorno da tool {tool_name}:\n{resultado}")
            messages.append(ToolMessage(content=str(resultado), tool_call_id=tool_call["id"]))

    logger.warning("Limite máximo de iterações atingido sem conclusão.")
    return "Erro: limite de iterações atingido."