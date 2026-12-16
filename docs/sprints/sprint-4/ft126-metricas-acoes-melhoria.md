# FT-126 — análise comparativa de métricas e ações de melhoria da Sprint 4

**Responsável:** Scrum Master — José Araújo Agra Neto  
**Recorte documental:** fontes consolidadas disponíveis em 05/12/2026  
**Situação:** preparação para ratificação na Planning 4; este documento não registra decisões ainda não aprovadas pela equipe.

## 1. Objetivo e critério de leitura

Consolidar aprendizados mensuráveis das Releases 1 e 2 e da Sprint 3 para apoiar o acompanhamento da Sprint 4. Os indicadores de conclusão por status são apresentados separadamente de aceite funcional e de cumprimento da Definition of Done (DoD). Os recortes e ressalvas históricos são preservados.

## 2. Comparação de fluxo e escopo

| Ciclo | Escopo final registrado | Concluído por status | Leitura correta |
|---|---:|---:|---|
| Sprint 1 / R1 | 64 SP | 64 SP (100%) | 23/23 issues em Done. O resultado por status não elimina a não conformidade histórica de revisão antes do merge: 0/10 PRs aprovadas previamente; 10/10 receberam revisão retrospectiva em 25/11. |
| Sprint 2 / R2 | 36 SP | 36 SP (100%) | 11 issues em Done. O relatório da sprint distinguiu 12 SP de histórias funcionais aceitas pelo PO e 2 SP com ressalva histórica (FT-58); velocity formal validada pela DoD dependia de confirmação na Review. |
| Sprint 3 / R2 | 48 SP no escopo final | 48 SP (100%) | 15/15 issues em Done após replanejamento de 58 para 48 SP. A redução líquida de 10 SP foi rastreada por movimentações para R3; status Done não substitui a conferência dos itens de DoD ainda desmarcados em FT-90/91/92. |

**Comparabilidade:** 64, 36 e 48 SP são fotografias de escopo final concluído por status, não medidas homogêneas de capacidade garantida. A Sprint 1 teve ressalva de DoD/revisão; a Sprint 2 manteve ressalva em FT-58 e pendências documentais no fechamento; a Sprint 3 teve mudança de escopo e itens de DoD/riscos a conferir. Não usar a média simples como compromisso automático da Sprint 4.

## 3. Burndown, distribuição do trabalho e previsibilidade

- **Sprint 1:** 0 SP restantes no encerramento; a consulta intermediária de 29/10 às 20h10 ainda mostrava 36 SP em aberto. O progresso foi concentrado nos últimos dias.
- **Sprint 2:** a captura de 12/11 mostrava 0 SP restantes; a documentação registra queda concentrada nos últimos dias e diferença entre a abertura do gráfico nativo e a reconstrução de escopo (40 SP). Não atribuir a diferença a eventos específicos sem a trilha do Jira.
- **Sprint 3:** a captura inicial de 26/11 mostrava 10 SP restantes e a fotografia posterior mostrou 0 SP no escopo revisado. O escopo mudou de 58 para 48 SP; a queda acumulada do gráfico não pode ser interpretada integralmente como entrega.

**Aprendizado transversal:** atualizar Jira e evidências ao longo da sprint, registrar mudanças de escopo no momento em que ocorrem e sinalizar dependências antes dos últimos dias. As curvas históricas não sustentam uma meta de redução diária rígida nem uma capacidade futura fixa.

## 4. Revisão de PR e qualidade

- **R1:** 0/10 PRs tiveram aprovação de outro integrante antes do merge (0% no período). A revisão retrospectiva de 25/11 registrou 10/10 (100%), mas não corrige retroativamente o processo histórico.
- **R2:** a regressão integral @R2 foi registrada como 29/29 aprovada na PR #51. O processo de revisão de PR foi acompanhado por FT-72; a documentação da Sprint 3 registra 19/19 PRs #39–#57 aprovadas por outro integrante antes do merge (e 18/18 no recorte estrito de main).
- **Rastreabilidade R2/S3:** FT-83 registra 5/5 US da Sprint 3 com vínculo teste/PR/Jira; isso mede rastreabilidade, não atendimento integral à DoD.
- **Sprint 4 — FT-37/FT-68:** as PRs #65 (cenários Cypress em viewport 360×800) e #72 (registro das evidências QA) foram integradas à `main`. Os 10/10 cenários passaram, sem rolagem horizontal ou controles ocultos; a inspeção exploratória não identificou defeitos. A FT-37 e a FT-68 estão concluídas no Jira. O CI da `main` após a integração (run [46928840708](https://github.com/moon-byme/feneme-tech/actions/runs/46928840708)) terminou com os jobs aplicáveis em sucesso.
- **Limite da medição:** o resultado de uma tarefa ou de uma suíte específica não deve ser generalizado para todas as histórias da Sprint 4. Cada indicador precisa manter seu denominador, ambiente, data e evidência.

## 5. Propostas de ações para ratificação na Planning 4

As propostas abaixo decorrem dos padrões observados. Permanecem **propostas**, até confirmação explícita da equipe.

