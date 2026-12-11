# Ata da Sprint Planning 4 — Feneme

**Data:** 01/12/2026  
**Sprint:** FT Sprint 4 · 01 a 10/12/2026 · Release 3 (Jira Sprint ID 5)  
**Facilitador previsto:** José Araújo Agra Neto — Scrum Master. A presença/facilitação efetiva não foi registrada nas fontes recuperadas.  
**Modalidade:** não registrada.  
**Horário da reunião:** início e término não registrados. O Jira registra o início da sprint às 11h18min30s BRT; esse horário é o início da sprint, não deve ser interpretado como horário de início da Planning.  
**Status do documento:** registro de reunião realizada em 01/12/2026, conforme confirmação do Scrum Master na FT-126 (comentário Jira 10407) e metadados da Sprint 4 no Jira.

> A realização da Planning está confirmada. A ata foi regularizada com as informações documentadas; não se atribuem presenças individuais, falas ou decisões adicionais sem evidência.

## 1. Participantes

| Integrante da equipe R3 | Papel | Registro de presença |
| --- | --- | --- |
| José Araújo Agra Neto | Scrum Master | Presença individual não registrada na ata/fonte recuperada |
| Lethycia Zenaide Queiroz Melo | PO / DevOps | Presença individual não registrada na ata/fonte recuperada |
| João Paulo de Araujo | QA | Presença individual não registrada na ata/fonte recuperada |
| Professora / convidada | Stakeholder | Não há registro recuperado de participação |

## 2. Objetivo da Planning

Validar o backlog preparado para a Sprint 4, esclarecer dependências ainda abertas, apresentar a DoD vigente, registrar o entendimento do time, formalizar o Sprint Goal e iniciar a sprint após as decisões da reunião.

## 3. Sprint Goal

**Objetivo registrado no Jira para a Sprint 4 (ID 5):**

> Permitir que o Gestor cadastre a entrega com cidades, tipo de carga e horário de saída e consulte até três rotas reais e distintas no mapa, com tratamento de falhas e substituição coordenada do cadastro manual de trajetos.

Os metadados da Sprint 4 registram que o objetivo foi preparado pela PO em 30/11/2026 e formalizado com o time na Planning de 01/12. Não foi recuperada uma ata contemporânea que registre alterações de redação ou ressalvas individuais; por isso, esta é a redação final que consta no campo Goal do Jira, sem atribuir falas ou votação específica aos participantes.

## 4. Baseline do backlog

A preparação consultada em 30/11 registra **15 itens / 46 SP** na Sprint 4. A distribuição por integrante é:

| Integrante | Itens | SP |
| --- | --- | ---: |
| Lethycia — PO/DevOps | FT-118, FT-121, FT-96 | 13 |
| João Paulo — QA | FT-115, FT-116, FT-117, FT-120, FT-125, FT-67, FT-82 | 18 |
| José — Scrum Master | FT-33, FT-37, FT-68, FT-119, FT-126 | 15 |
| **Total** | **15 itens** | **46** |

**Estado na preparação:** 12 itens em “Pronto para a sprint” e 3 em andamento (FT-115, FT-116 e FT-67). Manter os estados reais; não reiniciar trabalho já iniciado.

**Resultado documentado:** o baseline da Sprint 4 foi mantido em 15 itens / 46 SP. A preparação da PO registra que a equipe havia confirmado capacidade para assumir as tarefas atribuídas no período de 01 a 10/12. Não foi localizada uma ata contemporânea com registro de votação ou alteração do baseline na reunião; não há mudança de escopo da Planning documentada nas fontes consultadas.

## 5. Capacidade e compromisso

A PO informou em 30/11 que o grupo já confirmou que consegue assumir o trabalho atribuído para o período de 01 a 10/12. O registro desta reunião deve documentar esse alinhamento, sem solicitar nova coleta de horas ou presumir agendas individuais.

**Registro disponível:** em 30/11, a PO informou que a equipe já havia confirmado capacidade para assumir os 15 itens / 46 SP atribuídos. Não foram recuperadas ressalvas individuais, redistribuições ou uma nova deliberação de capacidade feita durante a reunião de 01/12.

## 6. Dependências e limites de escopo

| Sequência / dependência | Encaminhamento a confirmar |
| --- | --- |
| FT-115 / FT-116 → FT-118 | Evidência de orçamento, acesso, cota e tratamento do risco Google antecedem a integração real |
| FT-117 → FT-118 / FT-121 → FT-120 | Cadastro com tipo de carga e saída alimenta a geração de rotas; tratamento de falhas acompanha a integração; mapa depende das rotas |
| FT-119 com FT-118 / FT-120 | Preservar/arquivar dados legados; não retirar o fluxo manual antes de existir substituto utilizável |
| FT-31 / FT-63 | Permanecem na Sprint 5, totalizando 7 SP, para verificação integral após FT-118 e FT-57; não fazem parte do baseline de 15 itens / 46 SP da Sprint 4 |

