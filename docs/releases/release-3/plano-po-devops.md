# Plano de trabalho de PO e DevOps da Release 3

**Responsável:** Lethycia Zenaide Queiroz Melo · **R3:** 01 a 22/12/2026 · **Sprints:** 4 e 5 · **Preparado em:** 30/11/2026 · **Alinhamento S5/S6:** 09/12/2026.

A R3 deve permitir consultar rotas reais e comparar sua exposição prevista ao calor, com decisão final do Gestor. PO mantém escopo, prioridades e aceites; DevOps mantém integração, homologação, versionamento e evidências. Os papéis de SM e QA continuam separados: José Araújo Agra Neto e João Paulo de Araujo, respectivamente.

## Prioridade e valor do produto

| Etapa | Itens | Valor e condição |
| --- | --- | --- |
| Pré-requisitos S4 | FT-115 e FT-116 | Acesso seguro ao Google, orçamento/cotas e tratamento do R10 antes da integração |
| Fluxo principal S4 | FT-117, FT-118, FT-120 | Cadastro com carga/saída, rotas reais e mapa |
| Substituição coordenada | FT-119 | Remover o fluxo manual junto da entrada do substituto, preservando dados conforme decisão de migração |
| Qualidade S4 | FT-121, FT-33, FT-67, FT-125 | Confiabilidade, regras, segurança, usabilidade e preparação dos testes |
| Acompanhamento S4 | FT-126 e FT-124 | Métricas, impedimentos e DoD com SM |
| Diferencial S5 | FT-57 | Comparação térmica e destaque de menor exposição; persistência da escolha FT-122 na S6 |
| Verificação S5 | FT-31 e FT-63 | Determinismo e risco R04 após FT-118 e FT-57, com todos os critérios de seleção e cálculo térmico |
| Acessibilidade S5 | FT-101 | Login, cadastro, mapa e comparação térmica disponíveis; extensão das telas da S6 na FT-130 |
| Qualidade R3 | FT-76 e FT-9 | Medição Q-08 reproduzível, com universo, resultado e limitações; automação FT-127 na S6/R4 |

