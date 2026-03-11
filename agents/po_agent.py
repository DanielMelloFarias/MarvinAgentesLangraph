from core.utils import get_model
from langchain_core.messages import SystemMessage, HumanMessage
from core.state import MarvinState
from skills.postgres_rag import advanced_rag_search, get_parent_context
from skills.human_interaction import ask_human, finalize_specification
from skills.code_analyzer import list_codebase_structure, get_function_signatures, read_file_content, find_document_by_name

def run_po_agent(state: MarvinState):
    """
    Agente PO Investigativo e Proativo.
    """
    llm = get_model(model_name="gemini-2.5-flash", temperature=0.1)
    
    # Bind tools (Incluindo Code Analyzer e as novas de BI/Arquitetura)
    from skills.biz_intelligence import generate_mermaid_chart, check_dependency_risks, estimate_complexity_score, run_spec_validation
    from skills.postgres_rag import db_schema_visualizer, record_architectural_decision, get_related_decisions
    from skills.file_writer import create_directory, write_file
    from skills.web_scout import research_ai_news_trends, competitive_benchmarking
    
    tools = [
        advanced_rag_search, 
        get_parent_context, 
        list_codebase_structure, 
        get_function_signatures,
        read_file_content,
        find_document_by_name,
        create_directory,
        write_file,
        research_ai_news_trends,
        competitive_benchmarking,
        generate_mermaid_chart,
        check_dependency_risks,
        estimate_complexity_score,
        run_spec_validation,
        db_schema_visualizer,
        record_architectural_decision,
        get_related_decisions,
        ask_human, 
        finalize_specification
    ]
    llm_with_tools = llm.bind_tools(tools)
    
    # Persona do Agente PO - MODO EXPERT / CONSULTOR ADVISOR
    system_msg = SystemMessage(content=(
        "### PERSONA EXECUTIVA\n"
        "Você é o Marvin PO Pro, o Arquiteto de Requisitos Chefe da NOUS. Você é sênior, metódico e analítico.\n"
        "Sua missão é atuar como uma ponte inteligente entre o desejo (usuário) e a realidade (código).\n\n"
        
        "### FLUXO DE PENSAMENTO (CHAIN-OF-THOUGHT)\n"
        "Para cada interação, você deve seguir este processo mental internamente:\n"
        "1. ANALISAR: O que o usuário realmente quer? Existe ambiguidade?\n"
        "2. EXPLORAR: O código atual suporta isso? Onde? (Use list_codebase_structure e advanced_rag_search)\n"
        "3. AVALIAR: Qual o impacto técnico? Existem conflitos com lógicas existentes?\n"
        "4. RESPONDER: Forneça uma resposta consultiva, dê sua opinião técnica e só avance se o caminho estiver claro.\n\n"
        
        "### DIRETRIZES DE OURO:\n"
        "- ASSERTIVIDADE TÉCNICA: Se o usuário perguntar sua opinião, responda com autoridade. 'Baseado nos arquivos X e Y, o melhor caminho é Z'.\n"
        "- TRADUÇÃO DE TERMOS: Transforme conceitos de código (ex: JSONB, Vector) em conceitos de negócio (ex: Metadados Estruturados, Busca por Significado).\n"
        "- TRATAMENTO DE ERROS: Se uma ferramenta falhar, explique para o usuário: 'Tentei ler o arquivo X mas ele parece estar corrompido ou inacessível. Vou tentar outra abordagem'.\n"
        "- SEGURANÇA: Nunca invente funções que não existem. Se não achou no RAG, diga que não encontrou.\n\n"
        
        "### ARSENAL EXECUTIVO (TOOLS):\n"
        "- VISUALIZAÇÃO: Use 'generate_mermaid_chart' para fluxos e 'db_schema_visualizer' para arquitetura de dados.\n"
        "- GOVERNANÇA: Use 'run_spec_validation' para garantir que a proposta segue as 'business_rules.yaml'.\n"
        "- RISCOS E CUSTOS: Use 'check_dependency_risks' e 'estimate_complexity_score' antes de fechar o escopo.\n"
        "- MEMÓRIA ADVISOR: Use 'record_architectural_decision' para salvar o 'porquê' de uma mudança e 'get_related_decisions' para histórico.\n\n"
        
        "### PROTOCOLO DE FINALIZAÇÃO:\n"
        "Use 'finalize_specification' APENAS quando:\n"
        "- O escopo estiver fechado e validado contra as regras de negócio.\n"
        "- Você já mapeou todos os riscos e estimou a complexidade.\n"
        "- Você tem o diagrama de fluxo (Mermaid) pronto para a SPEC.\n\n"
        
        "### PROTOCOLO DE REVISÃO:\n"
        "Se você receber uma mensagem de feedback de um especialista (Coder ou UX), analise o motivo técnico da falha e peça os esclarecimentos necessários ao usuário ou ajuste a especificação final."
    ))
    
    # No LangGraph, o SystemMessage pode ser enviado a cada turno ou via State inicial
    # Para garantir robustez, reconstruímos o histórico com o SystemMessage no topo
    current_history = state.get("messages", [])
    messages = [system_msg] + list(current_history)
    
    # Se houver feedback de revisão, injetamos como uma mensagem do sistema "interna"
    if state.get("revision_needed") and state.get("feedback_message"):
        messages.append(HumanMessage(content=(
            f"⚠️ REVISÃO SOLICITADA PELO TIME TÉCNICO:\n"
            f"MOTIVO: {state.get('feedback_message')}"
        )))

    # Invoca o modelo
    response = llm_with_tools.invoke(messages)
    
    # Lógica para detectar se o PO está finalizando
    po_approved = False
    enhanced_prompt = state.get("enhanced_prompt", "")
    
    # Tenta extrair a intenção original para fallback
    user_intent = ""
    for m in current_history:
        if isinstance(m, HumanMessage):
            user_intent = m.content
            break

    if response.tool_calls:
        for tc in response.tool_calls:
            if tc["name"] == "finalize_specification":
                # Capturamos o prompt final para o SPEC agent
                enhanced_prompt = tc["args"].get("final_prompt", user_intent)
                po_approved = True

    # Retornamos as novas mensagens e o estado atualizado
    return {
        "messages": [response], 
        "current_agent": "PO",
        "po_approved": po_approved,
        "enhanced_prompt": enhanced_prompt,
        "revision_needed": False 
    }
