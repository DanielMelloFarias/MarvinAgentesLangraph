from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
import operator

class MarvinState(TypedDict):
    """Estado global do Marvin no LangGraph."""
    # Inputs e Loops
    messages: Annotated[Sequence[BaseMessage], operator.add]
    user_intent: str
    
    # RAG Context (Preenchido pelas tools do PO via PostgreSQL)
    retrieved_code_context: str
    retrieved_docs_context: str
    
    # Outputs dos Agentes
    enhanced_prompt: str
    spec_markdown: str
    ux_spec: str       # Especificação de UI/UX (JSON/YAML/MD)
    web_code: str       # Código gerado (HTML/CSS/JS)
    bdd_gherkin: str
    
    # Controle de Fluxo
    current_agent: str # "PO", "SPEC", ou "BDD"
    po_approved: bool # Flag para o Human-in-the-loop liberar a continuação
    # Ciclo de Feedback
    feedback_message: str
    revision_needed: bool
