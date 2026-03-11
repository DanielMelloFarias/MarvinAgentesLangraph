# language: pt

Funcionalidade: Exibição de Notícias na Landing Page
  Como um leitor de notícias
  Eu quero visualizar as notícias mais recentes
  Para me manter informado sobre Inteligência Artificial

  Contexto: Estar na página inicial da Landing Page
    Dado que existem notícias publicadas no sistema
    E a página inicial foi carregada com sucesso

  @smoke @critical
  Cenário: Visualizar a lista de notícias mais recentes
    Quando eu acesso a página inicial
    Então eu devo ver uma lista paginada das notícias mais recentes
    E cada notícia deve ser exibida em um card com título, resumo, autor, data, imagem de destaque e tags de categoria
    E o layout dos cards deve ser responsivo para diferentes tamanhos de tela

  @regressao
  Cenário: Navegar entre as páginas de notícias
    Dado que existem múltiplas páginas de notícias disponíveis
    Quando eu clico no controle de "Próxima Página"
    Então eu devo ver a próxima página de notícias
    E quando eu clico no controle de "Página Anterior"
    Então eu devo ver a página anterior de notícias
    E quando eu clico em um número de página específico
    Então eu devo ver as notícias correspondentes àquela página

  @smoke @critical
  Cenário: Acessar os detalhes de uma notícia
    Dado que uma notícia está visível na página inicial
    Quando eu clico no card da notícia
    Então eu devo ser redirecionado para a página de detalhes da notícia
    E a URL deve ser amigável e baseada no slug da notícia

Funcionalidade: Detalhe da Notícia
  Como um leitor de notícias
  Eu quero ver o conteúdo completo de uma notícia
  Para ler a matéria na íntegra

  Contexto: Estar na página de detalhes de uma notícia
    Dado que eu acessei a página de detalhes de uma notícia específica

  @smoke @critical
  Cenário: Visualizar o conteúdo completo de uma notícia
    Quando a página de detalhes é carregada
    Então eu devo ver o título da notícia em destaque
    E eu devo ver o autor e a data de publicação
    E eu devo ver a imagem de destaque da notícia
    E eu devo ver o conteúdo completo da notícia formatado
    E eu devo ver as categorias associadas à notícia
    E eu devo ver breadcrumbs que me permitem navegar de volta

Funcionalidade: Filtragem de Notícias por Categoria
  Como um leitor de notícias
  Eu quero filtrar as notícias por categoria
  Para encontrar notícias de meu interesse específico

  Contexto: Estar na página inicial com notícias exibidas
    Dado que existem categorias de notícias disponíveis
    E a lista de categorias está visível no cabeçalho ou barra lateral

  @smoke @regressao
  Cenário: Filtrar notícias por uma categoria específica
    Quando eu seleciono uma categoria na lista
    Então a lista de notícias na página principal deve ser atualizada para mostrar apenas notícias dessa categoria
    E a URL deve ser atualizada para refletir a categoria selecionada

  @regressao
  Cenário: Remover o filtro de categoria
    Dado que as notícias estão filtradas por uma categoria
    Quando eu seleciono a opção "Ver Todas"
    Então a lista de notícias deve exibir todas as notícias publicadas
    E a URL deve ser restaurada para a página inicial sem filtro de categoria

Funcionalidade: Busca de Notícias
  Como um leitor de notícias
  Eu quero pesquisar notícias por palavras-chave
  Para encontrar conteúdos específicos

  Contexto: Estar na página inicial com a barra de busca visível
    Dado que a barra de busca está presente no cabeçalho

  @smoke @critical
  Cenário: Realizar uma busca por termo existente
    Dado que existem notícias publicadas com o termo "Inteligência Artificial" no título ou conteúdo
    Quando eu digito "Inteligência Artificial" no campo de busca
    E eu submeto a busca
    Então eu devo ver uma lista de notícias que contêm "Inteligência Artificial" no título ou conteúdo
    E a URL deve ser atualizada com o termo de busca
    E a busca deve ser registrada na tabela de auditoria de buscas

  @regressao
  Cenário: Realizar uma busca por termo inexistente
    Dado que não existem notícias publicadas com o termo "Blockchain Avançado"
    Quando eu digito "Blockchain Avançado" no campo de busca
    E eu submeto a busca
    Então eu devo ver uma mensagem informando que nenhum resultado foi encontrado
    E a URL deve ser atualizada com o termo de busca
    E a busca deve ser registrada na tabela de auditoria de buscas

