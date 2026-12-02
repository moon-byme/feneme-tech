# FT-37 / FT-68 — matriz de verificação móvel

**Driver:** FT-37 — DA-USA-JA-01 (status visível em tela móvel)  
**Risco:** FT-68 — R09  
**Viewport-alvo:** 360 × 800 px  
**Meta de aceite:** 10/10 cenários independentes utilizáveis, sem rolagem horizontal e sem controles ocultos.

## Cobertura automatizada preparada

O cenário Cypress `mobile-status.feature` é um *Scenario Outline* com dez exemplos independentes. Cada execução cria uma entrega fictícia atribuída ao usuário `motorista_e2e`, com descrição e estado próprios:

| Caso | Conteúdo representativo | Estado esperado | Controle esperado |
|---|---|---|---|
| 01 | Caixas de frutas | Pendente | Iniciar transporte |
| 02 | Laticínios refrigerados — lote 02 | Em transporte | Confirmar entrega |
| 03 | Medicamentos e insumos hospitalares | Entregue | Desabilitado |
| 04 | Carga mista com descrição extensa | Pendente | Iniciar transporte |
| 05 | Produtos congelados e instrução de chegada | Em transporte | Confirmar entrega |
| 06 | Hortaliças orgânicas | Entregue | Desabilitado |
| 07 | Alimentos perecíveis com prioridade | Pendente | Iniciar transporte |
| 08 | Lote, caixas e caracteres especiais | Em transporte | Confirmar entrega |
| 09 | Identificação alfanumérica extensa | Entregue | Desabilitado |
| 10 | Abastecimento de centro de distribuição | Pendente | Iniciar transporte |

## Verificações executadas por cada cenário

- Documento e body não ultrapassam 360 px.
- O cartão da entrega permanece dentro do viewport.
- Status e controle estão visíveis e dentro do viewport.
- Controle corresponde ao estado: pendente, em transporte ou entregue.
- Cada exemplo cria e valida uma entrega distinta, sem depender de uma coleção de dez cartões em um único cenário.

## Resultado e evidência

**Estado atual:** dez cenários automatizados preparados; execução CI após esta revisão ainda pendente.  
**Resultado obtido:** não medido nesta versão.  
**Aceite 10/10:** não declarar até o pipeline executar e os resultados serem verificados.

A inspeção exploratória complementar em Chrome DevTools deve ser registrada separadamente pelo QA, incluindo ambiente, viewport, resultado e eventuais defeitos.
