# FT-136 — Auditoria documental das Sprints 0 a 3 e Releases 1 e 2

**Situação:** conferência documental consolidada, sujeita à validação final dos responsáveis pelos artefatos transversais. **Data:** 22/12/2026. **Responsável:** Scrum Master — José Araújo Agra Neto.

## Resultado executivo

A conferência cruzou Jira e documentos versionados no GitHub. Métricas e parte das evidências estão reconciliadas; permanecem pendências factuais e atualização de artefatos oficiais que impedem concluir a FT-136.

## Cerimônias e acordos

- **09/10/2026 (Sprint 0):** confirmado pela equipe: reunião presencial, às 08h, com José, João Paulo, Lethycia e a professora. A ata foi atualizada na PR #103; esta informação deixa de ser pendência.
- **19/10/2026:** os registros convergem para 20h30–21h, Google Meet, com os três integrantes. Classificar como reunião de avaliação das pendências da Sprint 0 e preparação documental da Sprint 1; não há evidência de Planning formal da Sprint 1 nem de Retrospective independente.
- **Calendário e acordos da R1:** a equipe confirmou que seguia o calendário de aulas disponibilizado pela professora. O arquivo original `Aulas2026_2.xlsx` foi disponibilizado em 21/12/2026; sua programação principal foi transcrita em `docs/sprints/fontes/calendario-disciplina-2026-2.md` para manter a evidência consultável no repositório. O calendário estabelece as datas das aulas e dos marcos das Sprints 0 e 1 (incluindo Planning em 20/10 e Review/Retrospectiva em 29/10), além das demais sprints do semestre. Esse documento é referência temporal da disciplina, não prova isolada de realização efetiva das cerimônias. Não foi identificado calendário próprio produzido pelo grupo nem acordo de trabalho separado. Os registros retrospectivos da R1 (`docs/releases/release-1/ata-retrospectiva-release-1-feneme.md` e `docs/releases/release-1/conferencia-po-devops-r1.md`) complementam o histórico e permanecem distintos do calendário da disciplina.
- **Calendário S2:** fonte editável reconciliada com Planning 03/11, 19h–22h, WhatsApp; Review 11/11, 20h–22h, remota por mensagens; Retrospectiva 12/11, 19h–19h30, presencial. O alinhamento de 06/11 permanece sem confirmação. A fonte Typst foi atualizada em 16/12/2026 e o PDF foi substituído/regularizado e integrado à `main` pela PR #105, com correção posterior do nome/caminho pela [PR #106](https://github.com/moon-byme/feneme-tech/pull/106). O arquivo vigente é `docs/sprints/sprint-2/calendario-cerimonias.pdf`. A versão PDF foi reproduzida em ferramenta alternativa, não compilada pelo Typst; a limitação de compilação direta deve ser preservada como ressalva técnica, sem manter a pendência de nome/caminho.
- **Retrospectiva S2:** presença de José Araújo Agra Neto como QA confirmada pelo próprio integrante. A ata-fonte foi atualizada para identificá-lo corretamente. Quanto às ações de melhoria, a equipe confirmou que os responsáveis foram registrados somente por papel (por exemplo, Scrum Master ou QA), sem atribuição nominal a integrantes específicos. Essa é uma limitação dos registros originais; não se devem inferir nomes retrospectivamente.

## Métricas

| Sprint | Estado final por status | Ressalva |
|---|---|---|
| S1/R1 | 23/23 issues, 64/64 SP | 15 SP nas cinco US; consulta 20h10 em 29/10 mostrava 36 SP pendentes, consulta posterior mostrava zero; hora final exata não localizada. |
| S2/R2 | 11/11 issues, 36/36 SP | Quatro SP entraram e oito saíram; 12 SP funcionais com aceite. |
| S3/R2 | 15/15 issues, 48/48 SP | Planning 58 SP, redução líquida de 10 SP; cinco US funcionais totalizam 19 SP; fotografia 38/48 é histórica, posterior registra zero restantes. |

