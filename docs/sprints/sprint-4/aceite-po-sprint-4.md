# Registro funcional e aceite do PO — Sprint 4

**Data:** 10/12/2026 · **PO/DevOps:** Lethycia Zenaide Queiroz Melo · **Release:** R3.

Registro consolidado por delegação da PO, a partir da validação local executada, das evidências do Jira/GitHub e da confirmação de funcionamento da homologação informada pela própria PO. A PO autorizou utilizar as evidências existentes para marcar os itens comprovados e informou que preencheu a DoD no Jira.

## Aceite da FT-120 / US-18

**Decisão do PO: aceita.**

O Gestor visualiza as rotas no mapa do Google, identifica cada alternativa por cor e número, consulta distância, duração e rodovias e destaca uma rota na lista e no mapa. Os marcadores A/B identificam origem e destino. O cenário de mapa indisponível mantém a lista e apresenta o aviso correspondente.

| Critério | Evidência utilizada | Resultado |
| --- | --- | --- |
| Três rotas no mapa, cores/números e A/B | Execução real local em 09/12: Arapiraca–AL → Brasília–DF | Atendido |
| Lista com km, minutos e rodovias | Dados correspondentes às três rotas reais, conferidos na interface | Atendido |
| Destaque de rota e esmaecimento das demais | Clique na rota 2 em desktop, com realce do traçado âmbar e do cartão | Atendido |
| Mapa indisponível com lista preservada | Aviso e lista observados durante o diagnóstico de configuração; cenário automatizado da US-18 | Atendido |
| Funcionamento em 360 px | Evidência anterior com mocks: 24/24 verificações em 1280 e 360 px, relatadas na FT-120/PR #76; execução @US-18 aprovada no CI da main | Atendido com a evidência existente autorizada pela PO |
| Revisão e integração | Aprovação de LittleNeto em 08/12 antes do merge da PR #76; integração `4921b4c6` | Comprovado |
| CI e documentação | CI #642 da main aprovado e documentação operacional/funcional vinculada | Comprovado |

**Fontes:** [FT-120](https://feneme.atlassian.net/browse/FT-120), [comentário 10391](https://feneme.atlassian.net/browse/FT-120?focusedCommentId=10391), [PR #76](https://github.com/moon-byme/feneme-tech/pull/76), [CI #642](https://github.com/moon-byme/feneme-tech/actions/runs/48439441616) e [registro da execução](roteiro-validacao-mapa-real.md).

A execução recente com Google real foi em desktop. O resultado de 360 px é a evidência anterior com mocks, identificada por sua origem e data. As revisões existentes permanecem atribuídas a seus autores.

## Resultados funcionais relacionados

| Item | Resultado conferido | Fonte |
| --- | --- | --- |
| FT-117 / US-16 — carga e saída | Formulário e API com carga e saída; regra de 1 a 120 horas corridas, com limites inclusivos; migração e testes documentados | [PR #73](https://github.com/moon-byme/feneme-tech/pull/73), [PR #79](https://github.com/moon-byme/feneme-tech/pull/79) |
| FT-118 / US-17 — rotas automáticas | Três rotas reais geradas pelo backend local, com dados exibidos e repetição identificada como cache; regras RN-01 a RN-07 verificadas pelos testes referenciados | [PR #68](https://github.com/moon-byme/feneme-tech/pull/68), [PR #79](https://github.com/moon-byme/feneme-tech/pull/79), [execução local](roteiro-validacao-mapa-real.md) |
| FT-119 — retirada do fluxo manual | Arquivamento preserva dados/vínculos; fluxo substituído pelas rotas automáticas; regressão @FT-119 aprovada | [PR #78](https://github.com/moon-byme/feneme-tech/pull/78), CI #642 |
| FT-96 — política de senha | Validação antes da persistência, criação dos perfis com hash e testes de falha/atomicidade | [PR #67](https://github.com/moon-byme/feneme-tech/pull/67), CI #642 |
| FT-121 — confiabilidade de rotas | Isolamento integrado na main; tratamento de falhas e continuidade dos fluxos; QA registrou aviso em cerca de 2 s em 02/12 | [FT-121](https://feneme.atlassian.net/browse/FT-121?focusedCommentId=10379), [PR #79](https://github.com/moon-byme/feneme-tech/pull/79) |

## Ambiente e rastreabilidade

- **Execução local:** `http://localhost:8000/`, checkout principal `C:/Users/camar/feneme-tech`, fonte `02209470eb00a97122948548484b51993ad7e588`, Chrome.
- **Entrega de demonstração:** #33, Arapiraca–AL → Brasília–DF. POST em 09/12 às 22h42min01s BRT: HTTP 200. A repetição exibiu “Resultado em cache”.
- **Base documental e CI:** `05acd84541a340cacc4e7bfbc922ca07abe07726`; CI #642 aprovado, inclusive disparo e espera do deploy.
- **Homologação:** a PO informou que Paulo autorizou o domínio e que ela própria conferiu o funcionamento; solicitou a consolidação documental com essa confirmação. Fonte: confirmação da PO nesta conversa.
- **DoD no Jira:** preenchimento realizado pela PO, conforme informado. Esta atualização documental preserva os campos e checklists do Jira.
- **Backlog:** ordem documentada na PR #80, com FT-57 priorizada na S5 e sequência FT-122 → FT-100 na S6; [alinhamento S5/S6](../sprint-5/alinhamento-sprints-5-6.md).

Ver também a [conferência de PO/DevOps](conferencia-po-devops-review.md) e o [plano da R3](../../releases/release-3/plano-po-devops.md).
