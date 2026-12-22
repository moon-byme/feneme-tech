# Pipeline da Release 3 — Sprints 4 e 5

**DevOps · Lethycia Zenaide Queiroz Melo · 22/12/2026**

A versão candidata [3bb4a3b](https://github.com/moon-byme/feneme-tech/commit/3bb4a3bd69896b01495163e18f28f0cb1aa8f304) passou nas seis etapas da [execução 894](https://github.com/moon-byme/feneme-tech/actions/runs/50956486169). O Render retornou HTTP 200 no [health check](https://feneme-homologacao.onrender.com/api/health/), com aplicação e banco em estado `ok` e SHA idêntico ao da candidata. A PO confirmou o uso do Render na Review de 22/12 às 12h. O health check e o histórico da main identificam 3bb4a3b como a versão apresentada. O merge seguinte ocorreu às 17h09. A correção da FT-31 é posterior à demonstração. Consultar o [relatório de qualidade](relatorio-qualidade.md) antes da publicação.

## Estabilidade

| Recorte | Sucessos | Falhas | Taxa de sucesso |
| --- | ---: | ---: | ---: |
| Push | 236/289 | 53 | 81,7% |
| Pull request | 131/146 | 15 | 89,7% |
| Total | 367/435 | 68 | 84,4% |
| Somente main, já incluída acima | 41/41 | 0 | 100% |

[Dados do GitHub Actions](ci-r3.csv) extraídos pela API do workflow [CI](../../../.github/workflows/ci.yml), de 01/12/2026 UTC até a execução 894 inclusive (460–894). Datas do CSV em UTC, dia/mês/ano. Cada ID conta uma vez pelo resultado da última tentativa. Push e PR podem testar o mesmo SHA. Os 68 resultados negativos não equivalem a 68 defeitos. A execução 895 da branch de documentação ficou fora do corte.

Na [R2](../release-2/relatorio-pipeline.md), 236/259 passaram (91,1%) e a main teve 34/34. A queda geral de 6,7 pontos percentuais se concentrou nas branches de trabalho. A transição final da FT-119 respondeu por 30/68 falhas (44,1%). Para a R4, validar migrações e executar os testes afetados antes do push, acompanhando separadamente main e PRs.

## Recuperação por branch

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

A R3 manteve a detecção de componentes, verificações Django com PostgreSQL, build TypeScript/Vite, varredura de segredos e deploy no Render. No Cypress, substituiu o cenário manual US-07 pela transição do legado (FT-119) e pelo mapa (US-18). Adicionou acessibilidade (FT-101) e retestes de QA (FT-134), preservando smoke e regressões R1/R2. O mapa usa chave fictícia e script simulado no CI. Validar o provedor real durante a demonstração. A cobertura automatizada FT-127 segue planejada para a S6.

Para reproduzir, seguir o [guia do Render](../../devops/homologacao.md) e a [configuração do Maps](../../devops/google-maps-platform.md). Após a integração na main, conferir no job de deploy se o disparo e a espera foram executados. Consultar o endpoint acima, comparar o campo commit com o SHA implantado e validar no navegador o mapa e a comparação térmica antes da Review.
