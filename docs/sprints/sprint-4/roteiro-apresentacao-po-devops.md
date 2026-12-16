# Roteiro de PO e DevOps para apresentar na Planning 4

**Data prevista:** 01/12/2026 · **Apresentadora:** Lethycia Zenaide Queiroz Melo · **Papéis:** PO e DevOps da R3.

Use este roteiro para apresentar a proposta, abrir o Jira e fechar as decisões com o time. A fonte detalhada é a [preparação da Planning](preparacao-po-devops.md).

## Abertura e valor

“Na R3 vamos evoluir do cadastro manual para rotas reais e, na Sprint 5, comparar a exposição ao calor. Na Sprint 4, proponho entregar o cadastro com tipo de carga e saída, as rotas automáticas e o mapa, preservando os controles de segurança e os fluxos já existentes.”

## Backlog e prioridade

Abrir o [board FT](https://feneme.atlassian.net/jira/software/projects/FT/boards/1), na FT Sprint 4.

“Temos 15 itens e 46 SP, com Sprint, Release, responsável e estimativa. Todos foram assumidos pelo time. A ordem coloca Google Cloud e R10 antes das rotas, enquanto tarefas independentes avançam em paralelo. Vamos organizar a execução por blocos.”

Mostrar FT-115/FT-116, depois FT-117 → FT-118/FT-121 → FT-120, com retirada do trajeto manual coordenada na FT-119. Explicar que a Sprint 3 terminou com 48 SP em Concluído no Jira; isso é referência de fluxo, não compromisso automático de capacidade nem comprovação isolada da DoD.

## DoR e compromisso

Abrir FT-117, FT-118 e FT-120 e mostrar o formato de US, os cenários Gherkin e as estimativas aprovadas no refinamento de 26/11.

“As estimativas já têm confirmação registrada e o time confirmou que consegue assumir as tarefas atribuídas. A capacidade e o compromisso com o trabalho foram registrados em 30/11. As regras das rotas e a diretriz de arquivamento já estão documentadas pela PO. Agora conferimos evidência de orçamento Google, fixtures e sequência técnica da substituição.”

O SM registra o alinhamento já informado e formaliza o objetivo na Planning. A organização é por blocos de trabalho, sem horários individuais presumidos. Consultar o mapa de dependências e manter a FT-115 visível como pré-requisito da integração da FT-118.

## Definition of Done

Abrir a planilha recebida (Feneme_Definition_of_Done_Preenchida_1.xlsx) e a FT-124. A aba “DoD da Sprint” contém 25 critérios: 1–19 gerais e 20–25 adicionais da equipe. A coluna Sprint 4 está em branco; os resultados serão registrados com evidências durante a execução e na Review. A aba “DoD da Release” também mantém a coluna Release 3 em branco.

Atenção: a aba “Acordo da equipe” ainda indica versão 2.1 como proposta para a Planning 3, Lethycia como SM e papéis antigos nas assinaturas. Isso diverge da rotação R3 (José — SM; João — QA; Lethycia — PO/DevOps), embora o histórico registre aprovação em 26/11. A aprovação coletiva da DoD já foi confirmada. Apresentar a divergência como ajuste documental: o cabeçalho ainda diz proposta/Planning 3 e conserva papéis antigos, embora a rotação R3 seja José — SM; João — QA; Lethycia — PO/DevOps. Preservar o histórico de aprovação de 26/11 e atualizar o cabeçalho em revisão, sem alterar assinaturas retroativamente.

“Esta planilha tem 25 critérios para a Sprint. A equipe já aprovou coletivamente a DoD; a coluna da Sprint 4 permanece vazia e será preenchida com evidências reais ao longo da execução. O cabeçalho e os papéis antigos precisam de correção documental para refletir a R3, preservando o histórico de aprovação.”

Registrar na ata apenas dúvidas, ajustes documentais e decisões novas da Planning; a aprovação coletiva da DoD já está confirmada.

## DevOps

Abrir o [CI de referência](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567), a [homologação](https://feneme-homologacao.onrender.com) e o [health check](https://feneme-homologacao.onrender.com/api/health/).

“O CI de referência passou por build, testes, segurança e deploy. A homologação foi conferida em 30/11 e responde com o mesmo commit da main. Na amostra das 20 últimas execuções da main, 18 passaram e 2 falharam; não vamos apresentar esse recorte como 100% de estabilidade. A previsão original de evolução da cobertura na S5 foi alinhada em 09/12 para FT-127/S6. A R3 mantém a medição Q-08 com evidências e limitações; meta e universo serão combinados antes de criar uma trava.”

“Nas integrações, exigiremos revisão de outro integrante e CI verde. As APIs externas serão simuladas nos testes, sem chaves ou chamadas pagas no CI. Vou acompanhar falhas até a recuperação e conferir o SHA implantado.”

## Decisões de encerramento

- Como acompanhar os 15 itens assumidos nos blocos de preparação, implementação e validação?
- Os acessos, orçamento/alertas, cotas e fixtures do Google estão disponíveis? Quem entrega a evidência e quando?
- Apresentar os parâmetros RN-01 a RN-07 confirmados e a diretriz de preservar/arquivar os trajetos antigos; conferir a sequência com executor e QA.
- A professora confirmou as premissas térmicas, rotas insuficientes e itens desejáveis?

“Vamos registrar o objetivo e o compromisso final na ata e no Jira. As funcionalidades só receberão aceite quando QA e evidências estiverem disponíveis. As release notes vão comunicar apenas o que foi entregue, com as limitações que permanecerem.”

Consultar também as [pendências por integrante](pendencias-apresentacao.md) e as [decisões do PO](decisoes-po-pre-planning.md).

## Materiais a deixar abertos

1. Board e Sprint 4 no Jira.
2. FT-117, FT-118, FT-120, FT-115 e FT-116.
3. Planilha oficial de DoD e FT-124.
4. Último CI, URL de homologação e health check.
5. [Plano de PO e DevOps da R3](../../releases/release-3/plano-po-devops.md).

## Comunicação do alinhamento com o time

> Nosso compromisso para a Sprint 4, de 01 a 10/12, são os 15 itens / 46 SP já atribuídos. A capacidade para assumir esse trabalho foi confirmada pelo time.
>
> Vamos organizar a execução por blocos: preparação e itens independentes; implementação e integração; validação e fechamento. Cada um mantém suas tarefas e comunica os bloqueios conforme aparecerem.
>
> A DoD vigente será mantida. Na Planning formalizamos o objetivo, apresentamos a DoD e conferimos as dependências técnicas restantes.

Para uma atualização prática de andamento, sem horários individuais:

> No bloco atual, estou trabalhando em ___. Para avançar, dependo de ___. Meu próximo resultado verificável é ___. A evidência está em ___.

A confirmação de capacidade e compromisso foi informada pela PO em 30/11; essa mensagem é um modelo de comunicação do alinhamento e não foi enviada automaticamente.