**Resultado do alinhamento técnico FT-119 entre executor e QA:** confirmado: o QA concordou com a sequência proposta. A execução deve preservar/arquivar os dados legados e manter o fluxo manual até que o substituto por rotas automáticas esteja utilizável.  
**Registro disponível:** a concordância do QA com a sequência de preservação/arquivamento dos dados legados e manutenção do fluxo manual até que o substituto automático estivesse utilizável foi confirmada pelo Scrum Master. Não foram recuperados prazo adicional ou responsável nominal acordado durante a Planning, além das atribuições já existentes no backlog.

## 7. Definition of Done (DoD)

**Arquivo analisado:** planilha enviada para esta preparação, Feneme_Definition_of_Done_Preenchida_1.xlsx, com três abas: “Acordo da equipe”, “DoD da Sprint” e “DoD da Release”. A planilha deve ser aberta na Planning junto da FT-124.

### DoD da Sprint — critérios existentes

A aba “DoD da Sprint” contém 25 critérios numerados. A coluna “Sprint 4” está em branco; portanto, nenhum resultado da Sprint 4 foi presumido. Os critérios estão organizados assim:

| Nº | Critério |
| ---: | --- |
| 1 | Sprint Goal atingido ou desvio justificado nas observações |
| 2 | Todas as US marcadas como concluídas atendem à DoD de US acordada pela equipe |
| 3 | Itens não concluídos voltaram ao backlog, com a pendência registrada na issue |
| 4 | Incremento demonstrado ao PO na Sprint Review |
| 5 | Aceite ou rejeição de cada US registrado nas issues |
| 6 | Pipeline de CI verde na branch principal ao fim da sprint |
| 7 | Bugs encontrados na sprint registrados com evidências e severidade |
| 8 | Nenhum bug crítico ou alto em aberto sem plano de tratamento |
| 9 | Regressão dos itens afetados executada |
| 10 | Board do Jira atualizado (status, responsável, story points, sprint e vínculos) |
| 11 | Sprint Planning realizada, com plano da sprint e Sprint Goal |
| 12 | Ata da Review em docs/sprints/ |
| 13 | Ata da Retrospectiva em docs/sprints/, com ações, responsáveis e prazos |
| 14 | Ações da retrospectiva anterior acompanhadas |
| 15 | Impedimentos registrados com status e resolução |
| 16 | Métricas da sprint registradas (burndown e velocity) |
| 17 | Backlog repriorizado pelo PO |
| 18 | Planilha de riscos atualizada |
| 19 | Itens da próxima sprint com critérios de aceite escritos e estimados (DoR) |
| 20 | Funcionalidades respeitam as permissões dos perfis Gestor e Motorista, quando aplicável |
| 21 | Funcionalidades concluídas verificadas pela equipe, sem falhas críticas conhecidas |
| 22 | Falhas nas APIs externas (Open-Meteo e, a partir da R3, Google Routes/Maps) apresentam mensagem adequada, sem expor detalhes técnicos ou chaves e sem impedir as demais operações, quando aplicável |
| 23 | Atualizações de status e histórico das entregas persistem corretamente no banco e podem ser consultadas posteriormente, quando aplicável |
| 24 | Testes automatizados no CI não fazem chamadas reais às APIs Google/Open-Meteo (usam mocks/fixtures) e nenhuma chave de API é versionada |
| 25 | Telas que exibem temperatura informam que se trata de previsão do ambiente (Open-Meteo), não de temperatura medida da carga, quando aplicável |

Os critérios 1–19 estão distribuídos entre meta/entregas, qualidade/integração, gestão/cerimônias e métricas/planejamento. Os critérios 20–25 são critérios adicionais da equipe. A aprovação coletiva da DoD já foi confirmada. Na Planning, apresentar os 25 critérios para alinhamento operacional e registrar eventuais dúvidas ou alterações futuras, sem reabrir a aprovação já concedida.

### Inconsistência no registro do acordo

Na aba “Acordo da equipe”, a planilha identifica a versão 2.1 – proposta, com acordo indicado para a Sprint 3 / Planning 3, responsável pela manutenção como Lethycia — Scrum Master, e assinaturas antigas: José — QA; João Paulo — PO/DevOps; Lethycia — SM. Esses papéis não correspondem à rotação da R3 registrada no planejamento atual (José — SM; João Paulo — QA; Lethycia — PO/DevOps).

O histórico da planilha registra a versão 2.1 como aprovada pela equipe em 26/11/2026, embora o cabeçalho ainda a chame de proposta e a referência à Planning 3 permaneça. Foi confirmado que houve aprovação coletiva da DoD. Portanto, considerar a DoD aprovada e vigente; a inconsistência de cabeçalho, referência de Planning e papéis é documental e deve ser corrigida em revisão, preservando o histórico e sem alterar retroativamente as assinaturas. Papéis atuais da R3: José — SM; João Paulo — QA; Lethycia — PO/DevOps.

