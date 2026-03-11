from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from typing import Any

@tool
def ask_human(question: str) -> str:
    """
    Suspende a execução do agente e faz uma pergunta direta ao usuário.
    Deve ser usada quando há ambiguidades nos requisitos ou regras de negócio.
    """
    # No LangGraph, isso costuma ser um ponto de interrupção (checkpoint)
    # Aqui a tool serve como um marcador para o sistema esperar input
    print(f"\n[MARVIN PO QUESTION]: {question}")
    return f"Wait for user response to: {question}"

@tool
def finalize_specification(final_prompt: str):
    """
    Marca o escopo como 'Perfeito' e pronto para ser transformado em SPEC.
    """
    return "Definition of Ready reached. Specification approved."
