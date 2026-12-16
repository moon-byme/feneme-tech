# Preparação de PO e DevOps para a Sprint Planning 4

**Reunião prevista:** 01/12/2026 · **Preparação:** 30/11/2026 · **Release:** R3 · **Sprint:** FT Sprint 4, 01 a 10/12/2026, conforme Jira.

O backlog da Sprint 4 está ordenado por dependência e valor. Em 30/11/2026, a PO confirmou que o time combinou que consegue assumir todas as tarefas atribuídas: **15 itens / 46 SP**, no período de **01 a 10/12/2026**. A organização será por blocos de trabalho. O Sprint Goal e a apresentação da DoD serão formalizados na Planning.

Este registro documenta a preparação e a confirmação de capacidade informada pela PO. Não é ata da Planning de 01/12 e não registra presença ou execução funcional futura.

## Papéis da Release 3

| Papel | Integrante | Responsabilidade na Planning |
| --- | --- | --- |
| PO e DevOps | Lethycia Zenaide Queiroz Melo | Valor, prioridade, regras, sequência de integração, CI e homologação |
| Scrum Master | José Araújo Agra Neto | Facilitação, capacidade, compromisso, impedimentos e acompanhamento da DoD |
| QA | João Paulo de Araujo | Critérios, estratégia de teste, fixtures, evidências e critérios de saída |

