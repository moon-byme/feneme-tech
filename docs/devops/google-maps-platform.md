# Google Maps Platform — projeto, chaves, cotas e alertas

> Responsável pela conta: **João Paulo de Araujo** (conta pessoal, projeto `feneme` no Google Cloud). Decisão registrada em [FT-112](https://feneme.atlassian.net/browse/FT-112); tarefa de configuração em [FT-115](https://feneme.atlassian.net/browse/FT-115).

## Passo a passo da configuração (FT-115)

Feito uma vez pelo dono da conta. Guardar os prints indicados em `evidencias/ft-115/`, **sempre com a chave oculta**.

1. *Google Cloud Console* → criar o projeto `feneme` e vincular a conta de faturamento (a Routes API exige faturamento; conferir o SKU e a franquia vigente antes do uso).
2. *APIs & Services → Library* → ativar **Routes API** e **Maps JavaScript API**.
3. *APIs & Services → Credentials → Create credentials → API key* → nomear `feneme-routes-backend` → *API restrictions*: só **Routes API**. Repetir para `feneme-maps-frontend` → só **Maps JavaScript API** → *Application restrictions*: **Websites** com `http://localhost:*/*` e o domínio da homologação (`https://feneme-homologacao.onrender.com/*`). Print: lista de chaves com as restrições.
4. *APIs & Services → Routes API → Quotas* → conferir a cota diária de **100 requisições/dia** documentada no comentário 10284 da FT-115; não aumentar para o exemplo antigo de 300. Print da cota.
5. *Billing → Budgets & alerts* → orçamento de **US$ 1** com alertas em 50%, 90% e 100%. Print do orçamento.
6. *IAM & Admin → IAM → Grant access* → José e Lethycia com o papel **Viewer**.
7. Colar as chaves só no `.env` local (`GOOGLE_MAPS_API_KEY`, `VITE_GOOGLE_MAPS_JS_KEY`) e, quando a US-17/US-18 forem implantadas, nas variáveis do serviço no Render. O job `Segurança - segredos fora do repositório` do CI falha se uma chave `AIza...` for versionada.

### Registro da configuração

| Item | Situação | Evidência |
| --- | --- | --- |
| Projeto `feneme` e faturamento | projeto documentado; faturamento a conferir | FT-115, comentário 10283; dono da conta confere Billing |
| Routes API e Maps JavaScript API ativas | registradas na FT-115 | comentários 10283/10284, sem nova inspeção do console nesta preparação |
| Chaves restritas por API e por site | restrições documentadas em 25/11 | comentário 10283 da FT-115, com chaves ocultas |
| Cota diária da Routes API (100/dia) | documentada em 25/11 | comentário 10284 da FT-115; conferir no console antes do uso |
| Orçamento de US$ 1 com alertas | a preencher | print |
| Equipe com acesso de leitura | documentado em 25/11 | comentário 10283 da FT-115; integrantes conferem acesso |
| Nenhuma chave no repositório | verificado no CI | job `Segurança - segredos fora do repositório` |

## APIs usadas

| API | Uso no Feneme | Onde é chamada |
| --- | --- | --- |
| Routes API | Rotas, distâncias, tempos e polilinhas (US-17) | Somente no backend |
| Maps JavaScript API | Desenho das rotas no mapa (US-18) | No navegador |

A previsão de temperatura continua na Open-Meteo, que não exige chave.

## Chaves

| Chave | Restrição de API | Restrição de aplicação | Variável |
| --- | --- | --- | --- |
| `feneme-routes-backend` | Só Routes API | Desenvolvimento: nenhuma; homologação: IP do servidor | `GOOGLE_MAPS_API_KEY` |
| `feneme-maps-frontend` | Só Maps JavaScript API | Sites: `http://localhost:*/*` e o domínio de homologação | `VITE_GOOGLE_MAPS_JS_KEY` |

Regras:

- As chaves ficam no `.env` local (já ignorado pelo Git) e nos *secrets* da homologação. **Nunca** no repositório, em prints, em mensagens ou em arquivos gerados que sejam versionados.
- Cada integrante usa a própria chave de desenvolvimento, restrita da mesma forma, para poder revogá-la sem afetar os outros.
- FT-128: `GOOGLE_MAPS_API_KEY` é exclusivamente a chave do servidor (Routes API); `VITE_GOOGLE_MAPS_JS_KEY` é a variável prevista para a chave do navegador (Maps JavaScript API). Não trocar os valores. Os scripts de spike usam `GOOGLE_MAPS_JS_KEY` para a chave do navegador, não para o backend. Em caso de HTTP 401/403, consulte o [diagnóstico sanitizado](rotas-automaticas.md#diagnóstico-de-configuração-ft-128).
- A chave do mapa fica visível no navegador por natureza; por isso a restrição por domínio é obrigatória.

## CI

O GitHub Actions **não recebe chave**. Testes de rotas, mapa e comparação térmica usam *mocks* com as respostas JSON gravadas nos spikes. Nenhum teste automatizado pode chamar as APIs reais.

## Custos, cotas e alertas

- Antes de usar, conferir os SKUs, a franquia vigente e o uso mensal no projeto. Uma cota diária não comprova gratuidade de todo o uso do mês.
- **Alerta de orçamento:** US$ 1 em *Billing → Budgets & alerts*, com alertas de 50%, 90% e 100% e destinatários conferidos. A evidência desse orçamento continua pendente na FT-115; alertas não encerram automaticamente o consumo.
- **Cota diária:** limite por API em *APIs & Services → [API] → Quotas*. A FT-115 documenta 100 requisições/dia na Routes API. A cota limita consumo da API correspondente, mas não garante custo total zero; o tratamento de indisponibilidade depende da FT-121.
- **Cache de rotas** por par origem–destino por 24 h (RN-07) reduz o número de chamadas.
- Conferir o painel de faturamento após a primeira semana de uso real.

Referências oficiais: [orçamentos e alertas](https://docs.cloud.google.com/billing/docs/how-to/budgets) e [gestão de custos de Maps](https://developers.google.com/maps/billing-and-pricing/manage-costs). A atualização de 30/11 reconciliou a documentação com os comentários da FT-115; não declara acesso ao console Google nesta preparação.

## Acesso da equipe

José e Lethycia entram no projeto com papel de leitura, para acompanhar uso, cotas e alertas.

## Se uma chave vazar

1. Revogar a chave em *APIs & Services → Credentials*.
2. Criar outra com as mesmas restrições e atualizar `.env`/*secrets*.
3. Registrar o ocorrido em [FT-103](https://feneme.atlassian.net/browse/FT-103).

## Contingência

Se a conta ou a API ficarem indisponíveis, o sistema usa o cache de rotas (RN-07) quando houver e mostra aviso quando não houver; os demais fluxos continuam funcionando ([DA-CON-JP-02, FT-121](https://feneme.atlassian.net/browse/FT-121); risco [R10, FT-116](https://feneme.atlassian.net/browse/FT-116)).

## Configuração validada para a conferência do PO — 10/12/2026

A [validação local de rotas e mapa](../sprints/sprint-4/roteiro-validacao-mapa-real.md) registrou sucesso com Google real em desktop, seleção de rota e cache. A PO confirmou o funcionamento da homologação após a autorização do domínio por João.

No desenvolvimento, a chave do servidor fica em GOOGLE_MAPS_API_KEY no .env da raiz; a chave do navegador fica em VITE_GOOGLE_MAPS_JS_KEY no frontend/.env ou no ambiente do build. No Render, o campo VALUE contém somente o valor da chave. O frontend deve ser reconstruído após alterar sua chave, e o backend reiniciado após alterar a chave do servidor. Cada endereço/porta usado pelo navegador deve constar das restrições correspondentes. As configurações locais permanecem ignoradas pelo Git.
