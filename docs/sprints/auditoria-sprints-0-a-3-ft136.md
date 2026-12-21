# FT-136 — Auditoria documental das Sprints 0 a 3 e Releases 1 e 2

**Situação:** conferência parcial, não representa aceite final. **Data:** 21/12/2026. **Responsável:** Scrum Master — José Araújo Agra Neto.

## Resultado executivo

A conferência cruzou Jira e documentos versionados no GitHub. Métricas e parte das evidências estão reconciliadas; permanecem pendências factuais e atualização de artefatos oficiais que impedem concluir a FT-136.

## Cerimônias e acordos

- **09/10/2026 (Sprint 0):** a ata confirma a data e a criação do projeto/ideia. Horário, modalidade e presença individual permanecem sem confirmação. A indicação antiga de 20h–21h e chat não é evidência.
- **19/10/2026:** os registros convergem para 20h30–21h, Google Meet, com os três integrantes. Foi reunião de avaliação das pendências da Sprint 0 e preparação documental da Sprint 1; não deve ser chamada de Planning formal da Sprint 1 nem de Retrospective independente sem confirmação adicional.
- **Registros da R1:** foram localizados a ata retrospectiva da Release 1 (`docs/releases/release-1/ata-retrospectiva-release-1-feneme.md`) e a conferência retrospectiva de PO/DevOps (`docs/releases/release-1/conferencia-po-devops-r1.md`). Eles documentam retrospectivamente papéis, aceites, ações e resultados da R1, mas não substituem um acordo de trabalho ou calendário contemporâneo. Não foi localizado um calendário/acordo específico da R1; não reutilizar documentos da R2 como se fossem da R1.
- **Calendário S2:** fonte editável atualizado com Planning 03/11, 19h–22h, WhatsApp; Review 11/11, 20h–22h, remota por mensagens; Retrospectiva 12/11, 19h–19h30, presencial. O alinhamento de 06/11 permanece sem confirmação. O PDF precisa ser regenerado.
- **Retrospectiva S2:** a ata-fonte tem conflito sobre a identidade do QA e as ações estão atribuídas apenas por papel sugerido. Planning 2 e retrospectiva R2 indicam Lethycia (SM), João Paulo (PO/DevOps) e José (QA), mas a presença e as atribuições nominais no encontro precisam ser confirmadas antes de substituir o registro.

## Métricas

| Sprint | Estado final por status | Ressalva |
|---|---|---|
| S1/R1 | 23/23 issues, 64/64 SP | 15 SP nas cinco US; consulta 20h10 em 29/10 mostrava 36 SP pendentes, consulta posterior mostrava zero; hora final exata não localizada. |
| S2/R2 | 11/11 issues, 36/36 SP | Quatro SP entraram e oito saíram; 12 SP funcionais com aceite. |
| S3/R2 | 15/15 issues, 48/48 SP | Planning 58 SP, redução líquida de 10 SP; cinco US funcionais totalizam 19 SP; fotografia 38/48 é histórica, posterior registra zero restantes. |

R2: 26/26 issues e 84/84 SP por status; nove US funcionais totalizam 31 SP com aceite registrado. Pontos por status não equivalem automaticamente à DoD nem à publicação formal da release.

## Impedimentos e ações

- **S1:** sete ações registradas. Há evidência posterior de proteção da main/PR (FT-72, PR #11), revisão externa (19/19 PRs #39–#57 na S3, com ressalvas de branch), rastreabilidade e testes de FT-45/FT-55. A concentração de entregas/documentação no fim continuou como melhoria nas retrospectivas da R2.
- **S2:** decisão de revisar dependências antes de selecionar itens aparece no replanejamento da FT-32 para S5, dependente da FT-57, e na sequência de rotas. A ata de retrospectiva da Sprint 2 está disponível em PDF, mas a identificação do QA presente e a atribuição nominal das ações não estão comprovadas nos registros textuais consultados; manter sem atribuição nominal até confirmação.

## Riscos

| Risco | Residual documentado | Evidência / encaminhamento |
|---|---:|---|
| R01 | 10 | FT-60 e conferência FT-124; conferir planilha oficial. |
| R02 | 10 | FT-61; redução de 15 para 10 registrada em 29/10. |
| R05 | 8 | FT-64 e relatório de riscos residuais R2; monitorar regressão. |
| R06 | 8 | FT-65; falhas dos fluxos manuais verificadas 10/10; extensão térmica depende da FT-57. |

R08 e R10 permaneciam em tratamento no recorte R2; não foram alteradas pontuações sem evidência.

## DoD e aceites

- **CI na Sprint 0:** o workflow foi criado em 22/10, após o encerramento da S0 (21/10); portanto, a resposta “Sim” não é sustentada pela cronologia e precisa ser corrigida para “Não”, salvo evidência contemporânea em contrário. A planilha versionada `docs/Feneme_Definition_of_Done_Preenchida (5).xlsx` é um artefato binário e ainda precisa de atualização verificável. Também permanece necessária a conferência, com o PO, dos campos de retorno ao backlog e aceite por história.
- **Retorno ao backlog S1:** N/A, pois o estado final registra 23/23 issues concluídas; não confundir com a fotografia intermediária de 20h10.
- **Aceites S1:** FT-43/44/54 aceitas em 29/10; FT-45/55 tiveram ressalvas em 29/10 e aceite integral posterior em 25/11. Preservar a cronologia.
- **R2:** aceites e ressalvas estão no aceite S3 e no relatório de métricas. Status Done não prova, isoladamente, aceite nem DoD.

## Fechamento e continuidade

FT-90 e FT-124 permanecem referências de acompanhamento e consolidação da R2. Manutenção da DoD, monitoramento de riscos e atualização da qualidade continuam como atividades transversais.

## Pendências para conclusão integral

1. Confirmar horário, modalidade e participantes de 09/10; a ata atual deixa esses campos explicitamente pendentes.
2. Confirmar com a equipe se existe acordo/calendário contemporâneo da R1 fora do repositório; se não existir, registrar formalmente a ausência. Os registros retrospectivos de PO/DevOps e retrospectiva da R1 já foram localizados e devem ser tratados como tais.
3. Confirmar QA presente na Retrospectiva S2 e atribuições nominais das ações.
4. Regenerar e conferir o PDF do calendário S2 a partir da fonte Typst já reconciliada.
5. Atualizar a planilha oficial da DoD: corrigir CI da S0 conforme a cronologia e conferir retorno ao backlog/aceite por história com o PO.
6. Conferir a planilha oficial de riscos contra R01/R02/R05/R06, preservando divergências históricas e sem alterar residuais sem decisão documentada.

**Conclusão:** a auditoria e a reconciliação de métricas avançaram, mas a FT-136 não deve ser marcada como concluída enquanto as pendências factuais e as atualizações oficiais não forem resolvidas.