Funcionalidade: Inscrição em Newsletter
  Como um visitante da Landing Page
  Eu quero me inscrever na newsletter
  Para receber atualizações por e-mail

  Contexto: Estar na Landing Page com o formulário de newsletter visível no rodapé

  @smoke @critical
  Cenário: Inscrição bem-sucedida na newsletter com email e nome
    Quando eu preencho o campo de e-mail com "teste@exemplo.com"
    E eu preencho o campo de nome com "João Silva"
    E eu submeto o formulário de inscrição
    Então eu devo ver uma mensagem de sucesso "Inscrição realizada com sucesso!"
    E meu e-mail e nome devem ser armazenados na tabela de assinantes da newsletter

  @regressao
  Cenário: Inscrição bem-sucedida na newsletter apenas com email
    Quando eu preencho o campo de e-mail com "outro@exemplo.com"
    E eu deixo o campo de nome vazio
    E eu submeto o formulário de inscrição
    Então eu devo ver uma mensagem de sucesso "Inscrição realizada com sucesso!"
    E meu e-mail deve ser armazenado na tabela de assinantes da newsletter

  @regressao
  Cenário: Tentar se inscrever com um e-mail já cadastrado
    Dado que o e-mail "existente@exemplo.com" já está cadastrado na newsletter
    Quando eu preencho o campo de e-mail com "existente@exemplo.com"
    E eu submeto o formulário de inscrição
    Então eu devo ver uma mensagem de erro "E-mail já cadastrado."
    E o e-mail não deve ser duplicado na tabela de assinantes

  @regressao
  Cenário: Tentar se inscrever com um e-mail inválido
    Quando eu preencho o campo de e-mail com "email-invalido"
    E eu submeto o formulário de inscrição
    Então eu devo ver uma mensagem de erro "E-mail inválido."
    E o e-mail não deve ser armazenado na tabela de assinantes

Funcionalidade: Autenticação na Área Administrativa
  Como um administrador
  Eu quero fazer login e logout
  Para gerenciar o conteúdo do site de forma segura

  Contexto: Estar na página de login da área administrativa

  @smoke @critical
  Cenário: Login bem-sucedido com credenciais válidas
    Quando eu acesso a página "/admin/login"
    E eu insiro um "usuário" e "senha" válidos
    E eu clico no botão de login
    Então eu devo ser redirecionado para o painel administrativo em "/admin/dashboard"

  @regressao
  Cenário: Login falho com credenciais inválidas
    Quando eu acesso a página "/admin/login"
    E eu insiro um "usuário" ou "senha" inválidos
    E eu clico no botão de login
    Então eu devo ver uma mensagem de erro indicando falha no login
    E eu devo permanecer na página de login

  @smoke @critical
  Cenário: Realizar logout da área administrativa
    Dado que eu estou logado na área administrativa
    Quando eu clico na opção de "Logout"
    Então minha sessão deve ser encerrada
    E eu devo ser redirecionado para a página de login

  @regressao
  Cenário: Acesso restrito a rotas administrativas sem autenticação
    Quando eu tento acessar uma rota administrativa como "/admin/noticias" sem estar logado
    Então eu devo ser redirecionado para a página de login "/admin/login"

