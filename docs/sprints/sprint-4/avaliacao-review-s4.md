# Avaliação do projeto e preparação da Review / Retrospectiva S4

**Conferência:** 10/12/2026, America/Sao_Paulo. **Entrega informada pela PO:** amanhã, 11/12. **Sprint no Jira:** 01–10/12, ainda ativa no corte. **Fonte de código:** main `05acd84541a340cacc4e7bfbc922ca07abe07726`. **Papéis R3:** Lethycia PO/DevOps; José SM; João QA.

## Resultado da avaliação

O incremento funcional da S4 tem implementação e evidências para cadastro com carga/saída, geração de rotas, mapa, fallback, preservação do legado e uso mobile. Não foi identificada funcionalidade da S4 ainda sem implementação nas fontes conferidas. A insuficiência atual está na consolidação/publicação das evidências e no registro das cerimônias. Isso não permite atribuir nota ou afirmar que todos os critérios docentes já foram aceitos.

O baseline atual do Jira é **15/15 itens e 46/46 SP concluídos**. FT-128/129 são bugs adicionais, concluídos, com 1 SP cada cadastrados em 10/12: **17/17 itens e 48/48 SP** no escopo atual. A documentação antiga da main que menciona 41/46 SP, FT-121 fora da main ou FT-82/125/126 não concluídas é um corte histórico de 09/12, superado pelas consultas atuais. Nenhum status ou checklist concluído foi alterado nesta avaliação.

A PO informou que **o SM está colocando os registros das cerimônias agora** e que **ela mesma atualiza DoD, Plano de Qualidade, Análise de Riscos e Plano de Teste**. Essas fontes ficam sob seu controle. Não se solicita novo preenchimento paralelo nem se presume ausência de atualização apenas por não ter sido lida nesta conversa.

## Exigências da professora

| Entregável | Evidência e trabalho concluído | O que precisa estar disponível na entrega |
| --- | --- | --- |
| DoD conferida item a item por US | [Matriz individual](aceite-po-sprint-4.md): 4 itens FT-117, 5 FT-118, 4 FT-120, com fontes e limites | Integrar #84 e usar o resultado nas fontes oficiais mantidas pela PO; fixtures sintéticas são uma adaptação aceita, não JSON dos spikes |
| Burndown e velocity a partir do GitHub | [Relatório, gráficos e dados](metricas-github-sprint-4.md); 39 SP/11 itens no recorte de integração; total Jira 46 SP separado | Integrar #84; atualizar corte e CI após últimos merges; explicar o universo sem equiparar merge a DoD |
| Backlog repriorizado pelo PO após Review | [Ordem aplicada no Jira](backlog-po-review.md); FT-57 Highest e primeira, critérios refinados | Confrontar a ordem já preparada com o feedback real quando o SM publicar a Review e registrar o resultado, mesmo que a ordem seja mantida |
| Registro de Riscos atualizado | Evidências existentes: R08 4/5; R09 10/10; R10=12 e integração #79 | Atualização oficial feita diretamente pela PO; não inventar novo residual nem pedir novo orçamento já dispensado |
| Registro das métricas de Qualidade atualizado | QA10403/10405: 14/14 CT S4, 43/43 testes focados; Q-14 10/10; métricas GitHub 18/18 revisões e 18/18 CI main | PO mantém a fonte oficial; declarar denominador, ambiente, período e limites; número de testes não equivale a cobertura |

## GitHub — pendências efetivas

