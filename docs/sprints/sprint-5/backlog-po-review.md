# Prioridades após a Review da Sprint 5

**PO da R3 · Lethycia Zenaide Queiroz Melo** — [Backlog no Jira](https://feneme.atlassian.net/issues/?jql=project%3DFT%20AND%20sprint%3D%22Sprint%206%22%20ORDER%20BY%20Rank).

Com a [US-09 aceita sem ressalvas](aceite-po-sprint-5.md), o próximo passo é levar a comparação até o Motorista. A PO manteve a sequência escolha, resumo, horários e Maps como proposta para a Planning. A equipe define o compromisso da S6 conforme a capacidade.

**Meta proposta** — Permitir que o Gestor compare horários, registre a rota escolhida e consulte os indicadores da decisão, e que o Motorista abra a rota da entrega atribuída. Demonstrar o fluxo integrado em homologação no Demo Day.

## Capacidade e decisão de escopo

A [Planning 5](ata-planning-sprint-5.md) selecionou 14 itens e 50 SP. O Jira registrou esses itens e cinco bugs adicionais concluídos (FT-138 a FT-142). A entrada de defeitos durante o ciclo justifica reservar tempo para reteste e regressão. Os 50 SP são a referência planejada da S5. A capacidade da S6 depende da disponibilidade da equipe e do ensaio final.

As sete estimativas indicativas das dez primeiras posições somam 25 SP. Estimar FT-100, FT-123 e FT-130 antes de fechar o total. Se a capacidade apertar, preservar a validação do fluxo principal e negociar o corte dos itens de prioridade média antes de incluir os desejáveis.

## Por que priorizar o fluxo até o Motorista

A [Review](ata-review-sprint-5.md) confirmou o aceite da comparação térmica. Com a FT-122, o Gestor poderá salvar a decisão antes que a previsão mude. A FT-100 depende desse registro para mostrar ao Motorista a rota correta. A FT-123 amplia a comparação para horários de saída com base na FT-57 e na saída informada na US-16.

A [velocity passou de 46 para 50 SP](../../releases/release-3/relatorio-metricas.md), mas 26 SP entraram na main entre 20 e 21/12. Para reduzir o risco de testar o fluxo inteiro perto do Demo Day, a proposta é revisar escolha e resumo assim que estiverem disponíveis e reservar capacidade para regressão antes de ampliar o escopo.

Na conferência do Jira em 22/12, FT-100 e FT-123 tinham prioridade máxima, critérios de aceite e estimativa prevista para a Planning 6. A FT-130, de prioridade alta, aplica os critérios de acessibilidade às novas telas dessas duas tarefas e da FT-122. Dimensionar somente o trabalho adicional, sem repetir os 3 SP da FT-101.

## Ordem no Jira e critérios para a Planning

SP reproduz as sugestões das descrições. O traço indica estimativa a definir. Os critérios resumem o que demonstrar e complementam as issues.

| Ordem | Prioridade | Item | SP | Dependência ou verificação |
| ---: | --- | --- | ---: | --- |
| 1 | Máxima | [FT-122](https://feneme.atlassian.net/browse/FT-122) Registrar escolha | 3 | Após FT-57, salvar autor, decisão, motivo opcional e indicadores. Mudança da previsão preserva o histórico. |
| 2 | Máxima | [FT-100](https://feneme.atlassian.net/browse/FT-100) Resumo | — | Após FT-122, conferir os dados salvos e restringir o Motorista às entregas atribuídas. |
| 3 | Máxima | [FT-123](https://feneme.atlassian.net/browse/FT-123) Horários | — | Com a FT-57, comparar oito saídas, indicar menor exposição e recalcular ao adotar o horário. |
| 4 | Máxima | [FT-133](https://feneme.atlassian.net/browse/FT-133) Google Maps | 3 | Usar a escolha da FT-122. Conferir trajeto e indisponibilidade da ação sem rota. |
| 5 | Alta | [FT-102](https://feneme.atlassian.net/browse/FT-102) Homologação | 5 | Reproduzir o ambiente e verificar aplicação, banco e commit. |
| 6 | Alta | [FT-103](https://feneme.atlassian.net/browse/FT-103) Auditoria | 3 | Documentar versões, achados e tratamentos sem divulgar segredos. |
| 7 | Alta | [FT-104](https://feneme.atlassian.net/browse/FT-104) Regressão integrada | 5 | Testar Gestor e Motorista na candidata e anexar resultados por US. |
| 8 | Alta | [FT-105](https://feneme.atlassian.net/browse/FT-105) Banco de dados | 3 | Restaurar cópia isolada e comparar registros e vínculos. |
| 9 | Alta | [FT-130](https://feneme.atlassian.net/browse/FT-130) Acessibilidade | — | Testar teclado, foco e anúncios nas telas de escolha, resumo e horários. Evitar duplicar FT-101. |
| 10 | Alta | [FT-127](https://feneme.atlassian.net/browse/FT-127) Cobertura | 3 | Reproduzir Q-08 no CI e localmente com as mesmas exclusões. |
| 11 | Média | [FT-132](https://feneme.atlassian.net/browse/FT-132) Conflito de status | — | Duas sessões devem convergir sem duplicar o histórico. |
| 12 | Média | [FT-93](https://feneme.atlassian.net/browse/FT-93) Editar entrega | 5 | Permitir edição somente enquanto pendente. |
| 13 | Média | [FT-95](https://feneme.atlassian.net/browse/FT-95) Senha | 5 | Validar senha atual e impedir alteração de outra conta. |
| 14 | Baixa | [FT-94](https://feneme.atlassian.net/browse/FT-94) Filtros | 3 | Combinar filtros apenas sobre entregas autorizadas. |
| 15 | Baixa | [FT-97](https://feneme.atlassian.net/browse/FT-97) Limitação de login | 5 | Acordar limiar e janela antes de validar o bloqueio. |
| 16 | Baixa | [FT-106](https://feneme.atlassian.net/browse/FT-106) Painel | 3 | Conciliar totais com a base e verificar o estado vazio. |
| 17 | Baixa | [FT-107](https://feneme.atlassian.net/browse/FT-107) CSV | 3 | Após FT-94, exportar somente o recorte autorizado. |
| 18 | Baixa | [FT-108](https://feneme.atlassian.net/browse/FT-108) Observações | 5 | Registrar autor e instante, restringindo a escrita ao Motorista responsável. |

Posições 14 a 18 permanecem como opções de Product Backlog, mesmo associadas à S6 no Jira. FT-94 e FT-97 seguem o [alinhamento anterior](alinhamento-sprints-5-6.md). A ordenação preserva a associação à sprint e as estimativas existentes.

**Acompanhamento contínuo** — FT-85 e FT-86 documentam ambiente e arquitetura. FT-10, FT-9, FT-8 e FT-124 mantêm testes, qualidade, riscos e DoD. Na Planning, conferir responsáveis, estimativas e critérios com o [plano de testes](../../qa/planos-de-teste/README.md).

## Conferência de 22/12/2026

Consulta ao Jira com os 18 itens da tabela em ORDER BY Rank ASC. Todas as posições coincidiram, com 4 itens Highest, 6 High, 3 Medium e 5 Low. Nenhuma reordenação necessária.
