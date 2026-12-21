# FT-134 — Consolidação de qualidade, rastreabilidade e tratamento de achados (Sprints 0 a 3 / R1 e R2)

| Campo | Valor |
|---|---|
| Issue | [FT-134](https://feneme.atlassian.net/browse/FT-134) — épico FT-109 |
| Responsável | QA da R3 — João Paulo de Araujo |
| Data | 21/12/2026 (FT Sprint 5 / Release 3) |
| Escopo | Entregas das Sprints 0 a 3 e Releases 1 e 2 |
| Base de código | `main` @ `90bdf88` |
| Relacionadas | FT-9, FT-10, FT-15, FT-16, FT-17, FT-69, FT-75, FT-91, FT-124; FT-136 (conferência do SM, PR #95) |

## 0. Fontes e limitação

- **Fontes consultadas:**
  - Jira: issues acima e seus comentários, FT-38, FT-58, FT-67, FT-71, FT-72, FT-76, FT-83 e FT-88;
  - GitHub: 101 PRs integradas e as respectivas revisões, consultadas pela API em 21/12;
  - documentos do repositório: relatórios de qualidade R1 e R2, relatório de defeitos, plano de evidências S2, cópias das planilhas;
  - calendário da disciplina (`Aulas2026_2.xlsx`).
- **Planilhas oficiais (Google Sheets) de DoD e Plano de Qualidade:** não abriram com a conta disponível na sessão ("A organização proprietária não permite o acesso"). As conferências da seção 4 usam a cópia `docs/Feneme_Definition_of_Done_Preenchida (5).xlsx` (12/11) e os registros do Jira. As alterações de célula ficam listadas para serem aplicadas na planilha oficial.
- Nenhum resultado histórico foi reescrito. Onde um registro está incompleto, a pendência fica indicada.

## 1. Resumo

| Critério de aceite da FT-134 | Situação |
|---|---|
| Plano de Qualidade e indicadores conferidos, com aprovação ou encaminhamento registrado | **Atendido com encaminhamento.** Aprovações localizadas e lacunas listadas (seção 2); regra da Q-01 e recortes de Q-04, Q-07 e Q-15 formalizados para decisão do PO na Review da S5 |
| Histórias, CT, resultados e PRs/CI com rastreabilidade verificável | **Atendido.** 13/13 US com Gherkin de sucesso e exceção; matriz CT por release; Q-04 recalculado PR a PR com a API do GitHub (seção 3) |
| Três achados com decisão de triagem e evidências do tratamento | **Atendido.** FT-140, FT-141 e FT-142 registrados; dois defeitos confirmados e corrigidos; um já corrigido e complementado; reteste aprovado e regressão automatizada (seção 6) |
| DoD, planos, relatórios e checklists coerentes | **Atendido com pendência de aplicação.** Divergências identificadas, com a correção de cada uma (seções 4 e 5). As células da planilha oficial dependem de acesso |
| Parecer final de QA registrado | **Atendido** (seção 8) |

## 2. Plano de Qualidade (FT-9 / FT-17)

### 2.1 Aprovações localizadas

| Item | Registro de aprovação encontrado |
|---|---|
| Q-01 (universo) | Parecer da QA R1 (FT-69, 26/11) aceita o recorte ampliado para rastreabilidade, sem trocar o denominador histórico. **Falta** a decisão formal PO/QA sobre a regra vigente (seção 3.1) |
| Q-03 | Medição R1 5/5 conferida pelo PO (FT-71, 25/11) |
| Q-07 | Resultado e ressalva aceitos pelo PO (FT-75, 11/11) |
| Q-08 | Instrumento alternativo (Coverage.py) validado pelo PO/DevOps (FT-76, comentário 10331, 26/11) |
| Q-11 | Métrica reescrita pela FT-112 (16/11) e medida na S5 (FT-79, 20/20) |
| Q-12 e Q-13 | Conferência formal do PO registrada (FT-91, 25/11) |
| Q-04 e Q-15 | Recortes da S3 confirmados pela SM (FT-72/10319, FT-83/10320 e 10338) |
| Metas Q-08 (≥ 70%) e Q-09 (≥ 90%) | **Não localizada** aprovação das metas; continuam marcadas como "propostas" na FT-9 |
| Responsáveis Q-01 a Q-15 | **Não localizada** aprovação da reconciliação com a rotação de papéis; a FT-9 registra que os nomes são os da planilha de 19/10 |

### 2.2 Encaminhamento

A FT-17 (To Do) continua sendo o ponto de aprovação formal. Proposta para a Sprint Review da S5 (22/12), com decisão do PO:

1. Aprovar a regra da Q-01 da seção 3.1.
2. Confirmar Q-08 ≥ 70% e Q-09 ≥ 90% como metas, ou ajustá-las com justificativa.
3. Registrar que o responsável operacional de cada medição é **o papel da release** (QA, SM, PO ou DevOps), não o nome da planilha de 19/10.
4. Registrar a data e a decisão na aba "Revisões" da planilha e fechar a FT-17.

## 3. Rastreabilidade e indicadores

### 3.1 Q-01 — universo de cada resultado

| Release | Recorte | Universo | Resultado | Fonte |
|---|---|---|---|---|
| R1 | Oficial (planilha original) | CT-01 a CT-05 | 5/5 = 100% | FT-69 |
| R1 | Controle ampliado | CT-01 a CT-05 + CT-13 a CT-17 | 10/10 = 100% | FT-69 (provisório, aceito pela QA R1) |
| R2 | Específicos da release | 20 CT das US da R2 | 20/20 = 100% | FT-91, run 45731598047 |
| R2 | Regressão da R1 | 10 CT da R1 | 10/10 = 100% | idem |
| R2 | Cumulativo (como no relatório) | 30 CT | 30/30 = 100% | `sprint-3-relatorio-parcial-r2.md` |

**Por que os números diferem:** 5, 10 e 30 não são medições conflitantes. São universos diferentes: o original da planilha, o ampliado do Plano de Testes v2.x e o acumulado com regressão.

**Regra proposta (para aprovação na FT-17):**
- Q-01 de uma release = CT **específicos** da release executados / planejados.
- A regressão das releases anteriores é informada **em linha separada**.
- O cumulativo serve só como informação.

Com essa regra, os valores na coluna da planilha ficam:
- **R1 = 5/5**, que é o registro histórico e não muda, com a nota "controle ampliado 10/10";
- **R2 = 20/20**, com a nota "regressão R1 10/10; cumulativo 30/30".

### 3.2 Q-03 / FT-15 — critérios de aceite das 13 US

Conferi as 13 US funcionais do backlog original (FT-43, 44, 45, 46, 47, 48, 49, 54, 55, 56, 57, 58 e 59): **13/13 têm Gherkin com pelo menos um cenário de sucesso e um de exceção.** A FT-57 foi reescrita na FT-112 e tem 9 cenários. A rastreabilidade US ↔ CT está no Plano de Testes v2.7 (20 US, 52 CT; FT-10, comentário de 09/12).

### 3.3 Q-04 — revisão obrigatória de código, por recorte

Recalculei PR a PR pela API do GitHub. Conta como revisada a PR com review APPROVED de outra pessoa **antes** do merge. As janelas seguem o calendário da disciplina. Dados em `docs/qa/sprint-5/ft134/q04-revisoes-prs.json`.

| Recorte | PRs | Revisadas antes do merge | Resultado | Sem revisão prévia |
|---|---|---|---|---|
| S1 / R1 (até 29/10) | #1–#10 | 0 | **0/10 = 0%** | todas (revisões retrospectivas em 25/11) |
| S2 (30/10–16/11) | #11–#38 (27) | 25 | **25/27 = 92,6%** | #11 e #12, integradas em 04/11 |
| S3 (17/11–30/11) | #39–#63 (25) | 25 | **25/25 = 100%** | — |
| **R2 (S2 + S3)** | #11–#63 (52) | 50 | **50/52 = 96,2%** | #11 e #12 |

**Diferença em relação aos registros:**
- O relatório R2 traz "19/19 na Sprint 3" (#39–#57). Esse foi o corte da conferência da SM durante o dia 26/11; as PRs #58–#63 foram integradas depois, no mesmo dia, todas com revisão. O recorte completo da S3 é **25/25**.
- O **agregado da R2 não atinge a meta de 100%**: fica em 96,2%, por causa das PRs #11 e #12, de 04/11, revisadas só depois do merge. O relatório R2 não declara o agregado, então não há valor errado publicado, mas a coluna R2 da planilha deve trazer **96,2% (50/52)**, com a nota "S3 25/25".
- **Observação para o fechamento da R3:** a PR #91 (FT-99, 16/12) foi integrada sem revisão. Na S4, o resultado é 24/24.

### 3.4 Q-15 — documentação e rastreabilidade

São **dois recortes**, e ambos estão corretos: **S3 = 5/5** (FT-48, 49, 59, 113 e 114) e **R2 = 9/9** (as quatro US da S2 mais as cinco da S3). A FT-58 entra com a ressalva histórica da revisão da PR #5. A coluna R2 deve usar **9/9**; 5/5 é o recorte da sprint.

### 3.5 Q-07 — resultado e protocolo

| Medição | Protocolo | Resultado | Critério de tempo |
|---|---|---|---|
| R2 / S2 (11/11, FT-75) | `docs/qa/sprint-2-plano-evidencias.md` §4: 5 participantes, remoto, sem cronômetro | 5/5 concluíram corretamente e sem ajuda | **Não comprovado objetivamente.** O plano de evidências registra os tempos como estimativas retrospectivas; a FT-75 os chama de "observados e anotados logo depois". O PO aceitou com essa ressalva |
| R3 / S4 (04/12, FT-67) | `docs/qa/sprint-4/ft67-usabilidade-r08.md`: roteiro padronizado, homologação, gravação de tela com relógio visível | 4/5 = 80% (P3 errou a data/hora) | **Comprovado por gravação** (01:05 a 02:11) |

**Conclusão:**
- Na coluna R2, registrar "5/5 correto e sem ajuda; tempo não cronometrado (meta não comprovada)".
- A primeira medição completa da Q-07 é a da R3, com **4/5 = 80%, meta atingida**.
- Pendência da FT-67: hash do commit e link das gravações P1–P5.
- Há uma divergência de texto entre a FT-75 ("tempos observados") e o plano de evidências ("estimativas retrospectivas"). O registro mais conservador, o do plano de evidências, é o que vale para a interpretação.

### 3.6 Indicadores sem mudança

Q-05 (20/20), Q-06 (20/20), Q-12 (20/20) e Q-13 (10/10) conferem com o relatório R2 e com o Jira.
**Q-02:** zero bugs críticos ou altos sem plano. Os três achados da R2 eram de severidade Média ou Baixa e agora têm ticket e tratamento (seção 6).

## 4. DoD — coerência entre a planilha e as avaliações individuais

**Regra usada:** o critério 2 ("todas as US marcadas como concluídas atendem à DoD de US") só fica "Sim" quando nenhuma US concluída tem critério da DoD individual não atendido. Ressalvas aceitas pelo PO não transformam o critério não atendido em atendido.

| Célula (DoD da Sprint) | Cópia (5) | Avaliações individuais | Valor correto | Observação a registrar |
|---|---|---|---|---|
| E6 — Sprint 1 | Sim | 5 US com 7/8 critérios; revisão antes do merge não atendida (FT-124, conferência de 25/11) | **Não** | "As 5 US da S1 entraram sem revisão de PR antes do merge (I-03). Aceites mantidos; revisões retrospectivas em 25/11." |
| F6 — Sprint 2 | (sem valor na cópia) | FT-46, FT-47 e FT-56 completas; FT-58 aceita com ressalva: código da PR #5 sem revisão (aceite do PO, 11/11) | **Não** | "FT-58 sem revisão do código da PR #5; aceite com ressalva. Demais US completas." |
| G6 — Sprint 3 | (sem valor na cópia) | FT-48, 49, 59, 113 e 114 completas; FT-114 validada manualmente em homologação (26/11) | **Sim** | "5/5 US com DoD individual atendida." |

A FT-124 já indicava a correção da E6 para "Não" (conferência de 26/11), mas a cópia disponível ainda tem "Sim". Os critérios de QA da DoD da Release 2 (E4: regressão; E7: relatório) estão atendidos pelo run 45731598047 e pela PR #61.

## 5. Plano e relatório de testes (FT-10 / FT-91)

| Divergência | Correção |
|---|---|
| A descrição da FT-10 começa com "revisão 2.2 (12/11/2026)", mas o documento vigente é a **v2.7** (09/12), e a FT-101 cita a **v2.8** (15/12) | Nota adicionada ao topo da FT-10 apontando a versão vigente e mantendo o texto da v2.2 como fotografia histórica. Recorte das entregas avaliadas preservado |
| A FT-91 está Done, mas a DoD dela mostra 3 itens desmarcados (indicadores, bugs/retestes, relatório publicado) | Comentário de reconciliação na FT-91: relatório final publicado pela PR #61 (26/11); plano v2.4 e relatório de defeitos pela PR #62; planilha atualizada pelo QA R2 (26/11); bugs e retestes tratados agora na FT-134 (FT-140 a FT-142) |
| O relatório final da R2 está em `docs/qa/sprint-3-relatorio-parcial-r2.md`; o nome diz "parcial", mas o conteúdo é o parecer final de 26/11 | Mantido o nome, para não quebrar links. Este relatório e a FT-91 registram que o arquivo é o parecer final |
| FT-16 (estratégia de testes) continua To Do, embora a estratégia esteja implementada | Ver seção 7 |

## 6. Achados QA-R2-01, QA-R2-02 e QA-R2-03

**Ambiente da reprodução e do reteste:**
- execução local (Django com PostgreSQL 16 servindo o build do frontend) e Google Chrome via Playwright, com as respostas da API interceptadas;
- o corpo do erro de validação é o devolvido pelo backend real para um cadastro com campos inválidos;
- script `docs/qa/sprint-5/ft134/reteste_achados_r2.py`, resultados em `resultado-antes.json` e `resultado-depois.json`, com capturas.

| Achado | Bug | Severidade | Antes (main 90bdf88) | Tratamento | Depois |
|---|---|---|---|---|---|
| QA-R2-01 — falha na consulta mostrada como lista vazia | [FT-142](https://feneme.atlassian.net/browse/FT-142) | Média | Defeito original **já corrigido**: alerta e "Tente atualizar", sem "Nenhuma entrega cadastrada". O contador ainda mostrava **0** | O contador mostra "—" (rótulo acessível "Total de entregas indisponível") quando a consulta falha sem dados | Alerta, orientação e contador "—"; com dados carregados, mantém "últimos dados carregados" |
| QA-R2-02 — só o primeiro erro de campo | [FT-141](https://feneme.atlassian.net/browse/FT-141) | Baixa | **Confirmado:** 1 de 3 mensagens exibida | `errorMessage()` (`api.ts`) junta todas as mensagens. Com um campo, o texto continua igual; com vários, cada mensagem vem com o nome do campo | 3/3 mensagens: "Origem: … Tipo de carga: … Data e hora de saída: …" |
| QA-R2-03 — previsão da localidade anterior | [FT-140](https://feneme.atlassian.net/browse/FT-140) | Média | **Confirmado:** "Aracaju - SE" exibida com "Arapiraca - AL" selecionada | `TemperatureForecast.tsx` numera as consultas; trocar a localidade invalida a consulta em andamento e a resposta antiga é descartada; `aria-busy` durante a consulta | Nenhuma previsão antiga exibida; a nova consulta mostra Arapiraca |

**Triagem:**
- As severidades foram definidas pelo QA da R3, com base no impacto: informação errada na tela (Média) ou retrabalho no formulário (Baixa).
- O QA-R2-02 tem baixa probabilidade pela interface, porque a validação nativa barra a maioria das combinações. O caso aparece quando o backend recusa um valor que o navegador aceitou.
- O comportamento esperado do QA-R2-02 (todas as mensagens, com o nome do campo) segue a recomendação do relatório de defeitos da R2. Fica sujeito à confirmação do PO na revisão da PR.

**Regressão automatizada:**
- `frontend/cypress/e2e/qa-achados-r2.feature` (`@R3 @FT-134 @regressao`), com 3 cenários;
- script `npm run e2e:qa-achados`, incluído no CI;
- a primeira execução do Cypress será a do CI da PR, porque o binário não baixa no ambiente local;
- build do frontend OK.

## 7. FT-15 e FT-16 — reconciliação com o trabalho comprovado

| Issue | Escopo | Evidência do trabalho | Encaminhamento |
|---|---|---|---|
| FT-15 — revisar critérios de aceitação das 13 US | Gherkin de sucesso e exceção; DoR; matriz do FT-10 | 13/13 US com Gherkin completo (seção 3.2); Q-03 R1 5/5 (FT-71); DoR conferido nas Plannings (FT-91, FT-101); matriz v2.7 com 20 US/52 CT | In Review, para o PO aceitar. A confirmação das regras (campos, recomendação, reatribuição) foi registrada nas US: FT-47 e FT-48 (10/11), FT-139 (reatribuição, 15/12), FT-57 (FT-112) |
| FT-16 — estratégia de testes BDD, integração e regressão | Ferramentas, dados, CI, tags, coleta de evidências | Django/DRF + Cypress/Cucumber no CI desde as PRs #11, #12 e #15; tags `@smoke`, `@R1`, `@R2`, `@US-*` e `@regressao`; seeds `seed_e2e_users`; mocks da Open-Meteo e do Google; Q-08 medida (FT-76); divergência da Q-01 tratada na seção 3.1 | In Review, para o PO aceitar. O único item aberto é a aprovação da regra Q-01, que passou para a FT-17 |

## 8. Parecer final de QA

As entregas das Sprints 0 a 3 têm qualidade verificável:
- os CT de cada release foram executados (R1 5/5 no recorte oficial e 10/10 no ampliado; R2 20/20 específicos) e a regressão passou;
- as 13 US do backlog original têm critérios de aceite completos;
- os indicadores da R2 estão sustentados por evidências rastreáveis;
- os três achados da R2 foram triados, registrados e tratados.

As correções desta consolidação são de **interpretação e recorte**, não de resultado:
- Q-04 agregado da R2 = 96,2%, abaixo da meta de 100%, por duas PRs da S2;
- Q-07 da R2 sem comprovação objetiva do tempo; a meta só foi comprovada na R3;
- a DoD das Sprints 1 e 2, no critério 2, deve ser "Não", com as ressalvas já aceitas pelo PO;
- Q-01 precisa da regra de universo aprovada.

**Pendências (fora do alcance do QA nesta sessão):**
1. Aplicar na planilha oficial: E6/F6/G6 da DoD e Q-01, Q-04, Q-07 e Q-15 do Plano de Qualidade (seções 3 e 4).
2. Decisões do PO na FT-17 (seção 2.2).
3. Merge da PR desta branch e execução do `@FT-134` no CI, para fechar FT-140 a FT-142.
4. FT-67: hash do commit e link das gravações.
