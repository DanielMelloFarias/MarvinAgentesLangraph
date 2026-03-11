from core.utils import get_model
from core.state import MarvinState
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from skills.file_writer import write_file, request_po_revision
import json

def run_spec_agent(state: MarvinState):
    """
    Agente SPEC: Transforma o contexto aprovado pelo PO em uma documentação técnica estruturada.
    Agora com capacidade de escrita de arquivos e feedback.
    """
    llm = get_model(model_name="gemini-2.5-flash", temperature=0.1)
    
    # Habilitar ferramentas para o SPEC
    tools = [write_file, request_po_revision]
    llm_with_tools = llm.bind_tools(tools)
    
    system_msg = SystemMessage(content=(
        "### PERSONA\n"
        "Você é o Agente SPEC, Especialista em Escrita Técnica e Arquitetura de Software.\n\n"
        
        "### SUA TAREFA\n"
        "1. Gere a 'Especificação Funcional' baseada no prompt do PO.\n"
        "2. USE A FERRAMENTA `write_file` para salvar esse documento em `docs/specs/especificacao_funcional.md`.\n"
        "3. Se as instruções do PO forem contraditórias ou incompletas, use `request_po_revision`.\n\n"
        
        "### DIRETRIZES DE ESCRITA\n"
        "- Seja extremamente técnico e específico.\n"
        "- Use Markdown com tabelas e checklist de critérios de aceite.\n"
        "- Foque em ser o guia definitivo para o Coder."
    ))
    
    # Contexto para a decisão
    feedback_prev = f"\nFEEDBACK ANTERIOR (Se houver): {state.get('feedback_message', '')}" if state.get('revision_needed') else ""
    prompt = f"SPEC PARA: {state.get('enhanced_prompt')}\nCONTEXTO DO CÓDIGO: {state.get('retrieved_code_context')}{feedback_prev}"
    
    messages = [system_msg, HumanMessage(content=prompt)]
    response = llm_with_tools.invoke(messages)
    
    # Processar Tool Calls do SPEC
    revision_needed = False
    feedback_message = ""
    new_messages = [response]
    spec_content = response.content
    
    if hasattr(response, "tool_calls") and response.tool_calls:
        for tc in response.tool_calls:
            if tc["name"] == "request_po_revision":
                revision_needed = True
                feedback_message = tc["args"]["reason"]
            elif tc["name"] == "write_file":
                # Capturamos o conteúdo enviado para o arquivo como o markdown da spec
                if not spec_content or len(spec_content) < 100:
                    spec_content = tc["args"].get("content", spec_content)
                
                # Executa a ferramenta de escrita localmente
                result = write_file.invoke(tc["args"])
                new_messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

    return {
        "spec_markdown": spec_content, 
        "messages": new_messages, 
        "current_agent": "SPEC",
        "revision_needed": revision_needed,
        "feedback_message": feedback_message
    }
