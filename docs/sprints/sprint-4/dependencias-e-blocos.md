# Dependências e blocos de execução da Sprint 4

**Período:** 01 a 10/12/2026. **Compromisso:** 17 itens / 53 SP com os responsáveis atuais, confirmado pelo time conforme informação da PO em 30/11/2026. A organização é por blocos de trabalho, sem agenda individual por hora.

A conferência abaixo considera os vínculos do Jira, as descrições e o código da branch baseada na main a3ceec3. Ela distingue pré-requisito já disponível, dependência de integração e evidência ainda necessária para fechar uma tarefa.

## Conferência de cada item

| Item e responsável | Dependências conferidas | Como encaminhar |
| --- | --- | --- |
| **FT-115 — João Paulo** | Conta Google sob responsabilidade de João; guia e variáveis de exemplo existem. A issue registra chaves/cota documentadas, mas ainda pede orçamento/alertas e execução local pelos integrantes. | Priorizar evidências faltantes e acesso de cada integrante. Prints com chaves ocultas. A integração real da FT-118 aguarda essa configuração. |
| **FT-116 — João Paulo** | Fechamento depende da configuração da FT-115, da verificação de falhas da FT-121 e da revisão do risco na FT-8. | Acompanhar desde o bloco inicial e concluir a avaliação residual após a validação do serviço de rotas. |
| **FT-117 — João Paulo** | FT-113 e FT-114 estão Concluídas; City e CargoType existem. Delivery já tem cidades, mas ainda não tem vínculo ao tipo de carga nem saída. | Pode começar sem esperar rotas/mapa. Implementar campos, validação de saída, formulário, API e migração com dados existentes. |
| **FT-118 — Lethycia** | FT-113 disponível; FT-115 em andamento. Há protótipos de seleção nos scripts/spikes, mas não serviço de rotas integrado. RN-01 a RN-07 foram confirmados documentalmente pelo PO em 30/11. | Preparar contrato da resposta, funções puras e testes com dados simulados; integrar a API real depois da configuração. Disponibilizar contrato para FT-120 e FT-121 cedo. |
| **FT-121 — Lethycia** | Usa o serviço/cache da FT-118 e as condições de falha de R10. | Desenvolver junto da integração, testando timeout, 5xx, 429 e 403 com mocks. A conclusão depende do comportamento real do serviço implementado. |
| **FT-120 — João Paulo** | Jira registra FT-118 como bloqueadora; a descrição também exige configuração Google. A interface atual só tem alternativas manuais. | Preparar lista/mapa com contrato e respostas simuladas em paralelo; integrar quando a FT-118 fornecer rotas e polilinhas. Conferir chave de mapa restrita. |
| **FT-119 — José Neto** | Depende da entrada do substituto da FT-118 para retirar o fluxo manual. RouteAlternative, endpoint e componente ainda estão ativos. | Preparar migração e ajustes de testes em paralelo. Aplicar a diretriz PO de arquivar/preservar os dados e conferir com QA a sequência técnica, evitando intervalo sem fluxo utilizável. |
| **FT-125 — João Paulo** | Critérios das US e Plano de Testes FT-10 disponíveis. Não foram encontrados JSON de respostas de rotas versionados em scripts/spikes. | Preparar matriz e fixtures sanitizadas desde o bloco inicial. Os scripts de protótipo ajudam, mas não substituem fixtures disponíveis no CI. |
| **FT-63 — Lethycia** | RN-01 a RN-07 dependem da FT-118; os casos térmicos RN-08 a RN-10 estão ligados à FT-57, prevista para S5. | Executar a verificação da seleção de rotas na S4 e manter identificada a parte térmica da S5. A conclusão integral do risco exige todos os critérios da issue. |
| **FT-31 — Lethycia** | A própria descrição separa S4 para seleção e S5 para comparação térmica; requer resultados determinísticos de FT-118 e FT-57. | Na S4, verificar repetibilidade da seleção com entradas fixas. Conservar a distinção entre evidência desta etapa e conclusão integral do driver. |
| **FT-33 — José Neto** | Os testes seguros de erros da R2 já existem, mas a extensão à integração Google precisa do novo serviço. | Preparar cenários negativos em paralelo; validar respostas e logs do serviço integrado, preservando como históricas as medições da R2. |
| **FT-67 — João Paulo** | Cidades e catálogo já existem; tipo de carga/saída dependem de FT-117. A medida exige 5 participantes, com pelo menos 4 concluindo o cadastro sem ajuda em até 3 minutos. | Organizar os participantes no início e executar a medição quando o formulário integrado estiver disponível. A disponibilidade desses participantes é distinta da capacidade dos três integrantes do time. |
| **FT-126 — José Neto** | Métricas e atas R1/R2 estão disponíveis; a tarefa inclui acompanhamento durante a S4 e situação final das ações. | Iniciar a análise e o acompanhamento no primeiro bloco e fechar o registro no encerramento. Não depende da implementação das rotas para começar. |
| **FT-37 — José Neto** | FT-58 e atualização manual de status já estão implementadas em MotoristaHome. | Trabalhar em paralelo às rotas; conferir 10 cenários em 360 px e vincular as evidências da verificação. |
| **FT-68 — José Neto** | Mesmo fluxo móvel de FT-37, com tratamento do risco R09 e registro residual na FT-8. | Coordenar os ajustes com FT-37 e reutilizar a medição da FT-82, mantendo distintos os critérios de cada item. |
| **FT-82 — João Paulo** | Depende da interface ajustada e dos 10 cenários móveis de FT-37/FT-68. | Preparar roteiro cedo e medir assim que os ajustes estiverem revisados. É a verificação de QA atribuída a João Paulo na R3. |
| **FT-96 — Lethycia** | Validadores Django estão configurados; create_feneme_user ainda chama create_user sem validate_password explícito. Não depende de Google ou rotas. | Pode avançar no bloco inicial com testes de senha inválida, válida e confirmação divergente. |

