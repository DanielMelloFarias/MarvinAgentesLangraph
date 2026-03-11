# Especificação Detalhada: Landing Page de Notícias de IA com UX Premium

## 1. Objetivo Geral

Desenvolvimento de uma Landing Page dedicada a notícias sobre Inteligência Artificial, incorporando funcionalidades essenciais como filtragem por categoria, busca textual, inscrição em newsletter e uma área administrativa completa para a gestão de todo o conteúdo. O foco é proporcionar uma experiência de usuário intuitiva e eficiente, tanto para o leitor quanto para o administrador, com um design moderno e premium.

## 2. Estrutura de Dados (Banco de Dados)

A estrutura de dados será composta pelas seguintes tabelas, garantindo a integridade e organização das informações:

| Tabela                 | Coluna                  | Tipo de Dados      | Restrições/Observações                               |
| :--------------------- | :---------------------- | :----------------- | :--------------------------------------------------- |
| `noticias`             | `id`                    | `UUID` / `INTEGER` | Chave primária, auto-gerada                          |
|                        | `titulo`                | `VARCHAR(255)`     | Obrigatório, único                                   |
|                        | `slug`                  | `VARCHAR(255)`     | Obrigatório, único, auto-gerado a partir do título, editável |
|                        | `resumo`                | `TEXT`             | Obrigatório                                          |
|                        | `conteudo`              | `TEXT`             | Obrigatório (suporte a HTML/Markdown)                |
|                        | `autor`                 | `VARCHAR(100)`     | Obrigatório                                          |
|                        | `data_publicacao`       | `TIMESTAMP`        | Obrigatório, editável                                |
|                        | `url_imagem_destaque`   | `VARCHAR(255)`     | Obrigatório, URL para imagem                         |
|                        | `status`                | `ENUM`             | `publicada`, `rascunho`, `arquivada` (default: `rascunho`) |
|                        | `created_at`            | `TIMESTAMP`        | Auto-gerado, data de criação                         |
|                        | `updated_at`            | `TIMESTAMP`        | Auto-gerado, data da última atualização              |
| `categorias`           | `id`                    | `UUID` / `INTEGER` | Chave primária, auto-gerada                          |
|                        | `nome`                  | `VARCHAR(100)`     | Obrigatório, único                                   |
|                        | `slug`                  | `VARCHAR(100)`     | Obrigatório, único, auto-gerado a partir do nome, editável |
| `noticias_categorias`  | `noticia_id`            | `UUID` / `INTEGER` | Chave estrangeira para `noticias.id`                 |
|                        | `categoria_id`          | `UUID` / `INTEGER` | Chave estrangeira para `categorias.id`               |
|                        | `PRIMARY KEY`           |                    | (`noticia_id`, `categoria_id`)                       |
| `assinantes_newsletter`| `id`                    | `UUID` / `INTEGER` | Chave primária, auto-gerada                          |
|                        | `email`                 | `VARCHAR(255)`     | Obrigatório, único, formato de e-mail válido         |
|                        | `nome`                  | `VARCHAR(100)`     | Opcional                                             |
|                        | `data_inscricao`        | `TIMESTAMP`        | Auto-gerado                                          |
| `search_audit_logs`    | `id`                    | `UUID` / `INTEGER` | Chave primária, auto-gerada                          |
|                        | `termo_busca`           | `VARCHAR(255)`     | Termo pesquisado                                     |
|                        | `data_busca`            | `TIMESTAMP`        | Auto-gerado                                          |
|                        | `ip_origem`             | `VARCHAR(45)`      | Endereço IP do usuário (para auditoria)              |

## 3. Princípios de Design e Paleta de Cores

*   **Estética Moderna:** Cores vibrantes, contrastes nítidos, bordas arredondadas.
*   **Intuitividade:** Navegação clara, componentes autoexplicativos.
*   **Eficiência:** Otimização da interação, minimização de cliques.
*   **Responsividade:** Abordagem "mobile-first".
*   **Acessibilidade:** Contraste adequado, semântica.
*   **Paleta de Cores:**
    *   **Primária (Ação/Destaque):** `#007BFF` (Azul Elétrico)
    *   **Secundária (Complementar):** `#28A745` (Verde Vibrante)
    *   **Neutras (Fundo/Texto)::** `#F8F9FA` (Branco Suave), `#E9ECEF` (Cinza Claro), `#6C757D` (Cinza Médio), `#343A40` (Cinza Escuro)
    *   **Feedback:** `#DC3545` (Vermelho), `#FFC107` (Amarelo)

