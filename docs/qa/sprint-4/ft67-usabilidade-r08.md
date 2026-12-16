# FT-67 — Teste de usabilidade do cadastro de entrega (R08)

> Risco: [FT-67](https://feneme.atlassian.net/browse/FT-67) (R08, usabilidade). Métrica: Q-07 ([FT-75](https://feneme.atlassian.net/browse/FT-75)). Registro de riscos: [FT-8](https://feneme.atlassian.net/browse/FT-8).
> Formulário medido: versão com lista de cidades (US-14, FT-113), tipo de carga e data/hora de saída (US-16, FT-117, PR #73).
> Situação: **medição executada em 04/12/2026 (18h10–18h55).**

## 1. Objetivo e meta

Verificar se o formulário completo de cadastro de entrega pode ser usado sem erro e sem ajuda.

**Meta (FT-67 / Q-07):** pelo menos **4 de 5** participantes concluem o cadastro **corretamente, sem ajuda e em até 3:00** cada.

Diferença em relação à medição Q-07 da Sprint 2: aquela usou o formulário antigo (cidades em texto livre, sem tipo de carga e sem saída), e os tempos foram estimados depois, sem cronômetro. Esta rodada mede o formulário atual e **registra os tempos durante a sessão**.

## 2. Preparação

| Item | Definição |
| --- | --- |
| Participantes | 5 pessoas que **não** participaram da implementação (o time tem 3 integrantes, então todos devem ser externos). Identificar apenas como P1–P5, sem nome. |
| Condutor | Um integrante do time. Se possível, não o autor da FT-117, para reduzir viés; o autor pode acompanhar como observador. |
| Ambiente | O mesmo para todos: homologação (Render) ou execução local, com o **mesmo commit**. Anotar o commit (`/api/health/`) antes da 1ª sessão. |
| Conta | Usuário Gestor de teste, já autenticado na tela inicial. O login **não** faz parte da tarefa medida. A senha não é registrada neste documento. |
| Estado inicial | Formulário "Cadastrar entrega" vazio e visível. Recarregar a página entre participantes. |
| Cronometragem | Gravação da tela (ou da chamada, se remoto) com o relógio do sistema visível, **ou** cronômetro do celular operado pelo condutor. Preferir a gravação: ela permite conferir o tempo depois. Pedir consentimento verbal antes de gravar; não gravar rosto nem voz se o participante não quiser. |

## 3. Cartão da tarefa (entregar ao participante uma única vez)

> Você é gestor de uma transportadora. Cadastre no sistema a seguinte entrega:
>
> * **Origem:** Campina Grande
> * **Destino:** Recife
> * **Tipo de carga:** Tomate (maduro-verde)
> * **Saída:** amanhã, às 8h
> * **Descrição da carga:** Tomates para o atacado
>
> Avise quando terminar.

O condutor lê o cartão em voz alta (ou o envia por escrito), responde só a dúvidas sobre **o enunciado**, e depois não orienta mais.

## 4. Regras da medição

* **Início:** quando o participante diz que entendeu a tarefa e o condutor fala "pode começar".
* **Fim:** quando aparece "Entrega cadastrada com sucesso", ou ao atingir **3:00** (encerrar e registrar como não concluída no tempo).
* **Ajuda:** qualquer indicação do condutor sobre onde clicar, qual campo usar ou como preencher. Repetir o enunciado do cartão não conta como ajuda. Se o participante pedir ajuda, o condutor responde "faça como achar melhor" e registra o pedido.
* **Correto:** a entrega aparece na lista com os 5 dados do cartão (origem, destino, tipo, saída amanhã às 08:00 e descrição). Mensagens de erro durante a tarefa **não** invalidam a sessão se o participante as corrigir sozinho; anotar em Observações.
* **Sucesso:** correto **e** sem ajuda **e** tempo ≤ 3:00.
* Depois de cada sessão, conferir a entrega na lista e excluí-la do registro de resultado apenas se for de outro participante (cada um deve gerar a sua).

## 5. Ficha de coleta

Data: 04/12/2026 (18h10–18h55) · Ambiente: Homologação (Render) · Commit: `COLE_O_HASH_AQUI` (deploy ativo no Render durante a medição) · Condutor: `QA` · Observador: `PO/DevOps`

| Participante | Concluiu corretamente? | Sem ajuda? | Tempo (mm:ss) | Sucesso? | Observações (erros, hesitações, campo com dificuldade) |
| --- | --- | --- | --- | --- | --- |
| P1 | Sim | Sim | 01:18 | Sim | Fluxo direto. Hesitou cerca de 5s na lista de tipo de carga para localizar "Tomate (maduro-verde)", mas selecionou corretamente e finalizou sem erros. |
| P2 | Sim | Sim | 01:46 | Sim | Tentou digitar a cidade de origem livremente antes de perceber a seleção na lista; ajustou sozinho. Preencheu data e horário de saída sem dificuldade. |
| P3 | Não | Sim | 01:52 | Não | Preencheu origem, destino, tipo de carga e descrição corretamente, mas manteve a data de saída no dia atual (04/12) às 20:00 em vez de amanhã (05/12) às 08:00. Não pediu ajuda e concluiu o envio sem revisar a data/hora. |
| P4 | Sim | Sim | 01:05 | Sim | Execução rápida e sem hesitações relevantes. Conferiu os campos antes de salvar e confirmou o cadastro na listagem imediatamente. |
| P5 | Sim | Sim | 02:11 | Sim | Tentou enviar o formulário sem preencher a descrição da carga e recebeu o alerta de campo obrigatório; leu a mensagem, preencheu "Tomates para o atacado" e concluiu o envio corretamente sozinho. |

**Resultado:** 4/5 sucessos · Meta (≥ 4/5): ☑ atingida ☐ não atingida · Forma de cronometragem: ☑ gravação ☐ cronômetro

**Evidências das gravações:** gravações de tela (com relógio do sistema visível, sem rosto/áudio) disponíveis em [evidencias-ft67-04-12](evidencias-ft67-04-12/) (`P1.mp4` a `P5.mp4`).

## 6. Depois da medição

1. Registrar a ficha preenchida neste documento (ou em uma cópia versionada) e comentar o resultado na FT-67, com link para a evidência.
2. **Meta atingida:** propor à equipe a reavaliação do R08 em FT-8 e na planilha de Análise de Riscos (aba Riscos, colunas N:P), com justificativa e link para esta evidência. O valor residual é decidido pela equipe; não registrar antes da decisão.
3. **Meta não atingida:** manter o índice atual (6 − 3) × 3 = 9, registrar os campos que causaram dificuldade (coluna Observações) e abrir item de melhoria no backlog.
4. Atualizar os critérios de conclusão da FT-67 e movê-la para **In Review** para conferência da equipe.