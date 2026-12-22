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

A revisão das PRs relacionadas à baseline identificou integração direta à `main` para 13 dos 14 itens, correspondentes a **45/50 SP**.

A FT-31 (5 SP) possui a PR #101, mas o destino registrado foi `feature/ft-137-pr-93-followup`, não `main`. Por isso, seus pontos não entram na métrica de integração direta à `main` neste corte, embora a issue esteja concluída no Jira e a PR esteja marcada como merged no GitHub.

- **Velocity por status do Jira:** 50 SP.
- **Histórico técnico de integração direta à main na Review:** 45 SP.
- **Itens integrados diretamente à main:** 13/14.
- **Limitação:** a métrica operacional do GitHub não substitui o aceite do PO nem a verificação integral da DoD.

PRs de referência incluem #91, #92, #93, #94, #97, #98, #99, #100, #102 e #104. A PR #101 é a exceção de destino de branch descrita acima. PRs documentais da FT-136 e bugs adicionais não devem ser somados novamente à baseline de 50 SP.

## 5. Impedimentos

Foi relatada indisponibilidade temporária de comunicação de alguns integrantes, possivelmente devido à resolução de outros problemas. O efeito foi pequeno e não impediu a execução das atividades.

Não foram informados períodos exatos, duração ou horários de início e resolução. Assim, não é possível calcular tempo de impedimento em horas nem atribuí-lo nominalmente. O registro qualitativo consta na ata da retrospectiva.

## 6. Critérios de leitura e limitações

- O burndown foi reconstruído com base nas datas de resolução do Jira; não representa snapshots diários históricos.
- A conclusão no Jira (50 SP) e a integração direta à `main` (45 SP) são métricas diferentes.
- Os bugs FT-138 a FT-142 foram tratados fora da baseline original.
- O aceite das entregas na Review foi confirmado sem ressalvas; isso não altera a distinção técnica de branch da FT-31.

## 7. Referências

- [Ata da Planning 5](ata-planning-sprint-5.md)
- [Ata da Review 5](ata-review-sprint-5.md)
- [Ata da Retrospective 5](ata-retrospectiva-sprint-5.md)
- [Board do Jira](https://feneme.atlassian.net/jira/software/projects/FT/boards/1)
- [Repositório GitHub](https://github.com/moon-byme/feneme-tech)

---
**Feneme — Release 3 · Sprint 5.**

## Conciliação da FT-31

A [cronologia dos merges](dod-sprint-5-conferencia.md) explica os 5 SP restantes. Registrar a integração cumulativa em novo corte após o merge, preservando os 45 SP originais.
