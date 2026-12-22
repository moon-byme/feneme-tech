# Retrospectiva consolidada — Release 3

**Projeto:** Feneme  
**Período considerado:** Sprint 4 e Sprint 5  
**Natureza do documento:** síntese das retrospectivas das duas sprints; não representa uma nova cerimônia da Release 3.

## 1. Fontes consideradas

- Retrospectiva da Sprint 4, realizada em 10/12/2026.
- Retrospectiva da Sprint 5, realizada em 22/12/2026, às 12h00, online, com os três integrantes e a professora.

## 2. Pontos positivos observados

Na Sprint 4, foram destacados colaboração, comunicação, organização das tarefas, qualidade dos testes e cumprimento do planejamento.

Na Sprint 5, a equipe destacou melhora na organização da sprint e agilidade no desenvolvimento das partes atribuídas aos integrantes.

## 3. Dificuldades recorrentes ou observadas

Na Sprint 4, foram apontadas dependências entre tarefas/funcionalidades e concentração da documentação no fim da sprint.

Na Sprint 5, houve períodos temporários em que alguns integrantes ficaram incomunicáveis, possivelmente por estarem resolvendo outros problemas. Isso dificultou um pouco o alinhamento, mas não impediu a execução das atividades nem a conclusão das entregas. Não foram informadas datas ou duração exata.

## 4. Acompanhamento de ações anteriores

Na retrospectiva da Sprint 4, a equipe revisou dez ações oriundas da Sprint 3: sete foram consideradas concluídas com evidência no escopo, duas apresentaram evidência parcial e uma foi replanejada para a Sprint 6 / Release 4 (FT-127).

Na retrospectiva da Sprint 5, o Scrum Master informou que, até onde se recorda, as ações anteriores foram acompanhadas durante a sprint. Essa confirmação é geral e não comprova individualmente a conclusão de cada ação.

## 5. Impacto do recesso

Na retrospectiva da Sprint 5, o Scrum Master não tinha conhecimento de impacto do recesso ou do encerramento do semestre sobre a disponibilidade dos integrantes ou sobre o andamento da sprint.

## 6. Melhorias e encaminhamentos

A retrospectiva da Sprint 4 reforçou a necessidade de identificar dependências mais cedo e distribuir as atualizações documentais ao longo da sprint.

Na retrospectiva da Sprint 5, não foram aprovadas novas ações formais para a Sprint 6. A equipe reconheceu a melhora de organização e ritmo; a manutenção dessas práticas fica registrada como observação, não como compromisso com responsável e prazo.

## 7. Síntese da Release 3

As retrospectivas apontam evolução na organização do trabalho e na velocidade de desenvolvimento. Permanecem como aprendizados importantes o acompanhamento antecipado das dependências, a atualização contínua da documentação e a manutenção de canais de comunicação entre os integrantes, especialmente quando alguém ficar temporariamente indisponível.

## 8. Avaliação de desempenho dos integrantes

**Critério 14 da DoD da Release 3 · F20** — Lethycia, José e João Paulo realizaram e validaram coletivamente a avaliação das Sprints 4 e 5, conforme [confirmação da PO na FT-124](https://feneme.atlassian.net/browse/FT-124?focusedCommentId=10507). Os papéis e as atribuições constam na [Planning da Sprint 5](../../sprints/sprint-5/ata-planning-sprint-5.md).

### Lethycia Zenaide Queiroz Melo — Product Owner e DevOps

Lethycia registrou os [aceites da Sprint 4](../../sprints/sprint-4/aceite-po-sprint-4.md) e vinculou o [aceite da US-09](../../sprints/sprint-5/aceite-po-sprint-5.md) aos casos de teste da comparação térmica. Ao [repriorizar o backlog](../../sprints/sprint-5/backlog-po-review.md), deixou claro o que o Gestor já podia fazer na versão demonstrada e o que ainda dependia da Sprint 6, como salvar a rota escolhida. Em DevOps, o [relatório do pipeline](relatorio-pipeline.md) identificou onde se concentraram as falhas e quanto tempo levou para o CI voltar a passar.

**Sugestão de melhoria.** Antes da próxima demonstração, conferir se as alterações aprovadas em branches intermediárias chegaram à versão implantada. Essa verificação anteciparia divergências como a da [FT-31](../../sprints/sprint-5/dod-sprint-5-conferencia.md).

### José Araújo Agra Neto — Scrum Master

José conduziu a Planning e deu continuidade ao [acompanhamento das ações da Sprint 4](../../sprints/sprint-4/ft126-metricas-acoes-melhoria.md). Na [Review da Sprint 5](../../sprints/sprint-5/ata-review-sprint-5.md), registrou o aceite das entregas. O [relatório de métricas](../../sprints/sprint-5/metricas-github-sprint-5.md) distinguiu os 50 pontos concluídos no Jira dos 45 integrados diretamente à main no momento da Review. Essa distinção ajudou a equipe a localizar a diferença de cinco pontos e acompanhar a integração posterior.

**Sugestão de melhoria.** Registrar cada impedimento quando surgir, com impacto, responsável pelo acompanhamento e data de resolução. Isso facilitará a análise de recorrência e duração na próxima retrospectiva.

### João Paulo de Araujo — Quality Assurance

João Paulo verificou a consistência dos indicadores térmicos em [20 cenários simulados da Q-11](../../qa/sprint-5/q11-ft79-consistencia-termica.md) e documentou a [regressão de segurança por perfil](../../qa/sprint-5/ft99-regressao-seguranca-r3.md). Também registrou as [verificações de acessibilidade](../../qa/sprint-5/ft101-acessibilidade.md) e o [reteste de problemas das releases anteriores](../../qa/sprint-5/ft134-consolidacao-qualidade-r1-r2.md). As evidências permitiram comparar o comportamento antes e depois das correções e distinguir os resultados automatizados das verificações de tela.

**Sugestão de melhoria.** Atualizar o [relatório de qualidade](relatorio-qualidade.md) ao longo da sprint, registrando por indicador os casos previstos, os executados e os resultados. Isso facilita identificar lacunas de cobertura antes da Review.

As sugestões orientam a próxima rotação de papéis. A equipe não definiu novos prazos ou responsáveis na retrospectiva. A dificuldade de comunicação descrita na seção 3 permanece um ponto coletivo, pois a ata não identifica os integrantes envolvidos.

---
**Feneme — Release 3.**
