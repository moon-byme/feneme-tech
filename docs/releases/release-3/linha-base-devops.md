# Linha de base de DevOps para a Release 3

**Conferência:** 30/11/2026 · **Responsável da R3:** Lethycia Zenaide Queiroz Melo. Este recorte prepara a Planning de 01/12 e não substitui o relatório histórico da R2.

## Estado verificado

| Verificação | Resultado |
| --- | --- |
| Main de referência | a3ceec34250b0c72ab5bbbb95456b74f01a6ce7d |
| Último workflow da main | [run 45910164567](https://github.com/moon-byme/feneme-tech/actions/runs/45910164567), criado em 26/11, concluído com sucesso |
| Jobs desse run | Detecção, backend, frontend, E2E, segurança e deploy aprovados |
| Deploy desse run | Disparo e espera da nova versão concluídos com sucesso, sem tratar etapas ignoradas como implantação |
| Health check em 30/11 | HTTP 200; status ok; database ok; SHA igual à main |
| Releases publicadas | v1.0.0 e v2.0.0 |
| Próxima evolução | Previsão original de 30/11: FT-127 na S5; alinhamento de 09/12: Sprint 6 / R4. A medição Q-08 da R3 permanece em FT-76/FT-9 |
| Proteção da main | Revalidada por API com autenticação Git existente: uma aprovação, descarte de aprovações antigas, checks backend/frontend/E2E, base atualizada e regras para administradores; force push e exclusão desabilitados |

Health check consultado: https://feneme-homologacao.onrender.com/api/health/ . A primeira tentativa atingiu timeout de 50 s; a segunda retornou em aproximadamente 7 s:

```json
{"status":"ok","database":"ok","commit":"a3ceec34250b0c72ab5bbbb95456b74f01a6ce7d"}
```

O timeout inicial não foi diagnosticado como defeito de código. Considerar o tempo de inicialização antes da demonstração e conferir o serviço no momento da reunião.

## Recorte de estabilidade

Fonte: as **20 execuções mais recentes na main**, retornadas pela API do GitHub Actions em 30/11. Total histórico informado pela API para main: 73 execuções; não foram usadas todas como denominador desta amostra.

| Universo | Sucessos | Falhas | Taxa |
| --- | ---: | ---: | ---: |
| Últimas 20 execuções da main, todos os eventos da amostra | 18 | 2 | 90,0% |
| Somente push dentro da mesma amostra | 17 | 2 | 89,5% |
| Workflow dispatch dentro da amostra | 1 | 0 | 100%, uma execução |

Os dois runs com falha são [45734971703](https://github.com/moon-byme/feneme-tech/actions/runs/45734971703) e [45735867289](https://github.com/moon-byme/feneme-tech/actions/runs/45735867289). As 11 execuções mais recentes da amostra são verdes, incluindo a recuperação em [45738722270](https://github.com/moon-byme/feneme-tech/actions/runs/45738722270). Causas e recuperação histórica estão no [relatório R2](../release-2/relatorio-pipeline.md).

Não apresentar a taxa da amostra como taxa global da R2, da R3 ou de todas as branches. Também não inferir tempo de correção apenas a partir dos horários de criação dos runs.

## Procedimento durante a R3

- Conferir a base main e o vínculo com a issue antes de abrir ou integrar PR.
- Exigir aprovação de outro integrante e checks aplicáveis verdes antes do merge.
- Atualizar cenários e seletores data-cy junto das mudanças de interface; usar mocks sem chaves no CI.
- Após integrar, conferir jobs e etapas efetivamente executadas; comparar SHA do health check ao SHA integrado.
- Registrar falhas e recuperação com fonte e horários, conforme [plano de PO/DevOps](plano-po-devops.md).
- Acompanhar FT-115/FT-116 e prazo/limites da infraestrutura; uma alerta de orçamento não garante bloqueio de cobranças.
- Atualizar o relatório da release e publicar apenas o incremento aceito no fechamento.

Guia vigente: [homologação e rollback](../../devops/homologacao.md). A leitura da infraestrutura do Render/Billing não foi feita por esta auditoria; validade do banco, orçamento e acesso continuam verificações dos responsáveis.

## Reprodução da conferência

Com uma conta autorizada no GitHub, consultar:

1. GET /repos/moon-byme/feneme-tech/actions/runs?branch=main&per_page=20.
2. GET /repos/moon-byme/feneme-tech/actions/runs/45910164567/jobs.
3. GET /repos/moon-byme/feneme-tech/releases?per_page=10.
4. GET https://feneme-homologacao.onrender.com/api/health/.
5. GET /repos/moon-byme/feneme-tech/branches/main/protection, com conta autorizada.

O [snapshot de Planning](../../sprints/sprint-4/evidencias-planejamento.json) conserva os campos necessários às contagens. Não foram executados novamente testes da aplicação para uma alteração exclusivamente documental; foram conferidos os resultados publicados no CI e a resposta pública da homologação.
