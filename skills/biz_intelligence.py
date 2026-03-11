import os
import yaml
from langchain_core.tools import tool

@tool
def generate_mermaid_chart(description: str, chart_type: str = "graph TD"):
    """
    Gera um código de diagrama Mermaid baseado em uma descrição ou lógica.
    Tipos: graph TD (Fluxo), sequenceDiagram, classDiagram, erDiagram.
    """
    # Esta tool é um gerador de código. O Marvin PO pode usá-la para documentar fluxos.
    # Em uma implementação futura, poderíamos renderizar isso em um arquivo .png
    # Por enquanto, retornamos o código para ser incluído na SPEC.
    
    header = f"### DIAGRAMA MERMAID ({chart_type})\n\n```mermaid\n{chart_type}\n"
    footer = "\n```\n"
    
    # Simulação de geração inteligente (o LLM enviará o conteúdo estruturado)
    return f"{header}{description}{footer}"

@tool
def check_dependency_risks(requirements_file: str = "requirements.txt"):
    """
    Analisa o arquivo de dependências em busca de riscos conhecidos ou bibliotecas obsoletas.
    """
    if not os.path.exists(requirements_file):
        return f"Erro: Arquivo '{requirements_file}' não encontrado."
        
    try:
        with open(requirements_file, "r") as f:
            deps = f.read().lower()
            
        risks = []
        if "psycopg2-binary" in deps:
            risks.append("- [AVISO] 'psycopg2-binary' é para dev/test. Em produção, prefira 'psycopg2'.")
        if "langchain" in deps and "langchain-core" not in deps:
            risks.append("- [DÍVIDA] LangChain detectado sem langchain-core. Pode haver problemas de compatibilidade futura.")
            
        return "Riscos detectados:\n" + "\n".join(risks) if risks else "Nenhum risco óbvio detectado nas dependências."
    except Exception as e:
        return f"Erro ao analisar dependências: {str(e)}"

@tool
def estimate_complexity_score(proposed_changes: str):
    """
    Calcula uma pontuação heurística de complexidade (1 a 10) baseada no impacto descrito.
    """
    score = 0
    reasons = []
    
    # Lógica heurística simples
    low_keywords = ["fix", "typo", "log", "print", "comentário"]
    med_keywords = ["refactor", "skill", "nova função", "update"]
    high_keywords = ["banco de dados", "schema", "fluxo principal", "novo agente", "migração"]
    
    change_lower = proposed_changes.lower()
    
    if any(k in change_lower for k in high_keywords):
        score += 7
        reasons.append("Alterações estruturais em banco ou agentes.")
    elif any(k in change_lower for k in med_keywords):
        score += 4
        reasons.append("Refatoração ou adição de novas funcionalidades.")
    else:
        score += 2
        reasons.append("Ajustes pontuais ou documentação.")
        
    return f"Pontuação de Complexidade: {min(10, score)}/10\nMotivos: {', '.join(reasons)}"

@tool
def run_spec_validation(spec_content: str):
    """
    Valida se uma especificação ou proposta fere as regras de negócio em 'business_rules.yaml'.
    """
    rules_path = "business_rules.yaml"
    if not os.path.exists(rules_path):
        return "Alerta: 'business_rules.yaml' não encontrado. Validação ignorada."
        
    try:
        with open(rules_path, "r", encoding="utf-8") as f:
            rules = yaml.safe_load(f)
            
        violations = []
        # Validação Proativa (Exemplo: Bloqueio de CPF)
        spec_lower = spec_content.lower()
        if "cpf" in spec_lower:
            violations.append("- [VIOLAÇÃO BR-002] Proposta fere a regra de privacidade: Não é permitido retornar CPFs dos usuários.")
        
        if "busca" in spec_lower and "audit" not in spec_lower:
             violations.append("- [VIOLAÇÃO BR-001] Toda funcionalidade de busca deve ter log de auditoria explícito.")
            
        return "Validação concluída: " + ("\n".join(violations) if violations else "Nenhuma violação encontrada.")
    except Exception as e:
        return f"Erro ao validar regras: {str(e)}"
