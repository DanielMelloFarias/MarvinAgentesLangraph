import os
import uuid
import glob
from dotenv import load_dotenv
import pandas as pd
from pypdf import PdfReader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import psycopg2
from psycopg2.extras import execute_values, Json

load_dotenv()

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

def ingest_directory(path, file_pattern="**/*.py"):
    """Lê arquivos de um diretório e os salva no PostgreSQL com embeddings."""
    # Usando o modelo solicitado pelo usuário com dimensão explícita
    embeddings_model = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        task_type="retrieval_document",
        output_dimensionality=768
    )
    
    # Splitter inteligente para código
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100,
        separators=["\ndef ", "\nclass ", "\n\n", "\n", " "]
    )

    files = glob.glob(os.path.join(path, file_pattern), recursive=True)
    conn = get_db_connection()
    
    try:
        with conn.cursor() as cur:
            for file_path in files:
                if "node_modules" in file_path or ".git" in file_path:
                    continue
                    
                ext = os.path.splitext(file_path)[1].lower()
                content = ""
                
                if ext in [".py", ".js", ".ts", ".txt", ".md"]:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                elif ext == ".pdf":
                    reader = PdfReader(file_path)
                    content = "\n".join([page.extract_text() for page in reader.pages])
                elif ext in [".xlsx", ".xls", ".csv"]:
                    df = pd.read_excel(file_path) if "xls" in ext else pd.read_csv(file_path)
                    content = df.to_markdown() # Converte tabela para texto legível
                
                if not content.strip():
                    continue

                print(f"Processando ({ext}): {file_path}")
                
                # Criar o documento "Pai" (Arquivo completo para contexto)
                parent_id = str(uuid.uuid4())
                metadata_parent = Json({"file_path": file_path, "type": "file_summary"})
                cur.execute(
                    """INSERT INTO documents (id, content, metadata, fts_tokens) 
                       VALUES (%s, %s, %s, to_tsvector('english', %s))""",
                    (parent_id, content[:500] + "...", metadata_parent, content[:500])
                )

                # Criar os Chunks (Filhos) com Embeddings
                chunks = text_splitter.split_text(content)
                for chunk in chunks:
                    embedding = embeddings_model.embed_query(chunk)
                    metadata_chunk = Json({"file_path": file_path, "type": "chunk"})
                    cur.execute(
                        """INSERT INTO documents (content, metadata, embedding, fts_tokens, parent_id) 
                           VALUES (%s, %s, %s, to_tsvector('english', %s), %s)""",
                        (chunk, metadata_chunk, embedding, chunk, parent_id)
                    )
            
            conn.commit()
            print("Ingestão concluída com sucesso!")
            
    except Exception as e:
        conn.rollback()
        print(f"Erro na ingestão: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    # Exemplo de uso
    # ingest_directory("./meu_projeto_alvo")
    pass