### DoD da Release

A aba “DoD da Release” mantém critérios separados para entrega da versão, documentação, gestão/rotação de papéis e itens exclusivos da Release 4. A coluna Release 3 está em branco. Não preencher resultados da Release 3 antes das evidências e do fechamento correspondente.

### Registro de confirmações e ajustes

- Aprovação coletiva da DoD: **confirmada**.
- Concordância do QA com a sequência da FT-119: **confirmada**.
- A divergência de cabeçalho/papéis da aba “Acordo da equipe” permanece como ajuste documental; atualizar em revisão, sem alterar o histórico.

**A aprovação coletiva da DoD e a concordância do QA com a sequência FT-119 estão confirmadas.** Isso não antecipa os resultados de Sprint 4/Release 3: durante a execução e na Review, preencher cada critério com Sim/Não/N/A e evidência, conforme a regra da planilha.

## 8. Impedimentos e riscos levantados

| Impedimento / risco | Impacto no objetivo ou sprint | Responsável | Prazo / próximo passo | Evidência / status |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

Registrar somente impedimentos reais. Para cada um, identificar impacto, responsável, prazo/encaminhamento e evidência. Atualizar o acompanhamento da DoD/FT-124.

## 9. Decisões e ações

| # | Decisão / ação | Responsável | Prazo acordado | Como verificar |
| --- | --- | --- | --- | --- |
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |

## 10. Início da Sprint — conferência posterior dos metadados Jira

- Sprint 4 iniciada no Jira: **Sim**.
- Horário registrado pelo Jira: **01/12/2026 às 11h18min30s BRT** (14h18min30s UTC). Esse é o início formal da sprint, não o horário da reunião Planning.
- Sprint Goal registrado no Jira: **Sim**, com a redação reproduzida na seção 3; o campo informa formalização com o time na Planning de 01/12.
- Baseline: **15 itens / 46 SP**.
- Alterações documentadas no baseline durante a Planning: **nenhuma alteração registrada**. Os bugs FT-128 e FT-129 foram adicionados posteriormente como escopo adicional, fora do baseline.
- Link do board / Sprint: https://feneme.atlassian.net/jira/software/projects/FT/boards/1

## 11. Encaminhamentos pós-Planning

| Encaminhamento | Responsável | Prazo | Situação |
| --- | --- | --- | --- |
| Vincular esta ata à FT-124 e ao material da Sprint 4 | José — SM | Após a reunião | Pendente |
| Atualizar a FT-124 com dúvidas, decisões e impedimentos reais da DoD | José — SM | Após a reunião e durante a S4 | Pendente |
| Registrar decisões de produto e eventuais mudanças de escopo | Lethycia — PO | Após a reunião, se houver | Pendente |
| Vincular matriz/fixtures e plano de execução de QA | João — QA | Conforme FT-125 | Pendente |
| Acompanhar board, dependências e impedimentos até a Review | José — SM | Durante a S4 | Pendente |

## 12. Validação e limitações do registro

- **Realização da Planning:** confirmada pelo Scrum Master na FT-126, comentário 10407, em 10/12/2026; a Sprint 4 também possui metadados de início/Goal no Jira.
- **Horário de início e término da reunião, modalidade e lista de presença:** não recuperados nas fontes consultadas. Não foram inferidos a partir do horário de início da sprint.
- **Sprint Goal:** redação final conforme campo Goal da Sprint 4 no Jira; os metadados registram formalização com o time na Planning.
- **Capacidade:** confirmação de 15 itens / 46 SP informada pela PO em 30/11 e preservada no baseline.
- **DoD:** aprovação coletiva já confirmada em 26/11/2026; esta ata não a reapresenta como votação ocorrida na Planning.
- **Sequência FT-119:** concordância do QA confirmada pelo Scrum Master; detalhes e horário da conversa não recuperados.
- **Revisão pelos participantes e correções solicitadas:** não há registro recuperado de validação posterior da ata. Solicitar conferência da equipe antes de marcar o documento como ratificado.

**Versão:** regularização documental em 10/12/2026. Fontes: Jira FT-126, comentário 10407; metadados da Sprint 4 (ID 5); preparação PO/DevOps de 30/11; confirmação de aprovação coletiva da DoD e concordância QA/FT-119 já registradas no planejamento.

---

**Referências:** [FT-124](https://feneme.atlassian.net/browse/FT-124) · [FT Sprint 4](https://feneme.atlassian.net/jira/software/projects/FT/boards/1) · [preparação PO/DevOps](preparacao-po-devops.md) · [pendências por integrante](pendencias-apresentacao.md) · [métricas e ações R1/R2 → R3](metricas-e-acoes.md).
