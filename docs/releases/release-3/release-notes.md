# Feneme • Release 3 | Sprints 4 e 5

O Gestor pode comparar até três rotas entre cidades do catálogo e identificar qual expõe a carga a menos calor ao longo do percurso. A recomendação considera o limite da carga e o horário informado. A decisão continua com o Gestor.

## O que mudou

- **Planejamento da viagem.** O cadastro reúne tipo de carga e saída. As rotas automáticas mostram rodovias, distância, duração e traçado no mapa. O fluxo manual foi retirado e os registros históricos foram arquivados. [Review da S4](../../sprints/sprint-4/aceite-po-sprint-4.md).
- **Comparação térmica.** A interface explica os indicadores, a origem do limite e o desempate. A temperatura é uma previsão ambiental da Open-Meteo. A medição real da carga exige instrumentação própria. Quando os dados são insuficientes, o sistema informa a limitação. [Aceite da US-09](../../sprints/sprint-5/aceite-po-sprint-5.md).
- **Uso e segurança.** Melhorias de navegação pelo teclado e anúncios de resultados, revogação do token de renovação no logout e testes de autorização. [Evidências de QA](../../qa/sprint-5/).

## Correções

FT-138 aplica a política de senhas às contas de demonstração. FT-139 impede reatribuir uma entrega concluída. FT-140 evita exibir a previsão da localidade anterior. FT-141 apresenta os erros simultâneos de cadastro. FT-142 distingue falha de consulta de uma lista vazia. [Retestes de QA](../../qa/sprint-5/ft134-consolidacao-qualidade-r1-r2.md).

## Referência técnica e próximos passos

O [relatório de pipeline](relatorio-pipeline.md) identifica a candidata 3bb4a3b em homologação e as 41 execuções aprovadas na main. A [proposta da S6](../../sprints/sprint-5/backlog-po-review.md) acrescenta o registro da decisão, o resumo, a comparação de horários e a abertura da rota no Google Maps.
