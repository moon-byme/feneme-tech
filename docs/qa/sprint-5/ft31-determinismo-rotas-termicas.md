# FT-31 — determinismo de rotas e comparação térmica

| Campo | Valor |
|---|---|
| Driver | [FT-31](https://feneme.atlassian.net/browse/FT-31), DA-CON-LZ-01 |
| Base | `feature/ft-137-pr-93-followup` em `de83abf` |
| Referências | FT-118, FT-57, [FT-63](r04-ft63-regras-rn01-rn10.md), [FT-79](q11-ft79-consistencia-termica.md), FT-137 |
| Ambiente | Windows, Python 3.14.5, pytest 9.2.0; regressão com SQLite em memória |
| Resultado FT-31 | 32/32 casos passaram; cada caso executa duas vezes, compara os resultados e verifica os valores esperados |
| Regressão relacionada | 25 testes Django passaram; R04 36/36 e Q-11 20/20 |

## Rastreabilidade e resultados

| Regra | Entradas | Esperado e obtido em ambas as execuções | Teste |
|---|---|---|---|
| RN-01 | 49 / 50 / 51 km | curta / não curta / não curta | `test_rn01_limite_duas_execucoes` |
| RN-02 | fatores 1,49 / 1,50 / 1,51 | manter / manter / descartar alternativa | `test_rn02_limite_duas_execucoes` |
| RN-03 | sobreposição 59 / 60 / 61% | manter / manter / descartar alternativa | `test_rn03_limite_duas_execucoes` |
| RN-10 | exposições 1,10 e 1,59 / 1,60 / 1,61; segunda rota mais rápida | rota 2 / rota 1 / rota 1 | `test_rn10_empate_decimal_duas_execucoes` |
| RN-08 a RN-10, comparação | 20 séries simuladas, limites, lacunas, empate e horizonte | indicadores e destaques especificados em `CASOS`, todos corretos | `test_series_termicas_duas_execucoes` C01–C20; detalhes de entradas e valores na [FT-79](q11-ft79-consistencia-termica.md) e no teste reutilizado |
| RN-01 a RN-10 | 36 casos incluindo seleção, geometria, cache, amostragem, horários e destaque | 36/36 corretos | `routing.test_r04_regras_rn01_rn10`; entradas e esperados na [FT-63](r04-ft63-regras-rn01-rn10.md) |

Os 20 casos térmicos reutilizam séries simuladas e oráculos calculados na FT-79, incluindo resultados completos de indicadores e destaque; os resultados das duas execuções são comparados integralmente. RN-01, RN-02, RN-03 e RN-10 têm casos de fronteira adicionais. A suíte R04 cobre as demais regras, mas seus 36 casos não foram individualmente repetidos pelo novo pytest. A integração usa interpolação linear e integração trapezoidal, com arredondamentos de 0,1 °C/min e 0,01 °C·h.

`choose`, `is_short_route`, cálculo térmico e destaque recebem entradas explícitas e não alteram as listas usadas nos testes. O serviço de geração e a integração com API/cache/relógio não são funções puras; parâmetros de seleção e térmicos usados pelo serviço estão em `ROUTE_RULES` e `THERMAL_RULES`. O limiar de empate agora compara os valores decimais exibidos, evitando classificação incorreta de diferença exatamente 0,50 por erro binário.

## Execução e limitações

Instalar dependências de `backend/requirements-test.txt`; a partir da raiz, com `backend` no PYTHONPATH, executar `python -m pytest backend/qa_ft31_determinismo.py -v`. Saída real: [pytest.txt](ft31/pytest.txt). Regressão: `python manage.py test routing.test_r04_regras_rn01_rn10 routing.test_q11_consistencia_termica routing.test_ft57_thermal routing.tests --noinput`; [saída real](ft31/regressao.txt). Para esta execução foi usado módulo temporário de settings com banco SQLite em memória; PostgreSQL não respondeu. A primeira tentativa com SQLite falhou por ausência local de WhiteNoise, dependência já declarada, e passou após instalá-la.

As respostas JSON brutas dos spikes não estão versionadas por risco de conter chave; foram usados os cenários sintéticos da FT-63 baseados nos mesmos pares de cidades. A fixture JSON da FT-79 contém respostas para interface e não é uma resposta bruta dos spikes. Portanto, a exigência literal de usar JSON dos spikes não foi demonstrada. A validação local não substitui CI, revisão de QA e aceite necessários ao fechamento.

## Reteste na v3.0.0

Realizado em 22/12/2026, após a integração pela [PR #111](https://github.com/moon-byme/feneme-tech/pull/111), no commit `d2fe999` (tag [v3.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v3.0.0)), que inclui também as PRs #113 e #114. Ambiente: Linux, Python 3.13 e PostgreSQL 16.

| Verificação | Resultado | Evidência |
|---|---|---|
| Determinismo, `qa_ft31_determinismo.py` | 32/32 | [Saída](ft31/reteste-v3.txt) |
| Regressão de rotas, `manage.py test routing` | 44/44, com R04 36/36 e Q-11 20/20 | [Saída](ft31/reteste-v3.txt) |
| Limite de empate, diferenças de 0,49, 0,50 e 0,51 °C·h | 30.003 pares, nenhum erro | [Saída](ft31/reteste-v3.txt) e [script](ft31/reteste_limite_v3.py) |
| Versão implantada na homologação | `/api/health/` respondeu `d2fe999`, o mesmo commit testado | [Deploy do CI 931](https://github.com/moon-byme/feneme-tech/actions/runs/51195377159/job/158129729807) |

Com diferença de exatamente 0,50 °C·h, a versão anterior à PR #111 indicava a rota errada em 94 dos 10.001 pares, como 0,07 e 0,57. A v3.0.0 acertou todos.

Limitações:

- O par 1,10 e 1,60 usado em `test_rn10_empate_decimal_duas_execucoes` passa também na versão anterior à correção. Ele não detectaria a volta do defeito. Recomenda-se incluir o par 0,07 e 0,57 na suíte.
- O reteste executou o código implantado fora do Render. O limite não foi retestado pela interface da homologação, porque a previsão real não permite fixar uma diferença de exatamente 0,50 °C·h.
