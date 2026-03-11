# Marvin

AI-Orchestrated System for Requirements Engineering and BDD Generation.

## 🚀 Como Rodar o Projeto

### 1. Requisitos
- Python 3.11+
- Docker & Docker Compose

### 2. Subir o Banco de Dados (PostgreSQL + pgvector)
Como você não tem o Postgres local, use o Docker:
```bash
docker-compose up -d
```
Isso subirá um container chamado `marvin_postgres` já com a extensão de vetores.

### 3. Configuração
Copie o `.env.example` para `.env` e preencha sua `GOOGLE_API_KEY`:
```bash
cp .env.example .env
```

### 4. Inicializar o Banco (Criar Tabelas)
Rode o script de setup para criar as tabelas e extensões:
```bash
python scripts/setup_db.py
```

### 5. Ingestão de Dados (Embedding de Pastas)
Para "ensinar" o Marvin sobre um projeto ou pasta específica:
```bash
python cli.py ./caminho/da/sua/pasta --pattern "**/*.py"
```
*Suporta: .py, .js, .ts, .pdf, .xlsx, .csv*

### 5. Executar o Marvin
```bash
python main.py
```

## 🧠 Human-in-the-loop (HitL)
O Marvin foi configurado para **Pausar e Esperar** sua aprovação quando:
1. O Agente PO chama a ferramenta `ask_human`.
2. (Opcional) Antes de cada ação do PO, se a variável `INTERRUPT_EACH_STEP=true` estiver no `.env`.

Para responder ao Marvin quando ele pausa, o `main.py` está preparado para capturar seu input via terminal e retomar o estado do grafo.

## 📂 Estrutura
- `agents/`: Definições das Personas (PO, SPEC, UX, Coder, BDD).
- `skills/`: Ferramentas modulares (RAG, Auditoria, FIle Management, BI).
- `core/`: Lógica do Grafo (LangGraph) e Gestão de Estado.
- `scripts/`: Schema SQL e lógica de ingestão.
- `output/`: Onde a mágica acontece (Sites e Documentos gerados).

## 🚀 Novidades: Premium Web Squad
O Marvin agora conta com um esquadrão completo:
1.  **PO:** Orquestração e Investigação.
2.  **SPEC:** Detalhamento Funcional.
3.  **UX:** Design Premium (HSL, Glassmorphism, Modern Fonts).
4.  **Coder:** Geração de Site Real (HTML/CSS/JS Vanilla).
5.  **BDD:** Testes de comportamento automatizados.

*O sistema agora possui loops de feedback: qualquer agente pode solicitar revisão ao PO se encontrar inconsistências.*
