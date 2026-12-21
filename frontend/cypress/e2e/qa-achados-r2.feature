# language: pt
# FT-134 — reteste dos achados de QA da Release 2 (docs/qa/relatorio-de-defeitos-r2.md).
# QA-R2-01 / FT-142 (US-04 / FT-55), QA-R2-02 / FT-141 (US-03 / FT-44) e QA-R2-03 / FT-140 (US-08 / FT-47).
# As respostas da API são simuladas no navegador; nenhuma chamada real à Open-Meteo.

@R3 @FT-134 @regressao
Funcionalidade: Reteste dos achados de QA da Release 2
  Como Gestor
  Quero mensagens e resultados que correspondam ao que aconteceu
  Para não decidir com base em uma lista vazia falsa, um erro incompleto ou a previsão de outra cidade

  Contexto:
    Dado que estou autenticado como Gestor
    E existe uma entrega cadastrada

  Cenário: QA-R2-01 — falha na consulta de entregas não aparece como lista vazia
    Dado que a consulta de entregas falha com HTTP 500
    Quando o painel de entregas é carregado novamente
    Então o painel informa a falha da consulta
    E o painel não afirma que não há entregas cadastradas

  Cenário: QA-R2-02 — todos os campos recusados pela API são informados
    Dado que a API recusa o cadastro em três campos
    E preenchi os campos obrigatórios aprovados para uma entrega
    Quando envio o cadastro recusado
    Então a mensagem de erro informa os três campos e suas mensagens

  Cenário: QA-R2-03 — resposta da localidade anterior é descartada
    Dado que a previsão da primeira localidade demora a responder
    Quando consulto a primeira localidade e troco para a segunda antes da resposta
    Então nenhuma previsão da primeira localidade é exibida
    E a nova consulta mostra a previsão da segunda localidade
