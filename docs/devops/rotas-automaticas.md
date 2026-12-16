# US-17 (FT-118) — rotas automáticas

## Configuração e execução

- Configure `GOOGLE_MAPS_API_KEY` com a **chave do servidor**, restrita exclusivamente à Routes API, no `.env` da raiz ou ambiente do Render (FT-115). Nunca coloque nela a chave da Maps JavaScript API, restrita a sites como localhost. Não envie a chave do servidor ao frontend, CI, Git ou logs.
- Para o mapa (FT-120), a variável prevista no projeto é `VITE_GOOGLE_MAPS_JS_KEY`, com a chave distinta do navegador, restrita à Maps JavaScript API e aos sites autorizados. `GOOGLE_MAPS_JS_KEY` é o nome usado pelos scripts de spike; não substitui a variável do backend.

### Diagnóstico de configuração (FT-128)

Se o Gestor receber “Não foi possível obter as rotas agora; tente novamente.” em uma consulta sem cache válido, confira o terminal do backend ou os logs do Render. Um aviso `Google Routes API: HTTP 403` (ou 401) indica recusa de acesso; não prova sozinho que a chave é do navegador. Confira se a Routes API está ativa, se `GOOGLE_MAPS_API_KEY` contém a chave do servidor e se suas restrições permitem a chamada do backend. Não copie o valor da chave para logs ou tickets. Corrija o `.env` e reinicie o backend. O log contém apenas o código HTTP e, para 401/403, orientação fixa; não registra mensagem, URL, corpo ou cabeçalhos do Google. O Gestor continua recebendo HTTP 503 com a mensagem genérica.

### Demais passos e regras
- Execute `python manage.py migrate` para criar o cache persistente, compartilhado entre processos do backend.
- Ajustes do PO em `config/settings.py`, dicionário `ROUTE_RULES`: 50 km; fatores 1,5 até 300 km e 1,3 acima; amostra/raio de 1 km, sobreposição máxima 60%; desvio 1,4; até três chamadas extras; até três rotas; TTL 24 h.
- A ação `POST /api/deliveries/{id}/automatic-routes/` usa JWT de Gestor e cidades oficiais da entrega. Retorna `routes` (id, distance_km, duration_minutes, description, encoded_polyline), `notice`, `cached`. O id é ordinal no resultado, não uma rota persistente. FT-120 usa a polilinha; FT-122 deverá definir persistência de escolha. Entrega antiga sem cidades reconhecidas: 400. Motorista: 403. Sem autenticação: 401. Indisponibilidade: 503 com mensagem fixa, sem corpo do provedor.
- A seleção é determinística: a rota padrão curta é exibida sozinha; no fluxo normal a mais rápida é primeira e as demais são escolhidas por menor sobreposição. A sobreposição usa amostras interpoladas, em ambos os sentidos (máximo), com raio de 1 km. Empates são resolvidos por duração, distância, polilinha e descrição; igualdade aos limites é permitida. A geometria é aproximada; não mede condições térmicas.
- RN-04 consulta cidades oficiais dentro do limite de desvio, alternando lados, e para quando há três rotas válidas ou três chamadas adicionais. Quando não há três rotas válidas, mostra as que existem, sem inventar alternativas.
- Cache por par ordenado de cidades/coordenadas/configuração: válido por menos de 24 horas; não reutiliza cache expirado. Consultas sequenciais válidas não chamam o provedor. Não há garantia de chamada única em requisições simultâneas. Verificar as condições de armazenamento/uso do provedor antes de uso em produção.
- Falhas externas têm resposta sanitizada; a FT-121 limita a espera pelo transporte a 2 s por chamada, inclusive DNS ou leitura bloqueada, com orçamento global de 8,5 s na geração e até 8 operações de transporte simultâneas por processo. Categorias fechadas de falha e códigos HTTP sanitizados preservam o diagnóstico da FT-128, sem chave, corpo ou traceback. Resposta truncada também produz indisponibilidade controlada. Banco, CPU e proxy continuam fora da garantia de tempo do transporte; conferir a latência total em homologação. Sem cache válido, falha em chamada adicional também gera aviso de indisponibilidade. Ver [matriz da FT-121](ft-121-confiabilidade-routes.md).
- A ação não altera o status nem o histórico da entrega. Após a FT-120, a FT-119 retirou o cadastro/comparação manuais da interface e da API. `RouteAlternative` e seus registros foram mantidos no banco apenas como histórico arquivado; a administração permite consulta dos registros, sem reativar o fluxo de escrita.

## Testes

```sh
cd backend
python manage.py test routing
python manage.py test
```

Os testes substituem o cliente Google por mocks; não utilizam chave nem rede. As respostas brutas dos spikes não estão versionadas (ver docs/produto/spikes-rotas-google.md); fixtures desta PR são sintéticas, no formato do contrato da API, para comprovar regras e integração sem atribuir a elas medições reais. Solicitar fixtures originais sanitizadas ao responsável pelo spike e realizar validação manual com chave restrita da FT-115. O limite de tempo real e a aprovação QA/PO permanecem pendentes.

## US-18 (FT-120) — rotas no mapa

- Ao clicar em **Gerar rotas**, o painel desenha as rotas no mapa do Google (Maps JavaScript API, carregada no navegador por `frontend/src/maps.ts`) a partir da `encoded_polyline` devolvida pela US-17. Nenhuma chamada nova ao backend ou à Routes API é feita para desenhar o mapa.
- Cada rota tem uma cor (azul, âmbar e roxo, com contraste ≥ 4,5:1 para o número em branco) e o **número da rota** no traçado e na lista; os marcadores **A** (origem) e **B** (destino) ficam nas pontas. A informação não depende só da cor (FT-101).
- Passar o mouse ou focar uma rota (na lista ou no traçado) destaca-a no mapa; clicar fixa o destaque (`aria-pressed`). As demais ficam esmaecidas. Destacar **não** registra escolha de rota (isso é da FT-122/FT-57).
- Os avisos de RN-01 (trajeto curto) e RN-06 (rotas insuficientes) vêm do campo `notice` e continuam exibidos acima do mapa.
- **Mapa indisponível:** sem `VITE_GOOGLE_MAPS_JS_KEY` no build, falha de rede ao carregar o script, recusa da chave pelo Google (`gm_authFailure`) ou tempo esgotado (15 s) → aviso "Mapa indisponível no momento" e a lista continua com km, minutos e rodovias.
- **Chave do navegador:** `VITE_GOOGLE_MAPS_JS_KEY` em `frontend/.env` (desenvolvimento) e na variável de mesmo nome do serviço no Render (lida no build). Como toda chave da Maps JavaScript API fica visível no navegador, a restrição por site da FT-115 é obrigatória. Cada abertura do mapa conta como um carregamento da Maps JavaScript API; o mapa é criado uma vez por geração de rotas.

### Testes do mapa

`frontend/cypress/e2e/mapa-rotas.feature` (`npm run e2e:map`, tag `@US-18`) cobre os três cenários da FT-120 e os avisos de RN-01/RN-06. O endpoint de rotas e o script do Google são simulados com `cy.intercept`; um mapa falso registra polilinhas e marcadores em `window.__fenemeFakeMaps`. O build usado nos testes precisa de `VITE_GOOGLE_MAPS_JS_KEY` com **qualquer valor** (no CI: `ci-mapa-simulado`) para o mapa ser montado; nenhuma chave real é usada e o Google não é chamado.
