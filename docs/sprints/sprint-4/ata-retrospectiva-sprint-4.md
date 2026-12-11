# Ata da Sprint Retrospectiva 4 — Feneme

**Data:** 10/12/2026. **Horário:** reunião realizada; horários efetivos não recuperados (07h30 era o horário previsto). **Sprint:** FT Sprint 4 · Release 3. **Facilitador:** José Araújo Agra Neto — Scrum Master.  
**Status:** reunião realizada. Registro reconstruído a partir das confirmações disponíveis; informações não lembradas ou não documentadas permanecem identificadas como não registradas.

> Registrar fatos e avaliações discutidos pela equipe. Não transformar propostas em decisões aprovadas sem confirmação coletiva.

## 1. Participantes

| Integrante | Papel na R3 | Presença |
|---|---|---|
| José Araújo Agra Neto | Scrum Master | Presente |
| João Paulo de Araujo | QA | Presente |
| Lethycia Zenaide Queiroz Melo | PO / DevOps | Presente |

**Horário início/término:** não registrado. **Presenças:** os três integrantes acima foram confirmados como presentes.

## 2. O que funcionou bem

| Observação | Evidência / exemplo | Impacto |
|---|---|---|
| Colaboração da equipe | Avaliação compartilhada pelo participante após a retrospectiva | Favoreceu o trabalho conjunto e a resolução de tarefas |
| Comunicação | Avaliação compartilhada pelo participante após a retrospectiva | Ajudou no alinhamento entre os integrantes |
| Organização das tarefas | Avaliação compartilhada pelo participante após a retrospectiva | Contribuiu para acompanhar e executar o trabalho planejado |
| Qualidade dos testes | Avaliação compartilhada pelo participante após a retrospectiva | Deu maior segurança às entregas |
| Cumprimento do planejamento | Avaliação compartilhada pelo participante após a retrospectiva | Ajudou a equipe a alcançar os objetivos da Sprint |

## 3. O que prejudicou ou deve melhorar

| Observação | Evidência / exemplo | Impacto |
|---|---|---|
| Dependências entre tarefas/funcionalidades | Dificuldade lembrada pelo participante; não foram recuperados exemplos específicos ou datas | Podem bloquear ou condicionar o avanço de atividades dependentes |
| Concentração da documentação no final da Sprint | Dificuldade lembrada pelo participante; não foram identificados documentos ou responsáveis específicos | Aumenta a carga de fechamento e reduz a atualização contínua dos registros |

## 4. Revisão das ações da retrospectiva R2

A equipe confirmou que revisou, durante a retrospectiva de 10/12/2026, as dez ações de melhoria acompanhadas na Sprint 4 e concordou com a avaliação documental registrada na seção 6.1 de `metricas-e-acoes.md`. A situação abaixo reflete as evidências consolidadas nesse documento; não representa uma transcrição de falas individuais.

| Resultado da revisão | Quantidade de ações | Observação |
|---|---:|---|
| Concluídas no escopo/evidência apurados | 7 | Ações 2, 3, 5, 6, 7, 8 e 9 |
| Parcialmente evidenciadas | 2 | Ações 1 e 4; há registros, mas não comprovação integral do acompanhamento contínuo |
| Replanejada | 1 | Ação 10; FT-127 encaminhada para Sprint 6 / Release 4 |

**Decisão da equipe:** concordância com a avaliação apresentada no documento de métricas. A concordância foi confirmada pelo usuário; não foram recuperados comentários individuais nem alterações propostas à classificação.

## 5. Novas ações de melhoria

O participante não se recorda de novas ações de melhoria aprovadas durante a reunião. Portanto, nenhuma ação nova foi registrada nesta ata. Isso não afirma que a equipe tenha deliberado formalmente pela inexistência de ações; indica apenas que não há lembrança ou evidência suficiente para registrar uma decisão coletiva.

## 6. Impedimentos e riscos para a Sprint 5

Não foram recuperadas lembranças ou registros suficientes de decisões específicas sobre impedimentos, riscos ou carryovers discutidos na Retrospectiva. Os riscos e estados técnicos documentados devem continuar sendo consultados nas fontes oficiais (Jira e planilha de riscos), sem atribuir à reunião decisões que não foram confirmadas.

## 7. Síntese e validação

**Principal aprendizado registrado:** antecipar a identificação e o tratamento de dependências e distribuir a atualização da documentação ao longo da Sprint, evitando concentração no fechamento. **Novas ações aprovadas:** nenhuma foi lembrada pelo participante; não há ação nova registrada. **Revisão das ações R2:** equipe confirmou a revisão e concordou com a avaliação documental. **Data da reunião:** 10/12/2026. **Horários efetivos:** não recuperados.

