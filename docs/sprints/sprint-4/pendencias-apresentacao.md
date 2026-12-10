# Pendências por integrante para a apresentação de 01/12

> Registro posterior do PO em 10/12: [conferência consolidada](conferencia-po-devops-review.md), [aceite funcional da FT-120](aceite-po-sprint-4.md) e [validação de rotas/mapa](roteiro-validacao-mapa-real.md). O quadro abaixo preserva o contexto histórico da Planning.

**Conferência:** 30/11/2026. **Sprint 4:** 01 a 10/12. Este quadro trata da preparação exigida para a Planning e dos encaminhamentos da sprint. Código e medições previstos para os dez dias não precisam estar concluídos antes da Planning.

## Exigências da professora

| Exigência para a Planning | Situação conferida | Ação restante |
| --- | --- | --- |
| Backlog da sprint no Jira | 15 itens / 46 SP, priorizados por dependência e valor | Abrir Sprint 4 no board |
| US no padrão, Gherkin e estimativas | FT-117, FT-118 e FT-120 têm US, critérios e estimativas aprovadas | QA conferir rastreabilidade; esclarecer dependências abertas |
| Pronto para a sprint, Sprint, Release e responsável | 15 itens com campos completos; 12 Pronto e três em andamento (FT-115, FT-116 e FT-67) | Manter o estado real dos trabalhos já iniciados |
| Capacidade, compromisso e disponibilidade | Grupo já confirmou que assume o trabalho atribuído | Registrar esse alinhamento na ata, sem nova coleta de horas |
| Condições restantes da DoR | Regras PO, senha e diretriz do legado documentadas | Evidência Google, fixtures/QA, alinhamento técnico e formalização do objetivo |
| DoD apresentada ao time | Material e referência oficial preparados; critérios mantidos | José abre a planilha, apresenta e registra a resposta real na reunião |
| Papéis da release no plano | PO/DevOps Lethycia; QA João; SM José registrados | Cada papel apresenta seu encaminhamento |

Não declarar a DoR completa enquanto seus checkpoints específicos continuam abertos. As pendências abaixo identificam quem produz a evidência e o que pode ser preparado em paralelo.

## Lethycia — PO e DevOps

### Preparação resolvida pela assistente

- Regras RN-01 a RN-07 e fronteiras confirmadas documentalmente na FT-118.
- Diretriz de preservar/arquivar o legado registrada na FT-119.
- Requisito e critérios da FT-96 revisados pelo PO.
- Escopo de testes conferido na FT-125, com insumos de casos de fronteira.
- Objetivo preparado atualizado no Jira, preservando datas e estado futuro.
- Backlog, dependências, compromisso do grupo, blocos, papéis, CI, homologação e roteiro documentados.
- Proteção da main revalidada: uma aprovação e checks obrigatórios; regras também para administradores.
- PR preparada com modelo oficial. Aprovação independente continua aberta.

Fontes e detalhes: [decisões do PO](decisoes-po-pre-planning.md), [preparação](preparacao-po-devops.md), [roteiro](roteiro-apresentacao-po-devops.md), [linha de base DevOps](../../releases/release-3/linha-base-devops.md).

### Ações que precisam acontecer ao vivo ou após evidência de outra pessoa

1. Na apresentação, mostrar objetivo, prioridade/valor e dependências no Jira; usar o roteiro pronto.
2. Responder aos quatro pontos da FT-112 com a professora e registrar a resposta real: abstração da refrigeração/catálogo, quantidade real de rotas, indicação térmica com decisão do Gestor e itens desejáveis. As premissas atuais estão documentadas; a confirmação docente ainda não foi registrada.
3. Com o plano FT-10 atualizado por João, registrar a revisão dessa versão; não aprovar documento ainda não entregue.
4. Acompanhar a evidência de orçamento de João e a própria execução local quando existir integração. Acesso de leitura já foi relatado no Jira; execução funcional futura não foi declarada feita.
5. Obter revisão independente da PR 64 antes do merge, pelos integrantes autorizados.

