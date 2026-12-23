# Conferência da Sprint 5 em 22/12/2026

## US-09 · [FT-57](https://feneme.atlassian.net/browse/FT-57)

Única história de usuário entre os 14 itens planejados. Conferência documental dos cinco critérios da descrição da issue, com base na versão da Review. A FT-31 é uma tarefa técnica separada.

| Critério | Resultado | Evidência |
|---|---|---|
| Critérios atendidos e demonstráveis | Sim, no escopo aceito | [Review](ata-review-sprint-5.md) e [CT-08, CT-21 e CT-43](aceite-po-sprint-5.md). A correção decimal posterior está discriminada abaixo. |
| Cálculo parametrizado | Sim | [Q-11](../../qa/sprint-5/q11-ft79-consistencia-termica.md) com 20/20 casos, incluindo empate e previsão ausente. |
| Integração simulada com Open-Meteo | Sim nos testes inspecionados | [Testes de integração](../../../backend/routing/test_ft57_thermal.py) substituem fetch_hourly_forecasts, inclusive em timeout. Não houve auditoria de tráfego de todo o CI. |
| Revisão, CI e documentação | Sim | [PR 93](https://github.com/moon-byme/feneme-tech/pull/93) aprovada por jpauloaraujo, [CI 894](https://github.com/moon-byme/feneme-tech/actions/runs/50956486169) e [documentação técnica](../../releases/release-3/registro-po-devops-pr93.md). |
| Verificação de QA e aceite da PO | Sim para a US-09 | [Revisão independente](https://github.com/moon-byme/feneme-tech/pull/93/files), [FT-8](https://feneme.atlassian.net/browse/FT-8) e [aceite sem ressalvas](https://feneme.atlassian.net/browse/FT-57?focusedCommentId=10505). |

## Conferência da Sprint · [FT-124](https://feneme.atlassian.net/browse/FT-124)

Numeração da planilha de 10/12. Esta conferência não modifica a planilha compartilhada.

| Nº | Verificação | Resultado e evidência |
|---|---|---|
| 1 | Meta | Atingida segundo a [PO](aceite-po-sprint-5.md). |
| 2 | DoD por US | Conferência acima. Confirmar com QA o alcance da verificação de chamadas externas. |
| 3 | Retorno ao backlog | Sem item aberto entre os 14 no Jira. FT-31 integrada posteriormente pela PR #111; ver conciliação abaixo. |
| 4 | Demonstração | Sim, no Render, conforme [ata](ata-review-sprint-5.md) e confirmação da PO sobre o ambiente. |
| 5 | Aceite individual | Sim, comentário 10505 da FT-57. |
| 6 | CI principal | [915 aprovado](https://github.com/moon-byme/feneme-tech/actions/runs/51171602315) em 7cc5a37. A PR #111 integrou a correção posterior; a evidência de CI e os testes específicos estão descritos na própria PR. |
| 7 | Bugs | FT-138 a FT-142 concluídos com severidade. Conferir anexos individuais no Jira. |
| 8 | Bugs sem plano | Nenhum Bug aberto na [consulta](https://feneme.atlassian.net/issues/?jql=project%3DFT%20AND%20issuetype%3DBug%20AND%20statusCategory%21%3DDone). |
| 9 | Regressão | [Segurança](../../qa/sprint-5/ft99-regressao-seguranca-r3.md) e rotas verificadas. Ciclo funcional completo da R3 ainda sem consolidação. |
| 10 | Board | 14/14 concluídos e cinco correções. Conferência integral dos vínculos pendente. |
| 11 | Planning | [Meta e plano registrados](ata-planning-sprint-5.md). |
| 12 | Review | [Ata publicada](ata-review-sprint-5.md). |
| 13 | Retro | [Ata publicada](ata-retrospectiva-sprint-5.md). Sem novas ações formais, responsáveis ou prazos. |
| 14 | Ações anteriores | [Acompanhamento da release](../../releases/release-3/ata-retrospectiva-release-3-feneme.md). Conferir baixas individuais. |
| 15 | Impedimentos | Comunicação pontual, com pequeno impacto e sem duração mensurada; FT-31 resolvida pela PR #111 em 22/12/2026. |
| 16 | Métricas | [Burndown e velocity](metricas-github-sprint-5.md). |
| 17 | Prioridades | 18/18 posições e prioridades conferidas por Rank no [backlog](backlog-po-review.md). |
| 18 | Riscos | [Revisão documentada](revisao-riscos-s5.md). Confirmar sincronização da planilha. |
| 19 | DoR seguinte | Parcial. Estimar FT-100, FT-123 e FT-130. |
| 20 | Perfis | [Regressão de autorização](../../qa/sprint-5/ft99-regressao-seguranca-r3.md). |
| 21 | Verificação | Aceite registrado e nenhum Bug crítico aberto no filtro. |
| 22 | APIs externas | CT-21 e testes de falha simulada da previsão. |
| 23 | Persistência | US-09 não altera status. Regressão de persistência da R3 a confirmar. |
| 24 | Simulações e segredos | Mocks da FT-57 e etapa de segurança do CI 915 aprovada. |
| 25 | Temperatura ambiental | Conferida em Q-11, com distinção entre previsão ambiental e temperatura da carga. |

## Decisão técnica sobre os 5 SP da [FT-31](https://feneme.atlassian.net/browse/FT-31)

Em 21/12, horário de Brasília, a [PR 100](https://github.com/moon-byme/feneme-tech/pull/100) integrou a branch de acompanhamento às 14h09min58s. A [PR 101](https://github.com/moon-byme/feneme-tech/pull/101) acrescentou 3eefd08 à mesma branch às 14h10min13s. Por isso 7cc5a37 não continha a correção.

Manter a FT-31 no escopo e integrar 3eefd08 em PR própria. O teste de diferença de exatamente 0,50 °C·h evita um empate indevido. Na integração local passaram 32 testes de determinismo e 37 testes Django de routing com PostgreSQL, incluindo R04 36/36 e Q-11 20/20. [Limitações das séries simuladas](../../qa/sprint-5/ft31-determinismo-rotas-termicas.md).

Na Review, preservar o corte histórico de 45/50 SP integrados à `main`; os 50 SP já estavam concluídos no Jira. Após a Review, a [PR #111](https://github.com/moon-byme/feneme-tech/pull/111) integrou a FT-31 diretamente à `main` em 22/12/2026, com merge commit [2a7effc](https://github.com/moon-byme/feneme-tech/commit/2a7effca59cdc695b4be50389807309cf6688689). Com isso, o total final passou a **50/50 SP (100%) e 14/14 itens**. A velocity da Sprint 5 permanece em 50 SP; os cinco bugs adicionais não são somados à baseline. A correção foi posterior à versão apresentada na Review e não deve ser atribuída à demonstração.
