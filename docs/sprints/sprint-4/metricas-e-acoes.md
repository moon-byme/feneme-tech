# Métricas R1/R2 e plano de acompanhamento — Sprint 4 / R3

**Responsável:** José Araújo Agra Neto — Scrum Master da R3  
**Preparação:** 30/11/2026  
**Sprint de acompanhamento:** FT Sprint 4 · 01 a 10/12/2026  
**Rastreabilidade:** FT-126, FT-124, FT-8 e retrospectiva da Release 2.

> Este documento separa métricas históricas verificadas, interpretações e ações propostas. Os números de status do Jira não são automaticamente velocity validada pela DoD. As ações propostas devem ser ratificadas na Planning; os resultados da Sprint 4 serão preenchidos durante e após sua execução.

## 1. Comparação das métricas históricas

### 1.1. Entrega por status e aceite funcional

| Indicador | Release 1 | Release 2 | Observação |
| --- | ---: | ---: | --- |
| Sprints incluídas | 1 | 2 | R1: Sprint 1; R2: Sprints 2 e 3 |
| Issues em Concluído no recorte final | 23/23 | 26/26 | Status do Jira |
| SP em Concluído por status | 64 SP | 84 SP | R2: 36 SP na S2 + 48 SP na S3 |
| Histórias funcionais com aceite do PO | 5 | 9 | Recorte funcional, distinto do total operacional |
| SP funcionais com aceite do PO | 15 SP | 31 SP | Aceite do PO não substitui a conferência integral da DoD |
| Velocity integral validada pela DoD | Não consolidada como total único | Não consolidada como total único | Não inventar um número de DoD a partir do status Done |

**Leitura:** a R1 encerrou uma sprint com 64 SP por status. A R2 encerrou duas sprints com 84 SP por status, média operacional de 42 SP por sprint (36 SP na S2 e 48 SP na S3). Esses números não devem ser comparados como capacidade equivalente sem considerar a quantidade de sprints, o escopo, as dependências, as mudanças e o critério de conclusão. Para a R3, usar o baseline real da Sprint 4 e acompanhar a evolução, sem transformar a velocity histórica em meta automática.

Na R1, quatro US foram movidas para Done em 26/10 antes do merge do PR #1 e sem a DoD da US integralmente marcada; portanto, os 64 SP são exclusivamente por status. Na R2, a FT-58 (2 SP) preserva a ressalva histórica de revisão do PR original. O subtotal de 31 SP com aceite do PO inclui esse recorte funcional, mas não comprova a DoD integral de todos os itens. A velocity por DoD exige conferência dos critérios/evidências por issue; não pode ser inferida do total Done nem do aceite funcional.

### 1.2. Burndown e distribuição das entregas

| Recorte | Evidência observada | Interpretação / limite |
| --- | --- | --- |
| R1 — Sprint 1 | 64 SP permaneceram sem redução nos cinco primeiros dias; 51 SP em 26/10, 49 SP em 28/10 e 0 SP no estado final de 29/10 | Entregas concentradas nos últimos dias; a consulta intermediária das 20h10 de 29/10 ainda mostrava 36 SP restantes |
| R2 — Sprint 2 | 36 SP no escopo final após entradas/saídas; o burndown caiu principalmente nos últimos dias e mostrou 0 SP restantes na captura de 12/11 | 40 SP reconstruídos + 4 SP de entradas − 8 SP de saídas = 36 SP; 40 SP não é valor inicial confirmado pelo gráfico nativo |
| R2 — Sprint 3 | 58 SP selecionados na Planning; 10 SP transferidos; escopo final de 48 SP. Em 26/11, uma fotografia registrava 38/48 SP; posteriormente, 48/48 SP em Concluído | A redução do escopo não deve ser confundida com entrega; o gráfico S3 contém pontos intermediários aproximados |

**Conclusão de processo:** nas duas releases houve concentração de atualizações/entregas no fim das sprints. Na R3, acompanhar o fluxo por blocos e atualizar Jira, PRs e evidências durante a execução, em vez de consolidar tudo apenas no fechamento.

### 1.3. Alterações de escopo

