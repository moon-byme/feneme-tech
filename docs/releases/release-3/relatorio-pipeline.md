# Pipeline da Release 3 — Sprints 4 e 5

**DevOps · Lethycia Zenaide Queiroz Melo · 22/12/2026**

A versão candidata [3bb4a3b](https://github.com/moon-byme/feneme-tech/commit/3bb4a3bd69896b01495163e18f28f0cb1aa8f304) passou nas seis etapas da [execução 894](https://github.com/moon-byme/feneme-tech/actions/runs/50956486169). O Render retornou HTTP 200 no [health check](https://feneme-homologacao.onrender.com/api/health/), com aplicação e banco em estado `ok` e SHA idêntico ao da candidata. A PO confirmou o uso do Render na Review de 22/12 às 12h. O health check e o histórico da main identificam 3bb4a3b como a versão apresentada. O merge seguinte ocorreu às 17h09. A correção da FT-31 é posterior à demonstração. A [validação complementar da PO](../../sprints/sprint-5/aceite-po-sprint-5.md) está registrada separadamente.

## Publicação de 22/12/2026

A tag [v3.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v3.0.0) aponta para [d2fe999](https://github.com/moon-byme/feneme-tech/commit/d2fe9991c18613b4725c816b899173c447be86fb), integrado pela [PR #114](https://github.com/moon-byme/feneme-tech/pull/114). Na [execução #931](https://github.com/moon-byme/feneme-tech/actions/runs/51195377159), passaram as seis etapas de detecção de componentes, verificação de segredos, build e testes do frontend, verificações e testes Django, smoke Cucumber/Cypress e deploy no Render.

Na verificação de 22/12, o [health check](https://feneme-homologacao.onrender.com/api/health/) retornou `status: ok`, `database: ok` e o SHA da tag, também presente na main naquele momento. O Render acompanha a main e pode exibir um commit posterior. Para reproduzir a versão publicada, usar a tag e o [guia de homologação](../../devops/homologacao.md).

## Estabilidade

| Recorte | Sucessos | Falhas | Taxa de sucesso |
| --- | ---: | ---: | ---: |
| Push | 262/315 | 53 | 83,2% |
| Pull request | 142/157 | 15 | 90,4% |
| Total | 404/472 | 68 | 85,6% |
| Somente main, já incluída acima | 48/48 | 0 | 100% |

[Dados do GitHub Actions](ci-r3.csv) extraídos pela API do workflow [CI](../../../.github/workflows/ci.yml), de 01/12/2026 UTC até a execução 931 inclusive (460–931). Datas do CSV em UTC, dia/mês/ano. Cada ID conta uma vez pelo resultado da última tentativa. Push e PR podem testar o mesmo SHA. Os 68 resultados negativos não equivalem a 68 defeitos. Não houve cancelamentos ou outros resultados. As 37 execuções após a candidata passaram, incluindo sete na main. A taxa geral subiu de 84,4% para 85,6%, ainda 4,4 pontos percentuais abaixo da meta de 90%.

Na [R2](../release-2/relatorio-pipeline.md), 236/259 passaram (91,1%) e a main teve 34/34. A queda geral de 5,5 pontos percentuais se concentrou nas branches de trabalho. A transição final da FT-119 respondeu por 30/68 falhas (44,1%). Para a R4, validar migrações e executar os testes afetados antes do push, acompanhando separadamente main e PRs.

## Recuperação por branch

Das nove branches com falhas, oito tiveram nova execução aprovada após a última falha. A mediana desses oito intervalos foi **6 min 20,5 s**. A FT-99 ficou fora do cálculo porque a execução #696 já estava em curso quando a #701 começou. Nenhuma nova execução foi iniciada nessa branch após a #701.

A tabela mostra a etapa da última falha em cada branch e o primeiro sucesso posterior na mesma branch, considerando ambos os eventos. O intervalo usa os horários finais registrados em updated_at. Mede a volta do CI ao verde após a última falha, sem estimar o início do atendimento ou o tempo total de trabalho. A coluna de alterações descreve o commit aprovado e não atribui a mesma causa a todas as falhas anteriores.

| Branch | Falhas | Última etapa com erro | Execuções | Intervalo | Alteração observada |
| --- | ---: | --- | --- | --- | --- |
| codex/ft-32-open-meteo-thermal-failures | 6 | Testes Django | [807](https://github.com/moon-byme/feneme-tech/actions/runs/50658773891) → [808](https://github.com/moon-byme/feneme-tech/actions/runs/50659076236) | 00:06:33 | Ajuste da contagem esperada de chamadas da previsão (a7ccb49) |
| codex/ft-57-comparacao-termica | 4 | Testes Django | [713](https://github.com/moon-byme/feneme-tech/actions/runs/49832426589) → [737](https://github.com/moon-byme/feneme-tech/actions/runs/49860175530) | 02:10:55 | Ajuste da mensagem esperada no E2E térmico (fb7cc2d) |
| codex/ft-57-fix-ci | 15 | Smoke | [815](https://github.com/moon-byme/feneme-tech/actions/runs/50694320651) → [816](https://github.com/moon-byme/feneme-tech/actions/runs/50694912654) | 00:08:20 | Alinhamento do texto de desempate no teste (7d2e4eb) |
| feature/FT-117-tipo-carga-saida | 2 | Smoke | [541](https://github.com/moon-byme/feneme-tech/actions/runs/47227758447) → [542](https://github.com/moon-byme/feneme-tech/actions/runs/47228364494) | 00:06:08 | Escape da barra no passo E2E da US-16 (5a8016d) |
| feature/ft-98-revogar-refresh-logout | 6 | Build frontend | [726](https://github.com/moon-byme/feneme-tech/actions/runs/49856293153) → [727](https://github.com/moon-byme/feneme-tech/actions/runs/49856343779) | 00:05:06 | Separação dos métodos da API de logout (6bd4593) |
| feature/ft119-archive-legacy-routes | 1 | Testes Django | [518](https://github.com/moon-byme/feneme-tech/actions/runs/46867372737) → [519](https://github.com/moon-byme/feneme-tech/actions/runs/46867379637) | 00:04:10 | Rastreamento de rotas manuais arquivadas (0340825) |
| feature/ft119-final-cutover | 30 | Testes Django | [609](https://github.com/moon-byme/feneme-tech/actions/runs/48187158452) → [610](https://github.com/moon-byme/feneme-tech/actions/runs/48187295371) | 00:06:48 | Correção da sintaxe da migração final (9eb2063) |
| qa/ft37-ft68-mobile-360 | 3 | Smoke | [526](https://github.com/moon-byme/feneme-tech/actions/runs/46867858494) → [527](https://github.com/moon-byme/feneme-tech/actions/runs/46867866229) | 00:01:59 | Verificação individual de entregas no teste mobile (18759d4) |
| qa/ft99-regressao-seguranca-r3 | 1 | Preparação do PostgreSQL | [701](https://github.com/moon-byme/feneme-tech/actions/runs/49699195971) | Indisponível | Push 696 aprovado no mesmo SHA, sem novo run posterior na branch |

O commit b413970 da FT-99 consta no histórico da main. A etapa de preparação do banco falhou no PR antes da execução dos testes correspondentes. A causa exata permanece sem confirmação.

## Evolução e reprodução

A R3 manteve a detecção de componentes, verificações Django com PostgreSQL, build TypeScript/Vite, varredura de segredos e deploy no Render. No Cypress, substituiu o cenário manual US-07 pela transição do legado (FT-119) e pelo mapa (US-18). Adicionou acessibilidade (FT-101) e retestes de QA (FT-134), preservando smoke e regressões R1/R2. O mapa usa chave fictícia e script simulado no CI. O teste com o provedor real depende da homologação. A cobertura automatizada FT-127 segue planejada para a S6.

Para reproduzir, seguir o [guia do Render](../../devops/homologacao.md) e a [configuração do Maps](../../devops/google-maps-platform.md). Após a integração na main, conferir no job de deploy se o disparo e a espera foram executados. Consultar o endpoint acima, comparar o campo commit com o SHA implantado e validar no navegador o mapa e a comparação térmica antes de cada demonstração.
