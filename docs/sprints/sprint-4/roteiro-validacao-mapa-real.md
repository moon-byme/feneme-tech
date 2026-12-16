# Validação do mapa real — Sprint 4

**Execução real desktop:** 09/12/2026 · **Consolidação documental:** 10/12/2026.
**Itens:** FT-118 e FT-120 · **PO/DevOps:** Lethycia Zenaide Queiroz Melo.

**Resultado:** mapa real e interação lista/mapa validados localmente em desktop. O [aceite da FT-120](aceite-po-sprint-4.md) combina essa execução com a evidência móvel anterior de 360 px e o cenário de fallback.

## Ambiente observado

| Campo | Registro |
| --- | --- |
| URL | http://localhost:8000/ |
| Fonte | `02209470eb00a97122948548484b51993ad7e588`, checkout principal `C:/Users/camar/feneme-tech` |
| Navegador / janela desktop | Google Chrome; captura de janela 1536 × 816 |
| Perfil | Gestor de demonstração local |
| Entrega | #33: Arapiraca–AL → Brasília–DF |
| Banco | PostgreSQL local, porta 5433; `migrate --check` aprovado |
| Build e servidor | `npm.cmd run build`, `manage.py check` e inicialização Django aprovados |
| Consulta real | POST `/api/deliveries/33/automatic-routes/`, HTTP 200 em 09/12 às 22h42min01s BRT |

## Rotas exibidas

| Rota | Distância | Duração | Rodovias |
| --- | ---: | ---: | --- |
| 1 | 1.797,01 km | 1.512,17 min | BR-101 |
| 2 | 2.014,14 km | 1.692,18 min | BR-020 |
| 3 | 1.820,54 km | 1.536,25 min | BR-101 e BR-242 |

## Conferência visual e funcional

| Verificação | Resultado | Origem da evidência |
| --- | --- | --- |
| Traçados no mapa Google | Três rotas azul, âmbar e roxo | Observação local com dados reais, 09/12 |
| Identificação | Números 1/2/3 no traçado e na lista; A em Arapiraca e B em Brasília | Observação local com dados reais, 09/12 |
| Lista correspondente | Km, minutos e rodovias conferidos para as três alternativas | Observação local com dados reais, 09/12 |
| Seleção da rota 2 | Rótulo DESTACADA; cartão e traçado âmbar realçados; demais rotas esmaecidas | Interação local em desktop, 09/12 |
| Repetição | Interface identificou “Resultado em cache” | Repetição local da mesma entrega, 09/12 |
| Mapa indisponível | Aviso apresentado e lista com dados preservada | Observação durante o diagnóstico de configuração e cenário automatizado da US-18 |
| Largura de 360 px | 24/24 verificações relatadas em 1280/360 px com mocks; seleção @US-18 aprovada no CI da main | [FT-120/10391](https://feneme.atlassian.net/browse/FT-120?focusedCommentId=10391), [PR #76](https://github.com/moon-byme/feneme-tech/pull/76), CI #642 |
| Avisos RN-01/RN-06 | Cenários conferidos na execução anterior e na seleção automatizada @US-18 | Evidência com mocks da #76 e `mapa-rotas.feature` |

As capturas e observações reais de desktop foram exibidas nesta conversa; as tabelas preservam seus resultados. A evidência móvel utilizada é a execução anterior com mocks, e a evidência real recente é a execução desktop.

## Homologação confirmada pela PO

A PO informou que Paulo autorizou o domínio da homologação e que ela própria conferiu seu funcionamento. Solicitou a consolidação documental utilizando essa confirmação. Fonte: relato da PO nesta conversa.

O [CI #642](https://github.com/moon-byme/feneme-tech/actions/runs/48439441616), da base `05acd84541a340cacc4e7bfbc922ca07abe07726`, passou em segurança, backend, build, E2E e nas etapas de disparo/espera do deploy no Render.

## Configuração operacional validada

1. `GOOGLE_MAPS_API_KEY` no `.env` da raiz, com a chave do servidor.
2. `VITE_GOOGLE_MAPS_JS_KEY` no `frontend/.env` ou no ambiente do build, com a chave distinta do navegador.
3. No Render, o campo VALUE contém somente o valor da chave; os nomes ficam no campo KEY.
4. A chave de navegador autoriza o host/porta utilizados. Alterar essa chave exige recompilar o frontend; alterar a chave do backend exige reiniciar seu processo.
5. A configuração local utiliza o PostgreSQL na porta 5433.

Verificado: arquivos locais ignorados pelo Git, chave de navegador incorporada no bundle local e chave do servidor ausente desse bundle. Credenciais permanecem nos arquivos e ambientes próprios de configuração.

## Rastreabilidade

[FT-120](https://feneme.atlassian.net/browse/FT-120) · [PR #76](https://github.com/moon-byme/feneme-tech/pull/76) · [PR #79](https://github.com/moon-byme/feneme-tech/pull/79) · [CI #642](https://github.com/moon-byme/feneme-tech/actions/runs/48439441616) · [aceite do PO](aceite-po-sprint-4.md) · [conferência de PO/DevOps](conferencia-po-devops-review.md).
