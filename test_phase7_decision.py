import os
import uuid
from core.graph import marvin_app
from langchain_core.messages import HumanMessage

def test_decision_and_estimate():
    print("\n" + "="*50)
    print("🧪 TESTE 3: DECISÃO ARQUITETURAL (ADR) E ESTIMATIVA")
    print("="*50)
    
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}
    
    user_input = "Estamos pensando em mudar o modelo de embeddings para um modelo local do Ollama para economizar custos. Qual a sua opinião técnica? Estime a complexidade dessa mudança e registre essa decisão no nosso histórico de arquitetura."
    
    initial_input = {
        "user_intent": user_input,
        "messages": [],
        "po_approved": False
    }
    
    print(f"\n👤 Pergunta: {user_input}\n")
    print("⚙️ Processando a cadeia de agentes...")
    
    try:
        for event in marvin_app.stream(initial_input, config=config):
            for node_name, state_update in event.items():
                if "messages" in state_update and state_update["messages"]:
                    last_msg = state_update["messages"][-1]
                    
                    content = last_msg.content
                    if isinstance(content, list):
                        text_parts = [part.get("text", "") for part in content if isinstance(part, dict)]
                        content = "".join(text_parts)
                    
                    if content and not getattr(last_msg, "tool_calls", None):
                        print(f"\n[{node_name}] Resposta:\n{content}")
                    elif getattr(last_msg, "tool_calls", None):
                        print(f"\n[{node_name}] Executando ferramentas: {[t['name'] for t in last_msg.tool_calls]}...")
                        
    except Exception as e:
        print(f"\n❌ Erro durante o teste: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_decision_and_estimate()
