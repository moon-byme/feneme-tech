# FT-136 — Auditoria documental das Sprints 0 a 3 e Releases 1 e 2

**Situação:** conferência parcial, não representa aceite final. **Data:** 16/12/2026. **Responsável:** Scrum Master — José Araújo Agra Neto.

## Resultado executivo

A conferência cruzou Jira e documentos versionados no GitHub. Métricas e parte das evidências estão reconciliadas; permanecem pendências factuais e atualização de artefatos oficiais que impedem concluir a FT-136.

## Cerimônias e acordos

- **09/10/2026 (Sprint 0):** a ata confirma a data e a criação do projeto/ideia. Horário, modalidade e presença individual permanecem sem confirmação. A indicação antiga de 20h–21h e chat não é evidência.
- **19/10/2026:** os registros convergem para 20h30–21h, Google Meet, com os três integrantes. Foi reunião de avaliação das pendências da Sprint 0 e preparação documental da Sprint 1; não deve ser chamada de Planning formal da Sprint 1 nem de Retrospective independente sem confirmação adicional.
- **Acordos/calendário R1:** não foram localizados documentos específicos da R1 na árvore revisada. Os acordos e o calendário em `docs/sprints/sprint-2/` pertencem à R2 e não comprovam a R1.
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
- **S2:** decisão de revisar dependências antes de selecionar itens aparece no replanejamento da FT-32 para S5, dependente da FT-57, e na sequência de rotas. Atribuições individuais da retrospectiva continuam pendentes.

## Riscos

| Risco | Residual documentado | Evidência / encaminhamento |
|---|---:|---|
| R01 | 10 | FT-60 e conferência FT-124; conferir planilha oficial. |
| R02 | 10 | FT-61; redução de 15 para 10 registrada em 29/10. |
| R05 | 8 | FT-64 e relatório de riscos residuais R2; monitorar regressão. |
| R06 | 8 | FT-65; falhas dos fluxos manuais verificadas 10/10; extensão térmica depende da FT-57. |

R08 e R10 permaneciam em tratamento no recorte R2; não foram alteradas pontuações sem evidência.

## DoD e aceites

- **CI na Sprint 0:** a resposta “Sim” na planilha precisa ser corrigida ou justificada. O workflow foi criado em 22/10, após o encerramento da S0 (21/10), portanto não comprova CI operacional durante aquela sprint. A planilha oficial ainda precisa ser editada.
- **Retorno ao backlog S1:** N/A, pois o estado final registra 23/23 issues concluídas; não confundir com a fotografia intermediária de 20h10.
- **Aceites S1:** FT-43/44/54 aceitas em 29/10; FT-45/55 tiveram ressalvas em 29/10 e aceite integral posterior em 25/11. Preservar a cronologia.
- **R2:** aceites e ressalvas estão no aceite S3 e no relatório de métricas. Status Done não prova, isoladamente, aceite nem DoD.

## Fechamento e continuidade

FT-90 e FT-124 permanecem referências de acompanhamento e consolidação da R2. Manutenção da DoD, monitoramento de riscos e atualização da qualidade continuam como atividades transversais.

## Pendências para conclusão integral

1. Confirmar horário, modalidade e participantes de 09/10.
2. Confirmar se existe acordo/calendário R1 fora da árvore revisada; caso não exista, registrar formalmente a ausência.
3. Confirmar QA presente na Retrospectiva S2 e atribuições nominais das ações.
4. Regenerar o PDF do calendário S2.
5. Corrigir CI da S0 na planilha oficial da DoD e conferir retorno ao backlog/aceite por história com PO.
6. Conferir a planilha oficial de riscos contra R01/R02/R05/R06.

**Conclusão:** a auditoria e a reconciliação de métricas avançaram, mas a FT-136 não deve ser marcada como concluída enquanto as pendências factuais e as atualizações oficiais não forem resolvidas.