**Dependências nativas já presentes no Jira:** FT-113 → FT-117; FT-114 → FT-117; FT-113 → FT-118; FT-115 → FT-118; FT-118 → FT-120. As demais relações de execução acima foram identificadas nas descrições e no código; não foram confundidas com vínculos Blocks já existentes.

### Sequência principal

```mermaid
flowchart LR
  C["FT-113 Cidades"] --> D["FT-117 Cadastro e saída"]
  T["FT-114 Catálogo"] --> D
  C --> R["FT-118 Rotas"]
  G["FT-115 Google"] --> R
  R --> M["FT-120 Mapa"]
  R --> F["FT-121 Falhas e cache"]
  R --> L["FT-119 Retirada do legado"]
  G --> Q["FT-116 Risco residual"]
  F --> Q
```

A preparação do mapa, das migrações, dos testes e das funções puras pode ocorrer antes da integração final. As setas indicam dependência de resultado; não exigem deixar todo o trabalho seguinte parado.

## Blocos de trabalho

Todos os blocos pertencem ao período de 01 a 10/12. As passagens entre eles acompanham os resultados disponíveis, com sobreposição quando não houver bloqueio técnico.

| Integrante | Bloco inicial: preparar e destravar | Bloco de implementação e integração | Bloco de validação e fechamento |
| --- | --- | --- | --- |
| **Lethycia** | FT-96; contrato e regras da FT-118; preparação de FT-31/FT-63 | FT-118 e FT-121; disponibilizar respostas para mapa/QA | Validar as regras da etapa S4, corrigir falhas e revisar PRs |
| **João Paulo** | FT-115, matriz/fixtures FT-125, início de FT-117; organizar participantes da FT-67 | FT-117; mapa com mocks e integração FT-120; medição móvel FT-82 após ajustes | Validar cadastro/mapa, medir FT-67, consolidar R10/FT-116 e evidências de QA |
| **José Neto** | FT-37/FT-68; início das métricas FT-126; preparar FT-119 | Concluir ajustes móveis com QA; preparar/estender cenários FT-33; migração do legado | Integrar FT-119 com o substituto disponível; validar segurança e fechar acompanhamento FT-126 |

Os itens atribuídos continuam os mesmos. Cada executor comunica o resultado disponível, a dependência encontrada e a próxima entrega verificável, sem precisar fornecer horários individuais.

## Preparação e leitura do burndown

A configuração do board foi consultada: a estimativa usa **Story point estimate (customfield_10016)** e a coluna final **Concluído** está associada ao status de conclusão. O escopo acordado é **53 SP**; os blocos não substituem as estimativas.

Para obter um gráfico útil e acompanhar a execução:

1. Conferir os 17 itens e os 53 SP antes de iniciar a sprint; usar o período de 01 a 10/12.
2. Priorizar a liberação de Google/contratos/fixtures e concluir também os itens independentes ao longo da sprint.
3. Quebrar internamente as US maiores em passos de resultado verificável, mantendo os pontos do item principal.
4. Atualizar Em andamento, Em revisão e Concluído a cada mudança efetiva. Manter espaço para revisão e QA dentro dos blocos.
5. Conferir diariamente o trabalho restante, bloqueios e mudanças de escopo com o SM; o resultado do gráfico vem das conclusões efetivas.
6. Tratar explicitamente FT-31/FT-63: a descrição atual contém critérios térmicos da S5. O compromisso do time está registrado e o PO manteve os critérios integrais. Sem divisão e reestimativa coletivas registradas, concluir apenas a seleção da S4 não baixa integralmente essas issues nem seus sete pontos.

O [relatório de burndown do Jira](https://support.atlassian.com/jira-software-cloud/docs/what-is-the-sprint-burndown-report/) acompanha estimativas dos itens principais; pontos de subtarefas não são somados ao relatório. A linha real será formada durante a sprint. Este planejamento não contém resultados futuros simulados como realizados.

## Evidências consultadas

- Jira: 17 itens da FT Sprint 4, respectivos responsáveis, pontos, descrições e links; FT-113/FT-114 concluídas; configuração do board FT.
- Código: [modelo Delivery e alternativas](../../../backend/deliveries/models.py), [serializer de cidades](../../../backend/deliveries/serializers.py), [modelos do catálogo](../../../backend/catalog/models.py), [interface do Motorista](../../../frontend/src/components/MotoristaHome.tsx), [trajetos manuais](../../../frontend/src/components/RouteAlternatives.tsx) e [criação administrativa](../../../backend/accounts/management/commands/create_feneme_user.py).
- Protótipos: scripts/spikes/spike_regras_rotas.py e spike_termico_rotas.py; guia de Google Maps Platform e workflow do CI.
- A conferência foi de código e documentação. Nenhuma chamada paga à API Google ou teste de funcionalidade futura foi executado.