Funcionalidade: Gerenciamento de Notícias (CRUD)
  Como um administrador
  Eu quero criar, visualizar, editar e excluir notícias
  Para manter o conteúdo do site atualizado

  Contexto: Estar logado na área administrativa e na seção de gerenciamento de notícias

  @smoke @critical
  Cenário: Listar todas as notícias
    Dado que existem notícias cadastradas no sistema
    Quando eu acesso a seção de gerenciamento de notícias
    Então eu devo ver uma tabela paginada com Título, Autor, Data, Status e Ações para cada notícia
    E eu devo poder filtrar as notícias por status
    E eu devo poder buscar notícias por texto

  @smoke @critical
  Cenário: Criar uma nova notícia
    Quando eu acesso o formulário de criação de notícia
    E eu preencho todos os campos obrigatórios (Título, Resumo, Conteúdo, Autor, Data de Publicação, URL da Imagem de Destaque)
    E eu seleciono o Status como "publicada"
    E eu seleciono uma ou mais categorias
    E eu submeto o formulário
    Então a nova notícia deve ser criada e listada na tabela de notícias
    E o slug da notícia deve ser auto-gerado a partir do título, mas permitindo edição manual

  @regressao
  Cenário: Editar uma notícia existente
    Dado que existe uma notícia cadastrada
    Quando eu acesso o formulário de edição de uma notícia
    E eu modifico o Título, Conteúdo, Status ou Categorias
    E eu submeto o formulário
    Então a notícia deve ser atualizada com as novas informações
    E o slug da notícia deve ser atualizado se o título for alterado e o slug não for editado manualmente

  @regressao
  Cenário: Excluir uma notícia
    Dado que existe uma notícia cadastrada
    Quando eu clico no botão de "Excluir" para uma notícia
    E eu confirmo a exclusão no modal
    Então a notícia deve ser removida do sistema
    E não deve mais aparecer na lista de notícias

Funcionalidade: Gerenciamento de Categorias (CRUD)
  Como um administrador
  Eu quero criar, visualizar, editar e excluir categorias
  Para organizar as notícias de forma eficiente

  Contexto: Estar logado na área administrativa e na seção de gerenciamento de categorias

  @smoke @critical
  Cenário: Listar todas as categorias
    Dado que existem categorias cadastradas no sistema
    Quando eu acesso a seção de gerenciamento de categorias
    Então eu devo ver uma tabela com Nome, Slug e Ações para cada categoria

  @smoke @critical
  Cenário: Criar uma nova categoria
    Quando eu acesso o formulário de criação de categoria
    E eu preencho o campo "Nome" com "Inteligência Artificial Geral"
    E eu submeto o formulário
    Então a nova categoria deve ser criada e listada na tabela de categorias
    E o slug da categoria deve ser auto-gerado a partir do nome, mas permitindo edição manual

  @regressao
  Cenário: Tentar criar uma categoria com nome duplicado
    Dado que a categoria "Machine Learning" já existe
    Quando eu tento criar uma nova categoria com o nome "Machine Learning"
    Então eu devo ver uma mensagem de erro indicando que o nome já existe
    E a nova categoria não deve ser criada

  @regressao
  Cenário: Editar uma categoria existente
    Dado que existe uma categoria cadastrada
    Quando eu acesso o formulário de edição de uma categoria
    E eu modifico o "Nome" da categoria para "Aprendizado de Máquina"
    E eu submeto o formulário
    Então a categoria deve ser atualizada com o novo nome
    E o slug da categoria deve ser atualizado se o nome for alterado e o slug não for editado manualmente

  @regressao
  Cenário: Excluir uma categoria
    Dado que existe uma categoria cadastrada e associada a algumas notícias
    Quando eu clico no botão de "Excluir" para uma categoria
    E eu confirmo a exclusão no modal
    Então a categoria deve ser removida do sistema
    E as notícias que estavam associadas a essa categoria devem ter a associação removida, mas as notícias devem permanecer
    E a categoria não deve mais aparecer na lista de categorias

Funcionalidade: Associação Notícia-Categoria
  Como um administrador
  Eu quero associar notícias a múltiplas categorias
  Para classificar o conteúdo de forma abrangente

  Contexto: Estar logado na área administrativa e no formulário de criação/edição de notícias

  @smoke @critical
  Cenário: Associar múltiplas categorias a uma notícia
    Dado que existem categorias disponíveis
    Quando eu estou no formulário de criação ou edição de uma notícia
    E eu seleciono múltiplas categorias no componente de seleção
    E eu submeto o formulário
    Então a notícia deve ser salva com todas as categorias selecionadas associadas

  @regressao
  Cenário: Visualizar categorias associadas ao editar uma notícia
    Dado que uma notícia está associada a várias categorias
    Quando eu acesso o formulário de edição dessa notícia
    Então o componente de seleção de categorias deve exibir todas as categorias previamente associadas como selecionadas
