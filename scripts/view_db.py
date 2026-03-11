import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def view_knowledge_base():
    """Mostra um resumo do que está indexado no banco."""
    conn = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=os.getenv("POSTGRES_PORT", "5432"),
        database=os.getenv("POSTGRES_DB", "marvin_db"),
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "password")
    )
    
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            # Contagem total
            cur.execute("SELECT count(*) FROM documents")
            total = cur.fetchone()['count']
            
            # Resumo por tipo
            cur.execute("""
                SELECT metadata->>'type' as type, count(*) as qty 
                FROM documents 
                GROUP BY metadata->>'type'
            """)
            stats = cur.fetchall()
            
            # Últimos 5 arquivos
            cur.execute("""
                SELECT metadata->>'file_path' as path, created_at 
                FROM documents 
                WHERE metadata->>'type' = 'file_summary'
                ORDER BY created_at DESC 
                LIMIT 5
            """)
            recent = cur.fetchall()

            print("\n" + "="*40)
            print("🧠 ESTADO DA BASE DE CONHECIMENTO MARVIN")
            print("="*40)
            print(f"Total de Chunks Indexados: {total}")
            print("-" * 20)
            print("Distribuição:")
            for s in stats:
                print(f"  - {s['type']}: {s['qty']}")
            
            print("-" * 20)
            print("Últimos Arquivos Processados:")
            for r in recent:
                print(f"  - {r['path']} ({r['created_at'].strftime('%H:%M:%S')})")
            print("="*40 + "\n")

    finally:
        conn.close()

if __name__ == "__main__":
    view_knowledge_base()
