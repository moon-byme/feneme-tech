# language: pt
# US-18 (FT-120); RN-01, RN-06; acessibilidade FT-101.
# As rotas (endpoint da US-17) e a Maps JavaScript API são simuladas: nenhum
# teste chama o Google. O build precisa de VITE_GOOGLE_MAPS_JS_KEY com qualquer
# valor para o mapa ser montado; o script do Google é substituído no navegador.

@R3
Funcionalidade: Visualizar as rotas no mapa
  Como Gestor
  Quero ver as rotas encontradas desenhadas em um mapa, cada uma com sua cor e seus dados ao lado
  Para entender por onde cada caminho passa antes de decidir

  Contexto:
    Dado que estou autenticado como Gestor
    E existe uma entrega cadastrada

  @US-18
  Cenário: Três rotas no mapa
    Dado que o sistema encontrou 3 rotas para a entrega
    Quando o Gestor abre a comparação
    Então o mapa mostra as 3 rotas em cores diferentes e os marcadores de origem e destino
    E a lista ao lado mostra km, minutos e rodovias de cada rota

  @US-18
  Cenário: Destaque de uma rota
    Dado que o mapa exibe 3 rotas
    Quando o Gestor seleciona a rota 2 na lista
    Então a rota 2 fica destacada e as demais ficam esmaecidas

  @US-18 @excecao
  Cenário: Mapa indisponível
    Dado que a Maps JavaScript API não carregou
    Quando o Gestor abre a comparação
    Então a lista de rotas continua disponível com aviso de mapa indisponível

  @US-18 @excecao
  Esquema do Cenário: Avisos de poucas rotas no painel
    Dado que o sistema encontrou <quantidade> rotas e o aviso "<aviso>"
    Quando o Gestor abre a comparação
    Então o painel mostra o aviso "<aviso>"
    E o mapa e a lista mostram <quantidade> rotas

    Exemplos:
      | quantidade | aviso                                                       |
      | 1          | Trajeto curto: condições térmicas equivalentes.             |
      | 2          | Foram encontradas apenas 2 rotas significativamente diferentes. |
