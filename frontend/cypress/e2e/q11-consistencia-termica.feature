# language: pt
# FT-79 / Q-11 — a tela mostra limite, fonte, indicadores e motivo do destaque
# para os 20 casos parametrizados. As respostas vêm de
# cypress/fixtures/q11-casos.json, gerado pelo teste Django
# routing.test_q11_consistencia_termica (Q11_EXPORT=1).

@R3 @Q-11
Funcionalidade: Consistência e transparência da comparação térmica na tela
  Como QA
  Quero conferir cada caso parametrizado na tela de rotas
  Para garantir que o Gestor vê limite, fonte e motivo do destaque corretos

  Contexto:
    Dado que estou autenticado como Gestor
    E existe uma entrega cadastrada

  Esquema do Cenário: Caso <codigo> do Q-11 — <descricao>
    Dado que a comparação térmica retorna o caso "<codigo>" do Q-11
    Quando o Gestor abre a comparação
    Então a tela mostra limite, fonte e avisos do caso
    E a tela mostra os indicadores de cada rota do caso
    E a tela destaca somente a rota esperada e explica o motivo

    Exemplos:
      | codigo | descricao |
      | C01 | Rota única, tudo abaixo do limite |
      | C02 | 3 rotas dentro do limite: vence a menor média (limite inclusivo na R3) |
      | C03 | Dentro do limite com média empatada: vence a mais rápida |
      | C04 | Empate em média e duração: vence o menor id |
      | C05 | Temperatura constante acima do limite |
      | C06 | Cruzamento ascendente do limite |
      | C07 | Cruzamento descendente do limite |
      | C08 | Empate técnico (diferença 0,2 °C·h): vence a mais rápida |
      | C09 | Diferença de exatamente 0,5 °C·h não é empate |
      | C10 | Diferença de 0,49 °C·h é empate: vence a mais rápida |
      | C11 | Uma rota sem exposição contra outra exposta |
      | C12 | 3 rotas com exposições diferentes (inteira, cruzamento e início no limite) |
      | C13 | Outro tipo de carga (limite 30 °C) |
      | C14 | Limite com casa decimal (23,5 °C) |
      | C15 | Saída fora da hora cheia (11h30) |
      | C16 | Previsão ausente (lacuna) em uma rota: sem destaque |
      | C17 | Previsão não cobre a chegada em uma rota: sem destaque |
      | C18 | Open-Meteo indisponível: rotas mantidas, sem destaque |
      | C19 | Entrega sem tipo de carga: aviso de dados faltantes |
      | C20 | Entrega sem horário de saída: aviso de dados faltantes |
