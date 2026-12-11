# Ata da Sprint Review 4 — Feneme

**Data:** 10/12/2026. **Horário:** reunião realizada; horário efetivo de início e término não recuperado (07h30 era o horário previsto). **Sprint:** FT Sprint 4 · Release 3. **Facilitador:** José Araújo Agra Neto — Scrum Master.  
**Status:** reunião realizada. Registro reconstruído a partir das confirmações disponíveis; campos sem evidência permanecem identificados como não registrados.

> Preencher apenas com fatos observados na Review. Não antecipar aceite, rejeição, feedback ou decisão de backlog.

## 1. Participantes

| Integrante | Papel na R3 | Presença |
|---|---|---|
| Lethycia Zenaide Queiroz Melo | PO / DevOps | Presente |
| José Araújo Agra Neto | Scrum Master | Presente |
| João Paulo de Araujo | QA | Presente |
| Professora da disciplina (nome não recuperado) | Stakeholder | Presente |

**Horário início/término:** não registrado; 07h30 era o horário previsto. **Ambiente:** homologação (lembrança provável, não confirmada). **Versão/deploy, URL, SHA e dados utilizados:** não registrados.

## 2. Sprint Goal

**Redação registrada na ata da Planning 4:**

> Permitir que o Gestor cadastre a entrega com cidades, tipo de carga e horário de saída e consulte até três rotas reais e distintas no mapa, com tratamento de falhas e substituição coordenada do cadastro manual de trajetos.

**Resultado do Sprint Goal:** não recuperado nas confirmações disponíveis. A demonstração de FT-117, FT-118 e FT-120 e o aceite dessas três US não são suficientes, isoladamente, para classificar o Sprint Goal completo como atingido.  
**Justificativa e desvios:** não registrados.

## 3. Incremento demonstrado

| Funcionalidade / issue | Versão/PR/SHA demonstrado | Demonstração realizada | Resultado observado |
|---|---|---|---|
| FT-117 — tipo de carga e saída | PR #73 / main 10bb9e57 | **Demonstrada na Review** | Detalhes específicos da execução não registrados |
| FT-118 — rotas automáticas | PR #68 / main 5fb80e42 | **Demonstrada na Review** | Detalhes específicos da execução não registrados |
| FT-120 — mapa | PR #76 / main 4921b4c6 | **Demonstrada na Review** | Detalhes específicos da execução não registrados |
**Limite do registro:** não há confirmação suficiente para afirmar que FT-121, FT-119, FT-37/FT-68 ou FT-67 foram demonstradas nesta reunião. Seus resultados técnicos permanecem documentados nas issues, PRs, evidências de QA e planilha de riscos; não foram incluídos como demonstrações confirmadas da Review.

## 4. Resultados, feedback e decisões do PO

| Issue / US | Decisão | Feedback do PO/stakeholder | Evidência / comentário Jira |
|---|---|---|---|
| FT-117 | **Aceita** | PO confirmou o aceite durante a Sprint Review | Registro de aceite funcional também consta nos registros da Sprint 4 |
| FT-118 | **Aceita** | PO confirmou o aceite durante a Sprint Review | Registro de aceite funcional também consta nos registros da Sprint 4 |
| FT-120 | **Aceita** | PO confirmou o aceite durante a Sprint Review | Registro de aceite funcional também consta nos registros da Sprint 4 |

**Feedback futuro da professora:** foi sugerida a possibilidade de, em uma etapa futura, exportar a viagem/rota para que o motorista possa utilizá-la pelo Google Maps. A sugestão foi condicionada à implementação da funcionalidade de característica térmica. Não foi registrada como requisito já implementado nem como compromisso de entrega nesta Sprint.
| FT-119 | Aceita / Rejeitada / Condicionada | Preencher | Preencher |
| Demais itens concluídos | Preencher por issue | Preencher | Preencher |

## 5. Indicadores e qualidade

