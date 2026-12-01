# FT-37 / FT-68 — matriz de verificação móvel

**Driver:** FT-37 — DA-USA-JA-01 (status visível em tela móvel)  
**Risco:** FT-68 — R09  
**Viewport-alvo:** 360 × 800 px  
**Meta de aceite:** 10/10 cenários utilizáveis, sem rolagem horizontal e sem controles ocultos.

## Cobertura automatizada preparada

O cenário Cypress `mobile-status.feature` prepara dez entregas fictícias atribuídas ao usuário `motorista_e2e`, com descrições de comprimentos e caracteres variados e distribuição de estados:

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

## Verificações executadas pelo teste

- Exatamente dez cartões são apresentados.
- Largura do documento e do body não ultrapassa 360 px.
- Cada cartão permanece dentro do viewport.
- Cada status e controle está visível e dentro do viewport.
- Controles correspondem ao estado: pendente, em transporte ou entregue.

## Resultado e evidência

**Estado atual:** teste automatizado adicionado; execução CI e inspeção visual em navegador móvel ainda pendentes.  
**Resultado obtido:** não medido.  
**Aceite 10/10:** não declarar até o pipeline executar e os resultados serem verificados.

A cobertura é uma matriz automatizada de dez registros com conteúdo/estado distintos, não dez evidências independentes de teste manual. A inspeção exploratória complementar em Chrome DevTools deve ser registrada separadamente pelo QA.