1. **#83 em draft, sem review registrada no corte:** acompanhamento final da FT-126. A versão proposta ainda carrega 44/46 SP e FT-126 em andamento; o SM deve atualizar para o estado atual, completar os resultados reais e então obter revisão/CI/merge. O Jira Done foi preservado; esta é uma pendência do artefato no GitHub.
2. **#84 aberta, sem aprovação registrada no corte:** consolida os registros de PO, esta avaliação, matriz individual, métricas e backlog. Precisa de revisão independente, CI no novo head e integração. A aprovação desta documentação não substitui as atas do SM.
3. **Planning/Review/Retrospectiva:** arquivos versionados na main ainda contêm campos em branco e números históricos. O SM está preparando os fatos, conforme confirmação da PO. Quando publicar, conferir participantes, horários, ambiente/SHA, demonstração, feedback, decisões e ações com responsável/prazo.
4. Após os merges documentais, capturar o run final da main e sua implantação. No corte atual, o [CI #642](https://github.com/moon-byme/feneme-tech/actions/runs/48439441616) e as duas etapas de deploy estão aprovados.

**Resolvido e não deve ser repetido como implementação pendente:** FT-121 na main pela #79; alinhamento S5/S6 pela #80; Q-14 pela #81; arquivamento final pela #78; correções FT-128/#74 e FT-129/#77. Não há PR funcional aberta nem issue GitHub independente retornada na listagem completa de até 100 registros.

## Jira — o que foi preservado e o que foi feito pelo PO

Os 17 itens da S4 continuam concluídos. Todas as três US funcionais têm sua DoD marcada no Jira pela PO; o complemento de aceite preparado em #84 registra a origem das verificações e o parecer de produto sem mudar o Jira. Na FT-118, o item que menciona JSON dos spikes precisa ser lido junto da adaptação autorizada em FT-125/10405: os testes usam dados sintéticos.

Na S5, foram aplicados Rank e prioridade da [ordem registrada](backlog-po-review.md), conferidos por nova consulta. Foram refinados os critérios da FT-57 e FT-101; somente os checkpoints comprovados da responsabilidade do PO na FT-57 foram marcados. Estimativas e compromissos coletivos não foram aprovados em nome da equipe. As fontes oficiais de planos/planilhas são mantidas pela própria PO.

**Limpeza documental desejável, sem reabrir itens:** FT-121 ainda contém trechos “PR #79 draft” e “resultado pendente”, embora #79 já esteja integrada e o QA tenha registrado a medida; FT-82 ainda tem texto “PR a ser aberta”, superado pelo comentário 10402/#81; FT-125 tem checklist antigo vazio, complementado pela conclusão QA10405; FT-126 tem descrição/checklist anteriores, complementados por #66/#82 e com artefato final #83 pendente. Não são quatro novas falhas de código; basta manter a trilha atualizada nas evidências de entrega. Esses textos foram preservados por orientação da PO.

## Conferência dos 25 critérios da DoD da Sprint

A tabela confere evidências, sem editar a planilha oficial nem substituir a avaliação da PO. “Com SM” remete ao trabalho de cerimônias já informado. A conferência individual de cada US está no documento de aceite.

| Nº | Critério | Evidência atual / encaminhamento |
| ---: | --- | --- |
| 1 | Sprint Goal atingido ou desvio justificado | Fluxo carga/saída → rotas → mapa comprovado; avaliação final e desvios na ata com SM/PO |
| 2 | US concluídas atendem à DoD acordada | 3 US/18 SP; 13 linhas da matriz individual, mantendo a adaptação de fixtures explícita |
| 3 | Itens não concluídos voltam ao backlog com pendência | Zero itens do baseline fora de Done no corte; não mover itens só para satisfazer checklist |
| 4 | Incremento demonstrado ao PO na Review | Validação funcional registrada em #84; demonstração da cerimônia será registrada pelo SM |
| 5 | Aceite/rejeição por US registrado | Aceites de produto das 3 US preparados em #84, com delegação; checklists do Jira preservados |
| 6 | CI verde na principal ao fim | Main atual #642 verde; atualizar após o último merge |
| 7 | Bugs registrados com evidência e severidade | FT-128/129 e PRs #74/#77; QA10403 registra triagem e conclusão |
| 8 | Nenhum bug crítico/alto sem plano | Consulta do projeto não retornou Bug aberto; limita-se aos defeitos cadastrados |
| 9 | Regressão dos itens afetados | QA10403: backend 227/227; @smoke 32/32; @R1 10/10; @R2 24/24; @US-08 2/2; @US-18 5/5; @FT-119 1/1 no CI #636; mesmas seleções aprovadas em #642 |
| 10 | Board atualizado | 17/17 Done no corte, responsáveis e SP presentes; bugs com 1 SP cada; rank S5 conferido |
| 11 | Planning com plano e Goal | Realização em 01/12 confirmada em FT-126/10407; completar ata com fatos, com SM |
| 12 | Ata da Review em docs/sprints | Modelo existe; preenchimento com SM conforme PO |
| 13 | Ata da Retrospectiva com ações/donos/prazos | Modelo existe; preenchimento com SM conforme PO |
| 14 | Ações anteriores acompanhadas | #66 publica análise; #83 propõe fechamento e precisa de dados atuais/ratificação efetiva |
| 15 | Impedimentos com status e resolução | FT-128/129 resolvidas; integração FT-121 resolvida #79; consolidar impacto/resolução na ata com SM |
| 16 | Métricas registradas | Burndown, velocity operacional, dados fonte e universos em #84 |
| 17 | Backlog repriorizado | Rank S5 aplicado; conferir feedback pós-Review; registrar manutenção ou alteração da ordem |
| 18 | Planilha de riscos atualizada | PO fará diretamente; manter evidências/residuais e histórico |
| 19 | Próxima sprint com critérios/estimativas | 10 itens/38 SP na S5; FT-57/101 refinadas; reestimativa de FT-57/98 e capacidade coletiva na Planning |
| 20 | Permissões dos perfis respeitadas | Regressões de autorização/acesso cruzado e testes dos endpoints no backend, QA10403/CI |
| 21 | Verificação sem falhas críticas conhecidas | QA 14/14 CT S4 e dois bugs concluídos; parecer não prova inexistência de defeitos não reportados |
| 22 | Falhas externas sanitizadas e isoladas | FT-121/#79 e FT-33/#70; falhas sintéticas, cache, aviso e continuidade; falha manual cerca de 2 s QA10379 |
| 23 | Status/histórico persistem e são consultáveis | Testes de persistência e regressões @R1/@R2; Q-14 usa transições reais contra o backend local |
| 24 | APIs simuladas no CI; nenhuma chave versionada | Fixtures sintéticas/mocks, secret scan aprovado, workflow sem chave real de Google/Open-Meteo |
| 25 | Temperatura identificada como previsão ambiente | Texto da previsão existente em TemperatureForecast; novo cálculo térmico FT-57/S5 deve preservar a exigência; não declarar N/A para toda a tela existente |

## Qualidade e limitações úteis para a apresentação

- **Teste funcional S4:** 14/14 CT, conforme QA10403; não somar tags de regressão como se fossem casos únicos.
- **Mobile Q-14:** 10/10 em 360×800 no perfil Motorista e emulação; não é pesquisa com dez motoristas reais.
- **Usabilidade R08:** 4/5 sucessos; há participante que errou data/hora. A gravação citada na ficha #75 está em pasta local, sem link versionado e com hash de homologação ainda como placeholder. Para compartilhamento docente, cabe ao QA disponibilizar a evidência sanitizada e identificar a versão, se exigida; o resultado reportado é preservado.
- **Mapa:** Google real em desktop e evidência prévia com mocks em 360 px; a distinção está no aceite e foi autorizada pela PO.
- **Cobertura Q-08:** testes aprovados não dão percentual de linhas; FT-127 automatizará na S6. A medição atual, se apresentada, precisa de ferramenta/escopo/resultado próprios.
- **Comparação térmica:** não implementada no incremento S4; é FT-57/S5. A feature antiga de recomendação não representa a nova regra.
- **Conflito de status E10:** estado visual permanece antigo até Atualizar; melhoria [FT-132](https://feneme.atlassian.net/browse/FT-132) criada no backlog com critérios verificáveis, sem afetar o 10/10 de layout.

## Pendências futuras do produto — não são faltas da entrega S4

**S5:** FT-57 (cálculo/indicadores/destaque), FT-31/63 (determinismo/regras), FT-32 (falha meteorológica na comparação), FT-35/66 (explicação), FT-79 (Q-11), FT-101 (acessibilidade), FT-98 (revogação no logout), FT-99 (segurança). Total cadastrado 38 SP; ordem, critérios e limites no [backlog PO](backlog-po-review.md).

**S6/R4:**

| Issue | Trabalho/registro cadastrado | Estado no Jira | SP atuais |
| --- | --- | --- | ---: |
| [FT-93](https://feneme.atlassian.net/browse/FT-93) | Permitir ao Gestor editar dados de uma entrega pendente | Tarefas pendentes | 5 |
| [FT-95](https://feneme.atlassian.net/browse/FT-95) | Permitir que Gestor e Motorista alterem a própria senha | Tarefas pendentes | 5 |
| [FT-100](https://feneme.atlassian.net/browse/FT-100) | Visualizar resumo da entrega com rota escolhida, horário e indicadores térmicos | Tarefas pendentes | 3 |
| [FT-102](https://feneme.atlassian.net/browse/FT-102) | Preparar ambiente de homologação seguro e reproduzível para a R4 | Tarefas pendentes | 5 |
| [FT-103](https://feneme.atlassian.net/browse/FT-103) | Auditar dependências e exposição de segredos antes da entrega da R4 | Tarefas pendentes | 3 |
| [FT-104](https://feneme.atlassian.net/browse/FT-104) | Executar regressão E2E integrada dos fluxos de Gestor e Motorista | Tarefas pendentes | 5 |
| [FT-105](https://feneme.atlassian.net/browse/FT-105) | Validar migrações, integridade e recuperação do PostgreSQL | Tarefas pendentes | 3 |
| [FT-106](https://feneme.atlassian.net/browse/FT-106) | Visualizar indicadores de entregas no painel do Gestor | Tarefas pendentes | 3 |
| [FT-107](https://feneme.atlassian.net/browse/FT-107) | Exportar relatório de entregas em CSV para o Gestor | Tarefas pendentes | 3 |
| [FT-108](https://feneme.atlassian.net/browse/FT-108) | Permitir ao Motorista registrar observações de uma entrega atribuída | Tarefas pendentes | 5 |
| [FT-122](https://feneme.atlassian.net/browse/FT-122) | [US-19] Registrar a rota escolhida pelo Gestor com os indicadores do momento da decisão | Tarefas pendentes | 3 |
| [FT-123](https://feneme.atlassian.net/browse/FT-123) | [US-20] Comparar horários de saída e destacar o de menor exposição ao calor | Tarefas pendentes | 5 |
| [FT-127](https://feneme.atlassian.net/browse/FT-127) | DevOps — Automatizar cobertura de linhas do backend no CI (Q-08) | Tarefas pendentes | 3 |
| [FT-130](https://feneme.atlassian.net/browse/FT-130) | Estender acessibilidade à escolha da rota, resumo e comparação de horários (S6) | Tarefas pendentes | Sem estimativa |

**Desejáveis e registros transversais/históricos ainda abertos:**

| Issue | Trabalho/registro cadastrado | Estado no Jira | SP atuais |
| --- | --- | --- | ---: |
| [FT-8](https://feneme.atlassian.net/browse/FT-8) | Plano de Riscos — matriz qualitativa e ações de tratamento | Em andamento | 5 |
| [FT-9](https://feneme.atlassian.net/browse/FT-9) | Plano de Qualidade — métricas Q-01 a Q-15 | Em andamento | 5 |
| [FT-10](https://feneme.atlassian.net/browse/FT-10) | Plano de Testes Funcional — 13 US e 26 casos CT-01 a CT-26 | Em andamento | 8 |
| [FT-15](https://feneme.atlassian.net/browse/FT-15) | Revisar critérios de aceitação das 13 US | Tarefas pendentes | 2 |
| [FT-16](https://feneme.atlassian.net/browse/FT-16) | Definir estratégia de testes BDD, integração e regressão | Tarefas pendentes | 3 |
| [FT-17](https://feneme.atlassian.net/browse/FT-17) | Validar os 15 indicadores do Plano de Qualidade com o PO | Tarefas pendentes | 2 |
| [FT-18](https://feneme.atlassian.net/browse/FT-18) | Especificar testes de cadastro, consulta e acompanhamento | Tarefas pendentes | 2 |
| [FT-19](https://feneme.atlassian.net/browse/FT-19) | Especificar testes de login e permissões por perfil | Tarefas pendentes | 2 |
| [FT-20](https://feneme.atlassian.net/browse/FT-20) | Manter documentação do Plano de Testes v2.1 e rastreabilidade | Tarefas pendentes | 2 |
| [FT-21](https://feneme.atlassian.net/browse/FT-21) | Especificar testes de falhas e exceções da Open-Meteo | Tarefas pendentes | 2 |
| [FT-22](https://feneme.atlassian.net/browse/FT-22) | Especificar testes de rotas automáticas, mapa e comparação térmica | Tarefas pendentes | 3 |
| [FT-23](https://feneme.atlassian.net/browse/FT-23) | Registrar bugs e acompanhar reexecução dos CT | Tarefas pendentes | 2 |
| [FT-24](https://feneme.atlassian.net/browse/FT-24) | Especificar e validar CT-01 a CT-26 das 13 US (plano v2.1) | Tarefas pendentes | 5 |
| [FT-25](https://feneme.atlassian.net/browse/FT-25) | Executar CT planejados e evidenciar resultados por sprint (v2.1) | Tarefas pendentes | 5 |
| [FT-27](https://feneme.atlassian.net/browse/FT-27) | Validar priorização e tratamento dos 9 riscos | Tarefas pendentes | 2 |
| [FT-28](https://feneme.atlassian.net/browse/FT-28) | Acompanhar riscos e evidências ao longo das sprints | Tarefas pendentes | 2 |
| [FT-85](https://feneme.atlassian.net/browse/FT-85) | Documentação unificada de DevOps e fluxo de desenvolvimento | Em andamento | 3 |
| [FT-86](https://feneme.atlassian.net/browse/FT-86) | Documentação da arquitetura técnica do Feneme | Em andamento | 3 |
| [FT-94](https://feneme.atlassian.net/browse/FT-94) | Pesquisar e filtrar entregas por status, origem e destino | Tarefas pendentes | 3 |
| [FT-97](https://feneme.atlassian.net/browse/FT-97) | Limitar tentativas de autenticação e registrar falhas de login com segurança | Tarefas pendentes | 5 |
| [FT-124](https://feneme.atlassian.net/browse/FT-124) | Definition of Done — manutenção, conferência e evidências por Sprint e Release | Em andamento | 3 |

As subtarefas antigas em aberto podem já ter execução descrita em outros registros. Esta lista é uma fotografia de pendências de estado documental; não determina refazer trabalho, reabrir entregas nem movimentar pontos de sprints encerradas. FT-85/86 têm PR #16 fechada sem merge: conferir conteúdo reaproveitável antes de um novo PR. As épicas abertas organizam o produto e não foram tratadas como funcionalidades faltantes.

## Responsáveis pelo fechamento de amanhã

| Pessoa/papel | Entrega restante |
| --- | --- |
| PO/DevOps — Lethycia | Conferir feedback com a ordem do backlog; revisar material #84; manter diretamente as quatro fontes oficiais conforme combinado |
| SM — José | Publicar as atas com fatos, acompanhamento das ações e atualização do fechamento #83; reconciliar os números atuais |
| QA — João | Conferir rastreabilidade/evidências referidas e revisar os documentos; tornar verificável a evidência local R08 se for cobrada; manter limitações de método explícitas |
| Revisor independente / autor de cada PR | Revisão e CI de #83/#84 antes do merge; depois conferir run/deploy final da main |

Não há nota atribuída pela assistente. O parecer da professora, a presença nos eventos e aprovações de outras pessoas só podem ser registrados quando ocorrerem.

## Adição ao backlog após o corte quantitativo

Em 10/12 às 07h34 BRT, a PO cadastrou por delegação a [FT-132](https://feneme.atlassian.net/browse/FT-132), melhoria do cartão após conflito de status entre sessões observada na E10/Q-14. Prioridade baixa, sem sprint, estimativa ou responsável atribuídos. Não altera os 46 SP do baseline ou a medição de layout 10/10. A FT-131, criada durante a conferência com o título “Bug”, é do tipo **Epic**, sem descrição; não foi contada como defeito crítico nem modificada.
