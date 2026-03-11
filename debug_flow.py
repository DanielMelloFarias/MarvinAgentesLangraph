import os
import uuid
from core.graph import marvin_app

def run_test():
    print("--- INICIANDO TESTE DE FLUXO ESTRUTURAL (MARVIN AIOS) ---")
    
    # 1. Configuração
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}
    
    # 2. Input: Pedido de Landing Page (Simulando PO já aprovado para encurtar o teste)
    initial_input = {
        "user_intent": "Criar uma Landing Page de vendas para um curso de IA",
        "po_approved": True,
        "current_agent": "PO",
        "enhanced_prompt": "Landing Page para curso de IA Avançada. Seções: Hero, Benefícios, Depoimentos, Preço e FAQ. Estilo Sleek/Dark."
    }

    print(f"\n[CONFIG] Thread ID: {thread_id}")
    print(f"[INPUT] Intent: {initial_input['user_intent']}")
    
    try:
        # Usamos stream_mode="updates" para ver a progressão dos nós
        print("\n--- PROCESSANDO GRAFO ---")
        for event in marvin_app.stream(initial_input, config=config, stream_mode="updates"):
            for node_name, node_output in event.items():
                print(f"\n>> NÓ COMPLETO: {node_name.upper()}")
                
                # Verificar se o SPEC gerou markdown
                if "spec_markdown" in node_output and node_output["spec_markdown"]:
                    print(f"   ✅ SPEC Gerado! (Tamanho: {len(node_output['spec_markdown'])} chars)")
                
                # Verificar mensagens
                if "messages" in node_output and node_output["messages"]:
                    last_msg = node_output["messages"][-1]
                    if hasattr(last_msg, "content") and last_msg.content:
                        print(f"   🤖 Resposta: {str(last_msg.content)[:100].replace('\n', ' ')}...")
                    
                    if hasattr(last_msg, "tool_calls") and last_msg.tool_calls:
                        tools = [tc['name'] for tc in last_msg.tool_calls]
                        print(f"   🛠️  Ferramentas usadas: {tools}")

        print("\n--- TESTE FINALIZADO COM SUCESSO ---")
        
        # 3. Verificação de arquivos gerados
        spec_path = "docs/specs/especificacao_funcional.md"
        if os.path.exists(spec_path):
            print(f"\n📂 ARQUIVO ENCONTRADO: {spec_path} (Sucesso!)")
        else:
            print(f"\n⚠️ ARQUIVO NÃO ENCONTRADO: {spec_path}")

    except Exception as e:
        print(f"\n❌ ERRO DURANTE O TESTE: {e}")

if __name__ == "__main__":
    run_test()
