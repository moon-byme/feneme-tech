# language: pt
# FT-37 (driver DA-USA-JA-01) e FT-68 (risco R09)
# Matriz de 10 variações de conteúdo e estado em viewport de 360 px.

@R3 @FT-37 @FT-68 @mobile @regressao @smoke
Funcionalidade: Usabilidade da área do Motorista em tela móvel
  Como Motorista
  Quero consultar minhas entregas e acessar os controles de status em uma tela estreita
  Para atualizar o transporte sem perder informações ou controles

  @CT-FT37-01 @CT-FT68-01
  Cenário: Dez entregas variadas permanecem utilizáveis em viewport de 360 px
    Dado que existem dez entregas variadas atribuídas ao Motorista para teste móvel
    Quando abro a área do Motorista em viewport de 360 pixels
    Então as dez entregas e seus controles cabem na tela sem rolagem horizontal
    E os controles respeitam o estado de cada entrega
