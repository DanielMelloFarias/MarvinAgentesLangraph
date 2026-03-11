-- Habilitar extensões necessárias
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pg_trgm;

-- Tabela principal de documentos e chunks de código
CREATE TABLE IF NOT EXISTS documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content TEXT NOT NULL,
    metadata JSONB DEFAULT '{}'::jsonb,
    embedding vector(768), -- Dimensão fixa em 768 para compatibilidade com gemini-embedding-001
    fts_tokens tsvector, -- Busca Lexical/Sintática (Palavras-chave)
    parent_id UUID REFERENCES documents(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices para busca vetorial (HNSW para performance)
CREATE INDEX IF NOT EXISTS documents_embedding_idx ON documents 
USING hnsw (embedding vector_cosine_ops);

-- Índice GIN para busca textual (BM25/Trigrama)
CREATE INDEX IF NOT EXISTS documents_content_trgm_idx ON documents 
USING gin (content gin_trgm_ops);

-- Índice GIN para Full-Text Search (Linguístico)
CREATE INDEX IF NOT EXISTS documents_fts_idx ON documents USING gin (fts_tokens);

-- Índice para metadados (Busca filtrada por projeto/tipo de arquivo)
CREATE INDEX IF NOT EXISTS documents_metadata_idx ON documents USING gin (metadata);

-- Tabela de Auditoria de Buscas
CREATE TABLE IF NOT EXISTS search_audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id TEXT,
    query TEXT,
    search_type TEXT,
    results_count INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices para performance em relatórios
CREATE INDEX IF NOT EXISTS idx_audit_user_id ON search_audit_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_audit_created_at ON search_audit_logs(created_at);

-- Comentários de auxílio
COMMENT ON TABLE documents IS 'Armazena chunks de texto e código com seus respectivos embeddings.';
COMMENT ON COLUMN documents.embedding IS 'Vetor gerado pelo modelo text-embedding-004 (768 dimensões).';
COMMENT ON COLUMN documents.parent_id IS 'Referência para o documento pai (ex: arquivo completo) quando se trata de um chunk (ex: método).';
