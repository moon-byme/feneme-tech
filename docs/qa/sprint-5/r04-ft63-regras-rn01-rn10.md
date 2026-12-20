# FT-63 — R04: Validar regras de seleção de rotas e do cálculo térmico (RN-01 a RN-10)

| Campo | Valor |
|---|---|
| Issue | [FT-63](https://feneme.atlassian.net/browse/FT-63) — épico FT-6 Gestão de Riscos |
| Risco | R04 — Confiabilidade, índice 16 (P2/S4), estratégia Evitar |
| Rastreabilidade | Driver FT-31 (DA-CON-LZ-01); US-17 FT-118, US-09 FT-57, US-20 FT-123; plano FT-8 |
| Sprint / Release | FT Sprint 5 / Release 3 |
| Execução | 20/12/2026, QA (João Paulo) |
| Base testada | `main` @ `71c2181` (após as PRs #92 e #97) |
| Ambiente | Local: Python 3.13, PostgreSQL 16, dependências de `backend/requirements.txt` |
| Suíte nova | `backend/routing/test_r04_regras_rn01_rn10.py` (36 casos parametrizados) |
| Medida verificável | 100% dos casos parametrizados (mínimo de 20) com o resultado esperado |
| **Resultado** | **36/36 casos corretos = 100%** (meta atingida) |

## 1. Como os casos foram montados

- O resultado esperado de cada caso foi definido a partir da regra escrita em [`docs/produto/escopo-r3-r4.md`](../../produto/escopo-r3-r4.md), não a partir do código. Na RN-04, o teste tem um oráculo próprio: calcula o desvio e o lado da reta de cada cidade, sem usar `routing.geometry`.
- As respostas do Google Routes foram simuladas no formato real da API. Usei as coordenadas das cidades dos spikes (Campina Grande, João Pessoa e Recife) e distâncias e durações nos valores-limite de cada regra.
- As temperaturas vêm de séries simuladas. Nenhum caso chama o Google ou a Open-Meteo.
- A maior parte dos casos passa pela API real (`POST /api/deliveries/{id}/automatic-routes/` e `POST /api/deliveries/`). A RN-03, a RN-05 e parte da RN-10 testam diretamente as funções puras `choose` e `highlight_route`, porque assim dá para medir a sobreposição exata (59%, 60% e 61%).

**Desvio em relação ao planejado:** o risco previa usar "as respostas reais gravadas nos spikes". Essas respostas não estão versionadas: o `.gitignore` as exclui porque podem conter dados da chave. Por isso, reproduzi os resultados do spike 2 com polilinhas sintéticas sobre os mesmos pares de cidades (casos `rn03_spike_*`).

## 2. Casos e resultados

| Regra | Caso | Esperado | Resultado |
|---|---|---|---|
| RN-01 | Rota padrão de 49 km | 1 rota + aviso "Trajeto curto" | OK |
| RN-01 | 50 km (limite: só abaixo de 50 é curto) | 3 rotas, sem aviso | OK |
| RN-01 | 51 km | 3 rotas, sem aviso | OK |
| RN-01 | Rota padrão do Google (49 km) vem depois de outra de 60 km | Vale a padrão: 1 rota + aviso | OK |
| RN-02 | Alternativa 1,49× a mais rápida (≤ 300 km) | Mantida | OK |
| RN-02 | Alternativa 1,50× (limite inclusivo) | Mantida | OK |
| RN-02 | Alternativa 1,51× (≤ 300 km) | Descartada | OK |
| RN-02 | Mais rápida com exatamente 300 km e alternativa 1,45× | Usa 1,5× → mantida | OK |
| RN-02 | Mais rápida com 301 km e alternativa 1,29× | Usa 1,3× → mantida | OK |
| RN-02 | Mais rápida com 301 km e alternativa 1,31× | Descartada | OK |
| RN-03 | Sobreposição de 59% | Mantida | OK |
| RN-03 | Sobreposição de 60% (limite ≤ 60%) | Mantida | OK |
| RN-03 | Sobreposição de 61% | Descartada | OK |
| RN-03 | Spike 2, CG → João Pessoa: alternativas repetem a BR-230 (70% e 100%) | 1 rota + aviso RN-06 | OK |
| RN-03 | Spike 2, CG → Recife: 3 traçados distintos | 3 rotas, sem aviso | OK |
| RN-04 | CG → Petrolina com 1 rota direta | 3 chamadas extras pelas cidades esperadas, alternando os lados | OK |
| RN-04 | CG → Recife com 1 rota direta | Nenhuma cidade com desvio ≤ 1,4× → 0 chamadas extras | OK |
| RN-04 | 3 rotas diretas | Nenhuma chamada extra | OK |
| RN-05 | Candidatas F (mais rápida), Z (cópia de F), Y (30%), X (0%) | Seleção F, X, Y | OK |
| RN-05 | Mesmas candidatas em ordem invertida | Mesma seleção | OK |
| RN-05 | Mesma resposta com e sem dados térmicos | Mesmas rotas e ordem; a mais fria só recebe o selo | OK |
| RN-06 | 2 rotas distintas | Aviso "apenas 2 rotas" | OK |
| RN-06 | 1 rota | Aviso "apenas 1 rota" | OK |
| RN-07 | 2ª entrega do mesmo par, saída 10 h depois | Cache usado (1 chamada ao Google), mesmas rotas, média térmica recalculada (+10 °C) | OK |
| RN-07 | Cache com 23h59 | Usado | OK |
| RN-07 | Cache com 24h | Expirado → nova chamada | OK |
| RN-08 | Rota de 25 km | Pontos a 0, 10, 20 e 25 km (frações 0; 0,4; 0,8; 1) | OK |
| RN-08 | Rota de 1.000 km | 60 pontos, passo uniforme, origem e destino incluídos | OK |
| RN-09 | Saída em agora + 59 min | Rejeitada ("pelo menos 1 hora") | OK |
| RN-09 | Saída em agora + 1 h | Aceita | OK |
| RN-09 | Saída em agora + 120 h | Aceita | OK |
| RN-09 | Saída em agora + 120 h 01 min | Rejeitada ("no máximo 5 dias") | OK |
| RN-10 | Exposições 3,0 / 0,25 / 4,0 °C·h | Destaque na rota 2 | OK |
| RN-10 | Empate: 2,0 e 1,8 °C·h (diferença < 0,5) | Destaque na mais rápida (rota 1) | OK |
| RN-10 | Nenhuma rota acima do limite | Destaque na menor média (rota 2) | OK |
| RN-10 | Previsão ausente em 1 das 3 rotas (via API) | 3 rotas mantidas, sem destaque, aviso de comparação incompleta | OK |

**Total: 36/36 = 100%.** Medida: (36 / 36) × 100 = 100%. Meta: 100% com no mínimo 20 casos. **Atingida.**

A RN-09 também prevê a chegada dentro dos 7 dias de previsão horária. Isso foi coberto no Q-11 (FT-79, caso C17: previsão que não cobre a chegada não gera indicador nem destaque).

## 3. Controles da própria medição

- **Primeira execução: 34/36.** As duas falhas eram erros meus na montagem dos casos, não do sistema:
  1. Na RN-04, eu esperava ao menos 1 chamada extra para CG → Recife. Pela regra, nenhuma cidade da lista tem desvio ≤ 1,4× nesse par (Caruaru dá 1,66× e João Pessoa 1,52×), então 0 chamadas está correto. Ajustei o caso e acrescentei CG → Petrolina, que tem cidades elegíveis.
  2. Na RN-05, o caso comparava as rotas com e sem o campo `thermal`. Corrigi a comparação para ignorar esse campo dos dois lados.
- **Teste de mutação:** alterei um parâmetro de cada vez em `ROUTE_RULES` e conferi se os casos detectam a mudança. Depois restaurei os valores.

  | Alteração | Casos que falharam |
  |---|---|
  | `short_km` 50 → 49 | 2 casos da RN-01 |
  | `duration_factor` 1,5 → 1,52 | RN-02 1,51× |
  | `cache_hours` 24 → 25 | RN-07 cache de 24 h |
  | `max_detour` 1,4 → 1,7 | RN-04 CG → Recife |

- **Suíte completa do backend:** 276 testes, 0 falhas.

## 4. Desvios e observações

1. As respostas brutas dos spikes não estão no repositório (seção 1). Os cenários do spike 2 foram reproduzidos com geometria sintética. A sobreposição do CG → João Pessoa ficou em 70% e 100% (no spike, 77% a 88%), com o mesmo efeito: alternativas descartadas.
2. A confirmação dos parâmetros pelo PO da R3, prevista no tratamento, foi dada por delegação (o PO delegou as aprovações ao QA em 09/12/2026). Os valores conferidos são os de `ROUTE_RULES` em `backend/config/settings.py`, iguais aos da tabela RN-01 a RN-10.
3. Nenhum defeito do sistema foi encontrado.

## 5. Risco residual (para a FT-8)

| | Probabilidade (P) | Severidade (S) | Índice (6 − P) × S |
|---|---|---|---|
| Antes | 2 (provável) | 4 | 16 |
| Residual proposto | 4 (improvável) | 4 | **8** |

Justificativa: as dez regras têm casos executados, inclusive nos valores-limite. Os casos detectam alterações de parâmetro, e as regras estão isoladas em funções puras com os parâmetros em `settings`. A severidade não muda, porque um destaque errado ainda levaria o Gestor a decidir com informação errada. Para manter a probabilidade baixa, a suíte precisa continuar rodando no CI a cada PR (ela já roda com `python manage.py test`).

Pendência: lançar o residual na planilha de Análise de Riscos (aba do R04).
