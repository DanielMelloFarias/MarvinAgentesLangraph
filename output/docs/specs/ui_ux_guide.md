# Guia de Estilo e Layout UI/UX: Landing Page de Notícias de IA com UX Premium

---

## 1. Introdução

Este documento detalha o Guia de Estilo e Layout para a Landing Page de Notícias de IA, com o objetivo de criar uma experiência de usuário moderna, intuitiva e visualmente atraente. As diretrizes aqui apresentadas visam garantir consistência, responsividade e uma estética premium em todas as interações.

## 2. Princípios de Design

Nossa abordagem de design é centrada em:

*   **Estética Moderna:** Cores vibrantes, contrastes nítidos e bordas arredondadas para um visual contemporâneo.
*   **Intuitividade:** Navegação clara e componentes autoexplicativos para facilitar o uso.
*   **Eficiência:** Otimização da interação para minimizar cliques e tempo de tarefa.
*   **Responsividade (Mobile-First):** Design priorizado para dispositivos móveis, adaptando-se fluidamente a tablets e desktops.
*   **Acessibilidade:** Garantia de contraste adequado, semântica e navegação por teclado.
*   **Glassmorphism:** Aplicação estratégica de efeitos de transparência e desfoque para profundidade e modernidade.
*   **Animações:** Uso de micro-animações para feedback visual e transições suaves.

## 3. Paleta de Cores

A paleta de cores foi cuidadosamente selecionada para evocar modernidade e dinamismo, com alto contraste para legibilidade.

*   **Primária (Ação/Destaque):** `#007BFF` (Azul Elétrico) - Usado para botões primários, links ativos, ícones de destaque.
*   **Secundária (Complementar):** `#28A745` (Verde Vibrante) - Usado para elementos de sucesso, confirmações, ou como cor complementar em gráficos.
*   **Neutras (Fundo/Texto):**
    *   `#F8F9FA` (Branco Suave) - Fundo principal de seções claras.
    *   `#E9ECEF` (Cinza Claro) - Fundo de elementos secundários, divisores.
    *   `#6C757D` (Cinza Médio) - Texto de parágrafos, ícones secundários.
    *   `#343A40` (Cinza Escuro) - Títulos, texto principal em fundos claros.
*   **Feedback:**
    *   `#DC3545` (Vermelho) - Mensagens de erro, ações destrutivas.
    *   `#FFC107` (Amarelo) - Alertas, avisos.

## 4. Tipografia

A tipografia é fundamental para a legibilidade e a estética moderna.

*   **Família de Fontes:** `Inter`, `Roboto` ou `Outfit` (preferencialmente `Inter` para consistência e modernidade).
*   **Títulos:**
    *   `H1`: 3rem (desktop), 2rem (mobile) - Peso `Bold` ou `Semi-Bold`. Cor: `#343A40`.
    *   `H2`: 2rem (desktop), 1.5rem (mobile) - Peso `Bold` ou `Semi-Bold`. Cor: `#343A40`.
    *   `H3`: 1.5rem (desktop), 1.2rem (mobile) - Peso `Bold` ou `Semi-Bold`. Cor: `#343A40`.
*   **Corpo do Texto (Parágrafos):**
    *   Tamanho: 1rem (desktop), 0.9rem (mobile).
    *   Peso: `Regular`.
    *   Altura da linha: 1.6.
    *   Cor: `#6C757D`.
*   **Elementos Menores (Legendas, Tags, Botões Secundários):**
    *   Tamanho: 0.8rem.
    *   Peso: `Regular` ou `Light`.
    *   Cor: `#6C757D` ou `#007BFF` para elementos interativos.

## 5. Componentes de UI e UX Detalhada

### 5.1. Header (Cabeçalho)

*   **Estilo:** Fundo com efeito Glassmorphism (`background: rgba(255, 255, 255, 0.15); backdrop-filter: blur(10px); border: 1px solid rgba(255, 255, 255, 0.2);`).
*   **Elementos:** Logo, Navegação Principal (Categorias), Barra de Busca.
*   **Responsividade:** Menu hambúrguer em dispositivos móveis para navegação e busca.

### 5.2. Cards de Notícia (Exibição de Notícias)

