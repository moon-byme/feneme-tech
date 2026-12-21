# Verificações planejadas para a Sprint 5

**Período:** 15 a 22/12/2026. **Release:** 3. **Responsável pelos itens abaixo:** Lethycia Zenaide Queiroz Melo.

| Item | SP | Pré-requisitos para a verificação integral |
| --- | ---: | --- |
| [FT-31](https://feneme.atlassian.net/browse/FT-31) — Resultados determinísticos | 5 | Seleção de rotas FT-118 e comparação térmica FT-57 disponíveis |
| [FT-63](https://feneme.atlassian.net/browse/FT-63) — Regras e risco R04 | 2 | Seleção FT-118 e cálculo FT-57, com rastreabilidade de qualidade em FT-79 |

Os dois itens estão atribuídos à FT Sprint 5 no Jira. Manter responsáveis, estimativas e critérios integrais. Os sete pontos desta tabela dizem respeito apenas a esses dois itens, não ao total da sprint.

## Sequência de verificação

1. Reutilizar as evidências de seleção produzidas nos testes da FT-118, sem duplicar a implementação.
2. Integrar os cenários térmicos RN-08 a RN-10 à disponibilidade da FT-57.
3. Executar os casos parametrizados, limites, empate, previsão ausente e repetição com entradas idênticas, conforme cada issue.
4. QA confere o resultado; reavaliar o risco residual na FT-8 e vincular testes, PR e evidências.
5. Concluir cada item somente após cumprir todos os seus critérios e a DoD vigente.

A comparação térmica e a medição Q-11 continuam rastreáveis em [FT-57](https://feneme.atlassian.net/browse/FT-57) e [FT-79](https://feneme.atlassian.net/browse/FT-79). A frase abaixo preserva o caráter histórico desta preparação; os resultados posteriores estão no [registro de PO/DevOps da PR #93](../../releases/release-3/registro-po-devops-pr93.md).

## Atualização pós-execução — 20/12/2026

A suíte Q-11 da [PR #97](https://github.com/moon-byme/feneme-tech/pull/97) (FT-79) registrou **20/20 casos automatizados corretos (100%)**. O head da PR #93 passou no CI de push e de pull request. A reavaliação do risco R07/FT-66 foi registrada com residual conservador P3/S4 = 12, mantendo a divergência histórica P2/S3 = 12 até a conferência independente de QA. A FT-135 foi validada documentalmente por PO/DevOps; a validação de QA continua separada.

Consultar o [plano de PO e DevOps da R3](../../releases/release-3/plano-po-devops.md).


## Alinhamento vigente com a Sprint 6

O [registro de 09/12/2026](alinhamento-sprints-5-6.md) delimita as duas sprints. FT-100 acompanha FT-122 na S6; FT-101 cobre as telas da S5, com extensão FT-130 na S6. FT-94/FT-97 retornam ao backlog desejável; FT-127 fica na S6/R4. A S5 não promete persistência da escolha. As estimativas e a capacidade continuam sujeitas ao refinamento; nenhuma Planning foi antecipada.