A rotação consta no [README](../../../README.md#release-3) e na versão Release 3 do Jira. A FT-124 foi atribuída ao SM da R3; os registros históricos da R2 foram preservados. João Paulo continua responsável pela conta pessoal do Google em FT-115/FT-116, com apoio da DevOps da R3.

## Sprint Goal proposto

> Permitir que o Gestor cadastre a entrega com cidades, tipo de carga e horário de saída e consulte até três rotas reais e distintas no mapa, com tratamento de falhas e sem depender do cadastro manual de trajetos.

Na previsão original de 30/11, comparação térmica e registro da escolha estavam na S5. **Alinhamento de 09/12:** [FT-57](https://feneme.atlassian.net/browse/FT-57) permanece na S5; [FT-122](https://feneme.atlassian.net/browse/FT-122) fica na S6/R4, antes do resumo FT-100. GPS, temperatura medida da carga e refrigeração continuam fora do escopo.

## Backlog atribuído e assumido pelo time

Todos os 15 itens têm responsável, estimativa e Sprint 4. A Release da FT-37 foi corrigida para R3; agora os 15 também têm Release 3. Há **12 itens em Pronto para a sprint e 3 em andamento** (FT-115, FT-116 e FT-67), carregados da R2; seus estados de execução foram mantidos.

| Ordem | Item | Entrega ou verificação | SP | Responsável atual | Compromisso |
| --- | --- | --- | ---: | --- | --- |
| 1 | [FT-115](https://feneme.atlassian.net/browse/FT-115) | DevOps — Configurar projeto Google Cloud: chaves, cotas, alertas e secrets | 2 | João Paulo | Confirmado |
| 2 | [FT-116](https://feneme.atlassian.net/browse/FT-116) | R10 — Dependência, cota e custo das APIs do Google (Routes e Maps) | 1 | João Paulo | Confirmado |
| 3 | [FT-117](https://feneme.atlassian.net/browse/FT-117) | [US-16] Informar tipo de carga e data/hora de saída da entrega | 5 | João Paulo | Confirmado |
| 4 | [FT-118](https://feneme.atlassian.net/browse/FT-118) | [US-17] Gerar automaticamente até 3 rotas distintas entre origem e destino | 8 | Lethycia | Confirmado |
| 5 | [FT-121](https://feneme.atlassian.net/browse/FT-121) | DA-CON-JP-02 — Isolar falhas e cota da Google Routes API | 3 | Lethycia | Confirmado |
| 6 | [FT-120](https://feneme.atlassian.net/browse/FT-120) | [US-18] Visualizar as rotas no mapa | 5 | João Paulo | Confirmado |
| 7 | [FT-119](https://feneme.atlassian.net/browse/FT-119) | Remover o cadastro e a comparação manual de trajetos e migrar dados existentes | 3 | José Neto | Confirmado |
| 8 | [FT-125](https://feneme.atlassian.net/browse/FT-125) | QA — Atualizar matriz de testes e regressão para as rotas automáticas (R3) | 2 | João Paulo | Confirmado |
| 9 | [FT-33](https://feneme.atlassian.net/browse/FT-33) | DA-SEG-JA-01 — Não expor dados sensíveis em erros e logs | 3 | José Neto | Confirmado |
| 10 | [FT-67](https://feneme.atlassian.net/browse/FT-67) | R08 — Simplificar o formulário de entrega com listas de cidades e tipo de carga | 2 | João Paulo | Confirmado |
| 11 | [FT-126](https://feneme.atlassian.net/browse/FT-126) | SM — Analisar métricas R1/R2 e acompanhar ações de melhoria na R3 | 2 | José Neto | Confirmado |
| 12 | [FT-37](https://feneme.atlassian.net/browse/FT-37) | DA-USA-JA-01 — Garantir acesso ao status em tela móvel | 5 | José Neto | Confirmado |
| 13 | [FT-68](https://feneme.atlassian.net/browse/FT-68) | R09 — Adequar atualização de status a telas móveis | 2 | José Neto | Confirmado |
| 14 | [FT-82](https://feneme.atlassian.net/browse/FT-82) | Q-14 — Uso do status em tela móvel | 1 | João Paulo | Confirmado |
| 15 | [FT-96](https://feneme.atlassian.net/browse/FT-96) | Validar política de senhas também na criação administrativa de contas | 2 | Lethycia | Confirmado |

**Total assumido:** 15 itens / 46 SP. Responsáveis e estimativas foram mantidos.

### Capacidade

| Referência | SP | Interpretação |
| --- | ---: | --- |
| Sprint 3 encerrada, consulta do Jira | 48 | 15 issues em Concluído; medida por status, não auditoria independente da DoD |
| Compromisso da Sprint 4 | 46 | Capacidade e trabalho atribuído confirmados pelo time, conforme informação da PO |

### Capacidade e compromisso confirmados

Em 30/11/2026, a PO informou que o time combinou que consegue assumir as tarefas já atribuídas para a Sprint 4, de **01 a 10/12/2026**. O compromisso abrange **todos os 15 itens / 46 SP**, com os responsáveis e estimativas existentes.

- [x] Capacidade para assumir o trabalho atribuído confirmada, conforme informação da PO.
- [x] Compromisso com as tarefas atribuídas registrado.
- [x] Organização por blocos de trabalho adotada.
- [ ] Formalizar o Sprint Goal e apresentar a DoD vigente na Planning de 01/12.

Não é necessário informar horários individuais para esse registro. Os blocos organizam a sequência de execução; cada integrante comunica bloqueios e ajusta seu trabalho com o time.

| Integrante | Trabalho atribuído e assumido | Organização |
| --- | --- | --- |
| Lethycia | FT-118, FT-121 e FT-96 — 13 SP | Blocos de preparação, implementação e validação |
| João Paulo | FT-115, FT-116, FT-117, FT-120, FT-125, FT-67 e FT-82 — 18 SP | Blocos de preparação, implementação e validação |
| José Neto | FT-33, FT-37, FT-68, FT-119 e FT-126 — 15 SP | Blocos de preparação, implementação e validação |

As dependências de cada item foram conferidas no Jira e no código e estão no [mapa de dependências e blocos](dependencias-e-blocos.md). Configuração do Google, fixtures, decisões de migração e verificação dos resultados continuam com suas evidências próprias. A confirmação de capacidade não encerra esses critérios técnicos.

## Pendências para a apresentação

Consultar o [checklist por integrante](pendencias-apresentacao.md) e as [decisões do PO](decisoes-po-pre-planning.md), registradas em 30/11. Regras de rotas, requisito de senhas e diretriz de preservação do legado já foram definidos. Evidências de Google, preparação de QA, revisão independente e formalizações da cerimônia continuam com os responsáveis indicados.

## Conferência da DoR

As três histórias funcionais [FT-117](https://feneme.atlassian.net/browse/FT-117), [FT-118](https://feneme.atlassian.net/browse/FT-118) e [FT-120](https://feneme.atlassian.net/browse/FT-120) já têm formato de US, cenários Gherkin e estimativas de **5, 8 e 5 SP**, com confirmação coletiva de refinamento registrada em 26/11/2026.

| Item ou grupo | Situação da preparação e próxima evidência |
| --- | --- |
| FT-117 | Prioridade, capacidade e compromisso com o trabalho atribuídos registrados; FT-113 e FT-114 concluídas |
| FT-118 | RN-01 a RN-07 confirmados pelo PO em 30/11; integração real aguarda condições da FT-115 |
| FT-120 | Sequência com FT-118 e disponibilidade da configuração Google |
| FT-119 | PO definiu arquivar/preservar os dados; executor e QA conferem a sequência de substituição sem interromper o fluxo |
| FT-125 | PO conferiu escopo/critérios; QA prepara a matriz oficial e confirma fixtures sanitizadas |
| FT-121 | Desenvolver e verificar falhas/cache com o serviço da FT-118; evidências próprias de conclusão |
| FT-115 e FT-116 | Comprovar orçamento/alertas, acesso e execução local; risco residual R10 ainda 12 |
| FT-67 | Integrar o formulário da FT-117 e organizar a medição com 5 participantes |
| FT-37, FT-68 e FT-82 | Base de status já existe; executar a medição móvel de 10 cenários após os ajustes |
| FT-96 | Sem dependência de rotas; aplicar e testar os validadores já configurados no Django |

**Pronto para a sprint não encerra automaticamente a DoR.** As condições ainda abertas nas descrições continuam abertas. A sprint não foi iniciada por esta preparação.

## DoD para apresentar ao time

Foi analisada a planilha enviada, Feneme_Definition_of_Done_Preenchida_1.xlsx. Ela contém as abas “Acordo da equipe”, “DoD da Sprint” e “DoD da Release”. A aba “DoD da Sprint” tem 25 critérios (1–19 gerais e 20–25 adicionais da equipe); a coluna Sprint 4 está em branco e será preenchida somente com resultados/evidências reais durante a sprint e na Review.

A aba “Acordo da equipe” ainda apresenta a versão 2.1 como proposta para a Planning 3, indica Lethycia como SM e mantém assinaturas antigas (José — QA; João — PO/DevOps; Lethycia — SM). Isso diverge dos papéis atuais da R3: José — SM; João Paulo — QA; Lethycia — PO/DevOps. O histórico diz “aprovada pela equipe” em 26/11, mas o cabeçalho ainda está desatualizado. A divergência deve ser levada à Planning e corrigida somente após confirmação da equipe.

A aba “DoD da Release” possui critérios de entrega, documentação, gestão/rotação de papéis e itens exclusivos da Release 4; a coluna Release 3 também está em branco. Não antecipar resultados da R3.

Abrir a planilha recebida e a [FT-124](https://feneme.atlassian.net/browse/FT-124). Na reunião, apresentar os critérios 1–25, confirmar se continuam válidos, registrar entendimento, dúvidas, concordância e a resolução da divergência de papéis/cabeçalho. A ata lista todos os critérios e campos de registro. Não presumir a aprovação.

- [x] Aprovação coletiva da DoD confirmada.
- [x] Concordância do QA com a sequência da FT-119 confirmada.
- [ ] Corrigir em revisão o cabeçalho/referência de Planning e os papéis antigos, preservando o histórico e sem alterar assinaturas retroativamente.
- [ ] Preencher resultados da Sprint 4 e evidências conforme a execução e a Review.
- [ ] Preencher resultados da Release 3 somente no fechamento da release.

A DoD apresentada não substitui os critérios de aceite das histórias. Revisão independente, CI, evidências, QA, aceite do PO, registro de bugs e acompanhamento de impedimentos continuam sendo verificações associadas às issues e aos critérios aplicáveis.

## Dependências e decisões de produto

1. **Google antes da integração:** concluir evidências da FT-115; FT-116 mantém o risco residual até a comprovação. Alerta de orçamento não deve ser tratado como garantia de bloqueio de cobrança.
2. **Ordem técnica:** FT-117 → FT-118/FT-121 → FT-120, com FT-119 coordenada à entrada do substituto. QA pode preparar a matriz e as fixtures desde o início.
3. **Regras:** parâmetros RN-01 a RN-07 confirmados pelo PO em 30/11, conforme [FT-112](https://feneme.atlassian.net/browse/FT-112), registrando qualquer decisão diferente antes de implementar.
4. **Quatro pontos para a professora:** (1) abstração da refrigeração e catálogo com limite ≥20 °C; (2) menos de três rotas quando não houver alternativas reais; (3) indicação de menor exposição com decisão final do Gestor; (4) itens deslocados para desejável. Esses encaminhamentos constam na FT-112 e não foram assinalados como aceitos.

## Situação de DevOps para a reunião

- R1 e R2 têm GitHub Releases publicadas: [v1.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v1.0.0) e [v2.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v2.0.0).
- O [último CI da main consultado](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567) terminou com backend, frontend, E2E, segurança e deploy aprovados.
- Em 30/11, o health check respondeu HTTP 200, status e banco OK, no commit a3ceec34250b0c72ab5bbbb95456b74f01a6ce7d, igual à main. Houve timeout na primeira tentativa e sucesso na segunda; abrir a homologação antes da apresentação.
- A evolução de cobertura já está na [FT-127](https://feneme.atlassian.net/browse/FT-127), Sprint 6 / R4 conforme alinhamento de 09/12, preservando a medição Q-08 da R3 em FT-76/FT-9. Ferramenta, universo e meta precisam de acordo com QA/PO antes de criar bloqueio por percentual.
- Proteção da main revalidada por API com autenticação Git existente: uma aprovação obrigatória, checks de backend/frontend/E2E, branch atualizada e regras também para administradores. Force push e exclusão desabilitados.

Detalhes no [plano de PO e DevOps da R3](../../releases/release-3/plano-po-devops.md) e na [linha de base de DevOps](../../releases/release-3/linha-base-devops.md).

## Encaminhamentos após a reunião

O SM registra a confirmação de capacidade e compromisso já informada, os participantes e as decisões efetivas da Planning; formaliza o Sprint Goal e inicia a sprint pelo fluxo previsto. PO registra decisões de regra; QA vincula a matriz da FT-125; DevOps acompanha integrações e homologação. Acompanhar os 15 itens assumidos por blocos de execução e registrar bloqueios e mudanças reais no Jira.

Fontes consultadas: [FT board](https://feneme.atlassian.net/jira/software/projects/FT/boards/1), FT-50, FT-112, FT-124, descrições da Sprint 4 e metadados GitHub, com recorte em 30/11/2026. O [snapshot](evidencias-planejamento.json) permite conferir contagens, estimativas e recorte do CI.