**Durante a sprint:** FT-118, FT-121 e FT-96 (13 SP). A implementação dessas tarefas continua planejada nos blocos.

## João Paulo — QA e responsável pela conta Google

### 1. Orçamento e acesso — FT-115 / FT-116

Antes da apresentação, resolver a evidência ainda ausente do orçamento:

1. Abrir o projeto feneme no Google Cloud com a conta responsável.
2. Em Billing > Budgets & alerts, conferir orçamento de US$ 1, período, escopo do projeto e alertas previstos de 50%, 90% e 100%; conferir destinatários.
3. Anexar à FT-115 evidência com projeto, valor e alertas, ocultando chaves e dados financeiros pessoais.
4. Conferir acesso de leitura da equipe. O comentário 10283 já relata IAM e restrições; atualizar só o que mudou ou carece de evidência.
5. Manter como referência a cota de 100 requisições/dia relatada no comentário 10284. Não aumentar para 300 apenas para coincidir com o exemplo antigo.
6. Registrar na issue o que está liberado e o que será testado após FT-118/FT-120. Rodar o código integrado e comprovar acesso local é trabalho futuro; uma mensagem de compromisso não comprova execução.
7. FT-116 permanece em acompanhamento até falhas/cache serem testados e o residual em FT-8 ser reavaliado. Não encerrar R10 só com print de orçamento.

O orçamento com alertas não é teto automático de cobrança. Ver [guia atualizado](../../devops/google-maps-platform.md).

**Pronto para apresentar:** evidência do orçamento vinculada; acessos e cota identificados; dependência de integração expressa. A assistente não teve acesso ao console Google para executar esse passo pelo dono da conta.

### 2. Matriz e fixtures — FT-125 / FT-10

Preparar o material de QA para a Planning, deixando a execução dos testes para a disponibilidade do código:

1. Abrir o Plano de Testes oficial FT-10; atualizar a mesma matriz com CT ↔ FT-117/118/119/120/121, sucesso, exceção, permissão, migração e fronteiras.
2. Usar os insumos de critérios já conferidos pela PO em [decisões](decisoes-po-pre-planning.md).
3. Recuperar JSON dos spikes, remover quaisquer segredos/metadados sensíveis e versionar fixtures em PR vinculada. Se não estiverem disponíveis, registrar o bloqueio e preparar dados sintéticos explicitamente identificados; não afirmar que são respostas reais.
4. Definir mocks de timeout, 403, 429 e 5xx, cache válido/expirado, menos de três rotas e mapa com polilinhas.
5. Apontar CT manuais a aposentar quando a FT-119 integrar; preservar resultados históricos.
6. Vincular matriz e fixtures na FT-125, solicitar revisão da versão preparada e registrar disponibilidade para o bloco inicial.

**Pronto para apresentar:** mostrar matriz preparada, localização dos dados e estratégia de execução; não preencher aprovação/resultado dos testes antes de executá-los.

### 3. Preparação das medições

- **FT-67:** separar roteiro e forma de cronometragem; combinar participação de cinco pessoas, com uso do formulário integrado quando disponível. Meta vigente: pelo menos quatro das cinco concluem sem ajuda em até três minutos. O grupo de desenvolvimento tem três pessoas, portanto a medição exige participantes adicionais.
- **FT-82:** preparar dez cenários de status em 360 px; executar após os ajustes de José.
- Explicar esses dois roteiros e o bloco em que serão usados. Confirmar a disponibilidade de participantes de teste não reabre a capacidade já confirmada do time.

**Durante a sprint:** FT-115, FT-116, FT-117, FT-120, FT-125, FT-67 e FT-82 (18 SP).

## José Neto — Scrum Master

### 1. Reunião e DoD — FT-124

