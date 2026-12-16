# Q-14 (FT-82) — Uso do status em tela móvel — Resultado R3

**Item do Plano de Qualidade:** Q-14 — Uso do status em tela móvel (Produto)  
**Métrica:** % de testes com controle visível e sem rolagem horizontal a 360 px  
**Meta:** 100% de 10 cenários  
**Forma de medição (planilha):** viewport de 360 px; teste exploratório com Motorista  
**Frequência:** R3  
**Rastreabilidade:** driver DA-USA-JA-01 (FT-37), risco R09 (FT-68), US-10 (FT-58), US-11 (FT-48), EPIC Usabilidade (FT-3)  
**Data da medição:** 09/12/2026  
**Versão medida:** `main` no commit `3155818` (merge da PR #78), que inclui FT-119, FT-120 e FT-129

**Cálculo:** (cenários adequados / 10) × 100

## Por que medir de novo

A FT-37 e a FT-68 registraram 10/10 em 02/12/2026 (PR #65, PR #72, CI da `main` run 46928840708). Depois disso, entraram na `main` alterações de estilo e layout (FT-120, mapa de rotas; FT-129, rolagem do catálogo em 360 px; FT-119, remoção dos estilos da comparação manual). Por isso, o resultado R3 da Q-14 foi apurado na versão atual, e não reaproveitado da medição de 02/12.

## Resultado

**10/10 cenários adequados = 100%. Meta atingida.**

A medição tem duas partes, ambas na `main` atual.

### 1. Regressão automatizada (CI)

- Workflow CI da `main`, [run 48193126438](https://github.com/moon-byme/feneme-tech/actions/runs/48193126438) (commit `3155818`, 09/12/2026), job *E2E - Cucumber/Cypress (@smoke)*.
- `mobile-status.feature`: **10 passing, 0 failing**. Cada exemplo confere largura do documento e do body ≤ 360 px, cartão e controle dentro do viewport e controle coerente com o estado.

### 2. Inspeção exploratória em 360 × 800 (perfil Motorista)

- **Ambiente:** reprodução local do ambiente do CI (PostgreSQL 16, `migrate` + `seed_e2e_users`, build do frontend servido pelo Django em `localhost:8000`).
- **Navegador:** Chromium 158.0.8127.107 (Playwright), viewport 360 × 800, emulação móvel com toque, densidade 2×.
- **Usuário:** conta fictícia `motorista_e2e` (perfil Motorista). As entregas foram criadas pela API como `gestor_e2e`. As transições de status foram feitas **pelos botões da tela**.
- **Roteiro:** `q14/q14_inspecao.py`. Em cada passo, o roteiro mede `scrollWidth` do documento e do body e as bordas de todos os botões, chips de status, cartões e mensagens visíveis. Depois grava uma captura de página inteira. As capturas também foram conferidas visualmente.

| ID | Cenário | doc / body (px) | Controles fora do viewport | Resultado |
|---|---|---|---|---|
| E01 | Área do Motorista sem entregas (estado vazio), com Sair e Atualizar | 360 / 360 | 0 | Adequado |
| E02 | Atualizar carrega lista com seis entregas em estados diferentes | 360 / 360 | 0 | Adequado |
| E03 | Entrega Pendente exibe "Iniciar transporte" habilitado | 360 / 360 | 0 | Adequado |
| E04 | Pendente → Em transporte pelo botão; mensagem de sucesso no cartão | 360 / 360 | 0 | Adequado |
| E05 | Em transporte → Entregue pelo botão; "Entrega finalizada" desabilitado | 360 / 360 | 0 | Adequado |
| E06 | Entrega Em transporte exibe "Confirmar entrega" | 360 / 360 | 0 | Adequado |
| E07 | Descrição longa (≈ 230 caracteres) | 360 / 360 | 0 | Adequado |
| E08 | Identificação extensa sem espaços | 360 / 360 | 0 | Adequado |
| E09 | Acentos, símbolos, aspas e sinais `< >` exibidos literalmente | 360 / 360 | 0 | Adequado |
| E10 | Transição recusada (status alterado em outra sessão): alerta no cartão | 360 / 360 | 0 | Adequado |

A tela de login também foi conferida em 360 px antes da autenticação (E01a, adequada). Ela não entra no denominador. O botão **Sair** encerrou a sessão ao final do roteiro.

Capturas: `q14/capturas/q14-E01.png` a `q14-E10.png` e `q14-E01a.png`. Dados brutos: `q14/resultados.json`.

## Observações

1. **Defeitos de layout:** nenhum encontrado nos 10 cenários.
2. **Observação fora da métrica (E10):** quando o status já foi alterado em outra sessão, a tela mostra o alerta "Transição não permitida…". Porém, o cartão continua com o chip "Em transporte" e o botão "Confirmar entrega" até o Motorista tocar em **Atualizar**. Isso não afeta a Q-14, porque o controle e o alerta permanecem visíveis em 360 px. A equipe/PO deve decidir se registra como melhoria ou bug da US-11.
3. **Limitação do método:** a planilha prevê "teste exploratório com Motorista". Esta medição usou o **perfil** Motorista (conta fictícia) em navegador com emulação móvel, não um motorista real nem um aparelho físico. O resultado comprova visibilidade dos controles e ausência de rolagem horizontal em 360 px. Ele não mede a percepção de um usuário real.

## Critérios de conclusão (FT-82)

- [x] Dez cenários especificados e executados com evidência visual.
- [x] Indicador calculado: (10 / 10) × 100 = 100%.
- [x] Resultado confrontado com a meta de 100%; nenhum defeito de layout a registrar.
- [ ] Evidências anexadas à FT-82.
- [ ] Resultado R3 lançado na planilha oficial (célula K17) ao encerramento da Release 3.
