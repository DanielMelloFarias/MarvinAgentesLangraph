import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_model(model_name: str = "gemini-2.5-flash", temperature: float = 0):
    """Retorna uma instância do modelo Gemini configurada."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("AVISO: GOOGLE_API_KEY não encontrada no arquivo .env")
    
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        google_api_key=api_key
    )
