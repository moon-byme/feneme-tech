# Revisão de riscos — Sprint 4 / Release 3

> **Nota de atualização — 10/12/2026:** este documento preserva o corte histórico de 09/12. A integração da FT-121 foi comprovada pela PR #79; os 15 itens / 46 SP do baseline estão concluídos no Jira no corte atual. Consulte a [avaliação atualizada](avaliacao-review-s4.md), as [métricas do GitHub](metricas-github-sprint-4.md), o [aceite individual das US](aceite-po-sprint-4.md) e a [priorização do PO](backlog-po-review.md). As atas estão sendo registradas pelo SM; as fontes oficiais de DoD, qualidade, riscos e testes serão atualizadas diretamente pela PO. Os resultados históricos abaixo não foram reescritos.


**Data do corte:** 09/12/2026. **SM:** José Araújo Agra Neto. **Apoio:** João Paulo de Araujo (QA) e Lethycia Zenaide Queiroz Melo (PO/DevOps). **Registro central:** [FT-8](https://feneme.atlassian.net/browse/FT-8).

Esta revisão reconcilia evidências localizadas e identifica decisões que dependem de ratificação. Não altera scores históricos por inferência.

## Riscos prioritários

| Risco | Registro/evidência | Situação e decisão necessária |
|---|---|---|
| R07 — FT-66 | Divergência histórica: planilha P3/S4 = 12; Jira P2/S3 = 12 | Não resolver unilateralmente. PO/equipe confirmam P/S vigente; manter ambos os registros históricos visíveis até decisão. |
| R08 — FT-67 | Medição em 04/12: 4/5 participantes concluíram corretamente, sem ajuda e em até 3 minutos (80%); meta ≥4/5 atingida. Ficha na [PR #75](https://github.com/moon-byme/feneme-tech/pull/75), merge em main 07/12. | Apresentar medição à equipe e registrar reavaliação. Score residual não alterado sem decisão explícita. |
| R09 — FT-68 | 10/10 cenários em 360×800; sem rolagem horizontal ou controles ocultos; inspeção exploratória sem defeitos. Evidências [PR #65](https://github.com/moon-byme/feneme-tech/pull/65), [PR #72](https://github.com/moon-byme/feneme-tech/pull/72) e [CI main #46928840708](https://github.com/moon-byme/feneme-tech/actions/runs/46928840708). | Residual indicado pelo PO: P4/S3 = 6. Preservar inicial P3/S3 = 9. Conferir mesmo residual no FT-8 e na planilha oficial. |
| R10 — FT-116 / FT-121 | PR #69 implementou tratamento específico, mas base de destino foi feature/ft-118-rotas-automaticas, não main. Comparação main...07f4addd mostra histórico divergente e dois commits à frente; arquivos específicos de confiabilidade não estão na main no corte. | Manter residual 12 (P3/S4), conforme PO. Vincular PR #69, mas não declarar integração principal. Confirmar com João/Lethycia uma PR para main ou outra evidência válida. Preservar limitações Google: dependência externa, projeto sem faturamento ativo na última reavaliação, disponibilidade/cota sujeitas ao provedor; testes sintéticos não são chamadas reais. |

## Demais riscos — fotografia anterior preservada

| Risco | Residual/estado documentado em 26/11 | Encaminhamento |
|---|---|---|
| R01 / FT-60 | P4/S5 = 10, tratado no escopo atual | Regressão por release |
| R02 / FT-61 | P4/S5 = 10, mantido | FT-98/FT-99 conforme backlog futuro |
| R03 / FT-62 | P4/S4 = 8, mantido para escopo testado | Revalidar com novos fluxos |
| R04 / FT-63 | Pendente; sem residual aprovado | S5: FT-118/FT-57 e driver FT-31 |
| R05 / FT-64 | P4/S4 = 8, tratado na R2 | Regressão por release |
| R06 / FT-65 | P4/S4 = 8, mantido para fluxos atuais | Verificar novas rotas quando aplicável |

Riscos complementares 33–35 (limites térmicos sem fonte primária; menos de três rotas; atraso da nova linha) continuam monitorados conforme FT-8, sem criar scores novos nesta revisão.

## Registro na planilha

A cópia de trabalho Feneme_Analise_de_Riscos_R10_S4_revisao_2026-12-09.xlsx mantém as três abas originais (Orientações, Riscos, Exemplo) e preserva valores iniciais. Na linha R08 acrescenta medição 4/5 e deixa explícito que reavaliação residual depende da equipe. Na linha R09 mantém residual P4/S3 = 6 e avaliação inicial P3/S3 = 9.

A cópia não substitui planilha oficial/registro central. Atualizar fonte oficial após conferência com João e Lethycia; R07 aguarda decisão e R10 mantém residual 12.

## Decisões e responsáveis

| Encaminhamento | Responsável | Prazo |
|---|---|---|
| Confirmar P/S vigente R07 sem apagar histórico | Lethycia (PO), com João (QA) e José (SM) | Review/fechamento S4 |
| Ratificar reavaliação residual R08 após medição 4/5 | Equipe; PO conduz, QA apresenta evidência | Review S4 |
| Reconciliar R09 P4/S3=6 no central e planilha oficial | José (SM), João (QA) e Lethycia (PO) | Fechamento S4 |
| Confirmar integração main FT-121 e manter R10=12 até decisão fundamentada | Lethycia/DevOps e João/QA; José acompanha | Antes de declarar integração |
| Conferir R01–R06 e riscos complementares | José (SM), com QA/PO | Retrospectiva S4 |

**Fontes:** comentários FT-8 (26/11 e 02/12); PRs #65, #69, #72, #75; Jira FT-66, FT-67, FT-68, FT-116 e FT-121; comparação GitHub main...07f4addd.

## Atualização da Sprint 5 — R07 / FT-66

**Data:** 20/12/2026 · **Responsável pelo registro:** Lethycia Zenaide Queiroz Melo (PO/DevOps).

A PR #93 forneceu a evidência técnica que faltava para a reavaliação: a suíte Q-11 passou com **20/20 casos automatizados corretos (100%)** no [CI de push #816](https://github.com/moon-byme/feneme-tech/actions/runs/50694912654) e no [CI de pull request #817](https://github.com/moon-byme/feneme-tech/actions/runs/50694916923). O conjunto verifica indicadores, destaque, limite, fonte, avisos e casos de empate/limite/previsão ausente.

O residual permanece **P3/S4 = 12**, sem alteração da severidade e sem apagar a divergência histórica do Jira (**P2/S3 = 12**). A implementação e a medição automatizada mitigam o risco, mas a validação independente de QA e a conferência de usabilidade ainda são condições para o aceite. Não há encerramento unilateral do R07 nesta atualização.

