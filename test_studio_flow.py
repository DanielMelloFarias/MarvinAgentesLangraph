
from core.graph import marvin_app
from langchain_core.messages import HumanMessage

def test_flow():
    state = {
        "messages": [HumanMessage(content="crie um LP onde aparecem vários informativos de IA, evolução dela")],
        "user_intent": "crie um LP onde aparecem vários informativos de IA, evolução dela",
        "po_approved": False,
        "revision_needed": False
    }
    
    print("--- Iniciando Teste de Fluxo (Simulando Studio) ---")
    # Usamos o marvin_app (com thread_id fixo para simular persistência)
    config = {"configurable": {"thread_id": "test_thread_123"}}
    
    try:
        for event in marvin_app.stream(state, config, stream_mode="updates"):
            print(f"\n[EVENTO]: {event}")
            if "po" in event:
                msg = event["po"]["messages"][0]
                print(f"\n[PO RESPONSE]: {msg.content}")
                if msg.tool_calls:
                    print(f"[TOOL CALLS]: {msg.tool_calls}")
    except Exception as e:
        print(f"\n❌ ERRO DURANTE EXECUÇÃO: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_flow()
