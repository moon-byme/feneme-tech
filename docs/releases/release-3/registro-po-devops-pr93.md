# Registro de PO/DevOps — PR #93

**Data:** 20/12/2026 · **Responsável:** Lethycia Zenaide Queiroz Melo (PO/DevOps) · **Release:** R3.

Este registro fecha as verificações que pertencem a PO/DevOps para a revisão da PR #93. Ele não substitui a revisão independente de QA nem marca o checklist do revisor.

## Base e validação técnica

- PR: [#93](https://github.com/moon-byme/feneme-tech/pull/93), branch `codex/ft-57-fix-ci` → `main`.
- Head validado: `7d2e4ebd143aae585d91e432c306c3fd330fa8c8`.
- Base atualizada: `behind_by = 0` na comparação com `main`.
- CI do head: [push run #816](https://github.com/moon-byme/feneme-tech/actions/runs/50694912654) e [pull_request run #817](https://github.com/moon-byme/feneme-tech/actions/runs/50694916923), ambos verdes em backend, frontend, segurança e E2E.
- A regra de `max_overlap` da FT-118 permanece em `0.60`; não foi alterada nesta PR.

## FT-66 / R07 — medição 20/20

A suíte Q-11 da [PR #97](https://github.com/moon-byme/feneme-tech/pull/97) (FT-79) registrou **20/20 casos automatizados corretos (100%)**, não como vinte execuções manuais. O universo está definido em [`test_q11_consistencia_termica.py`](https://github.com/moon-byme/feneme-tech/blob/main/backend/routing/test_q11_consistencia_termica.py): 20 casos únicos, com indicadores, destaque, limite, fonte, aviso de transparência e aviso de comparação conferidos em cada caso.

O conjunto inclui limite inclusivo, empate técnico, diferenças de 0,49 e 0,50 °C·h, média, duração, limite decimal, saída fora da hora cheia, previsão ausente, previsão curta, indisponibilidade do provedor e dados faltantes. Os dois runs acima validaram a PR #93 sem executar o cenário Cypress @Q-11. A API e o Cypress também conferem a fonte do limite, a fonte separada da previsão, as unidades e o critério completo de desempate.

**Limitação:** os 20 casos são parametrizados/simulados. QA ainda deve fazer a conferência independente e a validação funcional/manual da tela antes de transformar a medida em aceite de QA.

## FT-8 / R07 — reavaliação do risco residual

O tratamento técnico reduziu a incerteza de implementação: a suíte 20/20 passou e a interface explicita unidades, limite, fonte, previsão ambiental e regra de escolha. A reavaliação **não encerra o risco** porque ainda falta a conferência independente de QA e a validação de usabilidade.

Para este registro, mantenho o residual conservador **P3/S4 = 12**, já proposto na revisão de riscos, sem apagar a divergência histórica com o Jira (**P2/S3 = 12**). A severidade permanece 4 porque uma interpretação incorreta ainda pode levar o Gestor a uma decisão errada. O risco fica aberto, condicionado à revisão de QA e à repetição da suíte no CI.

## FT-135 — validação documental

A consolidação documental foi conferida: template oficial, fluxo de branches, ambiente, relatórios de pipeline, tags/releases, homologação e registro de incidentes estão vinculados em [`ft-135-consolidacao-evidencias.md`](../../devops/ft-135-consolidacao-evidencias.md). A PR #93 mantém os universos de métricas separados e registra os links do CI do head atual.

**Resultado PO/DevOps:** validação documental registrada em 20/12/2026. Isso não declara nova aprovação de QA, não substitui a planilha/registro oficial quando aplicável e não transforma a FT-135 em aceite independente de outro papel.

## Encaminhamento para QA

QA deve registrar a própria conclusão na PR/Jira, após:

1. revisar o diff e confirmar que a regra `max_overlap` da FT-118 não mudou;
2. executar ou inspecionar a suíte Q-11 e confirmar os 20 casos, inclusive os limites de 0,49/0,50 °C·h, empate, menor média e previsão ausente;
3. validar manualmente a tela: fonte do limite, fonte da previsão, aviso de temperatura ambiental, unidades, destaque e texto de “Como interpretar”. Para FT-35, executar o teste guiado com 5 participantes e registrar se pelo menos 4 explicam corretamente o motivo do destaque em até 60 segundos;
4. conferir que `service.py` mantém a docstring antes da atribuição de `limit_c` e que o CI do head continua verde;
5. registrar a reavaliação do residual do R07/FT-66 na FT-8 e a decisão de aceite/rejeição, sem marcar um aceite retroativo;
6. marcar o checklist de revisor da PR somente depois de registrar evidência e decisão.

Até esse registro independente, a PR pode estar tecnicamente verde e com a validação PO/DevOps concluída, mas o aceite de QA continua pendente.