- Baseline: 15 itens / 46 SP.
- Baseline aprovado: 15 itens / 46 SP.
- Corte atual do Jira informado pela PO: 15/15 itens e 46/46 SP concluídos no baseline (100%); FT-126 está concluída. Com FT-128 e FT-129, bugs adicionais fora do baseline e com 1 SP cada, o escopo atual registra 17/17 itens e 48/48 SP.
- Métrica GitHub atual: 39 SP / 11 itens no recorte de integração comprovada em `main`. Os 7 SP fora dessa curva são FT-115 (2), FT-116 (1), FT-125 (2) e FT-126 (2); FT-125 foi entregue no Google Doc oficial. Não comparar esse recorte técnico com os 46 SP concluídos por status no Jira.
- FT-121 foi integrada à main pela PR #79; corrigir qualquer registro antigo que ainda a trate como pendente de integração.
- FT-128 e FT-129 são bugs adicionais fora do baseline; ambas foram concluídas.
- QA reportou 14/14 CT aprovados (CT-33–42 e CT-49–52), 43/43 testes backend focados, Q-14 10/10 e plano de teste v2.7 revisado. No recorte GitHub, foram apuradas 18/18 PRs com aprovação independente pré-merge e 18/18 execuções de CI de push na `main` com sucesso; CI #642 também aprovado.
- A PO registrou aceite funcional das três US (FT-117, FT-118 e FT-120), total de 3 US / 18 SP, e conferiu suas DoD individuais. Não estender esse aceite às demais tarefas; a planilha oficial permanece sob atualização da PO.
- Burndown/velocity nativos Jira: anexar captura/exportação no corte final.

## 6. Decisões de backlog e encaminhamentos

| Decisão | Issue(s) | Responsável | Prazo | Registro |
|---|---|---|---|---|
| Carryover / retorno ao backlog | Preencher após decisão | PO/SM | Preencher | Jira |
| Ajuste de prioridade | Preencher após decisão | PO | Preencher | Jira |
| Risco ou impedimento aceito | Preencher após decisão | PO/equipe | Preencher | FT-8 |

## 7. Encerramento

**Resultado geral:** preencher. **Pendências para Retrospectiva:** preencher. **Ata revisada pelos participantes em:** preencher.  
Links: [Board Jira](https://feneme.atlassian.net/jira/software/projects/FT/boards/1) · [GitHub](https://github.com/moon-byme/feneme-tech).


## Registro complementar

A equipe confirmou que FT-117, FT-118 e FT-120 foram demonstradas durante a reunião. Não foram recuperados detalhes suficientes para descrever os passos executados, resultados observados, feedback, decisões adicionais ou encaminhamentos. O ambiente de homologação é uma lembrança provável do participante, ainda sem confirmação documental.

## Roteiro de condução — referência do modelo original

O roteiro abaixo é mantido como referência de conferência, não como evidência de que cada etapa ocorreu exatamente dessa forma.

1. Confirmar participantes, ambiente de homologação, URL, commit/versão e dados de demonstração.
2. Ler o Sprint Goal aprovado na Planning 4 (transcrever a redação final da ata da Planning; não usar a proposta como se fosse aprovação).
3. Apresentar apenas funcionalidades efetivamente demonstradas. Para FT-121, confirmar que a versão demonstrada contém a integração da PR #79 na main.
4. Solicitar feedback da PO/stakeholder e registrar decisão explícita de aceite, rejeição ou aceite condicionado por história/issue.
5. Conferir indicadores com consulta atualizada do Jira e evidências de CI; distinguir Done, integração em main, aceite funcional e DoD.
6. Registrar decisões de prioridade, carryover, riscos aceitos, responsáveis e prazos.
7. Encerrar listando pendências que serão levadas à Retrospectiva, sem transformar sugestões em decisões.

### Checklist rápido para a demonstração

- [ ] Homologação acessível; registrar URL, commit e resultado do health check.
- [ ] FT-117: demonstrar tipo de carga e data/hora de saída, se disponível no ambiente.
- [ ] FT-118/FT-121: demonstrar geração de rotas e tratamento de falhas somente se a integração estiver disponível e estável.
- [ ] FT-120: demonstrar visualização das rotas no mapa.
- [ ] FT-119: demonstrar substituição do fluxo manual e preservação dos registros legados.
- [ ] FT-37/FT-68/FT-82: apresentar verificação móvel 360 px e evidência QA, sem alegar teste ao vivo se não for executado.
- [ ] FT-67: apresentar resultado da medição R08 4/5 e solicitar decisão/avaliação da PO.
- [ ] Demais itens concluídos: listar por issue e abrir evidências correspondentes.

### Registro de decisão por história

Duplicar linhas conforme necessário; preencher na reunião, com decisão e feedback literais/resumidos fielmente.

| Issue | Demonstrada? | Decisão do PO | Feedback / condição | Responsável e prazo | Link do registro Jira |
|---|---|---|---|---|---|
| FT-117 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-118 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-120 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-121 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-119 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-33 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-37 / FT-68 / FT-82 | A preencher | A preencher | A preencher | A preencher | A preencher |
| FT-67 | A preencher | A preencher | A preencher | A preencher | A preencher |
| Outras US/itens concluídos | A preencher por issue | A preencher | A preencher | A preencher | A preencher |