*   **Layout:** Grade responsiva (3-4 colunas desktop, 2-3 tablets, 1 coluna mobile).
*   **Estilo (Glassmorphism):**
    *   Fundo: `rgba(255, 255, 255, 0.15)`.
    *   Desfoque: `backdrop-filter: blur(10px)`.
    *   Bordas: `border-radius: 12px`.
    *   Sombra: Suave, `box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1)`.
    *   Borda sutil: `border: 1px solid rgba(255, 255, 255, 0.2)`.
*   **Conteúdo:**
    *   **Imagem de Destaque:** Proporção fixa (ex: 16:9 ou 4:3), otimizada, `border-radius` superior.
    *   **Título (H3):** `#343A40`, `Semi-Bold`.
    *   **Resumo:** `#6C757D`, `Regular`.
    *   **Autor e Data:** `#6C757D`, `0.8rem`, `Light`.
    *   **Tags de Categoria:** Botões/badges com `border-radius`, fundo `#E9ECEF` e texto `#007BFF`. Hover com leve alteração de cor de fundo.
*   **Animações (Hover):**
    *   Elevação: `transform: translateY(-5px)`.
    *   Aumento sutil da sombra: `box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15)`.
    *   Brilho sutil na borda: `border: 1px solid rgba(0, 123, 255, 0.5)`.
    *   Transição suave para todas as propriedades (`transition: all 0.3s ease-in-out;`).
*   **Interação:** Card inteiro clicável para a página de detalhes.

### 5.3. Página de Detalhes da Notícia

*   **Layout:** Conteúdo centralizado, largura máxima definida para legibilidade.
*   **Elementos:**
    *   **Breadcrumbs:** `Home > Categoria > Título da Notícia`. Links com cor `#007BFF`.
    *   **Título (H1):** `#343A40`, `Bold`.
    *   **Autor e Data:** `#6C757D`, `0.9rem`, `Regular`.
    *   **Imagem de Destaque:** Maior, `max-width: 100%`, `height: auto`, `border-radius: 8px`.
    *   **Conteúdo:** Renderizado com estilos para HTML/Markdown (parágrafos, listas, citações, imagens). Cores de texto e links consistentes com a paleta.
    *   **Categorias Associadas:** Links/badges abaixo do conteúdo.

### 5.4. Filtro por Categoria

*   **Localização:** Cabeçalho (desktop) ou barra lateral (mobile).
*   **Componente:** Lista de botões ou links.
*   **Estilo:** Botões com `border-radius`, fundo `#E9ECEF`, texto `#6C757D`. Categoria ativa com fundo `#007BFF` e texto `white`.
*   **Animações (Hover):** Leve mudança de cor de fundo e texto.
*   **Opção "Ver Todas":** Botão com estilo similar, para remover o filtro.

### 5.5. Barra de Busca

*   **Localização:** Cabeçalho.
*   **Componente:** `input[type="text"]` com `border-radius`, `border: 1px solid #E9ECEF`. Placeholder: "Buscar notícias...".
*   **Ícone:** Lupa (`fa-search` ou similar) como botão de submissão ou dentro do input.
*   **Feedback:** Mensagens de "Nenhum resultado encontrado" com estilo de alerta (`#FFC107`).

### 5.6. Formulário de Inscrição em Newsletter

*   **Localização:** Rodapé.
*   **Componente:** `input[type="email"]` e `input[type="text"]` (nome opcional), ambos com `border-radius`, `border: 1px solid #E9ECEF`.
*   **Botão de Submissão:** Estilo primário (`#007BFF`, `white` text, `border-radius`).
*   **Validação:** Feedback visual para campos inválidos (borda vermelha, mensagem de erro `#DC3545`).
*   **Mensagens:** Sucesso (`#28A745`), Erro (`#DC3545`), Alerta (`#FFC107`) - com animação de entrada.

### 5.7. Paginação

*   **Localização:** Parte inferior da lista de notícias.
*   **Componente:** Botões para "Anterior", "Próxima" e números de página.
*   **Estilo:** Botões com `border-radius`, fundo `#E9ECEF`, texto `#6C757D`. Página ativa com fundo `#007BFF` e texto `white`.
*   **Animações (Hover):** Leve mudança de cor de fundo.

### 5.8. Área Administrativa (UX de Alto Nível)

