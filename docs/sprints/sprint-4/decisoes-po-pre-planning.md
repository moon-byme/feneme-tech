# Decisões da PO para preparar a Planning 4

**Registro:** 30/11/2026. **Planning:** 01/12/2026. **Sprint:** 01 a 10/12. **Responsável:** Lethycia, PO/DevOps da R3.

Decisões documentais registradas pela assistente por delegação expressa da PO para resolver suas pendências antes da apresentação. Não registram cerimônia realizada, teste executado, aceite funcional ou aprovação de outra pessoa.

## Objetivo e compromisso

O objetivo preparado pela PO e atualizado no Jira é permitir cadastrar cidades, carga e saída e consultar até três rotas reais e distintas no mapa, com tratamento de falhas e substituição coordenada do cadastro manual. Formalizar com o time na Planning.

Mantidos os 17 itens / 53 SP, responsáveis e estimativas. Capacidade e compromisso já foram confirmados pelo grupo conforme informação da PO. Usar blocos de preparação, implementação/integração e validação/fechamento, sem exigir horas individuais.

## Regras de rotas confirmadas — FT-118

Mantidos os valores da FT-112, com fronteiras explícitas para a especificação de testes:

| Regra | Decisão |
| --- | --- |
| RN-01 | Abaixo de 50 km: uma rota e aviso de trajeto curto. Com exatamente 50 km: fluxo normal. |
| RN-02 | Até 300 km inclusive: duração até 1,5 vezes a mais rápida; acima: até 1,3. Igualdade ao limite aceita. |
| RN-03 | Sobreposição até 60% inclusive, com amostragem a cada 1 km e raio de 1 km. |
| RN-04 | Cidades da lista, alternância de lados, desvio em linha reta até 1,4 inclusive e no máximo três chamadas extras. |
| RN-05 | No máximo três rotas: a mais rápida e alternativas com menor sobreposição. Temperatura não participa da seleção. |
| RN-06 | Mostrar a quantidade real disponível e o aviso correspondente; não inventar alternativas. |
| RN-07 | Cache por par origem–destino por 24 h. Idade abaixo de 24 h pode ser reutilizada; com 24 h ou mais, expira. Previsão térmica continua com tratamento próprio da S5. |

O checkpoint do PO foi marcado na FT-118. A configuração real do Google continua vinculada à FT-115.

## Legado — FT-119

**Diretriz definida: arquivar e preservar dados, vínculos e histórico dos trajetos manuais.** Não apagar esses dados para substituir o fluxo.

José prepara o mecanismo de arquivamento/migração e demonstra no PR que os registros anteriores permanecem recuperáveis. A remoção das telas e dos endpoints de escrita manual deve entrar coordenada com o substituto utilizável FT-118/FT-120. QA confere banco com dados antigos e ausência de intervalo sem fluxo de rotas.

A decisão de produto está registrada na issue. A conferência técnica conjunta da sequência, a implementação e a medição continuam com os executores; não foram marcadas como realizadas.

## Senhas — FT-96

Requisito, três cenários Gherkin, prioridade atual e ausência de dependência de Google foram revisados. Aplicar os validadores Django antes de persistir contas administrativas; senha fraca ou confirmação divergente não cria conta, senha válida cria hash e perfil corretos.

A revisão documental do PO foi marcada. Implementação, entendimento coletivo na Planning, testes, revisão e aceite permanecem nos marcos próprios.

## Regras que atravessam duas sprints — FT-31 / FT-63

Manter os critérios integrais e as estimativas existentes. Na S4, produzir evidência de seleção RN-01 a RN-07. RN-08 a RN-10 dependem da FT-57 na S5, com rastreabilidade em FT-79.

**Não marcar essas issues integralmente Concluídas pela etapa de seleção.** Na Planning, o SM deve tornar explícito que o escopo atual atravessa duas sprints. Se o time decidir separar entregas para permitir conclusão autônoma na S4, precisa registrar o novo limite e revisar as estimativas coletivamente antes do início; isso não foi presumido nesta preparação.

O registro de capacidade de 53 SP permanece. Ele não comprova que todos os critérios de ambos os itens possam ser encerrados até 10/12. Não baixar pontos nem enfraquecer critérios para desenhar uma curva ideal.

## Apoio à preparação de QA — FT-125

A PO conferiu escopo e critérios das histórias; esse checkpoint foi marcado na FT-125. João atualiza a matriz oficial FT-10, valida os dados e registra sua revisão.

Base para casos de fronteira da seleção, sem registrar execução:

| Casos a especificar | Resultado esperado conforme regra |
| --- | --- |
| 49 km; 50 km; 51 km | Curto apenas no primeiro caso |
| Duração 1,49; 1,50; 1,51 em distância até 300 km | Aceita; aceita; descarta |
| Distância 300 km; acima de 300 km | Fator 1,5; fator 1,3 |
| Duração 1,29; 1,30; 1,31 acima de 300 km | Aceita; aceita; descarta |
| Sobreposição 59%; 60%; 61% | Aceita; aceita; descarta |
| Desvio 1,39; 1,40; 1,41 | Candidata; candidata; rejeitada antes da chamada |
| Limite de três chamadas extras | Não realizar a quarta chamada |
| Uma ou duas alternativas válidas | Quantidade real e aviso |
| Mesmo par com cache abaixo de 24 h | Não chamar Routes novamente |
| Cache com idade de 24 h ou mais | Não reutilizar como cache válido |
| Temperaturas diferentes, mesmas rotas de entrada | Mesma seleção RN-05 |
| Mesmas entradas em duas execuções | Mesma seleção, com desempate estável documentado |

Acrescentar timeout, 403, 429 e 5xx com/sem cache, polilinhas no mapa, permissões, migração e regressão de cadastro/status. Estes são insumos de especificação, não fixtures reais nem resultados de QA.

Os JSON reais dos spikes não foram encontrados versionados. João deve recuperá-los, sanitizá-los e disponibilizá-los para testes sem rede; arquivos de mapa HTML podem conter chave e não devem ser copiados como fixtures. A revisão do plano oficial pelo PO será feita sobre a versão efetivamente atualizada.

## DevOps revalidado

- Proteção da main lida com autenticação Git existente em 30/11: uma aprovação obrigatória, descarte de aprovações antigas, checks backend/frontend/E2E, branch atualizada com a base e regras aplicadas também a administradores. Force push e exclusão desabilitados.
- CI da preparação no commit c3b8516: [run 455 aprovado](https://github.com/moon-byme/feneme-tech/actions/runs/46488627999).
- CI/deploy da main e health check já conferidos: [linha de base](../../releases/release-3/linha-base-devops.md).
- Guia Google atualizado para a cota de 100/dia documentada em FT-115, sem alegar nova inspeção do console. Orçamento/alertas continuam aguardando evidência do dono da conta.
- [PR 64](https://github.com/moon-byme/feneme-tech/pull/64) usa o template oficial; aprovação de outro integrante permanece necessária.

A DoD vigente não foi alterada. Ver [pendências da apresentação](pendencias-apresentacao.md).
