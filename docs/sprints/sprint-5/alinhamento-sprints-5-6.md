# Alinhamento das Sprints 5 e 6

**Data:** 09/12/2026. **Origem:** ajuste solicitado na revisão do projeto para conciliar o Jira, as dependências e a documentação. A Planning da S5 está prevista para a próxima semana; este registro organiza o backlog sem declarar a cerimônia realizada ou compromisso coletivo antecipado.

## Destinos e dependências

| Item | Destino vigente | Dependência e limite |
| --- | --- | --- |
| [FT-100](https://feneme.atlassian.net/browse/FT-100) — resumo completo | S6 / R4 | Após FT-122, na mesma sprint |
| [FT-101](https://feneme.atlassian.net/browse/FT-101) — acessibilidade base | S5 / R3 | Login, cadastro FT-117, mapa FT-120 e comparação térmica FT-57 disponíveis na S5 |
| [FT-130](https://feneme.atlassian.net/browse/FT-130) — extensão de acessibilidade | S6 / R4 | Após escolha FT-122, resumo FT-100 e horários FT-123; reutilizar a base da FT-101 |
| [FT-94](https://feneme.atlassian.net/browse/FT-94) e [FT-97](https://feneme.atlassian.net/browse/FT-97) | Backlog desejável | Sem sprint nem release de entrega comprometida, conforme a decisão já registrada |
| [FT-122](https://feneme.atlassian.net/browse/FT-122) — registro da escolha | S6 / R4 | Após FT-57 da S5; indicadores do momento da decisão e histórico persistidos |
| [FT-127](https://feneme.atlassian.net/browse/FT-127) — cobertura automática | S6 / R4 | Automação recorrente no CI; medição Q-08 da R3 continua em FT-76/FT-9 |

Datas e responsáveis existentes são preservados. Os pontos atuais continuam preliminares quando a issue assim os identifica. A FT-130 fica sem estimativa adicional até refinamento, para evitar duplicar os pontos existentes da FT-101.

## Metas propostas

**S5 / R3 — 15 a 22/12/2026:** permitir ao Gestor comparar a exposição ao calor das rotas por tipo de carga e horário informado, identificar a rota de menor exposição e compreender os indicadores, com confiabilidade, segurança e acessibilidade. FT-57 tem prioridade nesta sprint curta. O registro persistido da escolha não integra a entrega da S5.

**S6 / R4 — 02 a 18/02/2027:** registrar a rota escolhida e os indicadores da decisão, apresentar o resumo e comparar horários de saída; estender acessibilidade, automatizar cobertura e estabilizar o incremento para o Demo Day. As datas cadastradas no Jira foram preservadas.

## Sequência de resultados verificáveis

1. S5: FT-57 entrega cálculo/indicadores; FT-31/FT-63 verificam determinismo e regras; FT-35/FT-66 e FT-79 verificam explicação, usabilidade e qualidade. A FT-101 valida as telas disponíveis.
2. S6: FT-122 consome a comparação térmica da S5 e registra a decisão; FT-100 usa esse registro para apresentar o resumo completo.
3. A comparação de horários FT-123 usa a base térmica. A FT-130 verifica a extensão de acessibilidade após as telas da S6 estarem disponíveis.
4. FT-127 automatiza a cobertura na S6. Até lá, a R3 registra sua medição Q-08 por procedimento reproduzível, com universo, resultado, evidência e limitações; ausência de automação não deve ser registrada como cobertura medida.
5. QA, CI e PO registram os resultados e aceites somente após a execução real de cada item.

## Rastreabilidade

As descrições de FT-50 e FT-112, metas das sprints e descrições das Releases 3 e 4 no Jira foram alinhadas com estes destinos. Os registros antigos de preparação mantêm as previsões originais identificadas como históricas. Este ajuste não inicia/encerra sprints nem conclui tasks.

- [Board FT](https://feneme.atlassian.net/jira/software/projects/FT/boards/1)
- [Plano de releases — FT-50](https://feneme.atlassian.net/browse/FT-50)
- [Registro de escopo — FT-112](https://feneme.atlassian.net/browse/FT-112)
- [Plano de PO/DevOps da R3](../../releases/release-3/plano-po-devops.md)