Links: [Board Jira](https://feneme.atlassian.net/jira/software/projects/FT/boards/1) · [FT-126](https://feneme.atlassian.net/browse/FT-126) · [FT-8 — riscos](https://feneme.atlassian.net/browse/FT-8).


## Referência de evidências utilizada na consolidação da ata

O conteúdo abaixo serve como referência de rastreabilidade para a ata já realizada; não é pauta futura nem comprova, por si só, o que foi verbalizado na reunião.

### 1. Revisão das ações da retrospectiva R2

A equipe confirmou a revisão das dez ações e concordou com a avaliação abaixo, consolidada em `metricas-e-acoes.md`. A tabela preserva as evidências e ressalvas documentais:

| # | Ação acompanhada na S4 | Responsável previsto | Evidência consultada | Situação concordada pela equipe |
|---:|---|---|---|---|
| 1 | Atualizar issues, PRs e evidências durante a execução | Todos; SM acompanha | Histórico Jira, PRs e documentos | Parcialmente evidenciada |
| 2 | Acompanhar baseline e mudanças de escopo | SM, PO e equipe | Baseline 15 itens/46 SP; histórico Jira; FT-124 | Concluída quanto à reconciliação do escopo |
| 3 | Revisão independente e CI antes de merge | Autores/revisores; SM acompanha | PRs S4 e checks de CI | Concluída no recorte apurado |
| 4 | Acompanhar progresso e impedimentos por blocos | SM e responsáveis | Board, FT-124, FT-8 e registros disponíveis | Parcialmente evidenciada |
| 5 | Substituir fluxo manual preservando dados legados | José e QA; decisão PO | FT-119 e PRs #71/#78 | Concluída para FT-119 |
| 6 | Validar experiência móvel em 360 px | José e QA | FT-37/FT-68; evidência 10/10 | Concluída conforme evidência QA |
| 7 | Manter rastreabilidade do driver de segurança | José; QA | FT-33 e evidências Q-06 | Concluída no escopo S4 comprovado |
| 8 | Atualizar matriz/fixtures e formalizar defeitos/retestes | QA | FT-125, plano v2.7, CT e bugs FT-128/129 | Concluída conforme QA |
| 9 | Acompanhar dependência Google e risco residual | QA/DevOps; SM acompanha | FT-121, PR #79 e FT-8 | Concluída tecnicamente; risco residual registrado |
| 10 | Automatizar cobertura e manter coleta Q-08 | PO/DevOps com QA | FT-127, FT-76/FT-9 | Replanejada para S6/R4 |

### 2. Referência de tópicos para consulta

Os tópicos abaixo não são registro de decisões da reunião. Permanecem sem confirmação específica nesta consolidação.

- O que funcionou bem e deve ser repetido na próxima sprint? Citar um exemplo concreto.
- O que gerou atraso, retrabalho, bloqueio ou falta de clareza? Qual foi o impacto?
- As ações anteriores foram executadas como combinado? O que impediu as que não foram?
- A atualização contínua de Jira/PR/evidências melhorou a visibilidade ou ainda houve concentração no fechamento?
- A revisão independente e o CI ocorreram antes dos merges? Houve exceções?
- As dependências Google, fixtures e validações QA foram antecipadas suficientemente?
- O que devemos mudar já na Sprint 5, e como vamos medir se a mudança funcionou?

### 3. Novas ações

Nenhuma nova ação foi lembrada pelo participante. Não preencher responsáveis, prazos ou critérios sem confirmação.

| ID | Ação aprovada | Responsável direto | Prazo | Critério de verificação | Issue/registro |
|---|---|---|---|---|---|


### 4. Carryovers e riscos para a Sprint 5

A ata não atribui decisões de carryover à Retrospectiva, pois não foram recuperadas confirmações sobre esse ponto. Consultar o estado atualizado no Jira e na planilha oficial antes de registrar encaminhamentos.

| Referência | Ponto a revisar | Decisão / responsável / prazo |
|---|---|---|
| FT-126 | Concluída no Jira em 10/12/2026; não reabrir apenas para completar esta ata | Não foi recuperada decisão de carryover na reunião |
| FT-8 — R07/R08/R09/R10 | Ratificar probabilidade, severidade, residual, evidência e dono; preservar histórico | Preencher |
| FT-121 | Integrada à main pela PR #79; residual R10 P3/S4=12 documentado | Não foi recuperada decisão específica da Retrospectiva |
| FT-127 / Q-08 | FT-127 replanejada para S6/R4; consultar FT-76/FT-9 para coleta | Não foi recuperada decisão específica da Retrospectiva |
| FT-57 | Escopo térmico planejado para Sprint 5 | Não foi recuperada decisão específica da Retrospectiva |
| Outros itens não concluídos | Conferir status Jira, SP, motivo e decisão de carryover | Preencher |

### 5. Encerramento e validação

Esta consolidação registra apenas os fatos confirmados. Horários efetivos e decisões adicionais não recuperadas permanecem em aberto para eventual correção pelos participantes.