1. Deixar board, Sprint 4, DoD oficial e roteiro abertos antes de apresentar.
2. Preparar a ata com data, participantes a registrar, objetivo, 15 itens/46 SP, responsabilidades, blocos e dependências.
3. Registrar que o grupo já informou capacidade e compromisso; cada integrante comunica o resultado do bloco, dependência e próximo passo. Não exigir agenda por hora nem nova confirmação de disponibilidade.
4. Apresentar a DoD vigente e registrar na reunião entendimento, dúvidas e concordância efetiva. A apresentação não pode ser assinalada como já feita na véspera.
5. Lançar impedimentos reais no acompanhamento da DoD/FT-124 com impacto, responsável, prazo/encaminhamento e evidência. A planilha externa ainda depende desse preenchimento pelo SM.
6. Formalizar o Sprint Goal e iniciar a Sprint 4 no momento previsto, após as decisões da Planning, preservando o período de 01 a 10/12.

### 2. Dependências e escopo que atravessa sprints

- Confirmar com QA a sequência técnica da FT-119: arquivamento preserva dados e retirada do fluxo manual entra com substituto utilizável. A diretriz da PO já está definida.
- Conferir baseline de 15 itens/46 SP antes de iniciar. Qualquer divisão/reestimativa real precisa de novo registro; não mexer nos números apenas para melhorar o gráfico.
- Confirmar no Jira o resultado real das condições da DoR; status Pronto sozinho não substitui a conferência.
- FT-31 e FT-63 permanecem na Sprint 5 (7 SP), pois dependem da seleção de rotas FT-118 e da comparação térmica FT-57. Conferir que não entram no baseline da S4 e manter seus critérios integrais, sem encerramento parcial.

### 3. Métricas e revisão — FT-126 / PR 64

- Análise comparativa R1/R2 e plano de ações proposto para a R3 preparados em [métricas e ações](metricas-e-acoes.md); ratificação dos encaminhamentos permanece para a Planning.
- Modelo de ata da Planning preparado em [ata da Sprint 4](ata-planning-sprint-4.md); preencher apenas com decisões e participantes reais.

- Preparar a leitura das métricas R1/R2 e as ações da R3, com responsável, resultado esperado e como acompanhar. O acompanhamento até o encerramento pertence à sprint.
- João ou José, como outro integrante, revisa a PR 64: conferir documentação, links, recorte das evidências e template. Registrar review real; somente então integrar com checks verdes.
- Durante a sprint, manter board atualizado a cada mudança e registrar impedimentos até sua resolução.

**Durante a sprint:** FT-33, FT-37, FT-68, FT-119 e FT-126 (15 SP).

## Alinhamento prático por blocos

Mensagem pronta para o grupo, não enviada automaticamente:

> Para a Sprint 4, de 01 a 10/12, já assumimos os 15 itens / 46 SP atribuídos. Vamos trabalhar por blocos de preparação, implementação/integração e validação.
>
> Para amanhã, João traz evidência do orçamento Google, matriz/fixtures e roteiros de QA; José prepara ata, apresentação da DoD e acompanhamento dos bloqueios; Lethycia apresenta backlog, objetivo, regras e situação de DevOps com o material já preparado.
>
> Em cada atualização: estou em ___; dependo de ___; meu próximo resultado verificável é ___; evidência em ___. Se houver impedimento ou mudança real na disponibilidade, comunicar ao SM para ajustar o bloco com o grupo.

## O que permanece para a execução e o fechamento

PR por alteração de código, revisão por outro integrante, CI verde, board atualizado, bugs no modelo e impedimentos acompanhados são práticas durante a sprint. Resultados da DoD, QA, aceites, release notes R3, tag e relatório final devem refletir o incremento realmente entregue até o fechamento da R3. A previsão original era FT-127/S5; o alinhamento de 09/12/2026 mantém a automação na FT-127/S6/R4. A medição de qualidade Q-08 da R3 continua necessária em FT-76/FT-9.

**Situação honesta:** a preparação delegada de PO/DevOps foi adiantada e publicada em PR. Evidência do console Google, atualização/revisão de QA, revisão independente e registros da cerimônia dependem das pessoas indicadas; não foram declarados concluídos.