O [registro da Planning 4](../../sprints/sprint-4/preparacao-po-devops.md) reúne os 15 itens / 46 SP atribuídos e assumidos pelo time, conforme confirmação informada pela PO em 30/11. A execução será organizada por blocos de trabalho de 01 a 10/12. Se a Sprint 4 atrasar, proteger FT-57 na Sprint 5 e discutir o replanejamento de FT-98/FT-99, conforme [Release 3 no Jira e FT-112](https://feneme.atlassian.net/browse/FT-112). O escopo atual segue a decisão da PO de manter na S4 os itens concluíveis com as dependências disponíveis nessa sprint.

## Durante a sprint

Aplicar a DoD vigente, sem alteração dos critérios nesta preparação. Os resultados da R2 não preenchem automaticamente os critérios da R3.

| Evento | Ação de PO/DevOps | Evidência e papel associado |
| --- | --- | --- |
| Mudança de escopo ou dúvida de regra | Responder na issue e registrar decisão, motivo e impacto | FT-112 e US afetadas; PO |
| Início ou mudança de situação | Manter a issue coerente com o trabalho real | Board atualizado pelo executor; SM acompanha |
| Alteração no código | Abrir PR para main, vinculada à issue, com teste e documentação aplicáveis | [Template FT-51](../../../.github/PULL_REQUEST_TEMPLATE.md); aprovação de outro integrante |
| Falha de CI | Registrar run, primeiro horário da falha, detecção, responsável, correção e primeiro sucesso verificado | Tabela de incidentes abaixo; não integrar com checks vermelhos |
| Integração | Verificar CI do commit e deploy automatizado | SHA da main = SHA no health check |
| Bug encontrado | Usar o modelo oficial; não transformar impedimento de acesso em bug sem reprodução | [Modelo de bug](../../modelos/MODELO_BUG.md); QA verifica |
| Impedimento | Registrar impacto, responsável, prazo e vínculo no acompanhamento da DoD | FT-124 e FT-126; SM acompanha |
| Review | Conferir critérios e QA; decidir aceite/rejeição de cada item | Decisão na própria issue com evidências |
| Fechamento | Conferir DoD, relatório, tag, release e notas | Publicar apenas após decisões e checks do commit final |

### Registro de impedimentos

| Identificador ou vínculo | Situação no início da R3 | Responsável e encaminhamento |
| --- | --- | --- |
| FT-115 / FT-116 | Orçamento/alertas, acesso e validação local ainda com evidências pendentes; R10 residual 12 | João Paulo, responsável da conta, com acompanhamento de Lethycia; concluir pré-requisitos antes de integrar FT-118 |
| FT-118 / FT-120 | Dependência da configuração e contrato de rotas; parâmetros confirmados pelo PO em 30/11 | PO esclarece regras; executores integram conforme o mapa de dependências |
| FT-119 | PO definiu preservar/arquivar dados; sequência técnica ainda precisa de conferência | José e QA conferem migração e entrada coordenada do substituto |
| FT-125 | Fixtures e matriz precisam cobrir os fluxos novos | João Paulo, QA; preparar antes da integração |
| Proteção da main | Proteção revalidada por API em 30/11 | Uma aprovação obrigatória, checks backend/frontend/E2E e regras para administradores; manter durante as integrações |

Essas pendências devem ser acompanhadas na FT-124/FT-126. Esta lista não afirma que as planilhas externas já foram preenchidas.

## Pipeline da R3 e evolução na R4

Reutilizar o [workflow existente](../../../.github/workflows/ci.yml) e o [guia de homologação](../../devops/homologacao.md).

1. Manter backend, build frontend, E2E e segurança como pré-requisitos do deploy em push na main.
2. Usar mocks de Google Routes, Maps e Open-Meteo; versionar apenas fixtures sanitizadas. A retirada dos cenários manuais na FT-119 deve entrar junto dos testes do novo fluxo.
3. Na FT-127 (Sprint 6 / R4), combinar com QA/PO ferramenta, módulos elegíveis, exclusões e meta de cobertura. A referência proposta é ≥70%; não criar bloqueio por percentual sem decisão registrada.
4. Na R3, registrar a medição reproduzível da Q-08 (FT-76/FT-9), com linhas cobertas/elegíveis e limitações; a publicação recorrente automática no CI será entregue pela FT-127 na S6. Um passo de testes frontend ignorado por ausência de script não equivale a teste unitário aprovado.
5. Confirmar disponibilidade e validade do banco, variáveis, cotas e restrições da hospedagem antes das demonstrações.
6. Reproduzir deploy e conferir o health check do SHA esperado. Rollback de código não desfaz automaticamente migração de banco.
7. Preservar segredos nos locais previstos no guia; não publicar chaves, senhas, URL de banco ou Deploy Hook em issues, evidências ou arquivos.

A implementação da FT-127 fica planejada para a Sprint 6 / Release 4, conforme alinhamento de 09/12/2026. A medição Q-08 da R3 permanece necessária; a ausência de automação recorrente deve constar como limitação, com evidência da forma de medição disponível. O registro não declara implementação ou aceite.

A escolha persistida FT-122 e o resumo FT-100 também ficam na S6; a FT-101 cobre as telas disponíveis na S5, com extensão FT-130 na S6. FT-94/FT-97 ficam no backlog desejável. Ver [alinhamento das sprints](../../sprints/sprint-5/alinhamento-sprints-5-6.md).

### Registro de resposta a falhas

| Run com falha | Detectada em | Responsável | Causa confirmada | PR/commit de correção | Run recuperado e horário | Intervalo e limitação |
| --- | --- | --- | --- | --- | --- | --- |
| A preencher quando ocorrer | — | — | — | — | — | Medir do evento definido ao sucesso; não usar apenas diferença entre números de run |

Registrar os horários em BRT ou UTC de forma consistente. Distinguir tempo de detecção, tempo de correção e espera de fila/deploy; comparar universos iguais no relatório da release.

## Modelo de decisão de aceite na issue

> **Review da R3 — data real:** ...
>
> **História e versão/commit demonstrado:** ...
>
> **Critérios verificados:** ...
>
> **Evidência QA, testes, PR e CI:** ...
>
> **Conferência da DoD:** ...
>
> **Decisão do PO:** aceita / rejeitada / aceita com condição explícita.
>
> **Fundamento, ressalvas e encaminhamento:** ...
>
> **Responsável e prazo para a condição:** ...

Usar uma decisão por item e manter o histórico de rejeições/condições. Aceite de produto, validação de QA e conclusão da DoD são registros diferentes. Não marcar aceites futuros a partir desta preparação.

## Entregas por release e situação

| Release | Entrega de PO | Entrega de DevOps | Situação ou próximo marco |
| --- | --- | --- | --- |
| R1 | Backlog, prioridades, objetivo, DoD e notas | Repositório, templates, CI e ambiente documentado | [v1.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v1.0.0); manter ressalvas e conferência histórica |
| R2 | Refinamento pós-Review, aceites, objetivos S2/S3 e notas | Homologação automatizada, relatório, tag e release | [v2.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v2.0.0); carryovers Google/R10 encaminhados à R3 |
| R3 | Repriorização motivada, comparação térmica, aceite e notas do incremento real | Medição Q-08 reproduzível com limitações, deploy repetível, resposta a falhas e release versionada | Execução e fechamento pendentes das Sprints 4/5 |
| R4 | Registro da escolha, resumo, horários, extensão de acessibilidade e comunicação do valor no Demo Day | Automação Q-08 (FT-127), homologação estável, infraestrutura reproduzível e relatório final | Preparar conforme FT-102 a FT-105, na Sprint 6 |

Os documentos históricos da R1/R2 não são reescritos para parecerem entregas da R3. Fontes: [aceite do PO da S3](../release-2/aceite-po-sprint-3.md), [pipeline R2](../release-2/relatorio-pipeline.md), [FT-50](https://feneme.atlassian.net/browse/FT-50), [FT-112](https://feneme.atlassian.net/browse/FT-112) e [FT-124](https://feneme.atlassian.net/browse/FT-124).

## Preparação das release notes e versionamento da R3

Antes do fechamento, preencher: versão/tag acordada; commit exato e CI; funcionalidades aceitas e valor ao Gestor/Motorista; correções; migrações e compatibilidade; limitações; URL de homologação; pendências e destino.

A tag e a GitHub Release da R3 só devem ser criadas depois da Review, dos aceites aplicáveis, da DoD e da validação do commit final. Não foi publicada uma R3 antecipada.

## Registro funcional do PO da Sprint 4 — 10/12/2026

O [registro funcional e aceite](../../sprints/sprint-4/aceite-po-sprint-4.md), a [conferência de PO/DevOps](../../sprints/sprint-4/conferencia-po-devops-review.md) e a [validação do mapa](../../sprints/sprint-4/roteiro-validacao-mapa-real.md) consolidam as evidências da Sprint 4. A FT-120 foi aceita com mapa real em desktop e evidência anterior com mocks em 360 px. A PO confirmou o funcionamento da homologação e informou o preenchimento da DoD no Jira. A organização do produto permanece alinhada à PR #80: comparação térmica na S5 e registro da escolha/resumo na sequência da S6.
