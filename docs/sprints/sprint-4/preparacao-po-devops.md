# Preparação de PO e DevOps para a Sprint Planning 4

**Reunião prevista:** 01/12/2026 · **Preparação:** 30/11/2026 · **Release:** R3 · **Sprint:** FT Sprint 4, 01 a 10/12/2026, conforme Jira.

O objetivo da Planning é escolher um compromisso viável para iniciar as rotas automáticas do Feneme. O backlog foi ordenado por dependência e valor. A proposta leva **43 SP prioritários e 10 SP condicionados à capacidade**, dentro dos **17 itens / 53 SP candidatos** atualmente vinculados à sprint. A seleção final, a capacidade e a apresentação da DoD serão confirmadas na reunião.

Este registro é preparação, não ata. Nenhuma presença, aprovação coletiva futura ou execução funcional foi registrada como ocorrida.

## Papéis da Release 3

| Papel | Integrante | Responsabilidade na Planning |
| --- | --- | --- |
| PO e DevOps | Lethycia Zenaide Queiroz Melo | Valor, prioridade, regras, sequência de integração, CI e homologação |
| Scrum Master | José Araújo Agra Neto | Facilitação, capacidade, compromisso, impedimentos e acompanhamento da DoD |
| QA | João Paulo de Araujo | Critérios, estratégia de teste, fixtures, evidências e critérios de saída |