| Proposta | Responsável proposto | Prazo / frequência | Critério de verificação |
|---|---|---|---|
| Atualizar status, dependências, impedimentos e evidências no Jira no mesmo dia da mudança | Cada responsável; acompanhamento do SM | Contínuo, desde o dia 1 | Issues sem divergência entre estado real, Jira e PR; impedimentos registrados com responsável e próximo passo |
| Distribuir entregas e validações ao longo da sprint, evitando concentrar conclusão no fechamento | Equipe; acompanhamento do SM | Primeira conferência até o 3º dia e depois em cada acompanhamento | Pelo menos um incremento verificável até o 3º dia; bloqueios e desvios discutidos |
| Exigir aprovação de outro integrante e CI verde antes do merge | Autor da PR e revisor; SM acompanha | Toda PR | 100% das PRs integradas com aprovação prévia e checks aplicáveis aprovados |
| Separar métricas de status, aceite funcional e DoD nos relatórios | SM, com confirmação de PO e QA | Review e fechamento | Cada indicador declara denominador, período, fonte e ressalvas; nenhum Done é tratado automaticamente como aceite |
| Registrar evidência manual quando o critério exigir inspeção exploratória | QA, com apoio do responsável técnico | Antes do aceite da história | Evidência datada, viewport/ambiente, cenários executados, resultado e defeitos |
| Registrar mudanças de escopo e estimativa no momento da decisão | PO e SM | A cada alteração | Motivo, data, SP antes/depois, destino e impacto no Sprint Goal documentados |

## 6. Acompanhamento na Sprint 4

| Ponto de controle | Situação em 05/12/2026 |
|---|---|
| Compromisso/capacidade para as tarefas atribuídas | PO informou em 30/11 que o time consegue assumir os 15 itens / 46 SP atribuídos entre 01 e 10/12; compromisso registrado na FT-126. |
| Ratificação das propostas deste documento | Pendente de confirmação explícita na Planning 4; não há registro neste documento que permita tratá-las como aprovadas. |
| Acompanhamento do fluxo de PR | PRs #65 e #72 integradas após CI e evidências QA; outras PRs da Sprint 4 seguem em revisão/atualização, sem contabilizar como merge concluído. |
| Validação manual FT-37/FT-68 | Concluída: 10/10 cenários mobile e inspeção exploratória sem defeitos; FT-37 e FT-68 concluídas no Jira. |
| Resultado final da Sprint 4 | Não disponível na data deste documento; preencher após execução, Review e fechamento. |

## 7. Fontes e limitações

- `docs/releases/release-1/relatorio-qualidade.md` — indicadores, testes, CI, revisão e ressalvas da R1.
- `docs/sprints/sprint-1/metricas-e-impedimentos.md` — 64 SP por status, burndown e I-01 a I-03.
- `docs/sprints/sprint-2/fontes/metricas-e-impedimentos.typ` — 36 SP, composição, burndown, velocity e ressalvas da R2.
- `docs/releases/release-2/relatorio-metricas.md` — consolidação da R2.
- `docs/sprints/sprint-3/metricas-e-impedimentos.md` — 48 SP no escopo final, movimentações de escopo, PRs, regressão e ressalvas da S3.
- Jira: FT-126, FT-72, FT-83, FT-90, FT-91 e FT-92.
- GitHub: [PR #65](https://github.com/moon-byme/feneme-tech/pull/65), [PR #72](https://github.com/moon-byme/feneme-tech/pull/72) e [CI da main após a integração](https://github.com/moon-byme/feneme-tech/actions/runs/46928840708).

**Limitação:** este documento consolida registros existentes; não executa novamente testes históricos nem substitui a ratificação da equipe, a revisão da DoD ou a Review da Sprint 4. Valores por status e estimativas são mantidos com seus universos e ressalvas originais.


## Fechamento quantitativo e consolidação S4 — 09/12/2026

O corte quantitativo da Sprint 4 foi reconstruído a partir do histórico de status e dos Story Points das 15 issues do baseline. No corte de 09/12: 41/46 SP em Done no Jira (89,1%); 38/46 SP com integração comprovada em main (82,6%); 5 SP ainda não concluídos. A FT-121 representa 3 SP em Done, mas a PR #69 foi integrada à branch feature da FT-118, não à main, e não foi localizada outra integração que leve esses arquivos à main. O total de DoD/aceite ainda não foi apurado.

- [Fechamento quantitativo S4 — burndown, velocity e tabela de origem](fechamento-sprint-4.md)
- [Conferência dos 25 critérios da DoD S4](dod-sprint-4-conferencia.md)
- [Revisão de riscos S4](revisao-riscos-s4.md)
- [Ata da Review 4 — modelo](ata-review-sprint-4.md)
- [Ata da Retrospectiva 4 — modelo](ata-retrospectiva-sprint-4.md)

**Limites:** as atas de Review/Retrospectiva são modelos a preencher após as reuniões reais. A ata de Planning 4 ainda precisa ser regularizada caso a cerimônia tenha ocorrido. A planilha oficial da DoD não foi localizada; a matriz Markdown não a substitui. O corte final, os relatórios nativos do Jira e as decisões do PO/QA devem ser atualizados em 10/12.