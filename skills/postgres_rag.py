import os
import psycopg2
from psycopg2.extras import RealDictCursor
from langchain_core.tools import tool
from langchain_google_genai import GoogleGenerativeAIEmbeddings

def get_db_connection():
    """Cria uma conexão com o banco de dados PostgreSQL."""
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=os.getenv("POSTGRES_PORT", "5432"),
        database=os.getenv("POSTGRES_DB", "marvin_db"),
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "password")
    )

@tool
def advanced_rag_search(query: str, search_type: str = "hybrid", limit: int = 5):
    """
    Executa busca avançada no PostgreSQL combinando vetores e texto.
    """
    embeddings_model = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        task_type="retrieval_query",
        output_dimensionality=768
    )
    query_vector = embeddings_model.embed_query(query)
    
    conn = get_db_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            # Query Híbrida Super Avançada
            # 1. Vector Distance (Semântico)
            # 2. Textual Rank (Linguístico / FTS)
            # 3. Trigram Similarity (Sintático / Simbólico)
            sql = """
            WITH vector_matches AS (
                SELECT id, 1 - (embedding <=> %s::vector) as similarity
                FROM documents
                WHERE embedding IS NOT NULL
                ORDER BY embedding <=> %s::vector
                LIMIT 30
            ),
            fts_matches AS (
                SELECT id, ts_rank(fts_tokens, plainto_tsquery('english', %s)) as rank
                FROM documents
                WHERE fts_tokens @@ plainto_tsquery('english', %s)
                LIMIT 30
            ),
            trgm_matches AS (
                SELECT id, similarity(content, %s) as sml
                FROM documents
                WHERE content %% %s
                LIMIT 30
            )
            SELECT d.id, d.content, d.metadata, d.parent_id,
                   (COALESCE(v.similarity, 0) * 0.5) + 
                   (COALESCE(f.rank, 0) * 0.3) + 
                   (COALESCE(t.sml, 0) * 0.2) as hybrid_score
            FROM documents d
            LEFT JOIN vector_matches v ON d.id = v.id
            LEFT JOIN fts_matches f ON d.id = f.id
            LEFT JOIN trgm_matches t ON d.id = t.id
            WHERE v.id IS NOT NULL OR f.id IS NOT NULL OR t.id IS NOT NULL
            ORDER BY hybrid_score DESC
            LIMIT %s;
            """
            cur.execute(sql, (query_vector, query_vector, query, query, query, query, limit))
            results = cur.fetchall()
            
            # LOG DE AUDITORIA (Fase 5)
            try:
                log_search_query(query, search_type, len(results))
            except Exception as e:
                print(f"⚠️ Erro ao gravar log de auditoria: {e}")
                
            return results
    finally:
        conn.close()

def log_search_query(query: str, search_type: str, results_count: int, user_id: str = "default_user"):
    """
    Grava um registro de auditoria no banco de dados. (Self-healing)
    """
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            # Garantir que a tabela de auditoria existe (SERIAL é infalível)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS search_audit_logs (
                    id SERIAL PRIMARY KEY,
                    user_id VARCHAR(255),
                    query TEXT NOT NULL,
                    search_type VARCHAR(50),
                    results_count INTEGER,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                );
            """)
            cur.execute("""
                INSERT INTO search_audit_logs (user_id, query, search_type, results_count)
                VALUES (%s, %s, %s, %s)
            """, (user_id, query, search_type, results_count))
            conn.commit()
    finally:
        conn.close()

@tool
def get_parent_context(parent_id: str):
    """
    Busca o conteúdo original do arquivo/documento pai.
    """
    if not parent_id: 
        return "Erro: 'parent_id' não fornecido."
    
    try:
        conn = get_db_connection()
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT content, metadata FROM documents WHERE id = %s", (parent_id,))
            result = cur.fetchone()
            if not result:
                return f"Atenção: Nenhum contexto encontrado para o ID {parent_id}."
            return result
    except Exception as e:
        return f"Erro de banco de dados ao buscar contexto pai: {str(e)}"
    finally:
        if 'conn' in locals(): conn.close()

@tool
def get_search_audit_history(limit: int = 20):
    """
    Consulta os últimos registros de auditoria de busca no banco de dados.
    Ajuda o PO a entender quais investigações já foram feitas no passado recente.
    """
    try:
        conn = get_db_connection()
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT query, search_type, results_count, created_at 
                FROM search_audit_logs 
                ORDER BY created_at DESC 
                LIMIT %s
            """, (limit,))
            rows = cur.fetchall()
            if not rows:
                return "Histórico de auditoria está vazio."
                
            report = ["--- Histórico de Auditoria de Busca ---"]
            for r in rows:
                report.append(f"[{r['created_at']}] Query: '{r['query']}' | Tipo: {r['search_type']} | Resultados: {r['results_count']}")
            return "\n".join(report)
    except Exception as e:
        return f"Erro ao consultar auditoria: {str(e)}"
    finally:
        if 'conn' in locals(): conn.close()

