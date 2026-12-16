# Fechamento quantitativo da Sprint 4 — R3

> **Nota de atualização — 10/12/2026:** este documento preserva o corte histórico de 09/12. A integração da FT-121 foi comprovada pela PR #79; os 15 itens / 46 SP do baseline estão concluídos no Jira no corte atual. Consulte a [avaliação atualizada](avaliacao-review-s4.md), as [métricas do GitHub](metricas-github-sprint-4.md), o [aceite individual das US](aceite-po-sprint-4.md) e a [priorização do PO](backlog-po-review.md). As atas estão sendo registradas pelo SM; as fontes oficiais de DoD, qualidade, riscos e testes serão atualizadas diretamente pela PO. Os resultados históricos abaixo não foram reescritos.


**Corte da consulta:** 09/12/2026, 19h43 (America/Sao_Paulo).  
**Período planejado:** 01 a 10/12/2026.  
**Fonte primária:** Jira FT, Sprint 4, Story Points e histórico de transições de status.  
**Evidência técnica:** GitHub moon-byme/feneme-tech, PRs e branches de destino indicadas abaixo.

> Corte provisório de 09/12, não o fechamento final de 10/12. Os valores separam status Jira, integração em main e DoD/aceite. PR integrada a uma branch de feature não é contada como integração na main.

## 1. Baseline, alterações e resultado no corte

| Medida | Issues | SP | Critério |
|---|---:|---:|---|
| Baseline da Planning 4 | 15 | 46 | 15 itens originalmente atribuídos à S4 |
| Concluído por status Jira | 12 | 41 | Status Concluído/Done no corte de 09/12 |
| Não concluído no corte | 3 | 5 | FT-82 (1 SP), FT-125 (2 SP), FT-126 (2 SP) |
| Trabalho adicional sem SP no baseline | 2 | Não estimado | FT-128 e FT-129, bugs adicionados durante a S4 |
| Integração comprovada em main | — | 38 | Exclui FT-121 (3 SP): PR #69 teve destino feature/ft-118-rotas-automaticas |
| DoD integral / aceite formal de PO | — | Não apurado | Exige consolidação FT-124 e decisões por issue; não inferir de Done ou merge |

**Percentuais:** 41/46 = 89,1% do baseline por status Jira; 38/46 = 82,6% com integração técnica comprovada em main. Não são percentuais de DoD nem de aceite funcional.

## 2. Burndown reconstruído a partir do Jira

Uma issue reduz o saldo apenas quando estava em Done ao final do dia local. Reaberturas antes do fim do mesmo dia são respeitadas. Saldo inicial: 46 SP.

| Data local | Evento de conclusão considerado | SP concluídos no dia | SP restantes |
|---|---|---:|---:|
| 01/12 | FT-96 (2), FT-115 (2) | 4 | 42 |
| 02/12 | FT-37 (5), FT-116 (1) | 6 | 36 |
| 03/12 | FT-68 (2), FT-117 (5) | 7 | 29 |
| 04/12 | FT-118 (8) | 8 | 21 |
| 05/12 | Sem nova transição para Done | 0 | 21 |
| 06/12 | FT-121 (3); FT-67 foi reaberta para revisão antes do fim do dia | 3 | 18 |
| 07/12 | FT-67 (2) | 2 | 16 |
| 08/12 | FT-33 (3), FT-119 (3), FT-120 (5) | 11 | 5 |
| 09/12 | FT-82 passou a Em andamento; sem conclusão de baseline | 0 | 5 |

~~~mermaid
xychart-beta
    title "Burndown reconstruído — Sprint 4 (SP restantes)"
    x-axis ["01/12","02/12","03/12","04/12","05/12","06/12","07/12","08/12","09/12"]
    y-axis "SP restantes" 0 --> 46
    line [42,36,29,21,21,18,16,5,5]
~~~

**Método e ressalvas:** reconstrução do histórico Jira das 15 issues do baseline e seus Story Points. Não é captura do gráfico nativo do relatório Jira. Para a evidência oficial solicitada pelo PO, anexar também o relatório Burndown nativo do board 1 no corte final. O histórico Jira não registra um ponto diário nos dias sem transição de status.

## 3. Velocity e critério de conclusão

| Critério | Resultado | Leitura |
|---|---:|---|
| Issues em Done no Jira | 41 SP | Velocity por status, com ressalva |
| Entregas com integração comprovada em main | 38 SP | Indicador técnico complementar |
| Itens com DoD integral conferida e aceite PO documentado | Não apurado | Não publicar número até fechar a matriz FT-124 |

A diferença de 3 SP é FT-121. A issue está Done no Jira, mas a PR #69 foi mergeada em uma branch de feature. A comparação GitHub entre main e o merge commit da PR #69 indica histórico divergente e dois commits à frente da main; os arquivos específicos de confiabilidade da PR #69 não estão integrados à main no corte. Portanto, os 3 SP não entram na medida de integração principal até haver PR para main ou evidência de outra integração válida.

## 4. Tabela de origem — baseline de 15 itens