## 4. Tipografia

*   **Família de Fontes:** `Inter`, `Roboto` ou `Outfit`.
*   **Títulos (H1, H2, H3):** Peso `Bold` ou `Semi-Bold`.
    *   `H1`: 3rem (desktop), 2rem (mobile)
    *   `H2`: 2rem (desktop), 1.5rem (mobile)
    *   `H3`: 1.5rem (desktop), 1.2rem (mobile)
*   **Corpo do Texto (Parágrafos):** Peso `Regular`, 1rem (desktop), 0.9rem (mobile), Altura da linha: 1.6.
*   **Elementos Menores:** Peso `Regular` ou `Light`, 0.8rem.

## 5. Funcionalidades da Landing Page (Frontend) e UX Detalhada

### 5.1. Exibição de Notícias

*   **Descrição:** Página principal (`/`) com lista paginada das notícias mais recentes (`publicada`).
*   **UX:**
    *   **Layout:** Grade responsiva (desktops/tablets), lista vertical (móveis).
    *   **Card de Notícia:** Título (H3), Resumo, Autor, Data, Imagem de Destaque (proporção fixa, otimizada), Tags de Categoria (botões/badges clicáveis). Card inteiro clicável para detalhes.
    *   **Estilo do Card (Glassmorphism):** Fundo com transparência sutil (`rgba(255, 255, 255, 0.15)`), desfoque de fundo (`backdrop-filter: blur(10px)`), bordas arredondadas (`border-radius: 12px`), sombra suave.
    *   **Animações (Hover):** Leve elevação (`transform: translateY(-5px)`), aumento sutil da sombra, brilho sutil na borda.
    *   **Paginação:** Controles de navegação (Anterior, Próxima, Números de Página) na parte inferior.
*   **Critérios de Aceite:**
    *   [ ] A página inicial deve carregar as notícias mais recentes com status `publicada`.
    *   [ ] Cada notícia deve ser exibida em um card contendo título, resumo, autor, data, imagem e tags.
    *   [ ] O layout deve ser responsivo, adaptando-se a diferentes tamanhos de tela.
    *   [ ] A paginação deve funcionar corretamente, exibindo um número configurável de notícias por página.
    *   [ ] Clicar em um card de notícia deve redirecionar para a página de detalhes da notícia correspondente.

### 5.2. Detalhe da Notícia

*   **Descrição:** Página dedicada (`/noticia/{slug}`) para exibir o conteúdo completo.
*   **UX:**
    *   **Elementos:** Título (H1), Autor, Data, Imagem de Destaque (maior), Conteúdo completo (formatado com editor de texto rico), Categorias associadas (links/badges).
    *   **Navegação:** Breadcrumbs (`Home > Categoria > Título da Notícia`).
*   **Critérios de Aceite:**
    *   [ ] A página de detalhes deve exibir o conteúdo completo da notícia, incluindo título, autor, data, imagem e categorias.
    *   [ ] O conteúdo deve ser renderizado conforme o formato do editor de texto rico (HTML/Markdown).
    *   [ ] Breadcrumbs devem estar presentes e funcionais, permitindo o retorno à página inicial ou à categoria.
    *   [ ] A URL deve ser amigável e baseada no slug da notícia.

### 5.3. Filtro por Categoria

*   **Descrição:** Lista de categorias no cabeçalho ou barra lateral para filtrar notícias.
*   **UX:**
    *   **Componente:** Lista de links/botões com nomes das categorias.
    *   **Interação:** Clicar filtra a lista de notícias na página principal.
    *   **URL:** Reflete a categoria selecionada (`/categoria/{slug_categoria}`).
    *   **Opção "Ver Todas":** Link/botão para remover o filtro.
*   **Critérios de Aceite:**
    *   [ ] Uma lista de categorias deve ser visível e interativa no frontend.
    *   [ ] Selecionar uma categoria deve filtrar as notícias na página principal.
    *   [ ] A URL deve ser atualizada para refletir a categoria selecionada.
    *   [ ] A opção "Ver Todas" deve remover o filtro e exibir todas as notícias.

### 5.4. Barra de Busca