| Recorte | Escopo inicial | Entradas | Saídas | Escopo final |
| --- | ---: | ---: | ---: | ---: |
| R1 — Sprint 1 | 64 SP | Não identificadas no relatório | Não identificadas no relatório | 64 SP |
| R2 — Sprint 2 | 40 SP (reconstrução das issues) | +4 SP (FT-56 e FT-58) | −8 SP (FT-32 e FT-33) | 36 SP |
| R2 — Sprint 3 | 58 SP | 0 SP | −10 SP (FT-32, FT-67, FT-115 e FT-116) | 48 SP |
| R2 — agregado | 98 SP | +4 SP | −18 SP | 84 SP |

**Leitura:** as alterações da R2 tiveram justificativas e dependências, mas mudaram a trajetória do burndown. Na R3, preservar o baseline de **15 itens / 46 SP** da Sprint 4. Toda mudança real deve registrar issue, motivo, pontos afetados, impacto nas dependências, decisão do PO/time e atualização do Jira/documentos. FT-31 e FT-63 estão na Sprint 5, totalizando 7 SP, e não integram o baseline da Sprint 4.

### 1.4. Revisão de Pull Requests

| Indicador | R1 | R2 |
| --- | ---: | ---: |
| PRs com aprovação externa antes do merge | 0/10 (0%) | 33/35 (94,3%) |
| Sprint 3, recorte específico | — | 19/19 (100%); 18/18 (100%) no recorte estrito da main |