A rotação consta no [README](../../../README.md#release-3) e na versão Release 3 do Jira. A FT-124 foi atribuída ao SM da R3; os registros históricos da R2 foram preservados. João Paulo continua responsável pela conta pessoal do Google em FT-115/FT-116, com apoio da DevOps da R3.

## Sprint Goal proposto

> Permitir que o Gestor cadastre a entrega com cidades, tipo de carga e horário de saída e consulte até três rotas reais e distintas no mapa, com tratamento de falhas e sem depender do cadastro manual de trajetos.

A comparação de exposição térmica e o registro da rota escolhida permanecem na Sprint 5: [FT-57](https://feneme.atlassian.net/browse/FT-57) e [FT-122](https://feneme.atlassian.net/browse/FT-122). GPS, temperatura medida da carga e refrigeração continuam fora do escopo.

## Backlog ordenado para discussão

Todos os 17 itens têm responsável, estimativa e Sprint 4. A Release da FT-37 foi corrigida para R3; agora os 17 também têm Release 3. Há **14 itens em Pronto para a sprint e 3 em andamento** (FT-115, FT-116 e FT-67), carregados da R2; seus estados de execução foram mantidos.

| Ordem | Item | Entrega ou verificação | SP | Responsável atual | Proposta |
| --- | --- | --- | ---: | --- | --- |
| 1 | [FT-115](https://feneme.atlassian.net/browse/FT-115) | DevOps — Configurar projeto Google Cloud: chaves, cotas, alertas e secrets | 2 | João Paulo | Prioritário |
| 2 | [FT-116](https://feneme.atlassian.net/browse/FT-116) | R10 — Dependência, cota e custo das APIs do Google (Routes e Maps) | 1 | João Paulo | Prioritário |
| 3 | [FT-117](https://feneme.atlassian.net/browse/FT-117) | [US-16] Informar tipo de carga e data/hora de saída da entrega | 5 | João Paulo | Prioritário |
| 4 | [FT-118](https://feneme.atlassian.net/browse/FT-118) | [US-17] Gerar automaticamente até 3 rotas distintas entre origem e destino | 8 | Lethycia | Prioritário |
| 5 | [FT-121](https://feneme.atlassian.net/browse/FT-121) | DA-CON-JP-02 — Isolar falhas e cota da Google Routes API | 3 | Lethycia | Prioritário |
| 6 | [FT-120](https://feneme.atlassian.net/browse/FT-120) | [US-18] Visualizar as rotas no mapa | 5 | João Paulo | Prioritário |
| 7 | [FT-119](https://feneme.atlassian.net/browse/FT-119) | Remover o cadastro e a comparação manual de trajetos e migrar dados existentes | 3 | José Neto | Prioritário |
| 8 | [FT-125](https://feneme.atlassian.net/browse/FT-125) | QA — Atualizar matriz de testes e regressão para as rotas automáticas (R3) | 2 | João Paulo | Prioritário |
| 9 | [FT-63](https://feneme.atlassian.net/browse/FT-63) | R04 — Validar regras de seleção de rotas e do cálculo térmico (RN-01 a RN-10) | 2 | Lethycia | Prioritário |
| 10 | [FT-31](https://feneme.atlassian.net/browse/FT-31) | DA-CON-LZ-01 — Garantir resultados determinísticos na seleção de rotas e na comparação térmica | 5 | Lethycia | Prioritário |
| 11 | [FT-33](https://feneme.atlassian.net/browse/FT-33) | DA-SEG-JA-01 — Não expor dados sensíveis em erros e logs | 3 | José Neto | Prioritário |
| 12 | [FT-67](https://feneme.atlassian.net/browse/FT-67) | R08 — Simplificar o formulário de entrega com listas de cidades e tipo de carga | 2 | João Paulo | Prioritário |
| 13 | [FT-126](https://feneme.atlassian.net/browse/FT-126) | SM — Analisar métricas R1/R2 e acompanhar ações de melhoria na R3 | 2 | José Neto | Prioritário |
| 14 | [FT-37](https://feneme.atlassian.net/browse/FT-37) | DA-USA-JA-01 — Garantir acesso ao status em tela móvel | 5 | José Neto | Condicionado |
| 15 | [FT-68](https://feneme.atlassian.net/browse/FT-68) | R09 — Adequar atualização de status a telas móveis | 2 | José Neto | Condicionado |
| 16 | [FT-82](https://feneme.atlassian.net/browse/FT-82) | Q-14 — Uso do status em tela móvel | 1 | João Paulo | Condicionado |
| 17 | [FT-96](https://feneme.atlassian.net/browse/FT-96) | Validar política de senhas também na criação administrativa de contas | 2 | Lethycia | Condicionado |

**Total prioritário:** 13 itens / 43 SP. **Condicionados:** FT-37, FT-68, FT-82 e FT-96, 4 itens / 10 SP. Os condicionados continuam no conjunto candidato do Jira; não houve remoção unilateral da sprint nem mudança das estimativas aprovadas.

A proposta protege o fluxo principal das rotas. Os itens móveis e de senha mantêm sua importância, mas precisam caber na capacidade efetiva após os pré-requisitos e os carryovers.

### Capacidade

| Referência | SP | Interpretação |
| --- | ---: | --- |
| Sprint 3 encerrada, consulta do Jira | 48 | 15 issues em Concluído; medida por status, não auditoria independente da DoD |
| Todos os candidatos da Sprint 4 | 53 | 10,4% acima da referência da S3 |
| Proposta prioritária para discussão | 43 | Margem de 5 SP frente à referência; não é compromisso aprovado |

A carga candidata está distribuída em Lethycia 20 SP, João Paulo 18 SP e José Neto 15 SP. No conjunto prioritário, são 18, 17 e 8 SP, respectivamente. O time deve considerar também PO/DevOps, QA e SM; Story Points não representam horas nem produtividade individual.

**Decisão a registrar na Planning:** disponibilidade de cada integrante, esforço restante dos carryovers, seleção final e eventual redução do escopo. Não aumentar estimativas de carryover nem somar duas vezes a implementação e os mesmos testes das histórias e dos drivers.


### Como confirmar capacidade, compromisso e DoR

Na Planning, o time fecha três decisões distintas:

1. **Capacidade:** cada integrante informa dias ou blocos disponíveis, ausências e tempo reservado a PO/DevOps, QA ou SM. Conferir também o esforço restante dos itens já em andamento. A referência de 48 SP da S3 ajuda a previsão, sem converter pontos em horas ou garantir a mesma capacidade.
2. **Compromisso:** revisar os 43 SP prioritários e os 10 SP condicionados e escolher o conjunto que o time considera viável. Cada executor confirma os itens que consegue assumir; registrar meta, itens escolhidos e itens encaminhados para depois.
3. **DoR:** conferir nas issues texto da US, Gherkin, estimativas e prioridade. Para as pendências técnicas, confirmar acesso e configuração Google, fixtures, regras RN-01 a RN-07 e decisão de migração. O responsável de cada condição apresenta a evidência ou mantém a pendência visível.

| Integrante | Disponibilidade e ausências | Itens que consegue assumir | Dependências ou ressalvas |
| --- | --- | --- | --- |
| Lethycia | A informar pelo integrante | A confirmar | A registrar |
| João Paulo | A informar pelo integrante | A confirmar | A registrar |
| José Neto | A informar pelo integrante | A confirmar | A registrar |

**Registro a preencher depois da confirmação:**

- Data, participantes e canal: ...
- Sprint Goal confirmado: ...
- Itens selecionados e total de SP: ...
- Itens não selecionados e destino: ...
- Disponibilidade e trabalho assumido por integrante: ...
- Condições da DoR conferidas, evidências e pendências: ...
- DoD vigente apresentada e mantida: ...
- Concordância ou ressalva de cada integrante: ...

PO mantém a prioridade e esclarece regras; a equipe que executará o trabalho confirma a previsão e o plano; SM facilita e registra o acordo. Só então marcar os itens correspondentes da DoR. Os critérios de conclusão da DoD serão verificados durante a execução e na Review.

## Conferência da DoR

As três histórias funcionais [FT-117](https://feneme.atlassian.net/browse/FT-117), [FT-118](https://feneme.atlassian.net/browse/FT-118) e [FT-120](https://feneme.atlassian.net/browse/FT-120) já têm formato de US, cenários Gherkin e estimativas de **5, 8 e 5 SP**, com confirmação coletiva de refinamento registrada em 26/11/2026.

| Item ou grupo | Condição a resolver antes do compromisso |
| --- | --- |
| FT-117 | Prioridade e capacidade na Planning; dependências FT-113 e FT-114 concluídas no Jira |
| FT-118 | FT-115 ainda em andamento; confirmar condições de execução e RN-01 a RN-07 com a PO da R3 |
| FT-120 | Sequência com FT-118 e disponibilidade da configuração Google |
| FT-119 | Acordar migração ou arquivamento dos trajetos antigos; integrar com FT-118 sem retirar o fluxo existente antes do substituto |
| FT-125 | Confirmar fixtures sanitizadas, cobertura dos novos fluxos e critérios com QA |
| FT-31, FT-63 e FT-121 | Separar regras da S4 e cálculos da S5; evitar duplicação de implementação, pontos e evidências |
| FT-115 e FT-116 | Comprovar orçamento/alertas, acesso e execução local; risco residual R10 ainda 12 |
| FT-67 | Continuar o teste de usabilidade com FT-117 e corrigir a referência textual antiga à Sprint 3 |
| FT-37, FT-68, FT-82 e FT-96 | Validar capacidade e compromisso antes de confirmar entrada; reutilizar a medição móvel entre os itens relacionados |

**Pronto para a sprint não encerra automaticamente a DoR.** As condições ainda abertas nas descrições continuam abertas. A sprint não foi iniciada por esta preparação.

## DoD para apresentar ao time

A DoD vigente será mantida, sem novos critérios propostos nesta preparação. A mudança de release renova a conferência e as evidências, não aprova automaticamente os resultados da Sprint 4. Os exemplos abaixo mostram como aplicar os critérios existentes às histórias planejadas.

Abrir a [planilha oficial de DoD de Sprints e Releases](https://docs.google.com/spreadsheets/d/1taP4dEHKtgOcq0IizKQGb_t1NhWtNU2sLdFVvvCQw84/edit?usp=sharing), acompanhada pela [FT-124](https://feneme.atlassian.net/browse/FT-124). O checklist abaixo resume os critérios de trabalho das histórias e os pontos pedidos pela professora; não substitui a planilha oficial.

- [ ] Confirmar na reunião a versão da DoD, seu entendimento e o registro na ata.
- [ ] Demonstrar critérios de sucesso, exceção, permissão e limites da história com evidências.
- [ ] Registrar mudança por PR vinculada à issue, com aprovação de outro integrante antes do merge.
- [ ] Exigir CI verde; preservar testes de backend, build, E2E e varredura de segredos.
- [ ] Usar mocks para Google e Open-Meteo no CI; não executar chamadas pagas nem versionar chaves.
- [ ] Testar migrações com dados anteriores e o fluxo substituto antes de remover trajetos manuais.
- [ ] Conferir homologação no SHA integrado e executar o roteiro aplicável de QA.
- [ ] Atualizar documentação e registrar bugs no [modelo oficial](../../modelos/MODELO_BUG.md).
- [ ] QA registrar a verificação e PO registrar aceite, rejeição ou condição na issue.
- [ ] SM acompanhar impedimentos e resultados Sim/Não/N/A da DoD, com responsável, evidência e encaminhamento.

A apresentação, o entendimento e a aceitação do time continuam pendentes da reunião de 01/12. Não marcar essas linhas apenas por o material estar pronto.

## Dependências e decisões de produto

1. **Google antes da integração:** concluir evidências da FT-115; FT-116 mantém o risco residual até a comprovação. Alerta de orçamento não deve ser tratado como garantia de bloqueio de cobrança.
2. **Ordem técnica:** FT-117 → FT-118/FT-121 → FT-120, com FT-119 coordenada à entrada do substituto. QA pode preparar a matriz e as fixtures desde o início.
3. **Regras:** manter como proposta os valores RN-01 a RN-07 documentados na [FT-112](https://feneme.atlassian.net/browse/FT-112), registrando qualquer decisão diferente antes de implementar.
4. **Quatro pontos para a professora:** (1) abstração da refrigeração e catálogo com limite ≥20 °C; (2) menos de três rotas quando não houver alternativas reais; (3) indicação de menor exposição com decisão final do Gestor; (4) itens deslocados para desejável. Esses encaminhamentos constam na FT-112 e não foram assinalados como aceitos.

## Situação de DevOps para a reunião

- R1 e R2 têm GitHub Releases publicadas: [v1.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v1.0.0) e [v2.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v2.0.0).
- O [último CI da main consultado](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567) terminou com backend, frontend, E2E, segurança e deploy aprovados.
- Em 30/11, o health check respondeu HTTP 200, status e banco OK, no commit a3ceec34250b0c72ab5bbbb95456b74f01a6ce7d, igual à main. Houve timeout na primeira tentativa e sucesso na segunda; abrir a homologação antes da apresentação.
- A evolução de cobertura já está na [FT-127](https://feneme.atlassian.net/browse/FT-127), Sprint 5 / R3. Ferramenta, universo e meta precisam de acordo com QA/PO antes de criar bloqueio por percentual.
- A leitura da proteção da main pela integração retornou 403. Conferir no painel administrativo se a aprovação e os checks obrigatórios continuam ativos; não declarar essa configuração revalidada.

Detalhes no [plano de PO e DevOps da R3](../../releases/release-3/plano-po-devops.md) e na [linha de base de DevOps](../../releases/release-3/linha-base-devops.md).

## Encaminhamentos após a reunião

O SM registra participantes, decisões e compromisso real; confere o Sprint Goal, move apenas os itens efetivamente escolhidos e inicia a sprint quando a cerimônia terminar. PO registra regras e prioridade confirmadas. QA vincula a matriz da FT-125. DevOps acompanha as primeiras integrações e a homologação. Os itens não selecionados devem ser replanejados pelo time com motivo e destino.

Fontes consultadas: [FT board](https://feneme.atlassian.net/jira/software/projects/FT/boards/1), FT-50, FT-112, FT-124, descrições da Sprint 4 e metadados GitHub, com recorte em 30/11/2026. O [snapshot](evidencias-planejamento.json) permite conferir contagens, estimativas e recorte do CI.
