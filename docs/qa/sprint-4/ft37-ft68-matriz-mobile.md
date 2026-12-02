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

**Estado atual:** executado e verificado pelo QA em [02/12/2026].
**Resultado obtido:** 10/10 cenários aprovados (100%) em viewport 360 × 800, sem rolagem horizontal e sem controles ocultos.
**Aceite 10/10:** atingido — DA-USA-JA-01 (FT-37) e R09 (FT-68).

### Execução automatizada (CI)
- Pipeline da `main` após o merge da PR #65 (`d25bdb7`), job E2E - Cucumber/Cypress (@smoke): `mobile-status.feature` com 10 passing, 0 failing.
- Run: [link do run do GitHub Actions]

### Inspeção exploratória (QA)
- Ambiente: local, Windows, Chrome [versão], DevTools modo Responsive 360 × 800; usuário `motorista_e2e`.
- Transições executadas na própria tela: Pendente → Em transporte → Entregue; botão "Entrega finalizada" desabilitado ao final.
- Conferidos também descrição longa, caracteres especiais, lista com várias entregas, botões Atualizar e Sair.
- Sem rolagem horizontal e sem controles ocultos em nenhum passo; nenhum defeito encontrado.
- Evidências (capturas): anexadas na FT-37 e na FT-68.