Na R1, a ausência de revisão pré-merge foi um impedimento importante. Na R2, houve melhora expressiva: as duas PRs sem aprovação prévia (#11 e #12) são anteriores à proteção da main; #11 recebeu aprovação 16 segundos após o merge. Na Sprint 3, todas as 19 PRs do recorte #39–#57 tiveram aprovação externa prévia; a #42 foi integrada primeiro à feature e chegou à main pela #43. A PR #58 não integra esse denominador.

**Ação R3:** manter 100% das PRs com aprovação de outro integrante antes do merge, checks obrigatórios verdes e branch de destino conferida. Não considerar review após merge como aprovação prévia.

## 2. Lições e encaminhamentos da retrospectiva R2

A retrospectiva da R2 registrou como pontos de melhoria:
- distribuir documentação, métricas e evidências ao longo da sprint;
- acompanhar capacidade e mudanças de escopo antes e durante o compromisso;
- manter revisão independente e CI antes do merge;
- atualizar matriz de testes, registrar defeitos e retestes;
- antecipar validações de infraestrutura e dependências;
- registrar limitações metodológicas das medições.

A equipe ratificou as avaliações qualitativas da retrospectiva em 26/11. A revisão de riscos R01–R10 não foi realizada na reunião e ficou delegada a José e João Paulo; não tratar essa revisão como concluída sem evidência na FT-8/planilha.

## 3. Plano de ações proposto para a R3

**Estado inicial:** propostas para ratificação na Planning de 01/12. Os prazos abaixo correspondem aos marcos da Sprint 4 ou da Sprint 5; não são registros de execução já realizada.

| # | Ação de melhoria | Responsável | Prazo / frequência | Critério de verificação | Rastreabilidade |
| --- | --- | --- | --- | --- | --- |
| 1 | Atualizar issue, PR, evidências e documentação junto com a execução, sem acumular a consolidação no fim | Todos; acompanhamento de José (SM) | Durante a S4; conferência nos blocos e na Review | Issues com status, responsável, PR/evidência e impedimentos atualizados no momento da mudança | FT-124 / FT-126 |
| 2 | Acompanhar o baseline e registrar toda alteração de escopo com justificativa e impacto | José (SM), com decisão do PO e acordo do time quando aplicável | A cada mudança; consolidar na Review de 10/12 | Baseline de 15 itens / 46 SP preservado ou alterações documentadas e aprovadas; Jira e documentos coerentes | FT-126 / FT-124 |
| 3 | Manter revisão independente e CI antes de cada merge | Autores e revisores; José monitora o fluxo | Em toda PR da S4 | 100% das PRs com aprovação de outro integrante antes do merge e checks obrigatórios verdes | FT-126 / proteção da main |
| 4 | Fazer acompanhamento de progresso e impedimentos por blocos, registrando impacto, responsável, prazo e evidência | José (SM); cada responsável atualiza seu item | Durante a S4; revisar em cada alinhamento do time | Nenhum impedimento conhecido sem responsável e próximo passo; mudanças de estado refletidas no board | FT-124 / FT-126 |
| 5 | Confirmar com QA a sequência de migração e substituição do fluxo manual, preservando dados legados e evitando indisponibilidade funcional | José (executor) e João (QA); decisão de produto com Lethycia (PO) | Antes da retirada de telas/endpoints; durante FT-119 | Migração testada com dados anteriores; arquivo/preservação documentada; fluxo substituto FT-118/FT-120 utilizável antes de retirar o antigo | FT-119 |
| 6 | Conferir a experiência móvel de consulta/atualização de status | José (FT-37/FT-68); João executa QA | Após ajustes; até o fechamento da S4 | 10/10 cenários em viewport de 360 px, sem rolagem horizontal nem controles ocultos; evidências anexadas e risco reavaliado | FT-37 / FT-68 / FT-82 / FT-8 |
| 7 | Manter a rastreabilidade do driver de segurança e revalidar novos fluxos quando estiverem disponíveis | José; QA por João | S4 para conferência do escopo existente; novo fluxo quando FT-57 estiver disponível na S5 | Evidências Q-06 existentes preservadas; nenhuma exposição indevida; não declarar verificação da US-09 antes de sua implementação | FT-33 / FT-57 |
| 8 | Concluir a atualização da matriz/fixtures e formalizar defeitos e retestes | João (QA); acompanhamento de José | Durante S4, conforme integração do código | CT vinculados às issues, fixtures sanitizadas, bugs com severidade e reteste rastreável | FT-125 / FT-10 |
| 9 | Acompanhar a dependência Google antes da integração de rotas e preservar o tratamento do risco residual | João (conta Google/QA) e Lethycia (DevOps); José monitora | Evidência antes da integração; testes funcionais após FT-118/FT-120 | Orçamento/alertas, acesso e cota comprovados; falhas/cache testados; risco R10 reavaliado na FT-8 | FT-115 / FT-116 / FT-121 |
| 10 | Automatizar a medição de cobertura do pipeline; manter coleta Q-08 na R3 | Lethycia (responsável atual da FT-127), com QA/PO da release | Sprint 6 / R4 (alinhado em 09/12; previsão original S5) | Universo, ferramenta e meta acordados antes de transformar percentual em bloqueio | FT-127 |

### 3.1. Ações que dependem de ratificação na Planning

Registrar na ata se o time concorda com os responsáveis, prazos e critérios propostos. Alterações acordadas devem ser refletidas nesta tabela e nas issues correspondentes. Não registrar concordância por antecipação.

## 4. Acompanhamento durante a Sprint 4

### 4.1. Fotografia diária do board

Preencher a partir dos dados reais do Jira, sem estimar pontos concluídos:

| Data | Issues concluídas / total | SP concluídos / baseline | Itens em andamento | Alterações de escopo | Impedimentos novos/abertos | Evidência |
| --- | --- | --- | --- | --- | --- | --- |
| 01/12 | — | — / 46 | — | — | — | — |
| 02/12 | — | — / 46 | — | — | — | — |
| 03/12 | — | — / 46 | — | — | — | — |
| 04/12 | — | — / 46 | — | — | — | — |
| 05/12 | — | — / 46 | — | — | — | — |
| 06/12 | — | — / 46 | — | — | — | — |
| 07/12 | — | — / 46 | — | — | — | — |
| 08/12 | — | — / 46 | — | — | — | — |
| 09/12 | — | — / 46 | — | — | — | — |
| 10/12 | — | — / 46 | — | — | — | — |

### 4.2. Registro de impedimentos

| ID | Data | Descrição | Impacto | Responsável | Prazo / próximo passo | Status / resolução | Evidência |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |

### 4.3. Indicadores a fechar na Review/Retrospectiva

- Escopo inicial e final em issues/SP, com entradas e saídas justificadas.
- Pontos concluídos por status, separados de pontos que cumpriram a DoD.
- Histórias funcionais aceitas pelo PO, em subtotal separado.
- PRs com aprovação pré-merge / total de PRs integradas.
- Distribuição das entregas ao longo da sprint, usando histórico real do Jira.
- Impedimentos: quantidade, impacto, tempo até resolução quando houver dados e pendências.
- Ações da retrospectiva: concluídas, em andamento, não iniciadas ou transferidas, com evidência.

Não publicar percentuais sem denominador e recorte explícitos. Não tratar “Done” como sinônimo de DoD integral ou aceite funcional.

## 5. Referências e fontes

- [Métricas da Sprint 1 / R1](../sprint-1/metricas-e-impedimentos.md).
- [Métricas consolidadas da Release 2](../../releases/release-2/relatorio-metricas.md).
- [Métricas da Sprint 3](../sprint-3/metricas-e-impedimentos.md).
- [Relatório do pipeline R2](../../releases/release-2/relatorio-pipeline.md).
- [Retrospectiva da Release 2](../../releases/release-2/ata-retrospectiva-release-2-feneme.md).
- [Ata da Planning 4](../../sprints/sprint-4/ata-planning-sprint-4.md).
- [FT-126](https://feneme.atlassian.net/browse/FT-126) · [FT-124](https://feneme.atlassian.net/browse/FT-124) · [FT-8](https://feneme.atlassian.net/browse/FT-8).

## Histórico de revisão

| Data | Versão | Alteração |
| --- | --- | --- |
| 30/11/2026 | 0.1 | Linha de base comparativa R1/R2 e plano de ações proposto para ratificação na Planning 4 |


## 6. Acompanhamento factual e situação ao final da Sprint 4 — atualização de 10/12/2026

A Scrum Master confirmou que a Sprint Planning 4 ocorreu em 01/12/2026. A ata da Planning ainda contém campos em aberto; por isso, permanecem necessários os dados efetivos de participantes, horários, Sprint Goal e eventual ratificação das ações. A PO informou que o SM está consolidando os registros das cerimônias; completar Review e Retrospectiva somente com os fatos, feedbacks e decisões realmente registrados, sem presumir que os modelos em branco comprovem sua realização.

### 6.1. Situação das dez ações propostas

| # | Ação | Situação no corte de preparação do fechamento | Evidência / ressalva |
| --- | --- | --- | --- |
| 1 | Atualizar issue, PR, evidências e documentação durante a execução | Parcialmente evidenciada | Há atualizações de issues, PRs e documentos ao longo da S4. A fotografia diária desta seção 4.1 continua sem preenchimento; não afirmar acompanhamento diário completo sem reconstruir os registros. |
| 2 | Acompanhar baseline e registrar mudanças de escopo | Concluída quanto à reconciliação do escopo | O baseline foi preservado em 15 itens / 46 SP e está 15/15 itens, 46/46 SP em Done no Jira. FT-128 e FT-129 são bugs adicionais fora do baseline, com 1 SP cada; o escopo atual totaliza 17/17 itens e 48/48 SP. FT-126 está concluída. |
| 3 | Manter revisão independente e CI antes de cada merge | Concluída no recorte apurado | Relatório GitHub: 18/18 PRs integradas na `main` com aprovação independente pré-merge (100%) e 18/18 execuções de CI de push na `main` com sucesso (100%), no período e universo explicitados em `metricas-github-sprint-4.md`. |
| 4 | Acompanhar progresso e impedimentos por blocos | Parcialmente evidenciada | Há registros na FT-124, FT-8, planilha de riscos e issues. A tabela diária e o registro consolidado de impedimentos desta página não foram preenchidos integralmente; reconciliar responsáveis, prazos, estados e resoluções. |
| 5 | Validar a sequência de substituição do fluxo manual | Concluída para FT-119 | FT-119 foi concluída; a sequência acordada com QA preservou/arquivou os dados legados e condicionou a retirada do fluxo manual à existência do substituto utilizável. Ver FT-119 e PRs #71/#78. |
| 6 | Conferir a experiência móvel de consulta/atualização de status | Concluída conforme evidência QA | FT-37/FT-68: verificação reportada de 10/10 cenários em viewport 360 px; evidências vinculadas às issues e PRs da S4. |
| 7 | Manter rastreabilidade do driver de segurança | Concluída no escopo S4 comprovado | FT-33 foi concluída e a evidência Q-06/CI foi registrada. Não estender esta conclusão à US-09/FT-57, que pertence ao escopo posterior. |
| 8 | Atualizar matriz/fixtures e formalizar defeitos e retestes | Concluída conforme QA | FT-125 foi concluída; QA reportou 14/14 CT aprovados, 43/43 testes de backend, Q-14 10/10 e plano de teste v2.7 revisado. Bugs FT-128/FT-129 foram registrados com severidade e concluídos. |
| 9 | Acompanhar dependência Google e risco residual | Concluída no escopo técnico; risco residual registrado | FT-121 foi integrada à `main` pela PR #79. O residual R10 permanece P3/S4=12, com decisão de dispensa de orçamento registrada em 02/12; a PO mantém a planilha oficial. Não registrar a integração como pendente. |
| 10 | Automatizar cobertura e manter coleta Q-08 | Replanejada | A decisão de PO de 09/12 encaminhou FT-127 para Sprint 6 / Release 4. A coleta Q-08 permanece acompanhada pelas referências FT-76/FT-9; registrar limites e decisão no encerramento. |

### 6.2. Métricas e limites do fechamento

- Comparação histórica: R1 = 64 SP por status em uma sprint; R2 = 84 SP por status em duas sprints (36 SP na S2 e 48 SP na S3; média operacional de 42 SP/sprint). Históricos não são automaticamente velocity validada pela DoD.
- Sprint 4: baseline de 15 itens / 46 SP, com 15/15 itens e 46/46 SP em Done no Jira (100%). FT-126 está concluída. Com os bugs adicionais FT-128 e FT-129, ambos com 1 SP, o escopo atual é 17/17 itens e 48/48 SP; esses dois bugs permanecem fora do baseline original.
- Integração GitHub: 39 SP / 11 itens no recorte verificável em `main`. Os 7 SP fora dessa curva são FT-115 (2), FT-116 (1), FT-125 (2) e FT-126 (2). FT-121 integra a curva por meio da PR #79; FT-125 foi entregue no Google Doc oficial. Não usar o antigo indicador de 42/46 SP como métrica atual nem equiparar 39 SP GitHub a 46 SP Jira.
- Revisão e CI: 18/18 PRs com aprovação independente pré-merge e 18/18 CI de push na `main` com sucesso, no universo definido no relatório GitHub. CI #642 aprovado.
- Aceite funcional: a PO aceitou FT-117, FT-118 e FT-120 (3 US / 18 SP) e conferiu suas DoD individuais. Não extrapolar o aceite para todas as tarefas nem converter automaticamente status Jira ou merge em velocity formal por DoD.
- FT-128 e FT-129 são bugs adicionais, sem SP no baseline; mantê-los fora do denominador de 46 SP.
- A Review de 10/12/2026 ocorreu: FT-117, FT-118 e FT-120 foram demonstradas e aceitas pela PO. A professora sugeriu, como possibilidade futura condicionada à implementação da característica térmica, exportar a viagem/rota para uso do motorista no Google Maps. Não foram recuperados resultado formal do Sprint Goal, horário efetivo, versão/deploy ou decisões adicionais de backlog.
- A Retrospectiva de 10/12/2026 ocorreu com os três integrantes. A equipe revisou e concordou com a avaliação das dez ações da R2 apresentada na seção 6.1: sete concluídas no escopo/evidência apurados, duas parcialmente evidenciadas e uma replanejada para S6/R4. O participante não se recorda de novas ações aprovadas; isso não equivale a uma deliberação formal de que nenhuma ação seria necessária. Dependências entre tarefas e concentração da documentação no fim da Sprint foram lembradas como dificuldades. Não foram recuperadas decisões específicas de carryover ou riscos na reunião.

### 6.3. Fechamento da FT-126 e registros das cerimônias

A FT-126 está **Concluída no Jira desde 10/12/2026**, com os quatro critérios de sua DoD marcados. A análise comparativa, o acompanhamento das ações e a situação final foram documentados neste arquivo e nos registros vinculados à issue. Portanto, a FT-126 não deve continuar descrita como pendente de 2 SP nem ser reaberta apenas para completar campos de atas que dependem do registro das cerimônias.

Permanecem como trabalho documental do fechamento da Sprint 4, sem reclassificar a FT-126 como aberta:

1. A ata da Planning foi regularizada com os dados recuperados; presenças individuais, horários e modalidade continuam não registrados.
2. A ata da Review registra as três demonstrações confirmadas, os aceites da PO e a sugestão futura da professora. Detalhes de execução, versão/deploy, resultado do Sprint Goal e decisões adicionais não foram recuperados.
3. A ata da Retrospectiva registra participantes, pontos positivos e dificuldades lembrados, revisão concordada das dez ações da R2 e ausência de lembrança de novas ações aprovadas.
4. Manter DoD, Plano de Qualidade, Análise de Riscos e Plano de Teste nas fontes oficiais atualizadas pela PO, evitando cópias divergentes neste documento.
5. Não atribuir à Review ou à Retrospectiva decisões de carryover que não foram confirmadas; consultar o Jira para o estado operacional dos itens.


