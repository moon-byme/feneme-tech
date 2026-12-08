# language: pt
# FT-119: CT-06, CT-07, CT-18 e CT-19 deixam de representar fluxos disponíveis
# após a substituição aprovada pela US-17/US-18. A regressão verifica o corte.

@FT-119
Funcionalidade: Desativar cadastro e comparação manual de trajetos
  Como Gestor
  Quero utilizar somente as rotas automáticas
  Para evitar alternativas digitadas manualmente após a migração

  Contexto:
    Dado que estou autenticado como Gestor
    E existe uma entrega cadastrada

  @FT-119 @regressao
  Cenário: Endpoints e interface manuais indisponíveis
    Quando consulto os endpoints antigos de alternativas manuais
    Então a API rejeita a consulta e o cadastro manual
    E a interface oferece somente a geração automática de rotas
