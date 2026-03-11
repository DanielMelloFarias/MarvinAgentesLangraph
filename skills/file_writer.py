import os
from langchain_core.tools import tool

@tool
def create_directory(path: str) -> str:
    """
    Cria um novo diretório no caminho especificado.
    Cria diretórios pais se não existirem.
    """
    try:
        # Garante que estamos escrevendo dentro do projeto ou na pasta output
        if not (path.startswith("output") or path.startswith("web")):
           path = os.path.join("output", path)
           
        os.makedirs(path, exist_ok=True)
        return f"Diretório criado com sucesso: {path}"
    except Exception as e:
        return f"Erro ao criar diretório: {str(e)}"

@tool
def write_file(path: str, content: str) -> str:
    """
    Cria ou sobrescreve um arquivo com o conteúdo fornecido.
    """
    try:
        # Garante que o diretório pai existe
        directory = os.path.dirname(path)
        if directory:
            if not (directory.startswith("output") or directory.startswith("web")):
                path = os.path.join("output", path)
                directory = os.path.dirname(path)
            os.makedirs(directory, exist_ok=True)
            
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Arquivo escrito com sucesso: {path}"
    except Exception as e:
        return f"Erro ao escrever arquivo: {str(e)}"

@tool
def request_po_revision(reason: str) -> str:
    """
    Solicita uma revisão ao Agente PO quando algo na especificação está impedindo o progresso.
    Use isso se faltar informação, houver contradição ou erro técnico inviável.
    """
    return f"REVISÃO SOLICITADA AO PO: {reason}"
