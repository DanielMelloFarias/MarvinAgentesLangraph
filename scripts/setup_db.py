import os
import psycopg2
from dotenv import load_dotenv

# Carrega variáveis de ambiente do .env
load_dotenv()

def setup_database():
    """Conecta ao Postgres e aplica o schema.sql."""
    print("🐘 Conectando ao PostgreSQL...")
    
    try:
        conn = psycopg2.connect(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=os.getenv("POSTGRES_PORT", "5432"),
            database=os.getenv("POSTGRES_DB", "marvin_db"),
            user=os.getenv("POSTGRES_USER", "postgres"),
            password=os.getenv("POSTGRES_PASSWORD", "password")
        )
        conn.autocommit = True
        cur = conn.cursor()

        # Caminho para o arquivo SQL
        schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
        
        print(f"📄 Lendo schema de: {schema_path}")
        with open(schema_path, "r", encoding="utf-8") as f:
            sql_commands = f.read()

        print("🧹 Limpando dados antigos e sincronizando schema...")
        cur.execute("DROP TABLE IF EXISTS documents CASCADE;")
        
        print("🚀 Executando comandos SQL do schema...")
        cur.execute(sql_commands)
        
        print("✅ Banco de dados inicializado com sucesso!")
        print("   - Extensão 'vector' habilitada.")
        print("   - Extensão 'pg_trgm' habilitada.")
        print("   - Tabela 'documents' criada.")
        
        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Erro ao configurar banco de dados: {e}")
        print("\nDICA: Verifique se o Docker está rodando e se o seu arquivo .env tem os dados corretos.")

if __name__ == "__main__":
    setup_database()
