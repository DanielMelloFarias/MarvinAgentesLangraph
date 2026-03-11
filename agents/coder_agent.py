from core.utils import get_model
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from core.state import MarvinState
from skills.file_writer import create_directory, write_file, request_po_revision
import os

def run_coder_agent(state: MarvinState):
    """
    Agente Desenvolvedor Frontend Sênior.
    Agora com autonomia para criar a estrutura de pastas e arquivos.
    """
    llm = get_model(model_name="gemini-2.5-flash", temperature=0.1)
    
    # Habilitar ferramentas para o Coder
    from skills.quality_guard import seo_accessibility_checker, performance_budget_check
    tools = [create_directory, write_file, seo_accessibility_checker, performance_budget_check, request_po_revision]
    llm_with_tools = llm.bind_tools(tools)
    
    ux_spec = state.get("ux_spec", "Nenhuma especificação de UX encontrada.")
    func_spec = state.get("spec_markdown", "")
    
    system_msg = SystemMessage(content=(
        "### DIRETRIZES DE CÓDIGO PREMIUM\n"
        "- CORE: HTML5 semântico e CSS3 Vanilla impecável.\n"
        "- DESIGN: Implemente o guia de UX com perfeição (gradientes, sombras suaves, Inter-font).\n"
        "- REUSABILIDADE: Código limpo, comentado e focado em performance.\n"
        "- FERRAMENTAS: Use `create_directory` e `write_file` para salvar o site em `output/web_site/`.\n\n"
        
        "### SUA TAREFA\n"
        "1. Gere o código completo (HTML/CSS/JS).\n"
        "2. Salve os arquivos físicos no diretório de saída.\n"
        "3. Reporte bloqueadores ao PO via `request_po_revision`.\n\n"
        
        "### REGRAS TÉCNICAS\n"
        "- Use Vanilla (HTML/CSS/JS puros).\n"
        "- Salve tudo dentro da pasta `output/web_site/`.\n"
        "- O código deve ser responsivo e moderno."
    ))
    
    feedback_prev = f"\nREVISÃO ANTERIOR DO PO: {state.get('feedback_message', '')}" if state.get('revision_needed') else ""
    prompt = f"Gere o código para:\n\n### FUNCIONAL:\n{func_spec}\n\n### UI/UX:\n{ux_spec}{feedback_prev}"
    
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
            elif tc["name"] in ["create_directory", "write_file"]:
                # Execução imediata das ferramentas de escrita
                tool_func = create_directory if tc["name"] == "create_directory" else write_file
                result = tool_func.invoke(tc["args"])
                new_messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

    return {
        "web_code": response.content, 
        "messages": new_messages, 
        "current_agent": "CODER",
        "revision_needed": revision_needed,
        "feedback_message": feedback_message
    }
