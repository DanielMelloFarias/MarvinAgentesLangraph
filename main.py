from core.graph import marvin_app
import uuid

def run_marvin():
    print("\n" + "="*50)
    print("🤖 MARVIN AIOS - SISTEMA ATIVO")
    print("="*50)
    print("Dica: Digite 'sair' para encerrar.")
    
    # Gerar um ID de sessão único para esta conversa
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    while True:
        user_input = input("\n👤 Você: ")
        if user_input.lower() in ["sair", "exit", "quit"]:
            break

        initial_input = {
            "user_intent": user_input,
            "po_approved": False
        }
        
        # Execução Streaming
        print("\n" + "-"*30)
        print("🚀 Marvin está pensando...")
        try:
            # Usando stream_mode="updates" para pegar apenas o que mudou em cada nó
            for event in marvin_app.stream(initial_input, config=config, stream_mode="updates"):
                for node_name, node_output in event.items():
                    # Extrair mensagens se existirem no output do nó
                    if "messages" in node_output and node_output["messages"]:
                        last_msg = node_output["messages"][-1]
                        
                        # Se for uma mensagem de IA com conteúdo
                        if hasattr(last_msg, "content") and last_msg.content:
                            content = last_msg.content
                            # Sanitização para listas de conteúdo (multimodal/complexo)
                            if isinstance(content, list):
                                content = "".join([part.get("text", "") for part in content if isinstance(part, dict)])
                            
                            if content.strip():
                                print(f"\n[Agente: {node_name.upper()}]")
                                print(f"🤖 {content}")
                        
                        # Se houver chamadas de ferramentas
                        if hasattr(last_msg, "tool_calls") and last_msg.tool_calls:
                            tools_called = [tc['name'] for tc in last_msg.tool_calls]
                            print(f"\n🛠️  {node_name.upper()} está usando ferramentas: {tools_called}...")

        except Exception as e:
            print(f"\n❌ Erro durante a execução: {e}")
        
        print("\n" + "-"*30)

if __name__ == "__main__":
    run_marvin()
