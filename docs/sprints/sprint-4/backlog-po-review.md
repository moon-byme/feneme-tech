# Backlog priorizado pelo PO — preparação da Review S4

**Decisão:** 10/12/2026. **PO/DevOps R3:** Lethycia Zenaide Queiroz Melo. Registro executado por delegação expressa da PO. **Eventos:** o Scrum Master informará as atas; esta decisão não antecipa feedback de reunião ainda não documentado. Reconciliar com o feedback real após a Review.

## Ordem aplicada no Jira

A ordem abaixo foi aplicada ao Rank da S5 e conferida por consulta `project = FT AND sprint = 6 ORDER BY Rank ASC`. FT-57 passou de High para **Highest**. Nenhum status, responsável, sprint ou estimativa foi alterado.

| Ordem | Item | SP atuais | Justificativa |
| ---: | --- | ---: | --- |
| 1 | [FT-57](https://feneme.atlassian.net/browse/FT-57) — [US-09] Comparar a exposição térmica das rotas e destacar a de menor exposição | 8 | Entrega do diferencial térmico do produto e desbloqueia a sequência da R4 |
| 2 | [FT-31](https://feneme.atlassian.net/browse/FT-31) — DA-CON-LZ-01 — Garantir resultados determinísticos na seleção de rotas e na comparação térmica | 5 | Determinismo dos resultados do mesmo incremento |
| 3 | [FT-63](https://feneme.atlassian.net/browse/FT-63) — R04 — Validar regras de seleção de rotas e do cálculo térmico (RN-01 a RN-10) | 2 | Casos e fronteiras RN-01 a RN-10; risco R04 |
| 4 | [FT-32](https://feneme.atlassian.net/browse/FT-32) — DA-CON-JA-01 — Isolar falhas da Open-Meteo | 5 | Sem previsão, preservar rotas e impedir indicação térmica sem dados |
| 5 | [FT-35](https://feneme.atlassian.net/browse/FT-35) — DA-USA-LZ-01 — Explicar indicadores térmicos, limite da carga e motivo do destaque | 3 | Explicação dos indicadores, limite e destaque |
| 6 | [FT-66](https://feneme.atlassian.net/browse/FT-66) — R07 — Explicar os indicadores térmicos e a fonte do limite da carga | 2 | Clareza/fonte do limite; risco R07 |
| 7 | [FT-79](https://feneme.atlassian.net/browse/FT-79) — Q-11 — Consistência e transparência da comparação térmica | 2 | Medição Q-11 contra os casos da comparação térmica |
| 8 | [FT-101](https://feneme.atlassian.net/browse/FT-101) — Garantir acessibilidade nas telas de comparação, mapa e cadastro | 3 | Verificação inclusiva das telas disponíveis na S5 |
| 9 | [FT-98](https://feneme.atlassian.net/browse/FT-98) — Revogar tokens de renovação no logout | 5 | Controle de sessão, com reestimativa pendente pelo escopo reduzido |
| 10 | [FT-99](https://feneme.atlassian.net/browse/FT-99) — Executar regressão de segurança e autorização dos fluxos da R3 | 3 | Regressão integrada ao final das mudanças de R3 |

Esta ordem organiza o resultado a entregar e suas dependências; QA, segurança, usabilidade e acessibilidade acompanham a implementação, sem esperar o último dia. A S5 tem **10 itens / 38 SP cadastrados**, que não são capacidade confirmada: FT-57 e FT-98 explicitam reestimativa; demais estimativas continuam sujeitas à Planning. PO não estima em nome dos desenvolvedores.

## Refinamento concluído pelo PO

Na FT-57, confirmados parâmetros RN-08/RN-09/RN-10, prioridade, dependências já concluídas e critérios de fronteira: empate em 0,49/0,50/0,51 grau-hora; temperatura igual ao limite; sem previsão suficiente; teto de 60 pontos com origem/destino; selo não persiste escolha. Exemplo de validação: 24 °C constantes por 30 min, limite de 23 °C = 0,5 grau-hora e 30 minutos acima. História/reestimativa coletiva permanecem para a Planning; apenas os checkpoints do PO comprovados foram marcados.

Na FT-101, critérios complementados para teclado, foco, leitor de tela, mensagens, identificação sem cor e regressão 360 px. A extensão das telas futuras continua em FT-130/S6. O restante do Jira concluído foi preservado.

## Sequência da S6 e limites do produto

Mantido o alinhamento da [PR #80](https://github.com/moon-byme/feneme-tech/pull/80): **FT-57/S5 → FT-122/S6 → FT-100/S6**. FT-123 compara horários; FT-130 verifica as telas S6; FT-127 automatiza cobertura. FT-94 e FT-97 continuam desejáveis sem sprint. Não incluir escolha persistida, resumo ou horários como exigência de entrega da Sprint 4.

Para a S5, substituir `recomendacao.feature` antiga; explicitar seleção `@R3` no CI e ampliar rastreabilidade de tags `@CT-xx` conforme QA10403. São encaminhamentos de teste do novo incremento, sem afirmar que o código já existe. A cobertura Q-08 precisa de resultado medido; contar testes não mede cobertura. A fonte oficial será mantida pela PO.

## Pontos de produto para a Review

1. O incremento S4 permite cadastrar carga/saída e consultar rotas reais no mapa; resultado por US no [aceite](aceite-po-sprint-4.md).
2. Selo térmico e cálculo por rota ainda pertencem à S5. No estado atual, não apresentar o produto como calculando exposição térmica ao longo de toda a rota.
3. Seleção visual no mapa não persiste a escolha do Gestor; essa entrega permanece na FT-122/S6.
4. **Observação E10 da Q-14:** após conflito de status entre sessões, o cartão só atualiza após Atualizar. Decisão do PO: encaminhar como melhoria de sincronização da US-11, sem tratar como falha da medição mobile 10/10. Reteste esperado: conflito apresenta aviso e atualiza o estado/ação disponível. A melhoria foi cadastrada como [FT-132](https://feneme.atlassian.net/browse/FT-132), prioridade baixa, sem sprint, responsável ou estimativa presumidos, com critérios de concorrência, recarga do cartão, falha de sincronização e regressão mobile. Refinar com QA na próxima Planning.
5. Reavaliações de risco, valores e lançamentos oficiais serão feitos diretamente pela PO. O registro R10 P3/S4=12 e a decisão de orçamento dispensado em 02/12 já existem; a integração da FT-121 foi resolvida pela #79. Não repetir como pendência de implementação.

## Complemento após as atas

Após o Scrum Master publicar participantes, demonstração, feedback e ações aprovadas, a PO confrontará o feedback com esta ordem e registrará eventual ajuste. O fato de a repriorização já ter sido executada não comprova que ela foi realizada após uma Review ainda não documentada.
