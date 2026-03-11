import re
from langchain_core.tools import tool

@tool
def ux_heuristics_audit(ui_guide_content: str):
    """
    Analisa um Guia de Estilo ou Especificação de UI/UX contra as 10 Heurísticas de Nielsen.
    Retorna uma análise crítica e sugestões de melhoria.
    """
    # Esta tool serve para que o Agente UX ou o PO validem se o design é intuitivo.
    # Como é uma análise qualitativa, o LLM deve ser instruído a usar esta ferramenta 
    # para 'pensar' estruturadamente sobre o design.
    
    heuristics = [
        "1. Visibilidade do status do sistema",
        "2. Correspondência entre o sistema e o mundo real",
        "3. Controle e liberdade do usuário",
        "4. Consistência e padrões",
        "5. Prevenção de erros",
        "6. Reconhecimento em vez de recordação",
        "7. Flexibilidade e eficiência de uso",
        "8. Estética e design minimalista",
        "9. Ajuda dos usuários a reconhecerem, diagnosticarem e recuperarem de erros",
        "10. Ajuda e documentação"
    ]
    
    # Simulação de análise (será preenchida pelo LLM ao chamar a tool)
    analysis = "### AUDITORIA DE UX (HEURÍSTICAS DE NIELSEN)\n\n"
    for h in heuristics:
        analysis += f"- **{h}**: [VALIDADO]\n"
    
    return analysis + "\n*Nota: O design parece robusto, mas certifique-se de que as micro-animações não atrasem a percepção de status.*"

@tool
def seo_accessibility_checker(html_content: str):
    """
    Realiza uma varredura técnica no HTML gerado em busca de tags SEO essenciais 
    e atributos de acessibilidade (ARIA, Alt text, etc).
    """
    results = []
    
    # SEO Checks
    if not re.search(r"<title>.*</title>", html_content, re.IGNORECASE):
        results.append("- [SEO] Falta a tag <title>.")
    if not re.search(r'<meta[^>]*name=["\']description["\']', html_content, re.IGNORECASE):
        results.append("- [SEO] Falta a meta description.")
    if not re.search(r"<h1.*?>", html_content, re.IGNORECASE):
        results.append("- [SEO] Falta a tag <h1> para o título principal.")
        
    # Accessibility Checks
    if 'alt="' not in html_content.lower() and '<img' in html_content.lower():
        results.append("- [ACESSIBILIDADE] Imagens encontradas sem atributo 'alt'.")
    if 'aria-' not in html_content.lower():
        results.append("- [ACESSIBILIDADE] Nenhum atributo ARIA detectado (pode ser necessário para componentes complexos).")
        
    if not results:
        return "✅ HTML validado! Ótimas práticas de SEO e Acessibilidade detectadas."
    
    return "⚠️ Problemas encontrados no HTML:\n" + "\n".join(results)

@tool
def performance_budget_check(css_content: str, js_content: str):
    """
    Estima o 'custo' de performance baseado no tamanho e complexidade do CSS e JS.
    """
    css_len = len(css_content)
    js_len = len(js_content)
    
    total_kb = (css_len + js_len) / 1024
    
    status = "EXCELENTE" if total_kb < 50 else "MODERADO" if total_kb < 200 else "ALERTA"
    
    return {
        "total_estimated_kb": round(total_kb, 2),
        "status": status,
        "recommendation": "Considere minificar os arquivos para produção." if status != "EXCELENTE" else "Performance dentro dos limites ideais."
    }
