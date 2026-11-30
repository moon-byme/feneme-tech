# Roteiro de PO e DevOps para apresentar na Planning 4

**Data prevista:** 01/12/2026 · **Apresentadora:** Lethycia Zenaide Queiroz Melo · **Papéis:** PO e DevOps da R3.

Use este roteiro para apresentar a proposta, abrir o Jira e fechar as decisões com o time. A fonte detalhada é a [preparação da Planning](preparacao-po-devops.md).

## Abertura e valor

“Na R3 vamos evoluir do cadastro manual para rotas reais e, na Sprint 5, comparar a exposição ao calor. Na Sprint 4, proponho entregar o cadastro com tipo de carga e saída, as rotas automáticas e o mapa, preservando os controles de segurança e os fluxos já existentes.”

## Backlog e prioridade

Abrir o [board FT](https://feneme.atlassian.net/jira/software/projects/FT/boards/1), na FT Sprint 4.

“Temos 17 candidatos e 53 SP, com Sprint, Release, responsável e estimativa. A ordem coloca Google Cloud e R10 antes das rotas. A proposta prioritária soma 43 SP; 10 SP de ajustes móveis e senha dependem da capacidade que vamos confirmar.”

Mostrar FT-115/FT-116, depois FT-117 → FT-118/FT-121 → FT-120, com retirada do trajeto manual coordenada na FT-119. Explicar que a Sprint 3 terminou com 48 SP em Concluído no Jira; isso é referência de fluxo, não compromisso automático de capacidade nem comprovação isolada da DoD.

## DoR e compromisso

Abrir FT-117, FT-118 e FT-120 e mostrar o formato de US, os cenários Gherkin e as estimativas aprovadas no refinamento de 26/11.

“Os números 5, 8 e 5 SP já têm confirmação registrada. Ainda precisamos confirmar capacidade, compromisso, configuração do Google, parâmetros das rotas e estratégia de migração. Não vou considerar essas condições encerradas apenas porque os itens estão em Pronto para a sprint.”

O SM recolhe a disponibilidade de cada integrante e registra a seleção final. Manter a verificação da FT-115 visível como dependência da FT-118.

## Definition of Done

Manter a DoD vigente; não há proposta de novos critérios. Conferir os resultados e as evidências da Sprint 4 conforme sua execução.

Abrir a [planilha oficial](https://docs.google.com/spreadsheets/d/1taP4dEHKtgOcq0IizKQGb_t1NhWtNU2sLdFVvvCQw84/edit?usp=sharing) e a FT-124.

“Para concluir, precisamos de critérios demonstrados, testes de sucesso e exceção, PR vinculada com revisão de outra pessoa, CI verde, documentação, evidência em homologação, conferência de QA e decisão de aceite do PO. O SM acompanha impedimentos e registra os resultados da DoD. Confirmamos que todos entendem e concordam com a DoD desta sprint?”

Registrar a resposta real na ata após a reunião.

## DevOps

Abrir o [CI de referência](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567), a [homologação](https://feneme-homologacao.onrender.com) e o [health check](https://feneme-homologacao.onrender.com/api/health/).

“O CI de referência passou por build, testes, segurança e deploy. A homologação foi conferida em 30/11 e responde com o mesmo commit da main. Na amostra das 20 últimas execuções da main, 18 passaram e 2 falharam; não vamos apresentar esse recorte como 100% de estabilidade. Na Sprint 5, a FT-127 evolui a cobertura, com meta e universo combinados antes de criar uma trava.”

“Nas integrações, exigiremos revisão de outro integrante e CI verde. As APIs externas serão simuladas nos testes, sem chaves ou chamadas pagas no CI. Vou acompanhar falhas até a recuperação e conferir o SHA implantado.”

## Decisões de encerramento

- Qual conjunto cabe na capacidade real e o que fica condicionado?
- Os acessos, orçamento/alertas, cotas e fixtures do Google estão disponíveis? Quem entrega a evidência e quando?
- Mantemos os parâmetros RN-01 a RN-07 e qual será o tratamento dos trajetos antigos?
- A professora confirmou as premissas térmicas, rotas insuficientes e itens desejáveis?

“Vamos registrar o objetivo e o compromisso final na ata e no Jira. As funcionalidades só receberão aceite quando QA e evidências estiverem disponíveis. As release notes vão comunicar apenas o que foi entregue, com as limitações que permanecerem.”

## Materiais a deixar abertos

1. Board e Sprint 4 no Jira.
2. FT-117, FT-118, FT-120, FT-115 e FT-116.
3. Planilha oficial de DoD e FT-124.
4. Último CI, URL de homologação e health check.
5. [Plano de PO e DevOps da R3](../../releases/release-3/plano-po-devops.md).

## Mensagem para confirmar com o time

> Para fecharmos a Planning da Sprint 4, cada um pode informar sua disponibilidade de 01 a 10/12, ausências, itens que consegue assumir e bloqueios?
>
> Vamos revisar a proposta de 43 SP prioritários e 10 SP condicionados, confirmar o Sprint Goal e escolher o conjunto viável. Precisamos conferir Google/acessos, fixtures, regras de rotas e migração.
>
> Manteremos a DoD vigente. Após as respostas e o alinhamento, registraremos na ata e nas issues o conjunto escolhido, as evidências da DoR e eventuais ressalvas.

A mensagem é um texto para uso pela equipe; não foi enviada automaticamente. A confirmação pode ser registrada na reunião ou em respostas identificáveis do time, com data e concordâncias, sem substituir a discussão e o fechamento da Planning.
