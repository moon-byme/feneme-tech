# language: pt
# US-16 (FT-117); RN-09; R08 (FT-67).

@R3
Funcionalidade: Tipo de carga e data/hora de saída da entrega
  Como Gestor
  Quero informar o tipo de carga e a data e hora de saída ao cadastrar uma entrega
  Para que o sistema calcule a temperatura que a carga vai enfrentar no horário real da viagem

  @US-16 @smoke
  Cenário: Cadastro completo
    Dado que estou autenticado como Gestor
    E preencho origem, destino, tipo de carga e uma saída daqui a 2 dias
    Quando salvo a entrega
    Então a entrega é gravada com o tipo de carga e a data/hora de saída

  @US-16 @excecao @smoke
  Cenário: Saída no passado ou muito próxima
    Dado que estou autenticado como Gestor
    E preencho a entrega com uma saída daqui a 30 minutos
    Quando tento salvar a entrega com a saída informada
    Então o sistema rejeita e informa que a saída deve ser pelo menos 1 hora à frente

  @US-16 @excecao @smoke
  Cenário: Saída além do horizonte
    Dado que estou autenticado como Gestor
    E preencho a entrega com uma saída daqui a 6 dias
    Quando tento salvar a entrega com a saída informada
    Então o sistema rejeita e informa o limite de 5 dias

  @US-16 @excecao @smoke
  Cenário: Tipo de carga ausente
    Dado que estou autenticado como Gestor
    E preencho a entrega sem escolher o tipo de carga
    Quando tento salvar a entrega com a saída informada
    Então o campo de tipo de carga é indicado como obrigatório
