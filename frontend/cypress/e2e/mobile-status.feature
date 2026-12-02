# language: pt
# FT-37 (driver DA-USA-JA-01) e FT-68 (risco R09)
# Dez cenários independentes, cada um com uma entrega/conteúdo/estado, em viewport de 360 px.

@R3 @FT-37 @FT-68 @mobile @regressao @smoke
Funcionalidade: Usabilidade da área do Motorista em tela móvel
  Como Motorista
  Quero consultar minhas entregas e acessar os controles de status em uma tela estreita
  Para atualizar o transporte sem perder informações ou controles

  Esquema do Cenário: Uma entrega permanece utilizável em viewport de 360 px
    Dado que existe uma entrega atribuída ao Motorista com descrição "<descricao>" e estado "<estado>"
    Quando abro a área do Motorista em viewport de 360 pixels
    Então o cartão da entrega e seu controle permanecem visíveis sem rolagem horizontal
    E o controle de status corresponde ao estado "<estado>"

    Exemplos:
      | descricao                                                                    | estado         |
      | Caixas de frutas                                                             | PENDENTE       |
      | Laticínios refrigerados lote 02                                               | EM_TRANSPORTE  |
      | Medicamentos e insumos hospitalares manter temperatura                       | ENTREGUE       |
      | Carga mista com frutas verduras legumes e produtos embalados                 | PENDENTE       |
      | Produtos congelados verificar lacre e temperatura na chegada                 | EM_TRANSPORTE  |
      | Hortaliças orgânicas para distribuição regional                               | ENTREGUE       |
      | Alimentos perecíveis prioridade alta entrega no mesmo dia                    | PENDENTE       |
      | Lote 08 caixas grandes cuidado com empilhamento                               | EM_TRANSPORTE  |
      | Carga especial com identificação alfanumérica ABC-123456789                   | ENTREGUE       |
      | Produtos alimentícios diversos para abastecimento do centro de distribuição  | PENDENTE       |
