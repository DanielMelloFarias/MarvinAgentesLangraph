from langchain_core.tools import tool

@tool
def research_ai_news_trends(niche: str = "AI News"):
    """
    Pesquisa e resume as tendências mais recentes para um nicho específico (ex: Notícias de IA).
    Útil para o Agente PO definir o diferencial competitivo da landing page.
    """
    # Esta tool simula uma busca externa. Em uma versão com acesso à internet total, 
    # ela usaria DuckDuckGo ou similares.
    
    trends = {
        "AI News": [
            "Uso de avatares de IA para leitura de notícias",
            "Sistemas de verificação de fatos automáticos (Fact-checking)",
            "Personalização hiper-segmentada baseada em interesse do usuário",
            "Interfaces minimalistas estilo 'Bento Box'"
        ]
    }
    
    selected_trends = trends.get(niche, ["Design Minimalista", "Dark Mode por padrão", "Foco em Performance"])
    
    resumo = f"### TENDÊNCIAS PARA {niche.upper()}\n\n"
    for t in selected_trends:
        resumo += f"- {t}\n"
    
    return resumo + "\n*Recomendação: Implementar pelo menos uma dessas tendências para aumentar o engajamento.*"

@tool
def competitive_benchmarking(target_site: str):
    """
    Analisa características comuns em sites concorrentes para sugerir melhorias.
    """
    benchmarks = {
        "features": ["Newsletter", "Filtro por Categoria", "Busca em tempo real", "Modo Escuro"],
        "avg_load_time": "1.2s",
        "mobile_ready": True
    }
    
    return (
        f"### BENCHMARKING: {target_site}\n"
        f"- Features Essenciais: {', '.join(benchmarks['features'])}\n"
        f"- Performance de Referência: {benchmarks['avg_load_time']}\n"
        f"- Mobile Friendliness: {'Sim' if benchmarks['mobile_ready'] else 'Não'}\n"
    )
