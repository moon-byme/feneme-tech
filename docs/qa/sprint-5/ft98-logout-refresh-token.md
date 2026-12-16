# FT-98 — Revogação do refresh token no logout

## Escopo

O logout autenticado revoga o refresh token enviado pelo navegador usando a blacklist do Simple JWT. A operação não invalida um access token que já tenha sido emitido; ele permanece utilizável até seu vencimento (30 minutos, conforme a configuração atual).

## Endpoint

`POST /api/auth/logout/`

- Requer `Authorization: Bearer <access>`.
- Corpo JSON: `{"refresh": "<refresh-token-da-sessao>"}`.
- Sucesso: HTTP 204, sem corpo.
- Refresh ausente, inválido, expirado, já revogado ou pertencente a outro usuário: HTTP 400, com mensagem genérica e sem devolver o token.
- Sem access token válido: HTTP 401.

A blacklist é persistida pelo app `rest_framework_simplejwt.token_blacklist`; executar `python manage.py migrate` após atualizar a versão.

## Comportamento do frontend

O botão **Sair** envia o refresh token ao endpoint e, em seguida, remove a sessão do `sessionStorage). Se a API estiver indisponível, a interface encerra a sessão local e informa que não foi possível confirmar a revogação no servidor. Encerramentos automáticos por 401 continuam limpando a sessão local sem tentar reutilizar um token expirado.

## Validação

Testes automatizados em `backend/accounts/test_logout.py` cobrem revogação, reutilização recusada, access já emitido, novo login, autenticação obrigatória, tokens ausentes/inválidos/expirados/revogados e token de outro usuário.

Comandos:

```bash
cd backend
python manage.py migrate
python manage.py test accounts.test_logout -v 2
python manage.py test
```

A execução do CI e a revisão de QA devem confirmar os resultados antes do merge.
