# Conferência da Definition of Done — Sprint 4

> **Nota de atualização — 10/12/2026:** este documento preserva o corte histórico de 09/12. A integração da FT-121 foi comprovada pela PR #79; os 15 itens / 46 SP do baseline estão concluídos no Jira no corte atual. Consulte a [avaliação atualizada](avaliacao-review-s4.md), as [métricas do GitHub](metricas-github-sprint-4.md), o [aceite individual das US](aceite-po-sprint-4.md) e a [priorização do PO](backlog-po-review.md). As atas estão sendo registradas pelo SM; as fontes oficiais de DoD, qualidade, riscos e testes serão atualizadas diretamente pela PO. Os resultados históricos abaixo não foram reescritos.


**Data do corte:** 09/12/2026. **SM:** José Araújo Agra Neto. **QA:** João Paulo de Araujo. **PO/DevOps:** Lethycia Zenaide Queiroz Melo.

A DoD coletiva vigente já foi aprovada; esta conferência não reabre sua aprovação. A planilha oficial não foi anexada a esta revisão e não foi localizada na biblioteca acessível. Esta matriz usa os 25 critérios transcritos na ata da Planning 4 e deve ser reconciliada com a planilha oficial antes do fechamento.

**Legenda:** Sim = evidência localizada no corte; Não = evidência insuficiente para marcar como atendido (não significa necessariamente falha funcional); N/A = não aplicável ao incremento S4, com justificativa.

| # | Critério da DoD S4 | Resultado no corte | Evidência / lacuna | Responsável / próximo passo |
|---:|---|---|---|---|
| 1 | Sprint Goal atingido ou desvio justificado | Não | Ata Planning ainda é modelo; redação final não registrada | SM + PO regularizam ata |
| 2 | US marcadas concluídas atendem à DoD de US | Não | FT-124 sem conferência por issue; FT-121 sem integração main comprovada | SM + QA revisam cada issue |
| 3 | Itens não concluídos retornaram ao backlog com pendência | Não | FT-82, FT-125 e FT-126 ainda no escopo/andamento no corte | SM + PO decidem carryovers |
| 4 | Incremento demonstrado ao PO na Review | Não | Review prevista para 10/12; resultado não antecipado | PO + equipe preenchem após reunião |
| 5 | Aceite/rejeição de cada US registrado | Não | Aceites explícitos não localizados para todas as US S4 | PO registra decisão por US |
| 6 | CI verde na branch principal ao fim da sprint | Não | CI verde da integração mobile existe; falta capturar CI final da main | DevOps anexa run final |
| 7 | Bugs encontrados registrados com evidência e severidade | Não | FT-128/129 registradas e concluídas com PRs #74/#77; severidade precisa ser conferida | QA confere triagem |
| 8 | Nenhum bug crítico/alto aberto sem plano | Não | FT-128/129 concluídas; falta filtro final Jira por severidade | QA anexa consulta final |
| 9 | Regressão dos itens afetados executada | Sim (escopo verificado) | FT-37/68: 10/10 cenários 360×800; regressões de rotas nas PRs #68/#76; cobertura integral ainda a conferir | QA vincula CT na FT-125 |
| 10 | Board Jira atualizado | Sim (corte) | Consulta 09/12 mostra estados e responsáveis; FT-82 entrou em andamento às 19:34 | SM confere novamente em 10/12 |
| 11 | Sprint Planning realizada, com plano e Sprint Goal | Não | Ata disponível ainda é modelo com campos em branco | SM confirma se ocorreu e preenche fatos reais |
| 12 | Ata da Review em docs/sprints | Não | Modelo preparado; reunião pendente | SM preenche após Review |
| 13 | Ata da Retrospectiva com ações, responsáveis e prazos | Não | Modelo preparado; reunião pendente | SM preenche após Retrospectiva |
| 14 | Ações da retrospectiva anterior acompanhadas | Não | Plano de ações existe, mas estado final de cada ação depende de confirmação | SM revisa uma a uma |
| 15 | Impedimentos registrados com status e resolução | Não | Falta reconciliar impedimentos e decisão FT-121 | SM registra impacto, responsável e tratamento |
| 16 | Métricas da sprint registradas | Sim (provisório) | Burndown reconstruído por changelog em fechamento-sprint-4.md; relatório nativo Jira ainda deve ser anexado | SM atualiza em 10/12 |
| 17 | Backlog repriorizado pelo PO | Sim (registro documental) | PR #80 documenta alinhamento S5/S6; ainda draft e não integrada no corte | PO/SM concluem revisão e integração após CI/QA |
| 18 | Planilha de riscos atualizada | Não | Cópia revisada preparada; falta reconciliar registro central e planilha oficial | SM + QA + PO conferem FT-8 |
| 19 | Próxima sprint com critérios de aceite escritos e estimados (DoR) | Não | Critérios existem em FT-57/122/100/101/127/130; estimativas e DoR sujeitos a refinamento | PO + equipe confirmam na Planning |
| 20 | Permissões de Gestor/Motorista respeitadas | Não | Testes de permissão em PRs de rotas/fluxos, mas falta parecer consolidado QA | QA vincula evidências de autorização |
| 21 | Funcionalidades concluídas verificadas pela equipe, sem falhas críticas | Não | QA concluiu FT-119; FT-121 sem integração main comprovada; aceite global não consolidado | QA + PO demonstram e registram |
| 22 | Falhas Open-Meteo/Google tratadas sem exposição e sem bloquear operações | Não | FT-33 cobre sanitização; FT-121 foi mergeada em branch feature, não main | DevOps + QA confirmam integração ou desvio |
| 23 | Status/histórico persistem corretamente e são consultáveis | Não | Não localizada regressão S4 consolidada deste critério | QA anexa CT/evidência ou justifica N/A |
| 24 | CI usa mocks/fixtures para APIs externas e nenhuma chave é versionada | Sim (evidência de pipeline) | PRs de rotas usam mocks; secret scan e CI sem chaves reais | DevOps + QA vinculam run final |
| 25 | Telas de temperatura indicam previsão ambiental, não temperatura da carga | N/A (S4) | Comparação térmica FT-57 está planejada para S5; não há nova tela térmica entregue na S4 | PO + QA verificam quando FT-57 for entregue |

## Pendências para fechamento integral

1. Conferir os 25 resultados na planilha oficial e registrar evidência/responsável.
2. Obter pareceres QA e aceite/rejeição PO para cada US concluída.
3. Regularizar a ata Planning 4 se a reunião ocorreu; preencher Review/Retrospectiva somente depois dos eventos reais.
4. Capturar CI final da main, Burndown e Velocity nativos do Jira.
5. Resolver integração main da FT-121 e atualizar FT-8/planilha oficial.
6. Confirmar status final de FT-82, FT-125 e FT-126 no encerramento.

Esta matriz é instrumento de conferência e não substitui a planilha oficial. Não marca novo aceite coletivo nem altera o acordo aprovado.
