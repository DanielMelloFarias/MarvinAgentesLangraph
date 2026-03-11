import os
from typing import Literal
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from langgraph.checkpoint.memory import MemorySaver
from core.state import MarvinState
from agents.po_agent import run_po_agent
from agents.spec_agent import run_spec_agent
from agents.bdd_agent import run_bdd_agent
from agents.ux_agent import run_ux_agent
from agents.coder_agent import run_coder_agent
from skills.postgres_rag import (
    advanced_rag_search, 
    get_parent_context, 
    get_search_audit_history,
    db_schema_visualizer,
    record_architectural_decision,
    get_related_decisions
)
from skills.human_interaction import ask_human, finalize_specification
from skills.code_analyzer import (
    list_codebase_structure, 
    get_function_signatures, 
    read_file_content,
    find_document_by_name
)
from skills.biz_intelligence import (
    generate_mermaid_chart,
    check_dependency_risks,
    estimate_complexity_score,
    run_spec_validation
)
from skills.file_writer import create_directory, write_file, request_po_revision
from skills.web_scout import research_ai_news_trends, competitive_benchmarking
from skills.quality_guard import ux_heuristics_audit, seo_accessibility_checker, performance_budget_check

# Configuração das Tools
tools = [
    advanced_rag_search, 
    get_parent_context, 
    get_search_audit_history,
    db_schema_visualizer,
    record_architectural_decision,
    get_related_decisions,
    list_codebase_structure, 
    get_function_signatures,
    read_file_content,
    find_document_by_name,
    generate_mermaid_chart,
    check_dependency_risks,
    estimate_complexity_score,
    run_spec_validation,
    ask_human, 
    finalize_specification,
    create_directory,
    write_file,
    request_po_revision,
    research_ai_news_trends,
    competitive_benchmarking,
    ux_heuristics_audit,
    seo_accessibility_checker,
    performance_budget_check
]
tool_node = ToolNode(tools)

def should_continue(state: MarvinState) -> Literal["tools", "spec", "__end__"]:
    """Decide o próximo passo após o Agente PO."""
    # Se o PO aprovou via ferramenta, seguimos para SPEC
    if state.get("po_approved"):
        return "spec"
        
    messages = state["messages"]
    last_message = messages[-1]
    
    # Se a LLM chamou tools, vá para o nó de tool execution
    if getattr(last_message, "tool_calls", None):
        return "tools"
    
    # Se parou sem ferramentas e sem aprovação, aguarda o usuário (interrupção implícita do Studio no END)
    return "__end__"

# Definição do Grafo
workflow = StateGraph(MarvinState)

# Adicionar Nós
workflow.add_node("po", run_po_agent)
workflow.add_node("tools", tool_node)
workflow.add_node("spec", run_spec_agent)
workflow.add_node("ux", run_ux_agent)
workflow.add_node("coder", run_coder_agent)
workflow.add_node("bdd", run_bdd_agent)

# Arestas
workflow.set_entry_point("po")

def router_from_po(state: MarvinState) -> Literal["tools", "spec", "__end__"]:
    return should_continue(state)

def router_after_agent(state: MarvinState) -> Literal["po", "next"]:
    """Verifica se o agente solicitou revisão (volta para PO) ou segue o fluxo."""
    if state.get("revision_needed"):
        return "po"
    return "next"

workflow.add_conditional_edges("po", router_from_po, {
    "tools": "tools",
    "spec": "spec",
    "__end__": END
})

# Retorno das tools volta para o PO para ele pensar no resultado
workflow.add_edge("tools", "po")

# Novos loops de feedback (Todos podem voltar para o PO se precisarem)
workflow.add_conditional_edges("spec", router_after_agent, {"po": "po", "next": "ux"})
workflow.add_conditional_edges("ux", router_after_agent, {"po": "po", "next": "coder"})
workflow.add_conditional_edges("coder", router_after_agent, {"po": "po", "next": "bdd"})
workflow.add_edge("bdd", END)

# Persistência (Permite Human-in-the-loop real para execução local)
memory = MemorySaver()

# Versão 1: marvin_app (Para uso no terminal/main.py com persistência em memória local)
marvin_app = workflow.compile(
    checkpointer=memory,
    interrupt_before=["po"] if os.getenv("INTERRUPT_EACH_STEP") == "true" else []
)

# Versão 2: marvin_studio (Para uso no LangGraph Studio)
# O Studio gerencia a persistência automaticamente.
# Removida interrupção automática para fluxo contínuo; o Studio pausará naturalmente se o END for atingido ou se houver uma ferramenta de aprovação.
marvin_studio = workflow.compile()