*   **Descrição:** Campo de busca no cabeçalho para pesquisar notícias por palavras-chave (título ou conteúdo).
*   **UX:**
    *   **Componente:** Input de texto com botão de "Buscar" ou ícone de lupa.
    *   **Interação:** Resultados exibidos na Landing Page.
    *   **Feedback:** Mensagem clara se nenhum resultado for encontrado.
    *   **URL:** Inclui o termo de busca (`/busca?q={termo_busca}`).
*   **Critérios de Aceite:**
    *   [ ] A barra de busca deve estar presente no cabeçalho.
    *   [ ] A busca deve ser case-insensitive e pesquisar no título e conteúdo das notícias `publicadas`.
    *   [ ] Os resultados da busca devem ser exibidos na Landing Page.
    *   [ ] Todas as buscas devem ser registradas na tabela `search_audit_logs`.
    *   [ ] A URL deve ser atualizada com o termo de busca.
    *   [ ] Uma mensagem informativa deve ser exibida quando não houver resultados para a busca.

### 5.5. Inscrição em Newsletter

*   **Descrição:** Formulário no rodapé para inscrição na newsletter.
*   **UX:**
    *   **Componente:** Formulário com campos para `email` (obrigatório) e `nome` (opcional).
    *   **Validação:** Formato de e-mail no frontend e backend.
    *   **Feedback:** Mensagens de sucesso/erro (ex: "Inscrição realizada com sucesso!", "E-mail já cadastrado.", "E-mail inválido.").
*   **Critérios de Aceite:**
    *   [ ] O formulário de newsletter deve estar presente no rodapé.
    *   [ ] O campo `email` deve ser obrigatório e ter validação de formato.
    *   [ ] O campo `nome` deve ser opcional.
    *   [ ] Após a submissão, o e-mail e nome devem ser armazenados em `assinantes_newsletter`.
    *   [ ] Mensagens de sucesso ou erro devem ser exibidas de forma clara ao usuário.
    *   [ ] Não deve ser possível cadastrar o mesmo e-mail mais de uma vez.

## 6. Funcionalidades da Área de Administração (Backend/Admin) e UX (Alto Nível)

### 6.1. Autenticação

*   **Descrição:** Sistema de login para acesso restrito à área administrativa (`/admin`).
*   **UX:**
    *   **Página de Login:** Formulário simples em `/admin/login` com campos para usuário e senha.
    *   **Redirecionamento:** Após login bem-sucedido, para `/admin/dashboard`.
    *   **Logout:** Funcionalidade de logout disponível.
*   **Critérios de Aceite:**
    *   [ ] Deve existir uma página de login em `/admin/login`.
    *   [ ] O login deve ser realizado com usuário e senha válidos.
    *   [ ] Após o login, o usuário deve ser redirecionado para o painel administrativo.
    *   [ ] Deve haver uma funcionalidade de logout que encerre a sessão do usuário.
    *   [ ] Usuários não autenticados devem ser impedidos de acessar rotas `/admin/*` e redirecionados para o login.

### 6.2. Gerenciamento de Notícias (CRUD)

*   **Descrição:** Interface completa para criar, ler, atualizar e excluir notícias.
*   **UX:**
    *   **Listagem:** Tabela paginada com Título, Autor, Data, Status e Ações (Editar, Excluir). Filtros por status e busca textual.
    *   **Formulário de Criação/Edição:** Título, Conteúdo (editor de texto rico - WYSIWYG), Autor, Data de Publicação (seletor), URL da Imagem de Destaque, Slug (auto-gerado, editável), Status (dropdown), Seleção de Categorias (multi-select). Validação de campos.
    *   **Exclusão:** Modal de confirmação.
*   **Critérios de Aceite:**
    *   [ ] Deve ser possível listar todas as notícias com paginação, busca e filtro por status.
    *   [ ] Deve ser possível criar uma nova notícia com todos os campos especificados.
    *   [ ] O campo de conteúdo deve suportar um editor de texto rico.
    *   [ ] O slug deve ser auto-gerado a partir do título, mas permitir edição manual.
    *   [ ] Deve ser possível editar uma notícia existente, atualizando todos os campos.
    *   [ ] Deve ser possível excluir uma notícia após confirmação.
    *   [ ] A associação de categorias deve funcionar corretamente no formulário de notícias.

### 6.3. Gerenciamento de Categorias (CRUD)

*   **Descrição:** Interface para criar, ler, atualizar e excluir categorias.
*   **UX:**
    *   **Listagem:** Tabela com Nome, Slug e Ações (Editar, Excluir).
    *   **Formulário de Criação/Edição:** Nome, Slug (auto-gerado, editável). Validação de campos e unicidade.
    *   **Exclusão:** Modal de confirmação. Ao excluir, notícias associadas devem ter a associação removida.
