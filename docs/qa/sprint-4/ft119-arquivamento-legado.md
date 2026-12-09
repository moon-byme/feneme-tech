# FT-119 — remoção do fluxo manual e preservação do legado

**Data da preparação:** 05/12/2026  
**Corte final:** 08/12/2026  
**PR preparatória:** [#71 — preparar arquivamento preservando trajetos legados](https://github.com/moon-byme/feneme-tech/pull/71)  
**Dependência concluída:** [FT-120 / PR #76 — visualizar as rotas no mapa](https://github.com/moon-byme/feneme-tech/pull/76)  
**Branch do corte final:** `feature/ft119-final-cutover`

## Decisão da PO

Preservar e arquivar os trajetos manuais existentes, seus vínculos com entregas e o histórico. Não apagar os registros.

## Etapa preparatória — PR #71

- Adicionou `is_archived` e `archived_at` a `RouteAlternative`.
- A migração `0007_archivar_trajetos_manuais.py` arquivou os registros manuais existentes, sem excluir dados ou vínculos.
- A administração permite localizar e filtrar registros arquivados.
- A interface e a API manuais permaneceram ativas temporariamente, conforme a sequência combinada com QA.

## Corte final — após FT-120

A FT-120 / US-18 foi integrada à `main` pela PR #76 em 08/12/2026, com mapa de rotas, lista de dados e fallback quando o mapa não carrega. A PR recebeu aprovação de revisão.

O corte final da FT-119:

- Remove o componente `RouteAlternatives` da tela do Gestor.
- Remove o método de criação de alternativas do cliente frontend e os tipos de resposta manual.
- Retira o endpoint `/api/deliveries/{id}/route-alternatives/` e a exposição de `route_alternatives` no serializer de entrega.
- Mantém o modelo `RouteAlternative`, a relação com a entrega e a administração para preservar consulta histórica.
- Adiciona a migração `0008_finalizar_corte_trajetos_manuais.py`, que arquiva também qualquer alternativa criada durante a janela entre a migração preparatória e o corte.
- Atualiza a regressão Cypress: CT-06, CT-07, CT-18 e CT-19 deixam de testar criação/comparação manual e passam a ser cobertos como comportamento histórico retirado; a nova verificação confirma que GET/POST legados retornam 404, que a interface não mostra o componente antigo e que a geração automática permanece disponível.
- Atualiza o teste de indisponibilidade da Open-Meteo para não depender de cadastro/comparação manual; as falhas continuam verificando HTTP 503 e preservação do estado da entrega.
- Atualiza README e documentação operacional para refletir o fluxo atual.

## Preservação dos dados

A tabela e os registros de `RouteAlternative` não são removidos. A migração final marca como arquivadas as linhas que ainda estiverem com `is_archived=False`, preenchendo `archived_at`. A operação reversa não reativa automaticamente o fluxo legado. Os vínculos com `Delivery` e `created_by` permanecem.

## Verificações

- [x] FT-120 integrada à `main` e revisão aprovada.
- [x] Componente de cadastro/comparação manual retirado da interface.
- [x] Endpoint GET/POST manual retirado do roteador.
- [x] Dados históricos preservados no modelo e na administração.
- [x] Migração final criada para arquivar registros remanescentes.
- [x] Testes backend e Cypress atualizados para o comportamento pós-corte.
- [ ] CI desta PR concluído sem falhas.
- [ ] QA conferir a migração em banco de teste com registros legados e aprovar o corte.
- [ ] Integração da PR final e aceite da PO.

## Como validar

1. Executar `python manage.py migrate` e `python manage.py test deliveries weather`.
2. Conferir que `GET` e `POST /api/deliveries/{id}/route-alternatives/` retornam 404.
3. Conferir que `GET /api/deliveries/{id}/` não inclui o campo `route_alternatives`.
4. Conferir no Admin que os registros legados permanecem com `is_archived=True`, `archived_at` preenchido e vínculo com a entrega/criador preservado.
5. Executar `cd frontend && npm run build && npm run e2e:legacy-cutover`.
6. Executar regressões `@smoke`, `@US-18`, `@R1`, `@US-08` e `@R2`.

A migração preparatória e a final são separadas intencionalmente: a primeira arquivou o legado existente antes da transição; a segunda fecha a janela de transição sem perder as alternativas eventualmente criadas entre as duas etapas.
