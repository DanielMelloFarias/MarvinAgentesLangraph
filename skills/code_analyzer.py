import os
from langchain_core.tools import tool

@tool
def list_codebase_structure(directory: str = "."):
    """
    Lista a estrutura de arquivos e pastas do projeto para dar uma visão panorâmica ao PO.
    """
    if not os.path.exists(directory):
        return f"Erro: O diretório '{directory}' não existe."
        
    try:
        structure = []
        for root, dirs, files in os.walk(directory):
            # Ignorar pastas ocultas e ambientes virtuais
            if any(d in root for d in [".git", "__pycache__", "venv", ".venv", "node_modules"]):
                continue
            
            level = root.replace(directory, '').count(os.sep)
            indent = ' ' * 4 * (level)
            structure.append(f"{indent}{os.path.basename(root)}/")
            subindent = ' ' * 4 * (level + 1)
            for f in files:
                structure.append(f"{subindent}{f}")
                
        return "\n".join(structure) if structure else "Estrutura vazia ou sem permissão de leitura."
    except Exception as e:
        return f"Erro crítico ao listar estrutura: {str(e)}"

@tool
def get_function_signatures(file_path: str):
    """
    Lê um arquivo e extrai apenas as DEFINIÇÕES de funções e classes.
    """
    if not os.path.exists(file_path):
        return f"Erro: Arquivo '{file_path}' não encontrado. Verifique o caminho absoluto ou relativo."
        
    try:
        signatures = []
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                clean_line = line.strip()
                if clean_line.startswith(("def ", "class ")):
                    signatures.append(line.rstrip())
                    
        return "\n".join(signatures) if signatures else "Atenção: Nenhuma assinatura encontrada. O arquivo pode ser puramente de configuração ou dados."
    except Exception as e:
        return f"Erro ao processar arquivo: {str(e)}"

@tool
def read_file_content(file_path: str, start_line: int = 1, end_line: int = 200):
    """
    Lê o conteúdo completo de um arquivo (ou uma faixa de linhas) para análise profunda.
    """
    if not os.path.exists(file_path):
        return f"Erro: Arquivo '{file_path}' não encontrado."
        
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        total_lines = len(lines)
        # Garantir limites seguros
        start = max(1, start_line) - 1
        end = min(total_lines, end_line)
        
        content = "".join(lines[start:end])
        header = f"--- Conteúdo de '{file_path}' (Linhas {start+1} a {end} de {total_lines}) ---\n"
        return header + content
    except Exception as e:
        return f"Erro ao ler conteúdo: {str(e)}"
@tool
def find_document_by_name(filename_query: str, search_path: str = "."):
    """
    Busca arquivos por nome (fuzzy match) dentro das pastas de specs e output.
    Ajuda o PO a encontrar o caminho exato de um documento mencionado pelo usuário.
    """
    try:
        found_files = []
        for root, dirs, files in os.walk(search_path):
            if any(d in root for d in [".git", "__pycache__", "venv", "node_modules"]):
                continue
            for f in files:
                if filename_query.lower() in f.lower():
                    found_files.append(os.path.join(root, f))
        
        if not found_files:
            return f"Nenhum arquivo encontrado para a busca: '{filename_query}'."
            
        return "Arquivos encontrados:\n" + "\n".join(found_files)
    except Exception as e:
        return f"Erro ao buscar arquivos: {str(e)}"
