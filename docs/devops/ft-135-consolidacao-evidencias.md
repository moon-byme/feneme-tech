# FT-135 — Consolidação de evidências de integração e publicação

**Tarefa:** [FT-135](https://feneme.atlassian.net/browse/FT-135)

**Escopo:** conferência documental das Releases 1 e 2, sem reescrever os registros históricos.

**Conferência deste documento:** 20/12/2026.

## Fontes de referência

| Evidência | Registro |
| --- | --- |
| Modelo oficial de Pull Request | [FT-51](https://feneme.atlassian.net/browse/FT-51) · [`PULL_REQUEST_TEMPLATE.md`](../../.github/PULL_REQUEST_TEMPLATE.md) |
| Guia DevOps unificado | [FT-85](https://feneme.atlassian.net/browse/FT-85) · anexo `FENEME_GUIA_DEVOPS_UNIFICADO.md` mantido na issue |
| Fluxo de contribuição e branches | [`CONTRIBUTING.md`](../../CONTRIBUTING.md) · [`docs/modelos/README.md`](../modelos/README.md) |
| Ambiente, variáveis e execução local | [`README_IMPLEMENTACAO_SPRINT1.md`](../../README_IMPLEMENTACAO_SPRINT1.md) |
| Homologação e rollback | [`docs/devops/homologacao.md`](homologacao.md) |
| Pipeline da R1 | [`relatorio-pipeline.md` da R1](../releases/release-1/relatorio-pipeline.md) |
| Pipeline da R2 | [`relatorio-pipeline.md` da R2](../releases/release-2/relatorio-pipeline.md) · [CI #449](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567) |
| Publicação da R2 | [Release `v2.0.0`](https://github.com/moon-byme/feneme-tech/releases/tag/v2.0.0) · [FT-92](https://feneme.atlassian.net/browse/FT-92) |
| Homologação da R2 | [FT-110](https://feneme.atlassian.net/browse/FT-110) · [CI #351](https://github.com/moon-byme/feneme-tech/actions/runs/45738722270) |

## Conferência dos critérios

| Critério da FT-135 | Resultado conferido | Evidência e limite |
| --- | --- | --- |
| Estrutura, modelos e ambiente documentados | Atendido documentalmente | Os links oficiais estão reunidos acima. A existência do guia não substitui a conferência de cada segredo no ambiente. |
| Relatório do pipeline atualizado até a publicação da R2 | Atendido com rastreabilidade | O relatório da R2 mantém o histórico até o CI #375 e registra o complemento; o levantamento de fechamento até o [CI #449](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567) e o commit publicado está vinculado na [FT-135](https://feneme.atlassian.net/browse/FT-135). |
| Q-09 reconciliada | Parcial; manter separado até confirmação de QA | A estabilidade da `main` até a publicação foi registrada como **49/51 = 96,1%** no recorte de DevOps. O relatório de QA cita **22/22** como resultado da planilha, mas as fontes consultadas não identificam o universo nem a definição exata desse indicador. Não tratar esse valor como taxa do pipeline até QA confirmar sua origem. |
| Q-08 reconciliada | Atendido com ressalva de versão | A R1 registra **84%** medidos retrospectivamente na tag `v1.0.0`; a conferência comparável em `main` no fim da R2 registra **88%**. São medições de commits, datas e universos identificados, não uma única série contínua. |
| Tags, CI, homologação e publicação vinculados | Atendido | A R1 aponta `v1.0.0`; a R2 aponta `v2.0.0`, o CI de publicação e o health check do Render. O health check deve ser comparado ao SHA do run correspondente, conforme o procedimento de [`homologacao.md`](homologacao.md). |
| Falhas e recuperação consolidadas | Atendido no relatório da R2 | A seção de falhas do relatório lista causa, correção, intervalo e recuperação; as falhas de deploy da R2 estão separadas de regressões de código e a recuperação foi confirmada pelo CI #351. |

## Q-08 e Q-09 sem mistura de métricas

As duas métricas possuem fontes e significados diferentes:

- **Q-08** mede cobertura de linhas elegíveis. A medição de 84% foi feita retrospectivamente na tag `v1.0.0`, e a comparação de 88% foi feita em `main` no fim da R2. O relatório de qualidade da R1 informa ferramenta, módulos, linhas e data.
- **Q-09** mede estabilidade do pipeline em um universo de execuções. O recorte de DevOps até a publicação registra 49 sucessos em 51 execuções da `main` (96,1%). O relatório de QA cita `22/22` conforme a planilha, mas não informa nas fontes consultadas o universo ou a definição desse denominador; o significado exato aguarda confirmação de QA.

Não é correto somar, substituir ou comparar diretamente 84%/88% com 49/51 ou 22/22. As medições de cobertura e do pipeline têm versão, universo e fonte registrados; o `22/22` continua separado até que QA esclareça sua origem e definição.

## Incidentes e recuperação

O [relatório do pipeline da R2](../releases/release-2/relatorio-pipeline.md) é a fonte operacional para os incidentes: descreve as falhas por run, branch, job, causa, correção e tempo de recuperação. O documento também registra que nenhuma falha funcional chegou à `main` no recorte principal e que as falhas de deploy foram recuperadas antes do fechamento da homologação.

Quando uma nova falha ocorrer, registrar no mesmo formato: run, horário em BRT ou UTC, job, causa confirmada, commit/PR da correção, primeiro run verde e eventual limitação de medição. Não inferir tempo de correção apenas pelo número do run.

## Limitações preservadas

- Esta consolidação é documental; não declara uma nova aprovação de QA, aceite do PO ou fechamento da FT-135.
- A reconciliação de Q-09 com QA permanece parcial enquanto não houver confirmação do significado e do universo do `22/22` citado no relatório de QA.
- A conferência de cobertura depende das medições identificadas; a automação recorrente da Q-08 permanece planejada para a FT-127 na Sprint 6/Release 4.
- A homologação gratuita do Render pode hibernar; por isso o health check deve ser repetido no momento da demonstração e sempre comparado ao SHA esperado.

## Validação PO/DevOps da PR #93 — 20/12/2026

Esta atualização confere a aplicação do procedimento à PR [#93](https://github.com/moon-byme/feneme-tech/pull/93), sem reescrever os históricos das Releases 1 e 2. O head `7d2e4ebd143aae585d91e432c306c3fd330fa8c8` passou nos workflows [#816](https://github.com/moon-byme/feneme-tech/actions/runs/50694912654) e [#817](https://github.com/moon-byme/feneme-tech/actions/runs/50694916923). O template oficial, os links de CI e os limites de cada evidência permanecem rastreáveis na PR.

**Resultado:** validação documental de PO/DevOps concluída para esta revisão. O registro não equivale à aprovação de QA nem ao fechamento automático da tarefa; a revisão independente deve confirmar os testes, a usabilidade e a decisão de aceite.
