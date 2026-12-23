# Relatório comparativo de métricas — Release 3

**Resultado da Review da Sprint 5 — 50/50 SP (100%)**. A equipe concluiu os 14 itens planejados no Jira. Os cinco bugs adicionais ficaram fora da pontuação.

**Projeto:** Feneme  
**Release:** R3  
**Sprints consideradas:** Sprint 4 e Sprint 5  
**Corte de consolidação:** 22/12/2026

## 1. Escopo e método

Este relatório compara a baseline planejada, a conclusão registrada no Jira e a integração operacional no GitHub. Essas medidas são mantidas separadas: uma issue pode estar concluída no Jira sem que sua contribuição esteja integrada diretamente à branch `main`.

## 2. Comparativo

| Métrica | Sprint 4 | Sprint 5 |
| --- | ---: | ---: |
| Itens planejados na baseline | 15 | 14 |
| SP planejados | 46 | 50 |
| Itens concluídos no Jira | 15/15 | 14/14 |
| SP concluídos por status no Jira | 46/46 | 50/50 |
| SP integrados diretamente à main no fechamento | 39/46 | 50/50 |
| Percentual de integração no fechamento | 84,8% | 100% |

A Sprint 4 teve dois bugs adicionais em seu escopo corrente, totalizando 17 itens / 48 SP na fotografia documentada do período, mas o compromisso original usado nesta comparação permanece 15 itens / 46 SP. Na Sprint 5, cinco bugs adicionais foram acompanhados fora da baseline de 14 itens / 50 SP.

## 3. Variação entre as sprints

- A quantidade planejada caiu de 15 para 14 itens (-1 item).
- A capacidade comprometida aumentou de 46 para 50 SP (+4 SP, aproximadamente 8,7%).
- A conclusão por status no Jira foi de 100% nas duas sprints.
- A integração direta à `main` no fechamento passou de 39 para 50 SP (+11 SP).
- O percentual de integração no fechamento passou de 84,8% para 100% (+15,2 pontos percentuais).

A comparação deve ser interpretada com cautela: os escopos e as composições das sprints são diferentes, e a métrica de GitHub considera somente pontos cuja integração direta à `main` foi identificada.

## 4. Observação específica da Sprint 5

A FT-31 (5 SP) foi concluída no Jira, mas a PR #101 integrou sua implementação inicialmente à branch `feature/ft-137-pr-93-followup`. Assim, ela não compunha os 45/50 SP integrados à `main` no momento da Review. Após a Review, a PR [#111](https://github.com/moon-byme/feneme-tech/pull/111) integrou a FT-31 diretamente à `main` em 22/12/2026, no commit [2a7effc](https://github.com/moon-byme/feneme-tech/commit/2a7effca59cdc695b4be50389807309cf6688689). O fechamento passou a 50/50 SP e 14/14 itens integrados, sem alteração da velocity de 50 SP. Os cinco bugs adicionais permaneceram fora da baseline.

## 5. Conclusão

As duas sprints alcançaram 100% de conclusão da baseline por status no Jira. A Sprint 5 apresentou maior volume planejado em SP e encerrou com 100% da baseline integrada à `main`. O corte histórico da Review foi de 45/50 SP (90%), enquanto o fechamento pós-Review, após a PR #111, foi de 50/50 SP (100%). A distinção entre esses momentos, conclusão no Jira, integração no GitHub e aceite/DoD deve ser preservada na consolidação da Release 3.

A comparação entre as Sprints 4 e 5 demonstra crescimento de aproximadamente 8,7% na velocity, de 46 para 50 Story Points. A equipe cumpriu integralmente o planejamento da Sprint 5 e absorveu cinco demandas adicionais de correção de defeitos, fora da pontuação original.

A concentração das integrações na segunda metade da sprint evidencia oportunidade de melhoria na distribuição das revisões e entregas. Para a Sprint 6, recomenda-se acompanhar a evolução das integrações, antecipar a identificação de impedimentos e reservar tempo para a regressão final e preparação do Demo Day. Essas recomendações decorrem da análise das métricas e não representam ações formalmente aprovadas na retrospectiva.

## 6. Referências

- [Métricas da Sprint 4](../../sprints/sprint-4/metricas-github-sprint-4.md)
- [Métricas e ações da Sprint 4](../../sprints/sprint-4/metricas-e-acoes.md)
- [Planning da Sprint 5](../../sprints/sprint-5/ata-planning-sprint-5.md)
- [Métricas da Sprint 5](../../sprints/sprint-5/metricas-github-sprint-5.md)

---
**Feneme — Release 3.**
