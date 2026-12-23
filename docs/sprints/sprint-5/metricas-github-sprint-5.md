# Métricas e burndown — Sprint 5

**Resultado da Review da Sprint 5 — 50/50 SP (100%)**. A equipe concluiu os 14 itens planejados no Jira. Os cinco bugs adicionais ficaram fora da pontuação.

**Projeto:** Feneme  
**Sprint:** FT Sprint 5 · Release 3  
**Período:** 15/12/2026 08h44 a 22/12/2026 23h30  
**Corte de consolidação:** 22/12/2026

## 1. Baseline planejada

A Planning aprovou 14 itens, totalizando 50 SP. Esta é a baseline usada nos cálculos. Os bugs adicionados durante a sprint são apresentados separadamente e não alteram retroativamente o compromisso original.

## 2. Conclusão no Jira

Na consulta ao Jira, os 14 itens originais estavam com status **Concluído**, correspondendo a 50/50 SP (100% por status). A consulta geral da Sprint 5 também retornou cinco bugs adicionais (FT-138 a FT-142), que não fazem parte da baseline original de 14 itens / 50 SP.

## 3. Burndown por resolução no Jira

O burndown foi reconstruído a partir das datas de resolução das 14 issues originais. Os valores representam SP restantes ao fim de cada dia, não snapshots históricos do gráfico nativo.

| Data | SP resolvidos no dia | SP restantes |
| --- | ---: | ---: |
| 15/12 | 3 | 47 |
| 16/12 | 8 | 39 |
| 17/12 | 5 | 34 |
| 18/12 | 3 | 31 |
| 19/12 | 0 | 31 |
| 20/12 | 7 | 24 |
| 21/12 | 24 | 0 |
| 22/12 | 0 | 0 |

Houve resolução distribuída ao longo da sprint, com concentração maior em 21/12. Todos os 50 SP da baseline estavam resolvidos no Jira antes do término previsto.

## 4. Integração no GitHub

A integração direta à `main` alcançou 45/50 SP (13/14 itens) no corte da Review. A FT-31 (5 SP) havia sido integrada inicialmente à branch intermediária `feature/ft-137-pr-93-followup`, por meio da PR #101, e por isso não compunha aquele corte histórico.