@tool
def db_schema_visualizer():
    """
    Extrai a estrutura de todas as tabelas, colunas e tipos do banco de dados para auxiliar na arquitetura.
    Garante que as tabelas de auditoria existam antes de listar.
    """
    try:
        conn = get_db_connection()
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            # Garantir auditoria para o diagrama
            cur.execute("""
                CREATE TABLE IF NOT EXISTS search_audit_logs (
                    id SERIAL PRIMARY KEY,
                    user_id VARCHAR(255),
                    query TEXT NOT NULL,
                    search_type VARCHAR(50),
                    results_count INTEGER,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                );
            """)
            cur.execute("""
                SELECT table_name, column_name, data_type, is_nullable 
                FROM information_schema.columns 
                WHERE table_schema = 'public' 
                ORDER BY table_name, ordinal_position;
            """)
            rows = cur.fetchall()
            
            if not rows:
                return "Banco de dados vazio ou sem tabelas públicas."
                
            report = ["--- SCHEMA DO BANCO DE DADOS ---"]
            current_table = ""
            for r in rows:
                if r['table_name'] != current_table:
                    current_table = r['table_name']
                    report.append(f"\nTabela: {current_table}")
                report.append(f"  - {r['column_name']} ({r['data_type']}) {'[NULL]' if r['is_nullable'] == 'YES' else '[NOT NULL]'}")
            
            return "\n".join(report)
    except Exception as e:
        return f"Erro ao visualizar schema: {str(e)}"
    finally:
        if 'conn' in locals(): conn.close()

@tool
def record_architectural_decision(title: str, rationale: str):
    """
    Registra uma decisão arquitetural (ADR) no banco de dados para memória futura.
    """
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            # Garantir que a tabela existe (Lazy Create)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS architectural_decisions (
                    id SERIAL PRIMARY KEY,
                    title TEXT NOT NULL,
                    rationale TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            cur.execute(
                "INSERT INTO architectural_decisions (title, rationale) VALUES (%s, %s)",
                (title, rationale)
            )
            conn.commit()
            return f"Decisão '{title}' registrada com sucesso na memória de longo prazo."
    except Exception as e:
        return f"Erro ao registrar decisão: {str(e)}"
    finally:
        if 'conn' in locals(): conn.close()

@tool
def get_related_decisions(query: str = None):
    """
    Consulta o histórico de decisões arquiteturais registradas.
    """
    try:
        conn = get_db_connection()
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            if query:
                cur.execute("SELECT * FROM architectural_decisions WHERE title ILIKE %s OR rationale ILIKE %s ORDER BY created_at DESC", (f'%{query}%', f'%{query}%'))
            else:
                cur.execute("SELECT * FROM architectural_decisions ORDER BY created_at DESC LIMIT 10")
            
            rows = cur.fetchall()
            if not rows:
                return "Nenhuma decisão arquitetural encontrada."
                
            report = ["--- HISTÓRICO DE DECISÕES (ADR) ---"]
            for r in rows:
                report.append(f"[{r['created_at'].date()}] {r['title']}: {r['rationale'][:100]}...")
            return "\n".join(report)
    except Exception as e:
        return f"Erro ao buscar decisões: {str(e)}"
    finally:
        if 'conn' in locals(): conn.close()
