# language: pt
# FT-57 / US-09 — indicadores térmicos por rota.

@R3
Funcionalidade: Comparar a exposição térmica das rotas
  Como Gestor
  Quero comparar os indicadores térmicos das rotas
  Para identificar a rota de menor exposição ao calor

  Contexto:
    Dado que estou autenticado como Gestor
    E existe uma entrega cadastrada

  @US-09 @smoke
  Cenário: Exibir indicadores e destacar a menor exposição
    Dado que a comparação térmica encontrou indicadores para 3 rotas
    Quando o Gestor abre a comparação
    Então cada rota exibe seus indicadores térmicos
    E a rota 2 recebe o selo de menor exposição ao calor

  @US-09 @smoke @excecao
  Cenário: Não destacar rota sem previsão suficiente
    Dado que a comparação térmica está incompleta
    Quando o Gestor abre a comparação
    Então o painel informa que a comparação térmica está incompleta
    E nenhuma rota recebe o selo de menor exposição ao calor

  @US-09 @excecao
  Cenário: Preservar os indicadores das rotas com previsão disponível
    Dado que a previsão do tempo falhou somente na rota 2
    Quando o Gestor abre a comparação
    Então as rotas 1 e 3 exibem seus indicadores térmicos
    E a rota 2 informa que a previsão do tempo está indisponível
    E nenhuma rota recebe o selo de menor exposição ao calor

  @US-09 @excecao
  Cenário: Informar ausência de dados para comparação térmica
    Dado que a comparação térmica não tem tipo de carga ou horário de saída
    Quando o Gestor abre a comparação
    Então o painel térmico informa que faltam dados para a comparação
