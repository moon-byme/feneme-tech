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

## Conferência individual das US e decisão delegada do PO — 10/12/2026

**Decisão atual da PO, por delegação expressa nesta avaliação:** FT-117/US-16, FT-118/US-17 e FT-120/US-18 **aceitas funcionalmente**, total **3 US / 18 SP**, com as evidências e limites abaixo. Este é um parecer documental de produto sobre execuções já registradas, não nova execução de testes, aprovação de outra pessoa ou ata da cerimônia. Os status e checklists preenchidos pela PO no Jira foram preservados.

| US | Item da DoD individual | Conferência da evidência |
| --- | --- | --- |
| FT-117 | Critérios atendidos; testes de validação (backend e interface) com evidência. | PR #73; CT-33–35, quatro cenários de interface e dez testes backend conforme QA10403. Limites inclusivos de 1–120 h explicitados na #79. |
| FT-117 | Migração de banco aplicada e testada. | Migração 0006; testes e aplicação local registrados pelo implementador em 03/12, migração e testes no CI. |
| FT-117 | PR revisado; CI sem falhas; documentação atualizada. | #73 aprovada por moon-byme no head final antes do merge; CI da main atual verde. |
| FT-117 | QA verificou e PO registrou aceite. | Parecer QA da FT-125/10403 e esta decisão de aceite funcional da PO. |
| FT-118 | Critérios atendidos e demonstráveis. | RN-01–07 em #68/#79; consulta real e cache documentados neste PR; CT-36–40 conforme QA10403. |
| FT-118 | Testes unitários das regras (funções puras sobre polilinhas) usando os JSON dos spikes como fixtures. | Testes usam fixtures sintéticas, não JSON dos spikes. Adaptação autorizada por delegação ao QA na FT-125/10405 e ratificada documentalmente pela PO nesta decisão. Preservar essa origem; não declarar que os JSON reais foram versionados. |
| FT-118 | Testes de integração com mock da Routes API; nenhuma chamada real no CI. | backend/routing/tests.py e test_reliability.py; QA10403, CI #636/#642. |
| FT-118 | PR revisado; CI sem falhas; documentação atualizada. | #68 e #79 com revisão independente pré-merge no head final; integração #79 na main e documentação operacional. |
| FT-118 | QA verificou e PO registrou aceite. | QA10403/10405 e esta decisão funcional da PO, mantendo os limites de método. |
| FT-120 | Critérios atendidos e demonstráveis em desktop e 360 px. | Desktop real em 09/12; 24/24 verificações 1280/360 px com mocks relatadas na FT-120/10391; não há alegação de nova execução Google real em 360 px. Evidências existentes autorizadas pela PO no registro original deste PR. |
| FT-120 | Teste de interface com mock das rotas; nenhuma chave no repositório. | @US-18, 5/5 no CI #636 segundo QA; seleção aprovada no CI #642; secret scan aprovado. |
| FT-120 | PR revisado; CI sem falhas; documentação atualizada. | #76 aprovada por LittleNeto no head final antes do merge; main #642 verde; documentação neste PR. |
| FT-120 | QA verificou e PO registrou aceite. | QA10391/10403, parecer original de aceite acima e reafirmação nesta decisão. |

A diferença entre fixtures previstas e executadas fica registrada como adaptação metodológica aceita. A evidência de 360 px continua identificada como teste com mocks. As duas condições são transparentes para a Review e não autorizam reescrever resultados históricos.

## Roteiro de apresentação da PO

1. Apresentar o objetivo S4 e cadastrar/consultar uma entrega com carga e saída; mostrar as validações de fronteira com evidências.
2. Abrir as rotas reais, dados e mapa; destacar uma rota e repetir a consulta para demonstrar cache. Explicar RN-06 quando houver menos alternativas.
3. Mostrar as evidências de falha sanitizada, fallback do mapa, legado preservado e mobile.
4. Apresentar este aceite das três US, as [métricas do GitHub](metricas-github-sprint-4.md) e a [ordem do backlog](backlog-po-review.md).
5. Registrar com o SM o feedback efetivo e eventual repriorização após a Review. A comparação térmica completa continua na S5; seleção persistida e resumo na S6.