R2: 26/26 issues e 84/84 SP por status; nove US funcionais totalizam 31 SP com aceite registrado. Pontos por status não equivalem automaticamente à DoD nem à publicação formal da release.

## Impedimentos e ações

- **S1:** sete ações registradas. Há evidência posterior de proteção da main/PR (FT-72, PR #11), revisão externa (19/19 PRs #39–#57 na S3, com ressalvas de branch), rastreabilidade e testes de FT-45/FT-55. A concentração de entregas/documentação no fim continuou como melhoria nas retrospectivas da R2.
- **S2:** decisão de revisar dependências antes de selecionar itens aparece no replanejamento da FT-32 para S5, dependente da FT-57, e na sequência de rotas. A ata de retrospectiva da Sprint 2 está disponível em PDF. A identidade do QA foi confirmada como José; as ações de melhoria, porém, foram atribuídas apenas por papel, sem nomes individuais. Preservar esse nível de registro, sem inferir responsáveis nominais.

## Riscos

| Risco | Residual documentado | Evidência / encaminhamento |
|---|---:|---|
| R01 | 10 | FT-60 e conferência FT-124; conferir planilha oficial. |
| R02 | 10 | FT-61; redução de 15 para 10 registrada em 29/10. |
| R05 | 8 | FT-64 e relatório de riscos residuais R2; monitorar regressão. |
| R06 | 8 | FT-65; falhas dos fluxos manuais verificadas 10/10; em 21/12, após a PR #98 e CI pós-merge aprovado, PO/QA/equipe confirmaram manter P4/S4 = 8; evidência acrescentada à cópia de trabalho da planilha. |

R08 e R10 permaneciam em tratamento no recorte R2; não foram alteradas pontuações sem evidência.

**Conferência cruzada dos residuais (Jira × documentos × planilha recebida em 21/12/2026):** a cópia preenchida `Feneme_Analise_de_Riscos_Preenchida (1).xlsx`, aba `Riscos`, foi inspecionada diretamente. Os registros vinculados às issues confirmam os residuais: R01/FT-60 na linha 8 (N8:P8 = P4/S5 = 10); R02/FT-61 na linha 9 (N9:P9 = P4/S5 = 10); R05/FT-64 na linha 17 (N17:P17 = P4/S4 = 8); e R06/FT-65 na linha 18 (N18:P18 = P4/S4 = 8). Os valores coincidem com o Jira e com o relatório `docs/releases/release-2/riscos-residuais.md` para R05/R06. A linha 18 também registra a evidência da PR #98 e a decisão de manter o residual do R06 em 8, confirmada em 21/12. Assim, a conferência célula a célula dos quatro residuais está concluída na planilha compartilhada vigente; José confirmou em 21/12/2026 que o arquivo baixado e enviado é exatamente a versão atualmente compartilhada no Google Planilhas; portanto, a conferência corresponde à planilha oficial vigente.

## DoD e aceites

- **CI na Sprint 0:** o workflow foi criado em 22/10, após o encerramento da S0 (21/10); portanto, o “Sim” da planilha não é sustentado pela cronologia. Na cópia mais recente da DoD localizada na biblioteca (`Feneme_DoD_Sprint4_atualizada_2026-12-09.xlsx`, aba “DoD da Sprint”), a célula **D11 (Sprint 0, critério 6)** deveria passar de “Sim” para “Não”, pela cronologia de criação do CI após o fim da Sprint 0. Em 21/12/2026, José confirmou que essa alteração foi aplicada à versão final da planilha compartilhada; não foi possível inspecionar diretamente o arquivo atualizado nesta conversa.
- **Retorno ao backlog S1:** a planilha marcava “Não” em **E7 (Sprint 1, critério 3)**, mas a conferência da Sprint 1 registra 23/23 issues concluídas e nenhum item pendente. O documento `docs/sprints/sprint-1/dod-sprint-1.md` também classifica o critério como N/A. Em 21/12/2026, José confirmou que E7 foi alterada para “N/A” na versão final da planilha compartilhada. A alteração é registrada como confirmação do responsável, pois o arquivo atualizado não foi anexado para conferência direta.
- **Aceites das US da S1:** há registros de aceite nas cinco histórias FT-43, FT-44, FT-54, FT-55 e FT-45. FT-43, FT-44 e FT-54 foram aceitas originalmente; FT-55 e FT-45 tiveram ressalvas em 29/10, posteriormente regularizadas com aceite integral do PO em 25/11. Assim, a planilha pode manter “Sim” no critério 5 da Sprint 1, desde que a evidência e a cronologia das ressalvas sejam indicadas. Não reescrever o aceite original.
- **Retorno ao backlog S1:** N/A, pois o estado final registra 23/23 issues concluídas; não confundir com a fotografia intermediária de 20h10.
- **Aceites S1:** FT-43/44/54 aceitas em 29/10; FT-45/55 tiveram ressalvas em 29/10 e aceite integral posterior em 25/11. Preservar a cronologia.
- **R2:** aceites e ressalvas estão no aceite S3 e no relatório de métricas. Status Done não prova, isoladamente, aceite nem DoD.

## Fechamento e continuidade

FT-90 e FT-124 permanecem referências de acompanhamento e consolidação da R2. Manutenção da DoD, monitoramento de riscos e atualização da qualidade continuam como atividades transversais.

## Situação após a atualização de 22/12/2026

**Itens concluídos nesta auditoria:**

1. Calendário da disciplina da R1 transcrito e versionado como referência temporal; a documentação distingue esse calendário das atas e não o usa como prova isolada de realização.
2. Informações factuais da reunião de 09/10, classificação da reunião de 19/10 e identificação de José como QA da retrospectiva S2 registradas conforme confirmação dos participantes. A atribuição das ações da S2 permanece por papel, pois não há base documental para atribuir nomes retroativamente.
3. Métricas S1–S3 e R2 consolidadas, com escopo, mudanças, ressalvas e distinção entre conclusão por status e aceite/DoD.
4. R01/R02/R05/R06 reconciliados com Jira e planilha de riscos. José confirmou que o arquivo conferido corresponde à versão vigente da planilha compartilhada.
5. DoD: José confirmou que a planilha compartilhada foi corrigida em D11 = “Não” (S0/critério 6) e E7 = “N/A” (S1/critério 3). O critério 5 da S1 permanece “Sim” com a cronologia dos aceites e ressalvas documentada. A planilha final não foi anexada para inspeção independente; a evidência é a confirmação do responsável.
6. PDF do calendário S2 com caminho canônico integrado à `main` pela PR #106. O PDF não foi compilado diretamente pelo Typst; foi produzida uma reprodução equivalente por ferramenta alternativa, limitação que fica explicitada.

**Limites que não devem ser apagados no fechamento:**

- A reunião/alinhamento previsto para 06/11 permanece sem confirmação; não contabilizar como cerimônia realizada.
- As ações da retrospectiva S2 foram atribuídas somente por papel, sem nomes individuais; não inferir atribuições nominais.
- A cópia final da DoD não foi inspecionada diretamente nesta conversa; a atualização D11/E7 está registrada como confirmação de José.
- O acompanhamento contínuo da matriz de riscos e da DoD continua nas issues transversais FT-8, FT-27, FT-28 e FT-124. A FT-136 pode registrar a reconciliação histórica R1/R2, mas não deve declarar encerradas essas rotinas recorrentes nem substituir a validação final do PO/QA.

**Conclusão:** a maior parte do trabalho documental específico da FT-136 está consolidada e as pendências de calendário, métricas, riscos e DoD foram reconciliadas com as evidências disponíveis, respeitando as limitações acima. Antes de marcar a FT-136 como concluída, é necessária uma confirmação final do PO/equipe de que aceitam o pacote documental e de que a tarefa não está sendo usada para encerrar as atividades contínuas das FT-8/FT-27/FT-28/FT-124.