Após a Review, a PR [#111](https://github.com/moon-byme/feneme-tech/pull/111) integrou a FT-31 diretamente à `main` em 22/12/2026, no commit [2a7effc](https://github.com/moon-byme/feneme-tech/commit/2a7effca59cdc695b4be50389807309cf6688689). O total integrado passou de 45 para **50/50 SP (100%)**, abrangendo os 14 itens planejados. Os cinco bugs adicionais (FT-138 a FT-142) permaneceram fora da pontuação original.

- **Velocity da Sprint 5:** 50 SP (mantida; não recalculada após o merge).
- **Integração direta à main no momento da Review:** 45/50 SP (90%).
- **Integração final após a PR #111:** 50/50 SP (100%).
- **Itens integrados diretamente à main ao final:** 14/14.
- A correção da FT-31 foi integrada após a demonstração da Review; não deve ser atribuída à versão apresentada naquele encontro.

PRs de referência incluem #91, #92, #93, #94, #97, #98, #99, #100, #102 e #104. A PR #101 é a exceção de destino de branch descrita acima. PRs documentais da FT-136 e bugs adicionais não devem ser somados novamente à baseline de 50 SP.

## 5. Impedimentos

### Comunicação entre integrantes

Foi relatada indisponibilidade temporária de comunicação de alguns integrantes, possivelmente porque estavam resolvendo outros problemas. O impacto foi pequeno: houve dificuldade pontual de alinhamento, sem impedir a execução das atividades ou a conclusão das entregas. A retrospectiva não registrou medida corretiva específica, responsáveis, horários ou duração; por isso, não se atribui uma ação ou tempo de resolução que não tenha sido documentado. O impedimento deixou de afetar o andamento até o encerramento da sprint. Como prevenção sugerida, manter acompanhamento de alinhamento e sinalização de indisponibilidade durante a Sprint 6.

### Integração da FT-31 em branch intermediária

| Campo | Registro |
|---|---|
| Impedimento | A integração inicial da FT-31 (5 SP) ocorreu em `feature/ft-137-pr-93-followup`, e não diretamente na `main`. |
| Impacto | Diferença de 5 SP entre os itens concluídos no Jira (50 SP) e os integrados à `main` no corte da Review (45 SP). |
| Ação adotada | Conferência do histórico de merges e abertura de PR específica para levar a FT-31 à `main`. |
| Resolução | Integração pela [PR #111](https://github.com/moon-byme/feneme-tech/pull/111), commit [2a7effc](https://github.com/moon-byme/feneme-tech/commit/2a7effca59cdc695b4be50389807309cf6688689). |
| Data de resolução | 22/12/2026. |
| Status | Resolvido. |
| Prevenção sugerida | Conferir a branch de destino das PRs e acompanhar a integração definitiva na `main`. |

Não há registro de horário inicial do impedimento da FT-31; portanto, não é possível calcular o tempo decorrido até a resolução.

## 6. Burndown por integração no GitHub

Este burndown complementar utiliza os pontos de integração das PRs na `main`, considerando a baseline original de 14 itens / 50 SP. A linha real representa o saldo de Story Points ainda não integrados; a linha ideal distribui linearmente o escopo ao longo do período.

| Data | SP restantes ideais | SP restantes reais |
| --- | ---: | ---: |
| 15/12 | 50,0 | 50 |
| 17/12 | 35,7 | 39 |
| 19/12 | 21,4 | 31 |
| 21/12 | 7,1 | 5 |
| 22/12 | 0,0 | 0 |

```mermaid
xychart-beta
    title "Burndown da Sprint 5 — GitHub"
    x-axis "Data" ["15/12", "17/12", "19/12", "21/12", "22/12"]
    y-axis "SP restantes" 0 --> 50
    line [50, 35.7, 21.4, 7.1, 0]
    line [50, 39, 31, 5, 0]
```

*Legenda: primeira linha — ideal; segunda linha — progresso real.*

O burndown da Sprint 5 foi elaborado com base nas datas de integração das Pull Requests à branch principal do GitHub, considerando os 14 itens originalmente planejados, totalizando 50 Story Points. Cada item foi contabilizado uma única vez, conforme sua primeira integração à branch principal, evitando duplicidade de pontuação decorrente de Pull Requests complementares.

Durante a sprint, observou-se uma evolução inicialmente abaixo do ritmo ideal, seguida por uma aceleração das integrações na segunda metade do período. Entre os dias 20 e 21 de dezembro, foram integrados 26 Story Points, correspondentes a 52% do escopo planejado.

Em 21/12, a equipe alcançou 90% de integração, superando a projeção ideal para aquele momento. A sprint foi encerrada com 100% dos Story Points planejados integrados, além da resolução de cinco bugs adicionais, que permaneceram fora da pontuação original.

Como oportunidade de melhoria para a Sprint 6, recomenda-se antecipar a abertura das Pull Requests, distribuir as revisões ao longo da sprint e acompanhar continuamente as integrações, reduzindo a concentração de entregas nos últimos dias e ampliando o tempo disponível para testes de regressão.

## 7. Critérios de leitura e limitações

- O burndown do Jira, apresentado anteriormente, permanece como visão baseada nas datas de resolução das issues.
- O burndown do GitHub é uma visão complementar baseada nos pontos de integração à `main`.
- Os 45/50 SP correspondem ao corte da Review; os 50/50 SP correspondem ao fechamento após a PR #111.
- A velocity permanece em 50 SP; não foi recalculada após o merge.
- Os bugs FT-138 a FT-142 foram tratados fora da baseline original.
- A correção da FT-31 foi integrada após a demonstração da Review.
- O aceite das entregas na Review foi confirmado sem ressalvas.

## 8. Referências

- [Ata da Planning 5](ata-planning-sprint-5.md)
- [Ata da Review 5](ata-review-sprint-5.md)
- [Ata da Retrospective 5](ata-retrospectiva-sprint-5.md)
- [Board do Jira](https://feneme.atlassian.net/jira/software/projects/FT/boards/1)
- [Repositório GitHub](https://github.com/moon-byme/feneme-tech)

---
**Feneme — Release 3 · Sprint 5.**

## Conciliação da FT-31

A [conferência da DoD](dod-sprint-5-conferencia.md) registra a sequência de integração: 45/50 SP no corte da Review e 50/50 SP após a PR #111, sem alterar a velocity.
