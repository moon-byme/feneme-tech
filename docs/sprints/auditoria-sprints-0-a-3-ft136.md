# FT-136 — Auditoria documental das Sprints 0 a 3 e Releases 1 e 2

**Situação:** conferência parcial, não representa aceite final. **Data:** 21/12/2026. **Responsável:** Scrum Master — José Araújo Agra Neto.

## Resultado executivo

A conferência cruzou Jira e documentos versionados no GitHub. Métricas e parte das evidências estão reconciliadas; permanecem pendências factuais e atualização de artefatos oficiais que impedem concluir a FT-136.

## Cerimônias e acordos

- **09/10/2026 (Sprint 0):** confirmado pela equipe: reunião presencial, às 08h, com José, João Paulo, Lethycia e a professora. A ata foi atualizada na PR #103; esta informação deixa de ser pendência.
- **19/10/2026:** os registros convergem para 20h30–21h, Google Meet, com os três integrantes. Classificar como reunião de avaliação das pendências da Sprint 0 e preparação documental da Sprint 1; não há evidência de Planning formal da Sprint 1 nem de Retrospective independente.
- **Calendário e acordos da R1:** o integrante confirmou que a equipe seguia o calendário disponibilizado pela professora para a disciplina, com as datas estabelecidas para cada sprint. Esse calendário da disciplina era a referência temporal da equipe; não foi identificado um calendário próprio produzido pelo grupo nem um acordo de trabalho separado. Os registros retrospectivos da R1 (`docs/releases/release-1/ata-retrospectiva-release-1-feneme.md` e `docs/releases/release-1/conferencia-po-devops-r1.md`) complementam o histórico, mas não devem ser apresentados como se fossem o calendário da disciplina. Registrar essa distinção; não tratar a existência do calendário da professora como ausência de calendário.
- **Calendário S2:** fonte editável atualizado com Planning 03/11, 19h–22h, WhatsApp; Review 11/11, 20h–22h, remota por mensagens; Retrospectiva 12/11, 19h–19h30, presencial. O alinhamento de 06/11 permanece sem confirmação. A fonte Typst foi atualizada em 16/12/2026 (commit `5098d423`), mas o PDF versionado teve sua última alteração em 05/11/2026 (commit `f6e1fbd`); portanto, está desatualizado e precisa ser regenerado a partir da fonte.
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

**Conferência cruzada dos residuais (Jira × documentos × cópia da planilha):** Jira confirma R01 P4/S5 = 10, aprovado pela equipe em 26/11 (FT-60); R02 P4/S5 = 10, mantido na revisão de encerramento R2 (FT-61); R05 P4/S4 = 8, com lançamento na planilha reportado em 26/11 (FT-64); e R06 P4/S4 = 8, reconfirmado em 21/12 após evidência da PR #98 (FT-65). O relatório `docs/releases/release-2/riscos-residuais.md` também registra R05 e R06 = 8. A cópia de trabalho mais recente localizada na biblioteca (`Feneme_Analise_de_Riscos_R10_S4_R06_reavaliado_2026-12-21.xlsx`) mantém três abas (Orientações, Riscos e Exemplo) e contém a atualização narrativa do R06. Sua extração não permite confirmar, para R01/R02/R05, o espelhamento das células residuais na planilha compartilhada. Portanto, os valores estão sustentados no Jira, mas a conferência célula a célula da planilha oficial permanece aberta; não alterar scores unilateralmente.

## DoD e aceites

- **CI na Sprint 0:** o workflow foi criado em 22/10, após o encerramento da S0 (21/10); portanto, o “Sim” da planilha não é sustentado pela cronologia. Na cópia mais recente da DoD localizada na biblioteca (`Feneme_DoD_Sprint4_atualizada_2026-12-09.xlsx`, aba “DoD da Sprint”), corrigir **D10 (Sprint 0, critério 6)** de “Sim” para “Não”, salvo evidência contemporânea em contrário. A cópia oficial não pôde ser editada diretamente nesta etapa; a alteração deve ser aplicada à planilha compartilhada pela equipe.
- **Retorno ao backlog S1:** a mesma planilha marca “Não” em **E6 (Sprint 1, critério 3)**, mas a conferência da Sprint 1 registra 23/23 issues concluídas e nenhum item pendente. O documento `docs/sprints/sprint-1/dod-sprint-1.md` também classifica o critério como N/A. Recomenda-se corrigir E6 para “N/A”, preservando a justificativa de que não houve itens não concluídos a retornar. A confirmação final dessa classificação deve ser validada com o PO.
- **Aceites das US da S1:** há registros de aceite nas cinco histórias FT-43, FT-44, FT-54, FT-55 e FT-45. FT-43, FT-44 e FT-54 foram aceitas originalmente; FT-55 e FT-45 tiveram ressalvas em 29/10, posteriormente regularizadas com aceite integral do PO em 25/11. Assim, a planilha pode manter “Sim” no critério 5 da Sprint 1, desde que a evidência e a cronologia das ressalvas sejam indicadas. Não reescrever o aceite original.
- **Retorno ao backlog S1:** N/A, pois o estado final registra 23/23 issues concluídas; não confundir com a fotografia intermediária de 20h10.
- **Aceites S1:** FT-43/44/54 aceitas em 29/10; FT-45/55 tiveram ressalvas em 29/10 e aceite integral posterior em 25/11. Preservar a cronologia.
- **R2:** aceites e ressalvas estão no aceite S3 e no relatório de métricas. Status Done não prova, isoladamente, aceite nem DoD.

## Fechamento e continuidade

FT-90 e FT-124 permanecem referências de acompanhamento e consolidação da R2. Manutenção da DoD, monitoramento de riscos e atualização da qualidade continuam como atividades transversais.

## Pendências para conclusão integral

1. Obter ou localizar uma cópia/link do calendário da disciplina disponibilizado pela professora para anexar ou referenciar como evidência contemporânea da R1; a equipe confirmou que seguia esse calendário, mas ele não está versionado no repositório consultado. Não há registro de um calendário próprio ou acordo de trabalho separado.
2. Regenerar e conferir o PDF do calendário S2 a partir da fonte Typst já reconciliada.
3. Atualizar a planilha compartilhada da DoD: corrigir D10 (S0/critério 6) para “Não”; validar com o PO a correção de E6 (S1/critério 3) para “N/A”; manter o critério 5 da S1 como “Sim”, com a cronologia dos aceites e ressalvas documentada.
4. Concluir a conferência célula a célula da planilha compartilhada de riscos para R01/R02/R05/R06, verificando se os residuais P4/S5=10, P4/S5=10, P4/S4=8 e P4/S4=8 estão espelhados; preservar divergências históricas e não alterar residuais sem decisão documentada.

**Conclusão:** a auditoria e a reconciliação de métricas avançaram, mas a FT-136 não deve ser marcada como concluída enquanto as pendências factuais e as atualizações oficiais não forem resolvidas.