*   **Layout:** Dashboard com navegação lateral (menu) e área de conteúdo principal.
*   **Componentes:**
    *   **Tabelas:** Estilo limpo, linhas zebradas, cabeçalhos fixos. Ações (Editar, Excluir) como ícones ou botões pequenos.
    *   **Formulários:** Campos de input, `select` (dropdowns), `textarea` com `border-radius` e `border: 1px solid #E9ECEF`.
    *   **Editor de Texto Rico (WYSIWYG):** Interface intuitiva para formatação de conteúdo.
    *   **Modal de Confirmação:** Efeito Glassmorphism para o overlay e o modal em si.
    *   **Botões:** Consistentes com a paleta de cores (primário para salvar, secundário para cancelar, vermelho para excluir).
*   **Autenticação:** Página de login simples e segura, com campos de usuário e senha, botão de login primário.

## 6. Layout e Responsividade

*   **Abordagem Mobile-First:** O design será iniciado e otimizado para telas pequenas, escalando para telas maiores.
*   **Grid Responsivo:**
    *   **Mobile (até 767px):** Coluna única para a maioria dos conteúdos. Cards de notícia empilhados verticalmente.
    *   **Tablet (768px - 1023px):** 2 ou 3 colunas para cards de notícia.
    *   **Desktop (1024px+):** 3 ou 4 colunas para cards de notícia.
*   **Espaçamento:** Uso consistente de espaçamento (ex: múltiplos de 8px ou 16px) para margens, paddings e gaps.
*   **Imagens:** Todas as imagens serão responsivas (`max-width: 100%; height: auto; display: block;`) e otimizadas para carregamento rápido.

## 7. Animações e Micro-interações

*   **Transições de Página:** Transições suaves e rápidas (ex: `fade-in` ou `slide-up` sutil) entre rotas.
*   **Botões e Links:**
    *   **Hover:** Leve mudança de cor de fundo/texto, ou sutil elevação.
    *   **Click:** Animação de `press` ou `ripple` effect.
*   **Cards de Notícia:** Animações de hover conforme detalhado na seção 5.2.
*   **Feedback de Formulário:** Mensagens de sucesso/erro com animação de entrada (`fade-in-up` ou `slide-in-right`).
*   **Carregamento:** Indicadores de carregamento elegantes (spinners, esqueletos de conteúdo) para feedback visual durante o carregamento de dados.
*   **Entrada de Elementos:** Micro-animação de entrada (`fade-in`, `slide-up` sutil) para elementos que aparecem na tela (ex: cards de notícia ao rolar).

## 8. Acessibilidade

*   **Contraste de Cores:** Todas as combinações de cores de texto e fundo atenderão ou excederão os padrões WCAG AA (mínimo 4.5:1 para texto normal, 3:1 para texto grande).
*   **Foco Visual:** Estados de foco claros e visíveis (ex: anel de foco azul vibrante) para todos os elementos interativos, garantindo navegação por teclado eficiente.
*   **Semântica HTML:** Utilização correta de tags HTML semânticas (`<header>`, `<nav>`, `<main>`, `<article>`, `<aside>`, `<footer>`, etc.) para estrutura e significado.
*   **Textos Alternativos:** Todas as imagens terão atributos `alt` descritivos para usuários de leitores de tela.
*   **Navegação por Teclado:** Toda a interface será navegável e operável usando apenas o teclado, com a ordem de tabulação lógica.
*   **ARIA Attributes:** Uso de atributos ARIA quando necessário para melhorar a semântica e a acessibilidade de componentes complexos.

## 9. Glassmorphism em Detalhe

O efeito Glassmorphism será aplicado de forma estratégica para adicionar profundidade e um toque premium ao design.

*   **Header:** Fundo com transparência sutil (`rgba(255, 255, 255, 0.15)`), desfoque de fundo (`backdrop-filter: blur(10px)`), e uma borda suave (`border: 1px solid rgba(255, 255, 255, 0.2)`).
*   **Cards de Notícia:** Conforme detalhado na seção 5.2, com as mesmas propriedades de fundo, desfoque e borda.
*   **Modals e Overlays:** O fundo do modal ou o overlay que cobre o restante da tela terá um efeito Glassmorphism para criar uma sensação de profundidade e focar a atenção no conteúdo do modal.
    *   Overlay: `background: rgba(0, 0, 0, 0.3); backdrop-filter: blur(5px);`
    *   Modal: `background: rgba(255, 255, 255, 0.2); backdrop-filter: blur(15px); border-radius: 16px; border: 1px solid rgba(255, 255, 255, 0.3);`
