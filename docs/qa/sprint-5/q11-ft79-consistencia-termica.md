# FT-79 — Q-11: Consistência e transparência da comparação térmica

| Campo | Valor |
|---|---|
| Issue | [FT-79](https://feneme.atlassian.net/browse/FT-79) — épico FT-7 Gestão da Qualidade |
| Rastreabilidade | Drivers FT-31 e FT-35, riscos FT-63 e FT-66, US-09 FT-57 |
| Sprint / Release | FT Sprint 5 / Release 3 |
| Execução | 20/12/2026, QA (João Paulo) |
| Base testada | `main` @ `7cbd38b` (após o merge da PR #92) |
| Ambiente | Local: Python 3.13, PostgreSQL 16, Node 22, Google Chrome (Playwright) |
| Métrica | % de casos parametrizados com indicadores, destaque e explicação corretos |
| Meta | 100% de 20 casos |
| **Resultado** | **20/20 casos corretos = 100%** (meta atingida) |

## 1. Universo de medição

20 casos com séries de temperatura simuladas (sem Google nem Open-Meteo). Em cada rota a temperatura varia linearmente no tempo durante o trajeto, então os valores esperados foram calculados à mão, sem usar o código de produção:

- máxima = maior temperatura do trajeto;
- média = (temperatura inicial + final) / 2;
- minutos acima do limite = parte da duração com temperatura **maior** que o limite (limite inclusivo);
- grau-hora = área acima do limite, em °C·h.

Um caso só conta como correto se **todos** os itens conferirem: os quatro indicadores de cada rota, a rota destacada e o que a tela mostra (limite, fonte, aviso de transparência, aviso de comparação e motivo do destaque).

| Caso | Situação | Destaque esperado |
|---|---|---|
| C01 | Rota única, tudo abaixo do limite | 1 |
| C02 | 3 rotas dentro do limite: vence a menor média (limite inclusivo na R3) | 2 |
| C03 | Dentro do limite com média empatada: vence a mais rápida | 2 |
| C04 | Empate em média e duração: vence o menor id | 1 |
| C05 | Temperatura constante acima do limite | 2 |
| C06 | Cruzamento ascendente do limite | 1 |
| C07 | Cruzamento descendente do limite | 1 |
| C08 | Empate técnico (diferença de 0,2 °C·h): vence a mais rápida | 1 |
| C09 | Diferença de exatamente 0,5 °C·h não é empate | 2 |
| C10 | Diferença de 0,49 °C·h é empate: vence a mais rápida | 1 |
| C11 | Uma rota sem exposição contra outra exposta | 1 |
| C12 | 3 rotas: exposição total, cruzamento e início exatamente no limite | 2 |
| C13 | Outro tipo de carga (limite 30 °C) | 2 |
| C14 | Limite com casa decimal (23,5 °C) | 2 |
| C15 | Saída fora da hora cheia (11h30) | 1 |
| C16 | Previsão ausente (lacuna) em uma rota | nenhum + aviso |
| C17 | Previsão não cobre a chegada em uma rota | nenhum + aviso |
| C18 | Open-Meteo indisponível | nenhum + aviso |
| C19 | Entrega sem tipo de carga | nenhum + aviso de dados faltantes |
| C20 | Entrega sem horário de saída | nenhum + aviso de dados faltantes |

Os valores esperados de cada rota estão em `backend/routing/test_q11_consistencia_termica.py` (lista `CASOS`).

## 2. Execução

### 2.1 Cálculo e API — teste Django

```
python manage.py test routing.test_q11_consistencia_termica -v 2
Q-11: 20/20 casos corretos = 100% (meta 100%)
Ran 2 tests ... OK
```

O teste passa cada caso por `add_thermal_comparison` (o mesmo caminho da API) com a previsão simulada e compara indicadores, destaque, limite, fonte e avisos.

**Controle do próprio teste:** alterei de propósito dois valores esperados (grau-hora da rota 2 do C12 e o destaque do C03). O teste acusou 18/20 e apontou exatamente os dois casos, então ele detecta divergências. Os valores corretos foram restaurados.

A suíte completa do backend também passou: **275 testes, 0 falhas**.

### 2.2 Tela — verificação no navegador

As respostas dos 20 casos foram exportadas para `frontend/cypress/fixtures/q11-casos.json` (`Q11_EXPORT=1`). Com o build do frontend servido pelo Django, para cada caso a tela foi aberta como Gestor e conferido que:

- aparece `Limite da carga: X °C · fonte: Open-Meteo` (ou não aparece, quando faltam dados);
- o aviso "Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga." está visível;
- cada rota mostra máxima, média, minutos acima do limite e grau-hora com os valores do caso;
- só a rota esperada recebe o selo "Menor exposição ao calor" e a recomendação "Escolha a Rota N";
- "Como interpretar" explica o critério (menor grau-hora, empate abaixo de 0,5 grau-hora → mais rápida, todas dentro do limite → menor média);
- sem previsão suficiente, nenhum selo aparece e o aviso de comparação incompleta é exibido.

Resultado: **20/20 = 100%**.

O binário do Cypress não pôde ser baixado no ambiente de execução, então a conferência foi feita pelo script `docs/qa/sprint-5/q11/verificar_tela_q11.py` (Playwright + Chrome), que repete os mesmos passos e verificações do cenário Cucumber novo `frontend/cypress/e2e/q11-consistencia-termica.feature`. Esse cenário (tags `@R3 @Q-11`) fica no repositório para rodar no CI e na regressão da R4.

Capturas: `docs/qa/sprint-5/q11/` (C03, C08, C12, C16, C19).

Este resultado de tela corresponde somente à base registrada acima (`main` @ `7cbd38b`). Ele não confirma a interface da PR #93 nem desta branch de acompanhamento.

## 3. Resultado

| Parte | Casos corretos | % |
|---|---|---|
| Cálculo, destaque e campos da API | 20/20 | 100% |
| Tela (limite, fonte, indicadores, destaque e motivo) | 20/20 | 100% |
| **Q-11 (caso correto = as duas partes)** | **20/20** | **100%** |

**Cálculo:** (20 / 20) × 100 = **100%**. Meta: 100%. **Atingida.**

## 4. Desvios e observações

Nenhum caso falhou. Observações que não reprovam a métrica, mas valem registro:

1. **Espaços faltando no texto "Como interpretar"** (cosmético): na tela aparece "Como interpretar**Máx.**" e "acima do limite.**A** rota" grudados, porque os `<span>` ficam lado a lado sem espaço. Sugestão: tratar como bug de baixa severidade ou ajustar junto com a FT-66.
2. **"fonte: Open-Meteo" ao lado do limite** pode dar a entender que o limite da carga vem da Open-Meteo. A PR #93 (FT-66) separa a fonte do limite da fonte da previsão; quando entrar, o cenário Q-11 deve ser rodado de novo.
3. **A PR #93 troca o critério por "empate técnico"**. Com esse texto, o cenário Q-11 falha na explicação do motivo (não cita 0,5 grau-hora nem a menor média), o que reforça o pedido de ajuste feito na revisão da PR.
4. **Rota sem previsão não tem aviso próprio:** em C16/C17 a rota fica sem indicadores e só o aviso geral explica o motivo. Atende ao critério atual; pode virar melhoria de usabilidade.

As observações 1–3 descrevem a base testada em 20/12. A PR #93 separa fonte do limite e fonte da previsão e altera a explicação da unidade; a tela atual ainda precisa de execução no navegador para encerrar a conferência visual.

## 5. Pendências

- Lançar o resultado na coluna **Resultado R3** do Plano de Qualidade quando a Release 3 fechar (regra combinada em 09/12/2026).
- Repetir a medição na regressão da R4 (frequência definida no Q-11), rodando `@Q-11` no Cypress.

## 6. Acompanhamento da PR #93

Na branch local `feature/ft-137-pr-93-followup`, a suíte Django Q-11 foi executada após a atualização dos 20 casos para conferir também `limit_source_name`, `limit_source_url`, `limit_reference` e `limit_is_derived`. Resultado: **2 testes Django passaram; 20/20 casos do payload correto (100%)**. Os metadados da fonte usados nesses casos são valores simulados para conferir a resposta e o fixture, não uma nova fonte regulatória.

As etapas Cypress e o helper Playwright foram alinhados à interface da PR #93: limite de referência, fonte do limite, fonte da previsão e unidade `°C·h`. O TypeScript das etapas passou no `tsc --noEmit`. A execução Cypress desta branch não chegou aos cenários: o runner encerrou com `Invalid or incompatible cached data (cachedDataRejected)` e `CreateFile: Access denied`. O helper Playwright não pôde ser executado porque `playwright` não está instalado no ambiente local (`ModuleNotFoundError`). Portanto, a apresentação dos 20 casos no navegador permanece sem revalidação nesta branch.

A validação de usabilidade da FT-35 — 5 participantes, com pelo menos 4 explicando corretamente o motivo do destaque em até 60 segundos — também permanece pendente; não há resultado de participantes disponível nas fontes consultadas.
