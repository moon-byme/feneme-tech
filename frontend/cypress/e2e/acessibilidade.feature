# language: pt
# FT-101 — acessibilidade do login, cadastro, mapa e comparação térmica (S5).
# Rastreabilidade: CT-55 (Cenário 1), CT-56 (Cenário 2), CT-57 (Cenários 3, 4 e 5).
# As rotas e a Maps JavaScript API são simuladas. O build precisa de
# VITE_GOOGLE_MAPS_JS_KEY com qualquer valor para o mapa ser montado.
# A navegação real com Tab/Shift+Tab e a auditoria axe-core estão no relatório
# docs/qa/sprint-5/ft101-acessibilidade.md (o Cypress não simula a tecla Tab).

@R3 @FT-101
Funcionalidade: Acessibilidade das telas de cadastro, mapa e comparação
  Como Gestor ou Motorista
  Quero usar o cadastro, o mapa e a comparação com teclado e sem depender de cores
  Para entender e decidir mesmo com limitações visuais ou motoras

  Contexto:
    Dado que estou autenticado como Gestor
    E existe uma entrega cadastrada

  Cenário: Comparação compreensível sem cor
    Dado que a comparação térmica de 3 rotas é exibida no mapa
    Quando o Gestor abre a comparação
    Então cada rota é identificada pelo número e pelo nome, além da cor
    E a rota destacada é identificada pelo texto do selo
    E a legenda do mapa descreve as rotas em texto
    E o guia explica os indicadores em texto

  Cenário: Controles acionáveis por teclado com foco visível
    Dado que a comparação térmica de 3 rotas é exibida no mapa
    Quando o Gestor abre a comparação
    Então os controles da comparação são botões nativos sem ordem de tabulação forçada
    E a rota selecionada informa o estado pressionado
    E os controles mostram contorno de foco

  Cenário: Erro do cadastro associado ao campo e com foco
    Quando envio o cadastro com destino igual à origem
    Então o foco vai para o campo de destino
    E o campo de destino aponta para a mensagem de erro anunciada

  Cenário: Resultado e falha anunciados ao leitor de tela
    Dado que a comparação térmica de 3 rotas é exibida no mapa
    Quando o Gestor abre a comparação
    Então a região de status anuncia o total de rotas e a rota indicada
    Quando a busca de rotas falha
    Então a falha é exibida em uma mensagem de alerta

  @mobile
  Cenário: Comparação em 360 px sem rolagem horizontal
    Dado que a comparação térmica de 3 rotas é exibida no mapa
    Quando o Gestor abre a comparação em viewport de 360 pixels
    Então a página não rola na horizontal
    E a lista de rotas, o selo e a legenda continuam visíveis
