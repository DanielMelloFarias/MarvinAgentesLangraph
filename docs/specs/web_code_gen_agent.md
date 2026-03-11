# ESPECIFICAÇÃO: Squad de Geração de Código Web (UX + Coder)

## 1. Visão Geral

Implementação de um fluxo de agentes especializado para criar interfaces web do zero. O fluxo deixa de ser apenas funcional e passa a ter uma camada de design e outra de codificação pura.

## 2. Personas e Fluxo

1. **Marvin UX (Designer):** Recebe a SPEC funcional e define paleta de cores, tipografia, seções da página e estrutura de componentes.
2. **Marvin Coder (Developer):** Recebe o design do UX e gera os arquivos físicos: `index.html`, `style.css` e `script.js`.

## 3. Regras de Negócio

- [BR-001] O código deve ser Vanilla (HTML5/CSS3/JS) por padrão.
- [BR-002] Todo site gerado deve ser responsivo (Mobile First).
- [BR-003] O Coder deve seguir estritamente o guia de estilos gerado pelo Designer.

## 4. Critérios de Aceite

- [X] O Designer deve retornar um Markdown com paleta Hexadecimal e sugestão de fontes.
- [X] O Coder deve entregar os códigos em blocos distintos marcados com o nome do arquivo.
- [X] O Agente BDD deve ser capaz de validar o comportamento esperado desses arquivos.

## 5. Notas Técnicas

- **Nós no Grafo:** `ux` e `coder` adicionados entre `spec` e `bdd`.
- **Estado:** Campos `ux_spec` e `web_code` adicionados ao `MarvinState`.
