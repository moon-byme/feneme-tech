# FT-101 — Acessibilidade nas telas de comparação, mapa e cadastro

| Campo | Valor |
|---|---|
| Issue | [FT-101](https://feneme.atlassian.net/browse/FT-101) — épico FT-3 Usabilidade |
| Escopo (S5) | Login, cadastro de entrega, mapa (FT-120) e comparação térmica (FT-57) |
| Fora do escopo | Escolha persistida (FT-122), resumo (FT-100) e comparação de horários (FT-123), na FT-130/S6 |
| Rastreabilidade | CT-55 (Cenário 1), CT-56 (Cenário 2), CT-57 (Cenários 3, 4 e 5) |
| Execução | 21/12/2026, QA (João Paulo) |
| Base | `main` @ `e7973c2` + alterações desta branch |
| Navegador e viewports | Google Chrome (Playwright), 1280 × 900 e 360 × 800 |
| Ferramentas | axe-core 4 (regras WCAG 2.0/2.1/2.2 A e AA), navegação real por Tab/Shift+Tab/Enter, filtro de escala de cinza |
| Leitor de tela | Não houve leitor real nesta execução. Conferi o que ele lê: papéis, `aria-live`, `aria-describedby` e foco. Fica pendente uma conferência rápida com NVDA (seção 5). |

## 1. Situação inicial (antes das alterações)

| Verificação | Resultado |
|---|---|
| axe-core | Contraste insuficiente no login (3 elementos: `.eyebrow`, `.muted`, `.footnote`) e no painel do Gestor (rótulos `.eyebrow`, `.muted`, dica da data/hora, rótulos dos cartões, rodapé) |
| Foco visível | Campos e listas só mudavam de borda e sombra clara (sombra `#e2f1e9`, contraste 1,17:1 com o branco); botões e links dependiam do contorno padrão do navegador. Em 43 de 47 paradas de Tab no painel não havia contorno de foco definido pelo sistema |
| Erro no cadastro (origem = destino) | Mensagem exibida, mas o foco ficava no botão e o campo não apontava para a mensagem (`aria-describedby` ausente) |
| Erro da data/hora | O campo apontava só para a dica, não para a mensagem de erro |
| Resultado da comparação | A região `aria-live` era criada junto com o resultado, e por isso costuma não ser anunciada. Quando anunciada, leria o painel inteiro |
| Mapa | A legenda trazia só origem e destino. As rotas tinham número no traçado e na lista, mas a legenda não explicava as cores |
| Rota esmaecida | Opacidade de 70% no item inteiro, o que reduz o contraste do texto |
| 360 px | Sem rolagem horizontal no login e no painel |

## 2. Alterações

| Arquivo | Alteração | Critério |
|---|---|---|
| `frontend/src/styles.css` | Contorno de foco único (`3px solid #1a73e8`, contraste 4,5:1 com o branco e 4,2:1 com o fundo) em links, botões, `summary` e campos | Cenário 2 |
| `frontend/src/styles.css` | Cores de texto secundário ajustadas para contraste ≥ 4,5:1 (`--muted` `#5b6a65`, `.eyebrow` `#357a60`, rótulos `#56655f`, rodapé) | Cenários 1 e 5 |
| `frontend/src/styles.css` | Rota esmaecida muda só a borda e o fundo, sem reduzir o contraste do texto; campo inválido ganha borda vermelha | Cenário 1 |
| `frontend/src/App.tsx` | Cadastro: ao barrar o envio, o foco vai para o destino ou para a data/hora, e o campo aponta para a mensagem (`aria-describedby`). Login: os campos apontam para a mensagem de erro | Cenário 3 |
| `frontend/src/components/AutomaticRoutes.tsx` | Região de status sempre presente (`role="status"`, `aria-live="polite"`), com texto curto: "Buscando rotas…" e depois "3 rotas encontradas para a entrega N. Rota 2 indicada: menor exposição ao calor." (mais avisos de poucas rotas e de comparação incompleta). Saiu o `aria-live` do painel inteiro | Cenário 4 |
| `frontend/src/components/RouteMap.tsx` | Legenda textual do mapa: "Rota 1: linha azul com o número 1", e assim por diante | Cenário 1 |
| `frontend/cypress/e2e/acessibilidade.feature` + steps | 5 cenários `@R3 @FT-101`, um para cada critério de aceite | Todos |
| `frontend/package.json` e `.github/workflows/ci.yml` | Script `npm run e2e:a11y` e passo no CI para rodar os cenários `@FT-101` a cada PR | Todos |

## 3. Resultado por critério de aceite

| Cenário | Verificação | Resultado |
|---|---|---|
| **1. Comparação sem cor** | Na captura em escala de cinza, cada rota tem número no círculo, "Rota N" e o nome das rodovias. A rota destacada tem o selo "Menor exposição ao calor" e a recomendação "Escolha a Rota 2". A legenda do mapa e o guia "Como interpretar" estão em texto, e o tempo acima do limite também | **Atende** |
| **2. Teclado** | Login com 4 paradas e painel com 83 paradas, percorridos com Tab, todas com contorno de foco definido. A ordem segue a leitura da página, e o Tab volta ao início sem prender o foco em nenhum componente. Shift+Tab volta ao controle anterior. "Gerar rotas", seleção da rota (Enter → `aria-pressed="true"` e "destacada") e o guia (`summary` + Enter) funcionam pelo teclado | **Atende** (o mapa do Google real não foi testado: seção 5) |
| **3. Erro anunciado** | Origem = destino: foco no destino, `aria-invalid="true"`, `aria-describedby="destination-error"` e mensagem com `role="alert"`. Saída fora da janela: foco na data/hora, `aria-describedby="departure-hint departure-error"` | **Atende** |
| **4. Avisos e resultado anunciados** | A região de status já existe antes da busca (vazia) e recebe o resumo do resultado. A falha da API de rotas aparece em `role="alert"`, e "Mapa indisponível" em `role="status"` | **Atende** (conferência em leitor real pendente: seção 5) |
| **5. 360 px e regressão** | Sem rolagem horizontal no login, no painel com a comparação aberta e na área do Motorista. axe-core sem violações nos 2 viewports. A verificação de tela do Q-11 continua em 20/20 | **Atende** (a regressão Cypress das FT-37/FT-82 precisa rodar no CI: seção 5) |

**axe-core depois das alterações:** 0 violações no login e no painel com a comparação aberta (1280 e 360 px), 0 com uma rota destacada e 0 na área do Motorista em 360 px.

Evidências em `docs/qa/sprint-5/ft101/`:
- `auditoria-antes.json`, `auditoria-depois.json` e `auditoria-depois-teclado-e-anuncios.json`, com cada parada de Tab, o resultado do axe, os campos com erro e as regiões de anúncio;
- as capturas `ft101-comparacao-escala-de-cinza.png`, `ft101-comparacao-360px.png` e `ft101-rota2-destacada-teclado.png`;
- o script `auditoria_acessibilidade.py`, para repetir a auditoria.

## 4. Testes automatizados

- **Novo cenário Cucumber:** `frontend/cypress/e2e/acessibilidade.feature` (`@R3 @FT-101`), com 5 cenários. O Cypress não simula a tecla Tab, então a navegação real fica no script de auditoria. O cenário confere a semântica: botões nativos, nenhum `tabindex` positivo, `aria-pressed`, a regra de foco e a associação dos erros.
- **Build do frontend:** `tsc -b && vite build` OK.

## 5. Limitações e pendências

1. **Leitor de tela real.** Não havia NVDA ou outro leitor no ambiente. Conferi o que ele recebe (papéis, regiões ao vivo, descrições e foco), mas falta uma conferência rápida no Windows com NVDA e Chrome:
   - cadastrar com origem = destino e ouvir o erro;
   - gerar rotas e ouvir "3 rotas encontradas… Rota 2 indicada…".
2. **Mapa do Google real.** O ambiente usa o substituto do mapa, o mesmo do Cypress da US-18. O mapa real tem controles próprios de teclado. Vale conferir na homologação que o Tab entra e sai do mapa sem ficar preso.
3. **Cypress.** O binário não pôde ser baixado no ambiente de execução, então os cenários novos ainda não rodaram. Esta branch adiciona o script `npm run e2e:a11y` e um passo no CI (`Run accessibility scenarios (@FT-101)`): a primeira execução real será a do CI da PR. A regressão de 360 px das FT-37/FT-82 já roda no CI pelo `@smoke`.
4. A extensão para as telas da S6 continua na FT-130.
