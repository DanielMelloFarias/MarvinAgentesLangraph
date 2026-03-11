from core.utils import get_model
from core.state import MarvinState
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from skills.file_writer import write_file, request_po_revision

def run_bdd_agent(state: MarvinState):
    """
    Agente BDD: Transforma a SPEC em cenários de teste Gherkin profissionais.
    """
    llm = get_model(model_name="gemini-2.5-flash", temperature=0.1)
    
    # Habilitar ferramentas para o BDD
    tools = [write_file, request_po_revision]
    llm_with_tools = llm.bind_tools(tools)
    
    system_msg = SystemMessage(content=(
        "### PERSONA\n"
        "Você é o Agente BDD, Especialista em Quality Assurance e Testes Orientados a Comportamento.\n\n"
        
        "### SUA TAREFA\n"
        "Gere arquivos '.feature' no padrão Gherkin baseados na Especificação Funcional recebida.\n\n"
        
        "### DIRETRIZES DE GHERKIN\n"
        "1. IDIOMA: Escreva sempre em PORTUGUÊS (Funcionalidade, Cenário, Dado, Quando, Então).\n"
        "2. ESTRUTURA: Use 'Contexto' para pré-condições comuns.\n"
        "3. REUTILIZAÇÃO: Use 'Esquema do Cenário' e 'Exemplos' para testes baseados em dados.\n"
        "4. CLAREZA: Os passos devem ser independentes da tecnologia (não use 'Clique no botão X', use 'Ação de Confirmar').\n"
        "5. TAGS: Adicione tags como @smoke, @critical ou @regressao.\n\n"
        
        "### EXEMPLO DE OUTPUT (FEW-SHOT)\n"
        "Funcionalidade: Login de Usuário\n\n"
        "  Contexto: Estar na página de login\n"
        "    Dado que o servidor está online\n\n"
        "  Cenário: Login com sucesso\n"
        "    Quando eu insiro credenciais válidas\n"
        "1. Gere os cenários de teste Gherkin baseados na SPEC.\n"
        "2. USE `write_file` para salvar em `docs/specs/features/site_features.feature`.\n"
        "3. Reporte inconsistências ao PO via `request_po_revision`."
    ))
    
    prompt = f"BDD PARA A SPEC:\n{state.get('spec_markdown')}"
    messages = [system_msg, HumanMessage(content=prompt)]
    response = llm_with_tools.invoke(messages)
    
    # Processar Tool Calls
    revision_needed = False
    feedback_message = ""
    new_messages = [response]
    
    if hasattr(response, "tool_calls") and response.tool_calls:
        for tc in response.tool_calls:
            if tc["name"] == "request_po_revision":
                revision_needed = True
                feedback_message = tc["args"]["reason"]
            elif tc["name"] == "write_file":
                result = write_file.invoke(tc["args"])
                new_messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

    return {
        "bdd_gherkin": response.content, 
        "messages": new_messages, 
        "current_agent": "BDD",
        "revision_needed": revision_needed,
        "feedback_message": feedback_message
    }
