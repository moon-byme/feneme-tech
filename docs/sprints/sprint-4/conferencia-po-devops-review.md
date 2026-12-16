# Conferência de PO e DevOps — Sprint 4

**Conferência inicial:** 09/12/2026 · **Consolidação:** 10/12/2026 (America/Sao_Paulo).
**Responsável:** Lethycia Zenaide Queiroz Melo, PO/DevOps da R3.

O [registro funcional e aceite do PO](aceite-po-sprint-4.md) consolida a decisão sobre a FT-120 e os resultados verificados dos itens relacionados. A finalização foi solicitada pela PO, que confirmou o funcionamento da homologação e autorizou utilizar as evidências existentes.

## Integração e CI conferidos

| Item | Resultado | Evidência |
| --- | --- | --- |
| FT-121 / PR #79 | Aprovada por jpauloaraujo e integrada na main em `650086cd4af5dfa8ab7c55726b4fa0492f5c5aae` | [PR #79](https://github.com/moon-byme/feneme-tech/pull/79) |
| Alinhamento S5/S6 / PR #80 | Aprovada por jpauloaraujo e integrada em `02209470eb00a97122948548484b51993ad7e588` | [PR #80](https://github.com/moon-byme/feneme-tech/pull/80) |
| Base documental atual | `05acd84541a340cacc4e7bfbc922ca07abe07726`, integração da PR #82 | [PR #82](https://github.com/moon-byme/feneme-tech/pull/82) |
| CI #642 dessa base | Segurança, backend, build frontend e E2E aprovados | [Run 48439441616](https://github.com/moon-byme/feneme-tech/actions/runs/48439441616) |
| E2E do CI #642 | @smoke, @FT-119, @US-18, @R1, @US-08 e @R2 executados com sucesso | Job E2E do mesmo run |
| Deploy do CI #642 | Disparo do deploy no Render e espera da nova versão concluídos com sucesso | Job deploy do mesmo run |

A PR #79 integrou o isolamento da FT-121 na main, preservando os diagnósticos da FT-128 e os testes de segurança da FT-33. A PR #80 integrou a organização das dependências entre as Sprints 5 e 6.

## Evidências por item

| Item | Evidência conferida |
| --- | --- |
| [FT-117](https://feneme.atlassian.net/browse/FT-117) | #73: validações backend/interface, campos e migração; #79: fronteiras de 1 a 120 horas corridas explícitas |
| [FT-118](https://feneme.atlassian.net/browse/FT-118) | #68/#79: regras RN-01 a RN-07, integração com mocks e CI; execução local com rotas reais e cache |
| [FT-120](https://feneme.atlassian.net/browse/FT-120) | #76: revisão aprovada antes do merge; mapa real desktop em 09/12; evidência anterior de 24/24 verificações com mocks em 1280/360 px; @US-18 aprovado no CI; aceite da PO registrado |
| [FT-119](https://feneme.atlassian.net/browse/FT-119) | #78: arquivamento e preservação dos dados; revisão de jpauloaraujo aprovada; @FT-119 aprovado no CI |
| [FT-96](https://feneme.atlassian.net/browse/FT-96) | #67: seis testes específicos, senha válida/fraca/divergente, hash/perfil e atomicidade; revisão de jpauloaraujo aprovada |
| [FT-121](https://feneme.atlassian.net/browse/FT-121) | QA de 02/12: falhas simuladas e aviso em cerca de 2 s; #79: isolamento, espera limitada, saturação, corpo truncado e leitura bloqueada |

As fontes históricas mantêm suas datas e autores. A execução recente com Google real complementa os testes anteriores com mocks.

## Validação real e ambiente

Em `http://localhost:8000/`, fonte `0220947`, a entrega #33 mostrou três rotas reais de Arapiraca–AL a Brasília–DF, com cores/números, marcadores A/B e dados correspondentes. O clique na rota 2 destacou seu cartão e o traçado âmbar, esmaecendo os demais. A repetição mostrou resultado em cache. O Django registrou a primeira resposta HTTP 200 em 09/12 às 22h42min01s BRT.

Foram configuradas as chaves locais nos arquivos ignorados pelo Git, reconstruído o frontend e ajustada a porta do PostgreSQL de 5434 para 5433. Build, `manage.py check`, `migrate --check` e inicialização do servidor passaram. A chave do servidor foi verificada como ausente do bundle frontend.

Para 360 px, foi utilizada a evidência anterior autorizada pela PO: execução com mocks em 1280/360 px e CI @US-18. A origem dessa evidência está identificada no [registro de validação](roteiro-validacao-mapa-real.md).

A PO confirmou que Paulo autorizou o domínio de homologação e que ela já conferiu o funcionamento. Por sua orientação, esta consolidação utiliza essa confirmação. O preenchimento da DoD no Jira permanece exatamente como realizado pela PO.

## Organização do produto

O [alinhamento integrado pela #80](../sprint-5/alinhamento-sprints-5-6.md) mantém FT-57 como prioridade da S5 e FT-101 nas telas disponíveis. Na S6/R4, FT-122 precede FT-100, com FT-123, FT-130 e automação FT-127 na sequência documentada. FT-94/FT-97 estão classificadas como desejáveis.

O fundamento da ordem é entregar a comparação térmica antes da persistência da escolha e do resumo. A conferência de produto, o [registro de aceite](aceite-po-sprint-4.md) e o [plano de PO/DevOps da R3](../../releases/release-3/plano-po-devops.md) compartilham essa rastreabilidade.

## Avaliação refeita e material da Review

Conferência atualizada em 10/12: [avaliação e pendências](avaliacao-review-s4.md), [métricas calculadas a partir do GitHub](metricas-github-sprint-4.md), [burndown](burndown-integracao-github.svg), [velocity](velocity-integracao-github.svg), [backlog priorizado](backlog-po-review.md) e [conferência individual/aceite das três US](aceite-po-sprint-4.md).

Baseline Jira atual: 15/15 itens, 46/46 SP concluídos; com os dois bugs adicionais, 17/17 e 48/48 SP. O recorte GitHub tem 11 itens/39 SP e não substitui o total Jira. Revisão pré-merge no head final: 18/18 PRs; CI push main: 18/18 em sucesso no período observado. As atas estão com o SM; as quatro fontes oficiais de DoD, qualidade, riscos e testes serão atualizadas diretamente pela PO, conforme sua orientação de 10/12.

A melhoria observada na E10/Q-14 foi refinada e cadastrada em [FT-132](https://feneme.atlassian.net/browse/FT-132), com prioridade baixa, fora de sprint e sem estimativa atribuída pela PO.
