# Transição de PO e DevOps • R3 para R4

Lethycia Zenaide Queiroz Melo transfere a referência de produto e ambiente para José Araújo Agra Neto, PO e DevOps da R4. Lethycia assume QA e João Paulo de Araujo assume Scrum Master conforme a [rotação](../../../README.md#release-4).

## Produto

1. Partir do [aceite da US-09](../../sprints/sprint-5/aceite-po-sprint-5.md) e das [notas da R3](release-notes.md). A escolha deve manter os indicadores do instante da decisão mesmo quando a previsão mudar.
2. Levar a [ordem proposta](../../sprints/sprint-5/backlog-po-review.md) à Planning. Dimensionar resumo, horários e acessibilidade. Confirmar a capacidade incluindo regressão e ensaio.
3. Usar o [plano de testes](../../qa/planos-de-teste/README.md) para conferir os perfis, a escolha de rota diferente da destacada e o acesso do Motorista. Registrar o aceite por história no Jira.

## Ambiente e publicação

1. Conferir permissões de acesso ao GitHub e ao Render com os responsáveis. Consultar o [guia de homologação](../../devops/homologacao.md) e a [configuração de mapas](../../devops/google-maps-platform.md). Manter credenciais nos mecanismos de configuração do ambiente.
2. Comparar os jobs do [workflow](../../../.github/workflows/ci.yml) com o [histórico da R3](relatorio-pipeline.md). Conferir se o deploy executou e comparar o commit do [health check](https://feneme-homologacao.onrender.com/api/health/) com o da versão demonstrada.
3. Ensaiar com dados fictícios e mapa real. O CI simula o provedor. Se a aplicação não responder, conferir o serviço e os logs do Render antes de repetir o teste. Em caso de regressão, identificar a última implantação saudável e verificar a compatibilidade das migrações antes de restaurá-la.
4. Vincular a tag e as notas ao commit demonstrado. Preservar os resultados de QA e o link da execução correspondente para a DoD.
