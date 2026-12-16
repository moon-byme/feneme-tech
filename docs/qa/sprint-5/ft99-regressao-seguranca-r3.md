# FT-99 — Regressão de segurança e autorização dos fluxos da R3

| Campo | Valor |
|---|---|
| Issue | [FT-99](https://feneme.atlassian.net/browse/FT-99) — épico FT-2 Segurança |
| Sprint / Release | FT Sprint 5 / Release 3 |
| Execução | 15/12/2026, QA (João Paulo) |
| Base testada | `main` @ `858f97c` (após PR #87) |
| Ambiente | Local: Python 3.13, PostgreSQL 16, dependências de `backend/requirements.txt` |
| Suíte nova | `backend/config/test_regressao_seguranca_ft99.py` (22 testes) |
| Resultado da suíte completa | **249 testes, 0 falhas** (`python manage.py test`) |

Nenhuma credencial real foi usada. Todas as contas são criadas pelos testes com senha fictícia e descartadas no fim de cada caso.

## 1. Escopo e situação dos itens da R3

A FT-99 pede para não presumir que todos os itens da R3 estejam concluídos. Situação no Jira em 15/12/2026:

| Controle | Issue | Situação | Tratamento nesta regressão |
|---|---|---|---|
| Gestor × Motorista, operações proibidas | FT-29, FT-60 | Done | Revalidado (seções 2.1 a 2.3) |
| Credenciais e sessões inválidas | FT-30, FT-61, FT-78 | Done | Revalidado (seção 2.5) |
| Não expor dados em erros e logs | FT-33 | Done | Revalidado (seção 2.6) |
| Alteração de status pelo Motorista | FT-48 | Done | Revalidado (seção 2.4) |
| Política de senhas na criação administrativa | FT-96 | Done | Comando revalidado pelos testes existentes; outro caminho de provisionamento com falha (**achado A1**) |
| Revogar refresh no logout | FT-98 | Pronto para a sprint (S5) | Não implementado; comportamento atual registrado (seção 3) |
| Limitar tentativas de login | FT-97 | To Do, fora do escopo atual | Não implementado; risco residual (seção 3) |
| Alterar a própria senha | FT-95 | To Do, fora do escopo atual | Não implementado; risco residual (seção 3) |

## 2. Resultados por cenário

### 2.1 Matriz de perfis — Gherkin Cenário 1

| Endpoint | Anônimo | Motorista | Sem perfil | Gestor |
|---|---|---|---|---|
| `GET /api/drivers/` | 401 | 403 | 403 | permitido |
| `POST /api/deliveries/` | 401 | 403 | 403 | permitido |
| `POST /api/deliveries/{id}/assign-driver/` | 401 | 403 | 403 | permitido |
| `GET /api/deliveries/{id}/status-history/` | 401 | 403 | 403 | permitido |
| `POST /api/deliveries/{id}/automatic-routes/` | 401 | 403 | 403 | permitido |
| `GET /api/weather/locations/` e `/forecast/` | 401 | 403 | 403 | permitido |
| `GET /api/deliveries/` e detalhe | 401 | só as próprias | 403 | todas |
| `GET /api/cidades/`, `/api/tipos-carga/` | 401 | permitido | 403 | permitido |
| `POST /api/deliveries/{id}/update-status/` | 401 | só o atribuído | 403 | 403 |

Em toda negativa do Motorista, a contagem de entregas e o motorista atribuído permaneceram iguais e a resposta não trouxe dados de outro usuário. **Passou.**

### 2.2 Operações proibidas

- `PUT`, `PATCH` e `DELETE` em `/api/deliveries/{id}/` para Gestor e Motoristas: 403/404/405, sem alterar status, motorista ou descrição.
- Cadastro com `status=ENTREGUE` e `created_by` de outro usuário: a entrega nasce `PENDENTE` e com o Gestor autenticado como criador.
- Atribuição a Motorista inativo: 400, entrega continua sem motorista.

**Passou.**

### 2.3 Acesso cruzado

- O Motorista A lista apenas a própria entrega; detalhe e `update-status` da entrega de B ou de entrega livre retornam 404, sem histórico gravado.
- Entrega alheia e entrega inexistente têm a mesma resposta, sem revelar existência.
- Após reatribuição, o motorista anterior perde leitura e alteração imediatamente.

**Passou.**

### 2.4 Alteração de entrega conforme status

`PENDENTE → EM_TRANSPORTE → ENTREGUE` é o único caminho. Pulo de etapa, retorno e qualquer transição depois de `ENTREGUE` (incluindo valor inválido ou vazio) retornam 400, e o histórico fica com exatamente dois eventos. **Passou.** Observação sobre reatribuição em A2.

### 2.5 Autenticação e JWT — Gherkin Cenário 2

| Caso | Resultado |
|---|---|
| Cabeçalho vazio, token aleatório, prefixo `Token` | 401 |
| Payload adulterado (role/user_id) com assinatura original | 401 |
| Token com `alg: none` | 401 |
| Refresh token usado como access | 401 |
| Access expirado | 401 |
| Conta desativada com access e refresh ainda válidos | 401 nos dois |
| Claim `role=GESTOR` assinada em token de Motorista | 403 (o perfil vem do banco) |
| Gestor rebaixado a Motorista com token já emitido | 403 na requisição seguinte |

**Passou.**

### 2.6 Exposição de dados em erros e logs

- Login com senha errada e com usuário inexistente devolve o mesmo status e a mesma mensagem (sem enumeração); a senha digitada não aparece na resposta nem nos logs capturados.
- Login correto devolve apenas `id`, `username` e `role` do usuário, sem hash.
- `GET /api/drivers/` expõe somente `id` e `username`.
- Exceção interna com `DEBUG=False`: 500 genérico, sem traceback nem a mensagem interna.
- `/admin/` recusa contas sem `is_staff`.

**Passou.**

## 3. Itens não implementados — comportamento atual e risco residual

Sondagem exploratória executada no mesmo ambiente (não incorporada à suíte, porque descreve ausência de funcionalidade planejada, não regressão):

| Item | Comportamento observado | Risco residual | Encaminhamento |
|---|---|---|---|
| Limite de tentativas (FT-97) | 30 logins errados seguidos: todos 401, nenhum 429; o login correto em seguida funciona | Força bruta contra a homologação pública e o `/admin/` | Fica para R4 conforme backlog; mitigação atual: senhas fortes nas contas demo (depende de A1) |
| Revogação no logout (FT-98) | Não há endpoint de logout/blacklist (404). O mesmo refresh pode ser reutilizado durante 1 dia e não há rotação | Sessão roubada continua renovável até expirar | Reexecutar 2.5 + caso de logout quando a FT-98 for integrada na S5 |
| Alterar a própria senha (FT-95) | Não há endpoint | Troca de senha só por administrador | Sem ação na R3 |

## 4. Achados

### A1 — `seed_homologacao` aceita senha fraca (defeito → [FT-138](https://feneme.atlassian.net/browse/FT-138))

- **Severidade:** Média. **Prioridade sugerida:** Alta (correção pequena, ambiente público).
- O comando que cria `gestor_demo` e `motorista_demo` na partida da homologação (`render.yaml`) chama `set_password` sem `validate_password`. Com `HOMOLOG_GESTOR_PASSWORD=123` a conta foi criada e a senha aceita.
- A FT-96 corrigiu o `create_feneme_user` e previa "avaliar outros caminhos de provisionamento"; este caminho ficou de fora. Não há indício de que a senha atual da homologação seja fraca; o defeito é a falta da barreira.
- O mesmo vale para `seed_e2e_users`, que só roda com `DEBUG=True` ou `E2E_ALLOW_SEED=1` (risco baixo).
- **Correção sugerida:** chamar `validate_password(password, user=user)` antes de `set_password` e falhar a partida com mensagem clara, mais teste de regressão.
- **Decisão (PO, 15/12/2026):** corrigir na Sprint 5. Correção na branch `fix/ft-138-seed-politica-senhas`.

### A2 — Gestor reatribui entrega `EM_TRANSPORTE` ou `ENTREGUE` (decisão de produto → [FT-139](https://feneme.atlassian.net/browse/FT-139))

- `POST /assign-driver/` não verifica o status: uma entrega já `ENTREGUE` passou para outro Motorista (HTTP 200). O histórico de status mantém quem alterou cada etapa, mas a entrega concluída passa a aparecer para quem não a fez e some para quem fez.
- O README documentava "atribuição e reatribuição" sem restringir por status.
- **Decisão (PO, 15/12/2026):** bloquear a reatribuição **somente** em `ENTREGUE`, na Sprint 5. Em `PENDENTE` e `EM_TRANSPORTE` continua permitida, porque trocar o motorista durante a viagem é uma situação operacional real e o histórico de status mantém quem registrou cada etapa. Correção na branch `fix/ft-139-bloquear-reatribuicao-entregue`.

### A3 — Claim `role` de usuário sem perfil sai como `MOTORISTA` (observação, baixa)

`FenemeTokenObtainPairSerializer` usa `MOTORISTA` como valor padrão quando não há perfil. A API não é afetada (permissões consultam o banco e negam, seção 2.1), mas o frontend pode exibir menus de Motorista para essa conta. Sem ação obrigatória na R3.

## 5. Conclusão

Os controles de autorização, acesso cruzado, transição de status, JWT e não exposição de dados implementados até a R3 **não regrediram**. Os achados A1 e A2 viraram FT-138 e FT-139, ambos com decisão de corrigir na Sprint 5. Três controles planejados continuam ausentes (FT-95, FT-97, FT-98) e ficam registrados como risco residual. A verificação das correções pelo QA e a reexecução após a FT-98 completam o Gherkin Cenário 3.

## 6. Como reproduzir

```bash
cd backend
export DB_NAME=feneme DB_USER=feneme DB_PASSWORD=<senha local> DB_HOST=localhost DB_PORT=5432
python manage.py test config.test_regressao_seguranca_ft99 -v 2
python manage.py test
```
