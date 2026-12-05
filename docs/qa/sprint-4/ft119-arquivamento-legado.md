# FT-119 — preparação de arquivamento do legado de trajetos manuais

**Data:** 05/12/2026  
**PR:** [#71 — preparar arquivamento preservando trajetos legados](https://github.com/moon-byme/feneme-tech/pull/71)  
**Estado:** preparação técnica; a retirada da interface e dos endpoints permanece bloqueada até a FT-120 disponibilizar o mapa automático utilizável.

## Decisão da PO

Preservar e arquivar os trajetos manuais existentes, seus vínculos com entregas e o histórico. Não apagar os registros.

## Alterações desta etapa

- Adiciona `is_archived` e `archived_at` a `RouteAlternative`.
- A migração `0007_archivar_trajetos_manuais.py`, dependente da migração `0006_tipo_carga_e_saida.py`, marca os registros manuais existentes como arquivados, sem excluir dados ou vínculos.
- A administração permite localizar e filtrar registros arquivados.
- Testes verificam que registros arquivados continuam preservados e consultáveis durante a transição.
- O fluxo manual permanece temporariamente disponível para evitar interrupção enquanto o mapa da FT-120 não está integrado.

## Limite explícito

A FT-118 / US-17 foi integrada à `main` pela PR #68 em 02/12. A FT-120 / US-18 ainda não está concluída; sua interface de mapa é a parte que falta para substituir integralmente o fluxo manual.

Portanto, esta PR não remove ainda o componente `RouteAlternatives`, o endpoint `route-alternatives` nem os cenários históricos da US-06. A remoção será feita na etapa de corte coordenado com a FT-120, após confirmação de QA de que as rotas automáticas estão utilizáveis. Como o fluxo manual permanece ativo durante a transição, a migração final de corte também deverá arquivar quaisquer alternativas criadas depois desta migração preparatória, antes de desativar os endpoints. Até lá, manter o legado visível e utilizável é intencional.

## Verificação pendente

- [ ] CI e migração aprovados.
- [ ] QA confere os registros legados em banco de teste.
- [ ] FT-120 integrada e mapa automático demonstrado.
- [ ] Corte final remove telas/endpoints/serializers manuais sem intervalo sem rotas.
- [ ] Regressão final e aceite de QA.
