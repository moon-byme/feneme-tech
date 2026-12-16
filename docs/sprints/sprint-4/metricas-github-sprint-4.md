# Métricas da Sprint 4 a partir do GitHub

**Corte:** 10/12/2026, 07h30 BRT. **Período observado:** início real da S4 em 01/12, 11h18 BRT, até este corte. **Main:** `05acd84541a340cacc4e7bfbc922ca07abe07726`. A sprint ainda estava ativa. Fonte reproduzível: [JSON de evidências](fontes-metricas-github.json).

## Indicadores e universos

| Indicador | Resultado no corte | Universo e interpretação |
| --- | ---: | --- |
| Baseline S4 por status Jira | 15/15 itens; 46/46 SP (100%) | Não altera os status nem equivale a verificação completa da DoD |
| Escopo atual por status Jira | 17/17 itens; 48/48 SP | Baseline mais FT-128/129, atualmente 1 SP cada; estimativas dos bugs adicionadas em 10/12 |
| Velocity operacional de integração GitHub | **39 SP / 11 itens** | Subconjunto do baseline com entrega verificável em main; datas/SHAs/PRs do GitHub e pesos do Jira |
| Bugs adicionais integrados | 2 itens, hoje 2 SP | #74 e #77; fora do baseline e da curva de 39 SP; não retroagir os pontos para as datas dos merges |
| PRs integradas na main no período | **18** | #64–#82, excluída #69, cuja base era uma branch feature |
| Revisão independente pré-merge no commit final | **18/18 = 100%** | Pelo menos uma aprovação por outro autor, no head SHA final, anterior ao merge; revisões dismissadas não contam |
| CI de push na main no período | **18/18 = 100%** | Execuções concluídas com success; não inclui CI de branches, PRs, workflow_dispatch ou ciclos anteriores |
| CI/deploy da main atual | Aprovado | [CI #642](https://github.com/moon-byme/feneme-tech/actions/runs/48439441616): backend, frontend, E2E, scan e disparo/espera do deploy com success |
| Velocity formal por DoD | Não calculada | Depende da conferência da DoD e dos eventos reais; não converter Done ou merge em aceite docente |

Os **7 SP fora da série GitHub** são FT-115 (2, configuração Google), FT-116 (1, risco/planilha), FT-125 (2, plano oficial no Google Doc) e FT-126 (2, análise inicial em #66 e acompanhamento final ainda na #83). Permanecem contabilizados nos **46 SP do Jira**. A exclusão é metodológica para a curva de integração, sem questionar sua conclusão no Jira. Não apresentar 39 como “velocity total da S4” sem esse recorte.

## Burndown de integração

![Burndown de integração GitHub, baseline de 39 SP](burndown-integracao-github.svg)

A curva baixa uma issue apenas uma vez, quando o escopo verificado está integrado à main. Usa o último PR necessário para esse escopo: FT-118 e FT-121 usam #79; a #68 não comprovava o isolamento da #69 na main nem o alinhamento final das regras. FT-37/68 usam #72, que publicou a evidência mobile. Uma PR pode atender duas issues; seus SP pertencem às issues e não são somados por PR.

| Data BRT | SP integrados acumulados | SP restantes |
| --- | ---: | ---: |
| 01/12 | 2 | 37 |
| 02/12 | 9 | 30 |
| 03/12 | 14 | 25 |
| 04/12 | 14 | 25 |
| 05/12 | 14 | 25 |
| 06/12 | 14 | 25 |
| 07/12 | 16 | 23 |
| 08/12 | 27 | 12 |
| 09/12 | 39 | 0 |
| 10/12 | 39 | 0 |

A linha ideal é só uma referência linear entre 39 SP no início e zero no fim; não representa previsão de capacidade ou obrigação diária. O dia 10 está parcial no corte. A curva mede integração, não progresso diário de esforço e não reproduz o gráfico nativo do Jira. O período de 04 a 06/12 sem queda mostra ausência de integração contabilizável nesse recorte, não ausência de trabalho.

## Velocity de integração

![Velocity operacional GitHub, 39 SP no recorte verificável](velocity-integracao-github.svg)

São **39 SP integrados no recorte**, sendo 18 SP das três US funcionais FT-117/118/120. Os demais 21 SP são tarefas/drivers desse subconjunto. Não comparar diretamente 39 com 64/36/48 SP históricos por status: os universos diferem. Não somar as execuções E2E como casos distintos, pois as tags se sobrepõem.

## Origem de cada entrega

| Issue | SP | PR usada no corte | Merge em main (BRT) | SHA de integração |
| --- | ---: | --- | --- | --- |
| [FT-33](https://feneme.atlassian.net/browse/FT-33) | 3 | [#70](https://github.com/moon-byme/feneme-tech/pull/70) | 08/12 18:20 | `d276a760aaab` |
| [FT-37](https://feneme.atlassian.net/browse/FT-37) | 5 | [#72](https://github.com/moon-byme/feneme-tech/pull/72) | 02/12 22:06 | `258e9e18b7a0` |
| [FT-67](https://feneme.atlassian.net/browse/FT-67) | 2 | [#75](https://github.com/moon-byme/feneme-tech/pull/75) | 07/12 13:28 | `491a0953d1d0` |
| [FT-68](https://feneme.atlassian.net/browse/FT-68) | 2 | [#72](https://github.com/moon-byme/feneme-tech/pull/72) | 02/12 22:06 | `258e9e18b7a0` |
| [FT-82](https://feneme.atlassian.net/browse/FT-82) | 1 | [#81](https://github.com/moon-byme/feneme-tech/pull/81) | 09/12 19:55 | `3a95ac496d51` |
| [FT-96](https://feneme.atlassian.net/browse/FT-96) | 2 | [#67](https://github.com/moon-byme/feneme-tech/pull/67) | 01/12 20:44 | `d7ec1a907863` |
| [FT-117](https://feneme.atlassian.net/browse/FT-117) | 5 | [#73](https://github.com/moon-byme/feneme-tech/pull/73) | 03/12 21:13 | `10bb9e5791ac` |
| [FT-118](https://feneme.atlassian.net/browse/FT-118) | 8 | [#79](https://github.com/moon-byme/feneme-tech/pull/79) | 09/12 20:06 | `650086cd4af5` |
| [FT-119](https://feneme.atlassian.net/browse/FT-119) | 3 | [#78](https://github.com/moon-byme/feneme-tech/pull/78) | 08/12 21:07 | `31558184f31d` |
| [FT-120](https://feneme.atlassian.net/browse/FT-120) | 5 | [#76](https://github.com/moon-byme/feneme-tech/pull/76) | 08/12 19:54 | `4921b4c62261` |
| [FT-121](https://feneme.atlassian.net/browse/FT-121) | 3 | [#79](https://github.com/moon-byme/feneme-tech/pull/79) | 09/12 20:06 | `650086cd4af5` |

## Verificação e atualização

As 18 revisões foram confrontadas com autor, head SHA e horário de merge. As 18 execuções de push foram filtradas por main e início real da sprint; o run #642 teve as etapas de disparo e espera do deploy aprovadas, sem skip. As fontes ficam no JSON com PRs, datas, SHAs, revisões e runs para repetir os cálculos.

Após os merges documentais #83/#84 e eventual alteração da main, atualizar o corte e o CI final. A PO manterá diretamente DoD, Plano de Qualidade, Análise de Riscos e Plano de Teste; este relatório não edita essas fontes.
