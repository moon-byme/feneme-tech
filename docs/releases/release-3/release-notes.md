# Feneme • Release 3 | Sprints 4 e 5

O Gestor pode comparar até três rotas entre cidades do catálogo e identificar qual expõe a carga a menos calor ao longo do percurso. A recomendação considera o limite da carga e o horário informado. A decisão continua com o Gestor.

**[v3.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v3.0.0) · 22/12/2026** · [Homologação](https://feneme-homologacao.onrender.com/) · [Validação da PO](../../sprints/sprint-5/aceite-po-sprint-5.md)

## O que mudou

- **Planejamento da viagem.** O cadastro reúne tipo de carga e saída. As rotas automáticas mostram rodovias, distância, duração e traçado no mapa. O fluxo manual foi retirado e os registros históricos foram arquivados. [Review da S4](../../sprints/sprint-4/aceite-po-sprint-4.md).
- **Comparação térmica.** A interface explica os indicadores, a origem do limite e o desempate. A temperatura é uma previsão ambiental da Open-Meteo. A medição real da carga exige instrumentação própria. Quando os dados são insuficientes, o sistema informa a limitação. [Aceite da US-09](../../sprints/sprint-5/aceite-po-sprint-5.md).
- **Uso e segurança.** Melhorias de navegação pelo teclado e anúncios de resultados, revogação do token de renovação no logout e testes de autorização. [Evidências de QA](../../qa/sprint-5/).

## Correções

FT-138 aplica a política de senhas às contas de demonstração. FT-139 impede reatribuir uma entrega concluída. FT-140 evita exibir a previsão da localidade anterior. FT-141 apresenta os erros simultâneos de cadastro. FT-142 distingue falha de consulta de uma lista vazia. [Retestes de QA](../../qa/sprint-5/ft134-consolidacao-qualidade-r1-r2.md).

## Ajustes posteriores à Review

- A [PR #111](https://github.com/moon-byme/feneme-tech/pull/111) corrigiu o cálculo no limite de 0,50 °C·h para evitar um empate indevido.
- A [PR #113](https://github.com/moon-byme/feneme-tech/pull/113) isolou falhas de previsão por rota. Uma falha parcial deixa de interromper a consulta das demais alternativas.
- Na homologação, as PRs [#113](https://github.com/moon-byme/feneme-tech/pull/113) e [#114](https://github.com/moon-byme/feneme-tech/pull/114) ajustaram a simulação de saídas vencidas e o reaproveitamento de previsões completas.

## Referência técnica e próximos passos

O [relatório de pipeline](relatorio-pipeline.md) distingue a candidata da Review (`3bb4a3b`) da versão publicada (`d2fe999`) e registra 48/48 execuções aprovadas na main. A [proposta da S6](../../sprints/sprint-5/backlog-po-review.md) acrescenta o registro da decisão, o resumo, a comparação de horários e a abertura da rota no Google Maps.
