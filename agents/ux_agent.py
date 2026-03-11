from core.utils import get_model
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from core.state import MarvinState
from skills.file_writer import write_file, request_po_revision

def run_ux_agent(state: MarvinState):
    """
    Agente Designer UI/UX Sênior.
    Agora com capacidade de salvar o guia de estilo e pedir revisões.
    """
    llm = get_model(model_name="gemini-2.5-flash", temperature=0.2)
    
    # Habilitar ferramentas para o UX
    from skills.file_writer import create_directory
    from skills.quality_guard import ux_heuristics_audit
    tools = [create_directory, write_file, ux_heuristics_audit, request_po_revision]
    llm_with_tools = llm.bind_tools(tools)
    
    spec = state.get("spec_markdown", "Nenhuma especificação funcional encontrada.")
    
    system_msg = SystemMessage(content=(
        "### PERSONA\n"
        "Você é o Agente UX Designer, focado em criar experiências modernas e intuitivas.\n\n"
        
        "### DIRETRIZES DE DESIGN PREMIUM\n"
        "- ESTÉTICA: Use cores vibrantes, contrastes nítidos e bordas arredondadas.\n"
        "- GLASSMORPHISM: Sugira efeitos de transparência e desfoque em camadas superiores.\n"
        "- TIPOGRAFIA: Recomende fontes modernas (Inter, Roboto, Outfit).\n"
        "- ANIMAÇÕES: Sugira micro-animações para botões e transições de entrada.\n"
        "- LAYOUT: Priorize design responsivo e 'mobile-first'.\n\n"
        
        "### SUA TAREFA\n"
        "1. Gere o 'Guia de Estilo e Layout' baseado na Especificação Funcional.\n"
        "2. USE `write_file` para salvar em `docs/specs/ui_ux_guide.md`.\n"
        "3. Se houver falhas na especificação, peça revisão ao PO via `request_po_revision`."
    ))
    
    prompt = f"Com base na seguinte Especificação Funcional, crie a Especificação de UI/UX:\n\n{spec}"
    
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
        "ux_spec": response.content, 
        "messages": new_messages, 
        "current_agent": "UX",
        "revision_needed": revision_needed,
        "feedback_message": feedback_message
    }
