import os
import uuid
from core.graph import marvin_app

def test_web_squad_flow():
    print("\n" + "="*50)
    print("🧪 TESTE FASE 8: WEB SQUAD (UX + CODER)")
    print("="*50)

    # Simular entrada do usuário para uma Landing Page de Advocacia
    user_query = "Quero criar uma landing page para um escritório de advocacia focado em direito digital. Preciso de um Hero com CTA, Seção de Serviços e Rodapé."
    
    # Simular que o PO já aprovou para pular o loop de perguntas no teste
    initial_state = {
        "user_intent": user_query,
        "messages": [],
        "po_approved": True, # Força a ida para SPEC -> UX -> CODER
        "current_agent": "PO"
    }

    config = {"configurable": {"thread_id": "test-web-squad-" + str(uuid.uuid4())[:8]}}

    print(f"👤 Pergunta: {user_query}")
    print("\n⚙️  Executando fluxo completo de agentes...")

    try:
        # Percorre o grafo
        for event in marvin_app.stream(initial_state, config=config, stream_mode="values"):
            if "messages" in event and event["messages"]:
                last_msg = event["messages"][-1]
                agent = event.get("current_agent", "System")
                
                # Só imprime quando mudar o agente para não poluir
                if hasattr(last_msg, "content") and last_msg.content:
                    content = last_msg.content
                    if isinstance(content, list):
                        text_parts = [part.get("text", "") for part in content if isinstance(part, dict)]
                        content = "".join(text_parts)
                    
                    if content.strip():
                        print(f"\n✅ [{agent}] finalizou sua tarefa.")
                        # Mostra um resumo do que cada um fez
                        if agent == "UX":
                            print(f"🎨 Design gerado (preview): {content[:100]}...")
                        elif agent == "CODER":
                            print(f"💻 Código gerado (preview): {content[:100]}...")
                        elif agent == "SPEC":
                            print(f"📝 Spec gerada (preview): {content[:100]}...")

        print("\n" + "="*50)
        print("✨ TESTE CONCLUÍDO COM SUCESSO!")
        print("="*50)

    except Exception as e:
        print(f"\n❌ Erro durante o teste: {e}")

if __name__ == "__main__":
    test_web_squad_flow()