| Issue | SP | PR / evidência GitHub | SHA da PR | SHA de integração em main | Data local | QA | Aceite PO | DoD |
|---|---:|---|---|---|---|---|---|---|
| FT-115 | 2 | [#48](https://github.com/moon-byme/feneme-tech/pull/48) (FT-110/115) | 9e71bf7 | 21e5c446 | 25/11 20:03 (antes da S4; issue reaberta e concluída em 01/12) | PR registra revisão QA marcada; evidência do console Google é limitada | Não localizado como aceite explícito | Conferir FT-124 |
| FT-116 | 1 | Sem PR dedicada identificada | — | — | — | Evidências/decisão em Jira; sem PR própria identificada | Não localizado | Conferir FT-124 |
| FT-117 | 5 | [#73](https://github.com/moon-byme/feneme-tech/pull/73) | 5a8016d | 10bb9e57 | 03/12 21:13 | PR registra checklist QA aprovado e testes/build | Não localizado | Conferir FT-124 |
| FT-118 | 8 | [#68](https://github.com/moon-byme/feneme-tech/pull/68) | cffc601 | 5fb80e42 | 01/12 21:32 | PR registra implementação e testes; conferir parecer QA | Não localizado | Conferir FT-124 |
| FT-121 | 3 | [#69](https://github.com/moon-byme/feneme-tech/pull/69) | e2ad5f8 | 07f4addd (merge na branch feature, não main) | 01/12 21:38 na feature | PR registra checklist QA aprovado | Jira Done; aceite PO explícito não localizado | Integração main não comprovada |
| FT-120 | 5 | [#76](https://github.com/moon-byme/feneme-tech/pull/76) | 348e2ee | 4921b4c6 | 08/12 19:54 | PR registra verificação e checklist QA | Não localizado | Conferir FT-124 |
| FT-119 | 3 | [#71](https://github.com/moon-byme/feneme-tech/pull/71) e [#78](https://github.com/moon-byme/feneme-tech/pull/78) | 3b51979; 8a4df9c | 31558184 | 08/12 21:07 | QA marcou FT-119 como concluída no Jira em 08/12 | Não localizado | Jira Done; conferir matriz |
| FT-125 | 2 | Sem PR identificada | — | — | — | Responsável QA; issue em Pronto para a sprint | Pendente | Pendente |
| FT-33 | 3 | [#70](https://github.com/moon-byme/feneme-tech/pull/70) | f8ea23c | d276a760 | 08/12 18:20 | PR registra 28 cenários sintéticos e revisão/aceite QA | Não localizado | Conferir FT-124 |
| FT-67 | 2 | [#75](https://github.com/moon-byme/feneme-tech/pull/75) (medição R08) | 94c0f24 | 491a0953 | 07/12 13:28 | Medição 4/5; meta ≥4/5 atingida | Não localizado | Conferir FT-124 e reavaliação |
| FT-126 | 2 | [#66](https://github.com/moon-byme/feneme-tech/pull/66) (análise inicial R1/R2) | 788d15d | 2815ed62 | 08/12 18:09 | Falta revisão final dos artefatos S4 | Pendente | Em andamento |
| FT-37 | 5 | [#65](https://github.com/moon-byme/feneme-tech/pull/65) + [#72](https://github.com/moon-byme/feneme-tech/pull/72) | ed594f3; 53d96f7 | d25bdb7b; 258e9e18 | 02/12 13:48; evidência 22:06 | 10/10 cenários 360×800; CI main run 46928840708 verde | Não localizado | Conferir matriz |
| FT-68 | 2 | [#65](https://github.com/moon-byme/feneme-tech/pull/65) + [#72](https://github.com/moon-byme/feneme-tech/pull/72) | ed594f3; 53d96f7 | d25bdb7b; 258e9e18 | 02/12 13:48; evidência 22:06 | 10/10 cenários 360×800; CI main run 46928840708 verde | Não localizado | Conferir matriz |
| FT-82 | 1 | Sem PR identificada | — | — | — | QA; passou para Em andamento em 09/12 19:34 | Pendente | Pendente |
| FT-96 | 2 | [#67](https://github.com/moon-byme/feneme-tech/pull/67) | 3d9e8e8 | d7ec1a90 | 01/12 20:44 | PR/CI e checklist a conferir | Não localizado | Conferir FT-124 |

Horários convertidos de UTC para America/Sao_Paulo. SHA da PR é o commit de cabeça revisado; SHA de integração é o merge commit na branch indicada. Para FT-121, a data refere-se à branch feature, não à main. “Não localizado” significa ausência de evidência explícita na consulta, não rejeição presumida.

## 5. Trabalho adicional fora do baseline

| Issue | SP no Jira | PR | Integração main | Observação |
|---|---:|---|---|---|
| FT-128 | Sem estimativa | [#74](https://github.com/moon-byme/feneme-tech/pull/74) | 0d8d38b5 — 04/12 20:49 | Bug adicional concluído; não somar aos 46 SP |
| FT-129 | Sem estimativa | [#77](https://github.com/moon-byme/feneme-tech/pull/77) | af50e61d — 08/12 20:09 | Bug adicional concluído; não somar aos 46 SP |

## 6. Próxima atualização

No corte final de 10/12: atualizar FT-82/125/126; confirmar integração main da FT-121; anexar Burndown/Velocity nativos do Jira Reports; preencher QA, aceite PO e DoD com pareceres efetivos; registrar carryovers e bugs adicionais separadamente.

**Fontes:** Jira FT Sprint 4 (issues, SP e histórico de status); PRs #48, #65–#78; comparação GitHub main...07f4addd para PR #69; preparação PO/DevOps S4; CI main run 46928840708.
