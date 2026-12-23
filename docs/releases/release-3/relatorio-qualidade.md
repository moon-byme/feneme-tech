# Qualidade e riscos da Release 3 · 22/12/2026

[Plano FT-9](https://feneme.atlassian.net/browse/FT-9) · [Decisões FT-17](https://feneme.atlassian.net/browse/FT-17) · [Histórico R1/R2](../../qa/sprint-5/ft134-consolidacao-qualidade-r1-r2.md)

Na Sprint 5, o Jira registrou cinco bugs e cinco conclusões. FT-138, FT-139, FT-140 e FT-142 tinham severidade média e FT-141 baixa. A consulta por Bug aberto no projeto retornou zero. A contagem exclui defeitos não registrados e não permite inferir tendência entre releases sem equalizar o período de coleta.

| Indicador | Medição ou pendência |
|---|---|
| Q-01 Casos funcionais | R1 5/5 específicos e R2 20/20. [CT-08, 21 e 43](../../sprints/sprint-5/aceite-po-sprint-5.md) rastreados. Consolidar total específico R3 e separar regressão R1/R2. |
| Q-02 Bugs graves | Zero Bugs abertos na consulta de 22/12. Meta de zero sem plano atendida no rastreador. |
| Q-03 Critérios | 1/1 US da S5 com critérios na FT-57. Falta total da R3. |
| Q-04 Revisões | R1 0/10, R2 50/52. PR 93 aprovada. Falta calcular todas as PRs da R3. |
| Q-05 Acesso cruzado | [FT-99](../../qa/sprint-5/ft99-regressao-seguranca-r3.md) verificou negativas sem alteração. Não inferir 20/20 sem a bateria completa. |
| Q-06 Logs | R2 sem exposições em 20 cenários. Revalidar o conjunto R3. |
| Q-07 Cadastro | R2 5/5 sem cronômetro. R3 4/5 com gravação segundo [FT-67](https://feneme.atlassian.net/browse/FT-67), atingindo o mínimo. |
| Q-08 Cobertura | Meta ≥70%. Faltam linhas cobertas e elegíveis da R3. A automação FT-127 está na S6. |
| Q-09 CI | [367/435, 84,4%](relatorio-pipeline.md), abaixo de 90%. R2 236/259, 91,1%. Main 41/41 no corte do relatório. Priorizar validação de migrações antes do push. |
| Q-10 Sessões | [Revogação FT-98](../../qa/sprint-5/ft98-logout-refresh-token.md) e FT-99. Reconciliar os 20 casos do indicador. |
| Q-11 Comparação | [20/20 simulados](../../qa/sprint-5/q11-ft79-consistencia-termica.md), meta atingida. |
| Q-12 Status | Reconfirmar 20 transições persistidas na R3. |
| Q-13 Open-Meteo | CT-21 cobre indisponibilidade. Reconciliar os dez cenários da métrica. |
| Q-14 Mobile | [FT-82](https://feneme.atlassian.net/browse/FT-82), 10/10 cenários a 360 px. |
| Q-15 Rastreabilidade | US-09 vinculada a testes, PR e aceite na [DoD](../../sprints/sprint-5/dod-sprint-5-conferencia.md). Consolidar todas as US da R3. |

## Riscos e regressão

A [FT-8](https://feneme.atlassian.net/browse/FT-8) mantém R06 residual 8. A [revisão da Sprint 5](../../sprints/sprint-5/revisao-riscos-s5.md) registra a decisão sobre R07. Para R04, a [bateria de regras](../../qa/sprint-5/r04-ft63-regras-rn01-rn10.md) passou em 36/36 cenários.

A correção de precisão decimal da [FT-31](https://feneme.atlassian.net/browse/FT-31) foi integrada à `main` em 22/12/2026 pela [PR #111](https://github.com/moon-byme/feneme-tech/pull/111), commit `2a7effc`, e está presente na versão [v3.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v3.0.0). O [reteste de 22/12](../../qa/sprint-5/ft31-determinismo-rotas-termicas.md#reteste-na-v300) no commit da v3.0.0 (`d2fe999`) aprovou o limite de empate de 0,50 °C·h: 32/32 casos de determinismo, 44/44 testes de rotas, R04 36/36, Q-11 20/20 e nenhum erro nos 30.003 pares de valores em torno do limite. A homologação executa esse mesmo commit, conforme o [deploy do CI 931](https://github.com/moon-byme/feneme-tech/actions/runs/51195377159/job/158129729807). O reteste foi feito sobre o código implantado, fora do Render. Não há registro de reteste do limite pela interface da homologação, onde a previsão real não permite fixar uma diferença de exatamente 0,50 °C·h.

O [CI 894](https://github.com/moon-byme/feneme-tech/actions/runs/50956486169) da demonstração e os testes da integração posterior são execuções distintas. QA deve conciliar a matriz da [FT-10](https://feneme.atlassian.net/browse/FT-10) com as execuções antes de encerrar o ciclo completo. Este registro não altera a planilha externa.
