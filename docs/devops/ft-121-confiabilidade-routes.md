# FT-121 — Isolamento de falhas e cota da Google Routes API

Driver de confiabilidade vinculado à [FT-121](https://feneme.atlassian.net/browse/FT-121), US-17 (FT-118), R10 (FT-116) e CT-40. O Jira contém a identificação DA-CON-LE-02 no título e DA-CON-JP-02 no corpo; usar FT-121 como referência inequívoca, sem alterar os registros.

## Comportamento

- Cache válido do par origem–destino (menos de 24 h): resposta 200 e nenhuma nova chamada ao Google, inclusive em indisponibilidade.
- Timeout, HTTP 5xx, 429 ou 403 sem cache válido: resposta 503 com o aviso fixo "Não foi possível obter as rotas agora; tente novamente.", nunca 500 por falha do provedor.
- Logs em `feneme.routing` registram apenas código HTTP numérico, orientação fixa de configuração para 401/403 e uma categoria fechada (timeout, quota, forbidden, upstream, network, invalid_response, missing_key, busy, deadline, unavailable), sem corpo, cabeçalhos, chave ou traceback.
- Até 2 s de espera por chamada, orçamento global de 8,5 s na geração, no máximo 8 transportes bloqueados simultaneamente por processo. Não há retentativa automática em falha ou fila ilimitada. A thread daemon pode continuar bloqueada após o retorno; o slot só é liberado ao final. O limite é por processo, não uma cota global do projeto Google (FT-115/116).
- Entregas, atribuição, status e histórico independem do serviço externo.

## Matriz de verificação

| Cenário | Esperado | Evidência automatizada |
| --- | --- | --- |
| Timeout, 500, 429, 403 sem cache | 503, até 10 s, mensagem e logs sem chave | test_required_failures_no_cache_and_other_flows_remain_available (4 subcasos) |
| Cache válido e expirado | 200 sem transporte; após expiração, 503 em falha | test_valid_cache_serves_during_outage_expired_cache_is_not_used |
| Transporte bloqueado | Retorno dentro do prazo reduzido mesmo sem término do transporte | test_blocked_transport_cannot_hold_request_past_timeout |
| JSON inválido e falha de rede | 503 sanitizado | test_invalid_response_and_network_failures |
| Chave ausente | 503 sem transporte | test_missing_key_does_not_make_external_request |
| Falha no ponto de passagem | 503 sem cache incompleto | test_failure_on_additional_waypoint_is_isolated |
| Corpo HTTP truncado | 503 sanitizado, sem cache de erro | test_truncated_response_is_sanitized |
| Leitura do corpo bloqueada | Retorno antes do fim da leitura, sem expor corpo parcial | test_blocked_body_read_cannot_hold_request_past_timeout |
| Saturação do limite de transportes | 503 imediato sem nova chamada | test_saturated_transport_rejects_without_waiting |

## Execução e evidências

```sh
cd backend
python manage.py test routing.test_reliability --verbosity 2
python manage.py test
```

Os testes substituem o transporte HTTP, não o serviço de rotas; exercitam o endpoint DRF, verificam o tempo com relógio monotônico, conteúdo da resposta, logs de aplicação e persistência/consulta de status. Chave fictícia e respostas sintéticas, sem chamadas reais ao Google. A meta é 4/4 falhas obrigatórias sem 500, cada uma em até 10 s, e 0 ocorrência da chave em resposta ou logs capturados. Os testes falham se essas condições não forem atendidas.

**Resultado:** a preencher com execução do CI/QA; não constitui aceite nem evidência de latência real em homologação. O limite de rede não garante tempo total sob sobrecarga de CPU, banco, servidor ou proxy; confirmar em ambiente de homologação com a configuração FT-115. Não provocar falhas reais de faturamento ou cota.

## Correção da integração — 09/12/2026

A PR #69 foi integrada à branch da FT-118 após a PR #68 já ter entrado na main. Esta correção restaura a implementação e os testes da FT-121 sobre a main, preservando os diagnósticos da FT-128 e a regressão da FT-33. Aprovação ou merge da #69 em uma branch intermediária não comprovam que seu código estava na main. A validação desta correção deve ser vinculada ao novo PR e ao SHA testado.
