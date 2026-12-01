# US-17 (FT-118) — rotas automáticas

## Configuração e execução

- Configure a chave **Routes API** somente no backend, via `GOOGLE_MAPS_API_KEY` no ambiente local ou Render, de acordo com FT-115. Não envie a chave ao frontend, CI, Git ou logs.
- Execute `python manage.py migrate` para criar o cache persistente, compartilhado entre processos do backend.
- Ajustes do PO em `config/settings.py`, dicionário `ROUTE_RULES`: 50 km; fatores 1,5 até 300 km e 1,3 acima; amostra/raio de 1 km, sobreposição máxima 60%; desvio 1,4; até três chamadas extras; até três rotas; TTL 24 h.
- A ação `POST /api/deliveries/{id}/automatic-routes/` usa JWT de Gestor e cidades oficiais da entrega. Retorna `routes` (id, distance_km, duration_minutes, description, encoded_polyline), `notice`, `cached`. O id é ordinal no resultado, não uma rota persistente. FT-120 usa a polilinha; FT-122 deverá definir persistência de escolha. Entrega antiga sem cidades reconhecidas: 400. Motorista: 403. Sem autenticação: 401. Indisponibilidade: 503 com mensagem fixa, sem corpo do provedor.
- A seleção é determinística: a rota padrão curta é exibida sozinha; no fluxo normal a mais rápida é primeira e as demais são escolhidas por menor sobreposição. A sobreposição usa amostras interpoladas, em ambos os sentidos (máximo), com raio de 1 km. Empates são resolvidos por duração, distância, polilinha e descrição; igualdade aos limites é permitida. A geometria é aproximada; não mede condições térmicas.
- RN-04 consulta cidades oficiais dentro do limite de desvio, alternando lados, e para quando há três rotas válidas ou três chamadas adicionais. Quando não há três rotas válidas, mostra as que existem, sem inventar alternativas.
- Cache por par ordenado de cidades/coordenadas/configuração: válido por menos de 24 horas; não reutiliza cache expirado. Consultas sequenciais válidas não chamam o provedor. Não há garantia de chamada única em requisições simultâneas. Verificar as condições de armazenamento/uso do provedor antes de uso em produção.
- FT-121: timeout de socket e espera máxima por chamada (2 s), com até 8 transportes simultâneos por processo e orçamento de 8,5 s para geração/seleção. Uma operação de transporte que permanece bloqueada não retém o chamador; ocupa seu slot até terminar. Falha ou saturação retorna 503 com aviso fixo, sem detalhes do provedor. Cache válido é consultado antes de qualquer transporte; sem cache válido, falha em chamada adicional também gera aviso. Ver [driver de confiabilidade e testes](ft-121-confiabilidade-routes.md). O orçamento não é garantia universal de latência do servidor/banco; a homologação deve medir o tempo de ponta a ponta.
- A ação não altera o status nem o histórico da entrega. O componente de rotas automáticas é adicional: FT-119 retira o fluxo manual e FT-120 adiciona mapa.

## Testes

```sh
cd backend
python manage.py test routing
python manage.py test
```

Os testes substituem o cliente Google por mocks; não utilizam chave nem rede. As respostas brutas dos spikes não estão versionadas (ver docs/produto/spikes-rotas-google.md); fixtures desta PR são sintéticas, no formato do contrato da API, para comprovar regras e integração sem atribuir a elas medições reais. Solicitar fixtures originais sanitizadas ao responsável pelo spike e realizar validação manual com chave restrita da FT-115. O limite de tempo real e a aprovação QA/PO permanecem pendentes.