*   **Critérios de Aceite:**
    *   [ ] Deve ser possível listar todas as categorias.
    *   [ ] Deve ser possível criar uma nova categoria com nome e slug.
    *   [ ] O slug deve ser auto-gerado a partir do nome, mas permitir edição manual.
    *   [ ] Deve ser possível editar uma categoria existente.
    *   [ ] Deve ser possível excluir uma categoria após confirmação.
    *   [ ] Ao excluir uma categoria, as notícias que a possuíam devem ter a associação removida, mas a notícia deve permanecer.

### 6.4. Associação Notícia-Categoria

*   **Descrição:** Componente de seleção múltipla no formulário de criação/edição de notícias.
*   **UX:**
    *   **Componente:** Multi-select ou lista de checkboxes com categorias disponíveis.
    *   **Interação:** Administrador pode selecionar várias categorias.
*   **Critérios de Aceite:**
    *   [ ] O formulário de notícias deve apresentar um componente para seleção múltipla de categorias.
    *   [ ] As categorias selecionadas devem ser corretamente salvas e carregadas ao editar uma notícia.

## 7. Fluxo de Usuário (Frontend)

```mermaid
graph TD
    A[Usuário Acessa Landing Page] --> B{Página Inicial - Exibição de Notícias}
    B --> C{Interação com Notícias}
    C --> C1[Visualizar Notícias Paginadas]
    C1 --> C1.1[Clicar em Notícia para Detalhes]
    C1.1 --> D[Página de Detalhes da Notícia]
    D --> D1[Voltar para Página Inicial]

    C --> C2[Filtrar por Categoria]
    C2 --> C2.1[Selecionar Categoria]
    C2.1 --> B{Página Inicial - Notícias Filtradas}

    C --> C3[Usar Barra de Busca]
    C3 --> C3.1[Digitar Termo de Busca]
    C3.1 --> C3.2[Submeter Busca]
    C3.2 --> B{Página Inicial - Resultados da Busca}

    B --> E{Inscrição na Newsletter}
    E --> E1[Preencher Formulário de Newsletter]
    E1 --> E2[Submeter Formulário]
    E2 --> E3{Validação e Armazenamento}
    E3 -- Sucesso --> E4[Mensagem de Sucesso]
    E3 -- Erro (Email Duplicado/Inválido) --> E5[Mensagem de Erro]
```

## 8. Layout e Responsividade

*   **Abordagem Mobile-First:** Otimizado para dispositivos móveis, expandindo para tablets e desktops.
*   **Grid Responsivo:** Sistema de grid flexível (CSS Grid ou Flexbox).
    *   **Mobile:** Coluna única.
    *   **Tablet:** 2 ou 3 colunas.
    *   **Desktop:** 3 ou 4 colunas.
*   **Espaçamento:** Consistente e generoso.
*   **Imagens:** Otimizadas e responsivas (`max-width: 100%; height: auto;`).

## 9. Animações e Micro-interações

*   **Transições de Página:** Suaves e rápidas.
*   **Botões e Links:** Animações de hover e click.
*   **Cards de Notícia:** Animações de hover.
*   **Feedback de Formulário:** Animações de entrada para mensagens de sucesso/erro.
*   **Carregamento:** Indicadores de carregamento elegantes.
*   **Entrada de Elementos:** Micro-animação de entrada ao aparecerem na tela.

## 10. Glassmorphism

Aplicado estrategicamente para profundidade e modernidade.

*   **Header:** Fundo com transparência e desfoque.
*   **Cards de Notícia:** Fundo dos cards com transparência e desfoque.
*   **Modals:** Fundo do modal ou overlay com efeito glassmorphism.
*   **Propriedades CSS:** `background: rgba(255, 255, 255, 0.15); backdrop-filter: blur(10px); border: 1px solid rgba(255, 255, 255, 0.2);`

## 11. Acessibilidade

*   **Contraste de Cores:** Atenderá aos padrões WCAG AA ou AAA.
*   **Foco Visual:** Estados de foco claros e visíveis para navegação por teclado.
*   **Semântica HTML:** Utilização de tags HTML semânticas.
*   **Textos Alternativos:** Todas as imagens terão atributos `alt` descritivos.
*   **Navegação por Teclado:** Toda a interface será navegável e operável usando apenas o teclado.
