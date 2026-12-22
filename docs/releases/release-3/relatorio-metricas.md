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
| SP integrados diretamente à main (métrica operacional) | 39/46 | 45/50 |
| Percentual operacional de integração | 84,8% | 90,0% |

A Sprint 4 teve dois bugs adicionais em seu escopo corrente, totalizando 17 itens / 48 SP na fotografia documentada do período, mas o compromisso original usado nesta comparação permanece 15 itens / 46 SP. Na Sprint 5, cinco bugs adicionais foram acompanhados fora da baseline de 14 itens / 50 SP.

## 3. Variação entre as sprints

- A quantidade planejada caiu de 15 para 14 itens (-1 item).
- A capacidade comprometida aumentou de 46 para 50 SP (+4 SP, aproximadamente 8,7%).
- A conclusão por status no Jira foi de 100% nas duas sprints.
- A integração operacional direta à `main` passou de 39 para 45 SP (+6 SP).
- O percentual operacional de integração passou de 84,8% para 90,0% (+5,2 pontos percentuais).

A comparação deve ser interpretada com cautela: os escopos e as composições das sprints são diferentes, e a métrica de GitHub considera somente pontos cuja integração direta à `main` foi identificada.

## 4. Observação específica da Sprint 5

A FT-31 (5 SP) foi concluída no Jira, mas sua PR #101 foi integrada à branch `feature/ft-137-pr-93-followup`, não diretamente à `main`. Por isso, a FT-31 não foi contabilizada nos 45 SP da integração operacional da Sprint 5.

## 5. Conclusão

As duas sprints alcançaram 100% de conclusão da baseline por status no Jira. A Sprint 5 apresentou maior volume planejado em SP e maior integração operacional direta à `main`, tanto em pontos absolutos quanto em percentual. A distinção entre conclusão no Jira, integração no GitHub e aceite/DoD deve ser preservada na consolidação da Release 3.

## 6. Referências

- [Métricas da Sprint 4](../../sprints/sprint-4/metricas-github-sprint-4.md)
- [Métricas e ações da Sprint 4](../../sprints/sprint-4/metricas-e-acoes.md)
- [Planning da Sprint 5](../../sprints/sprint-5/ata-planning-sprint-5.md)
- [Métricas da Sprint 5](../../sprints/sprint-5/metricas-github-sprint-5.md)

---
**Feneme — Release 3.**
