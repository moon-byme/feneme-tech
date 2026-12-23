# Feneme

Sistema web para gestão de entregas no transporte de alimentos, desenvolvido como projeto acadêmico. O Feneme busca apoiar a organização das operações logísticas, reunindo informações sobre entregas, responsáveis e, nas próximas etapas, dados climáticos e informações de trajetos.

> **Release 3 publicada · [v3.0.0](https://github.com/moon-byme/feneme-tech/releases/tag/v3.0.0)** · [Homologação](https://feneme-homologacao.onrender.com/) · [Notas da versão](docs/releases/release-3/release-notes.md)

## Sumário

- [Visão geral](#visão-geral)
- [Estado atual do projeto](#estado-atual-do-projeto)
- [Funcionalidades implementadas](#funcionalidades-implementadas)
- [Funcionalidades previstas](#funcionalidades-previstas-ou-ainda-não-disponíveis)
- [Arquitetura e funcionamento](#arquitetura-e-funcionamento)
- [Tecnologias utilizadas](#tecnologias-utilizadas)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Executar localmente](#executar-localmente)
- [API disponível](#api-disponível)
- [Testes e qualidade](#testes-e-qualidade)
- [Processo de desenvolvimento](#processo-de-desenvolvimento)
- [Equipe e papéis](#equipe-e-papéis)
- [Documentação complementar](#documentação-complementar)

## Visão geral

O transporte de alimentos envolve fatores como origem, destino, duração do deslocamento, características da carga e condições de temperatura. A falta de integração dessas informações pode dificultar o planejamento logístico e aumentar o risco de atrasos, perdas de qualidade e prejuízos.

O Feneme está sendo desenvolvido para apoiar a gestão dessas operações por meio de uma aplicação web. A proposta contempla dois perfis principais:

- **Gestor:** organiza as entregas, consulta os registros e atribui motoristas.
- **Motorista:** consulta suas entregas e atualiza manualmente o status conforme o andamento do transporte.

O sistema está sendo desenvolvido incrementalmente, em releases e sprints. Por isso, nem todas as funcionalidades previstas para o produto estão necessariamente disponíveis na versão atual.

## Estado atual do projeto

A Release 1 estabeleceu o fluxo básico de autenticação e gestão de entregas. O repositório já contém uma aplicação integrada, com frontend React, backend Django e persistência em PostgreSQL.

Na versão analisada, o fluxo funcional implementado permite:

1. autenticar usuários com perfil Gestor ou Motorista;
2. cadastrar entregas como Gestor;
3. consultar as entregas como Gestor;
4. consultar os motoristas cadastrados;
5. atribuir uma entrega a um Motorista;
6. permitir que cada Motorista consulte somente as entregas atribuídas à própria conta;
7. atualizar manualmente o status dessas entregas e persistir cada alteração no histórico (FT-48; pendente de QA e aceite do PO).

Na Release 3, o Gestor pode visualizar até três rotas no mapa e comparar a exposição térmica estimada da carga. A proposta para a Release 4 inclui salvar a escolha e disponibilizar a rota ao Motorista.

- **Sprint 5** · [Review](docs/sprints/sprint-5/ata-review-sprint-5.md) · [Aceite e homologação](docs/sprints/sprint-5/aceite-po-sprint-5.md) · [Prioridades da Sprint 6](docs/sprints/sprint-5/backlog-po-review.md)
- **Fechamento da R3** · [Métricas](docs/releases/release-3/relatorio-metricas.md) · [Qualidade e riscos](docs/releases/release-3/relatorio-qualidade.md) · [Pipeline e implantação](docs/releases/release-3/relatorio-pipeline.md) · [Transição para a R4](docs/releases/release-3/passagem-bastao-po-devops.md)

## Funcionalidades implementadas

As funcionalidades abaixo foram identificadas no código disponível no repositório analisado.

### Autenticação e contas

- Login por nome de usuário e senha.
- Autenticação baseada em tokens JWT.
- Identificação do perfil do usuário no retorno da autenticação.
- Perfis de acesso Gestor e Motorista.
- Encerramento da sessão pela interface.
- Tratamento de sessão expirada ou token inválido.
- Criação de contas por meio da administração do Django ou de comando administrativo.
- Não existe cadastro público de usuários na interface.

### Gestão de entregas — Gestor

- Cadastro de entrega com origem, destino e descrição da carga.
- Consulta das entregas cadastradas.
- Exibição dos dados da entrega e de seu status.
- Consulta de contas ativas com perfil Motorista.
- Atribuição e reatribuição de uma entrega a um Motorista válido enquanto ela não estiver `ENTREGUE` (FT-139).

### Consulta de entregas — Motorista

- Consulta das entregas atribuídas ao usuário autenticado.
- Exibição do identificador, origem, destino, descrição da carga e status.
- Atualização manual da listagem por meio do botão de atualização.
- Exibição de estado de carregamento, erro e lista vazia.
- Isolamento dos dados: o Motorista não consulta entregas atribuídas a outras contas.

### Atualização manual de status — FT-48 / US-11

- Somente o Motorista atribuído altera o status, seguindo `PENDENTE → EM_TRANSPORTE → ENTREGUE`.
- Não são permitidos saltos, retornos, repetição do mesmo estado ou mudanças após `ENTREGUE`.
- A interface oferece a próxima transição, informa carregamento, sucesso e erro e desabilita entregas finalizadas.
- Status e histórico são gravados em uma transação com bloqueio da entrega no PostgreSQL.
- Cada evento registra entrega, estado anterior, novo estado, Motorista e data/hora; ordenação por `changed_at, id`.
- O Gestor consulta o status persistido na listagem existente, sem controles de alteração.
- A FT-49 oferece o acompanhamento do status atual; a FT-59 disponibiliza a consulta cronológica dos eventos efetivamente registrados.

Execução, decisões e evidências da FT-48: [PR #41](https://github.com/moon-byme/feneme-tech/pull/41), com resultados dos testes, e [CI #260](https://github.com/moon-byme/feneme-tech/actions/runs/44357992089) no commit `1b68903`. O roteiro de verificação de persistência após reinício está em [`backend/verify_delivery_status_restart.py`](backend/verify_delivery_status_restart.py).

### Histórico de status 

- O Gestor seleciona **Consultar histórico** no cartão de uma entrega; a interface consulta a API e apresenta os eventos existentes em ordem cronológica (data/hora e ID).
- Cada evento mostra status anterior, novo status, Motorista responsável pela alteração e data/hora; somente transições realmente persistidas pela FT-48 aparecem.
- Uma entrega sem transições exibe **Ainda não há mudanças de status registradas para esta entrega** e mostra seu status atual.
- **Atualizar histórico** busca os dados novamente. Após sair e autenticar-se, os mesmos eventos permanecem disponíveis.
- Apenas Gestor autenticado consulta o histórico; Motorista recebe 403, anônimo 401 e entrega inexistente 404. A API é somente leitura e não altera transições.
- Sem GPS, ocorrência detalhada, rota escolhida ou indicadores térmicos (ampliações previstas para a FT-122).

### Lista única de cidades — FT-113 / US-14

- Origem e destino da entrega são escolhidos em uma lista fechada de 26 cidades (13 estados + DF, decisão D5 da FT-112), exposta em `GET /api/cidades/` com nome, UF e coordenadas.
- A previsão do clima (FT-47) usa a mesma lista; a lista própria do clima (`weather/locations.py`) foi removida e Sousa-PB saiu.
- A API só aceita `origin_city` e `destination_city` (IDs da lista); origem igual ao destino e cidade inexistente são rejeitadas com erro de validação. Os textos `origin`/`destination` passam a ser preenchidos a partir da cidade.
- Entregas antigas em texto livre foram vinculadas às cidades pela migração `0005`; as não reconhecidas ficam com `needs_review` e aparecem com a etiqueta **revisar cidades**.

### Catálogo de tipos de carga — FT-114 / US-15

- Catálogo somente leitura com 7 tipos de carga (decisão D4 da FT-112): tomate, frangos de corte, suínos, bovinos zebuínos, medicamentos de temperatura ambiente, amostras biológicas e cosméticos.
- Cada tipo mostra categoria, limite de referência em °C, o que a fonte diz, a fonte (link) e o tipo de fonte; cosméticos aparecem como **limite derivado**.
- Critério de entrada: limite ≥ 20 °C e fonte verificável, porque o Feneme considera transporte sem refrigeração.
- Dados carregados por migração (`catalog/seed.py`); a API não aceita criação, edição nem exclusão (405).

### Tipo de carga e data/hora de saída — FT-117 / US-16

- O cadastro da entrega exige o tipo de carga, escolhido no catálogo da US-15 (`cargo_type`), e a data e hora de saída (`departure_at`).
- RN-09: a saída deve ficar entre agora + 1 h e agora + 5 dias, no fuso America/Sao_Paulo; fora desse intervalo a API e a interface rejeitam com mensagem explicativa.
- O cartão da entrega mostra o tipo de carga, o limite de referência e a saída. Entregas anteriores à US-16 ficam com os dois campos nulos e aparecem como "não informados" (migração `0006`).

### Segurança e autorização

- As permissões são verificadas no backend, não apenas na interface.
- Operações exclusivas do Gestor são bloqueadas para Motoristas.
- A listagem e a consulta individual de entregas aplicam o filtro de acordo com o usuário autenticado.
- Uma consulta individual de entrega não atribuída ao Motorista retorna `404`, evitando expor se o registro existe.
- A atribuição exige uma conta ativa com perfil Motorista.

### Geração automática de rotas — FT-118 / US-17

- O Gestor solicita até três rotas distintas para as cidades da entrega; distância, duração, rodovias e polilinha são retornadas pelo backend.
- Configuração e testes: [rotas automáticas (FT-118)](docs/devops/rotas-automaticas.md). O isolamento de transporte, cache e falhas está descrito na [matriz da FT-121](docs/devops/ft-121-confiabilidade-routes.md). O mapa das rotas foi integrado pela FT-120. O fluxo manual foi retirado na FT-119; os registros históricos permanecem arquivados no banco e acessíveis pela administração.

### Comparação térmica e acessibilidade

A US-09 (FT-57) compara a exposição ao calor e destaca a rota de menor exposição. A FT-101 inclui melhorias de acessibilidade no login, cadastro, mapa e comparação.

Consulte o [relatório do pipeline da R3](docs/releases/release-3/relatorio-pipeline.md) e o [guia de homologação](docs/devops/homologacao.md).

## Funcionalidades previstas ou ainda não disponíveis

> **Mudança de escopo em 16/11/2026.** Após a Sprint Review da Sprint 2, a equipe aprovou uma nova linha do produto: o Feneme passa a comparar até 3 rotas reais entre cidades de uma lista fechada e a indicar qual delas expõe menos a carga ao calor, conforme o tipo de carga e o horário de saída. O Gestor decide. Detalhes completos em [`docs/produto/escopo-r3-r4.md`](docs/produto/escopo-r3-r4.md) e no Jira ([FT-112](https://feneme.atlassian.net/browse/FT-112)).

As funcionalidades abaixo permanecem **planejadas, não implementadas**:

| Funcionalidade | Jira | Sprint |
| --- | --- | --- |
| Registro da rota escolhida pelo Gestor | FT-122 (US-19) | 6 |
| Comparação de horários de saída | FT-123 (US-20) | 6 |
| Resumo completo da entrega, após o registro da escolha | FT-100 | 6 |
| Extensão de acessibilidade à escolha, resumo e horários | FT-130 | 6 |
| Automação da cobertura do backend no CI | FT-127 | 6 |

**Fluxo manual substituído (FT-119):** o cadastro e a comparação manual de trajetos (`RouteAlternative`, FT-46/FT-56) foram removidos da interface e da API. Os registros existentes, seus vínculos e datas foram preservados e arquivados; não são apagados.

**Continua fora do escopo:** GPS e rastreamento em tempo real, sensores e temperatura medida da carga, modelagem de veículo refrigerado e aplicativo nativo. A temperatura usada é sempre a **prevista do ambiente**.

## Arquitetura e funcionamento

O projeto utiliza uma arquitetura web com frontend separado do backend durante o desenvolvimento, mas com a interface compilada sendo servida pelo Django na execução integrada.

### Visão geral

```text
Navegador
   |
   v
Frontend React + TypeScript
   |
   | Requisições HTTP / JSON
   | Token JWT no cabeçalho Authorization
   v
Backend Django + Django REST Framework
   |
   +---- accounts
   |       - autenticação
   |       - perfis
   |       - permissões
   |
   +---- deliveries
   |       - cadastro e consulta
   |       - atribuição de motoristas
   |       - regras de acesso
   |
   v
PostgreSQL
   - usuários e perfis
   - entregas
```

### Backend

O backend é uma aplicação Django organizada em dois apps principais:

- `accounts`: complementa o usuário do Django com o perfil de acesso, implementa a autenticação customizada que inclui o papel no token e disponibiliza a listagem de motoristas.
- `deliveries`: contém o modelo de entrega, serializers, validações, endpoints e regras de autorização para consulta e atribuição.

O Django REST Framework disponibiliza a API em `/api/`. A autenticação da API utiliza JWT, com tokens de acesso e renovação.

### Frontend

O frontend utiliza React com TypeScript. O componente principal `App.tsx` controla o login, a sessão e a área do Gestor. A área do Motorista está separada em `components/MotoristaHome.tsx`. A comunicação HTTP com a API está centralizada em `api.ts`, enquanto os tipos compartilhados ficam em `types.ts`.

Durante o desenvolvimento, o Vite pode servir a interface separadamente. Na execução integrada documentada, o comando de build gera os arquivos estáticos em `frontend/dist/`, e o Django entrega a interface e os recursos estáticos.

### Banco de dados

O sistema utiliza PostgreSQL. Entre os dados persistidos estão:

- usuários do Django;
- perfil de cada usuário, relacionado ao usuário por uma relação um-para-um;
- entregas, incluindo origem, destino, descrição da carga, motorista atribuído, usuário criador, status e datas de criação/atualização;
- eventos de histórico de status, associados à entrega e ao Motorista responsável, com estados anterior/novo e data/hora.

O motorista atribuído pode ser nulo, permitindo que uma entrega permaneça sem responsável até que o Gestor faça a atribuição.

## Tecnologias utilizadas

| Camada | Tecnologia |
|---|---|
| Linguagem do backend | Python |
| Framework backend | Django |
| API | Django REST Framework |
| Autenticação | Simple JWT |
| Banco de dados | PostgreSQL |
| Linguagem do frontend | TypeScript |
| Biblioteca frontend | React |
| Ferramenta de desenvolvimento/build frontend | Vite |
| Versionamento | Git e GitHub |
| Integração contínua | GitHub Actions |

A Open-Meteo faz parte da proposta do produto, mas não deve ser considerada uma integração ativa na versão de código aqui documentada.

## Estrutura do repositório

```text
feneme-tech/
├── .github/
│   ├── ISSUE_TEMPLATE/          # Modelos de issues
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── ci.yml               # Pipeline de integração contínua
├── backend/
│   ├── accounts/                # Contas, perfis, autenticação e permissões
│   ├── config/                  # Configurações e rotas do Django
│   ├── deliveries/              # Entregas, API, validações e testes
│   ├── manage.py
│   └── requirements.txt
├── docs/
│   ├── Feneme_Definition_of_Done_Preenchida (5).xlsx # Planilha de DoD
│   ├── img/
│   │   └── Burndown Sprint 1.png
│   ├── modelos/                 # Modelos de documentação
│   ├── releases/                # Registros históricos por release
│   │   └── release-1/
│   │       ├── ata-retrospectiva-release-1-feneme.md
│   │       └── relatorio-pipeline.md
│   └── sprints/                 # Documentação histórica por sprint
│       ├── sprint-0/
│       │   ├── ata-criacao-projeto-09-10-2026.md
│       │   └── ata-retrospectiva-19-10-2026.md
│       ├── sprint-1/
│       │   ├── ata-planejamento-retrospectiva-sprint-1.md
│       │   ├── ata-review.md
│       │   ├── ata-retrospectiva.md
│       │   ├── dod-sprint-1.md
│       │   └── metricas-e-impedimentos.md
│       └── sprint-2/
│           ├── fontes/
│           │   ├── acordos-de-trabalho.typ
│           │   ├── ata-planning.typ
│           │   ├── ata-review.typ
│           │   ├── ata-retrospectiva.typ
│           │   ├── calendario-cerimonias.typ
│           │   └── metricas-e-impedimentos.typ
│           ├── ata-planning.pdf
│           ├── ata-review.pdf
│           ├── acordos-de-trabalho.pdf
│           ├── burndown-sprint-2.png
│           ├── calendario-cerimonias.pdf
│           ├── metricas-e-impedimentos.pdf
│           └── velocity-sprint-2.png
├── evidencias/                  # Evidências de validações e execuções
├── frontend/
│   ├── src/
│   │   ├── components/           # Componentes da interface
│   │   ├── App.tsx               # Fluxo principal e área do Gestor
│   │   ├── api.ts                # Comunicação com a API
│   │   ├── main.tsx              # Inicialização do React
│   │   ├── styles.css            # Estilos
│   │   └── types.ts              # Tipos TypeScript
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.ts
├── .env.example                  # Exemplo de variáveis do backend
├── CONTRIBUTING.md               # Orientações de contribuição
├── iniciar.ps1                   # Inicialização integrada no Windows
├── README.md
└── README_IMPLEMENTACAO_SPRINT1.md # Guia detalhado de implementação da R1
```

Arquivos gerados, como `frontend/dist/`, e ambientes virtuais locais não precisam ser versionados. O arquivo `.env` contém configurações locais e não deve ser enviado ao repositório.

## Executar localmente

O procedimento detalhado de instalação e execução está no documento [`README_IMPLEMENTACAO_SPRINT1.md`](README_IMPLEMENTACAO_SPRINT1.md). Ele descreve a configuração do PostgreSQL, das variáveis de ambiente, do Python, do Node.js, a criação de usuários e a inicialização do servidor.

### Pré-requisitos

- Python 3.12 ou superior.
- Node.js 22 ou superior, com npm.
- PostgreSQL 14 ou superior.
- Git.

### Resumo da preparação

1. Clone o repositório e entre na pasta do projeto.
2. Crie um banco PostgreSQL e um usuário para a aplicação.
3. Copie `.env.example` para `.env` e configure as credenciais locais do banco e a chave secreta do Django.
4. Crie o ambiente virtual Python e instale `backend/requirements.txt`.
5. Instale as dependências do frontend e gere o build.
6. Aplique as migrações do Django.
7. Crie um superusuário e as contas de demonstração necessárias.

Exemplo dos comandos de instalação, a partir da raiz do repositório:

```powershell
python -m venv backend/.venv
.\backend\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt

Push-Location frontend
npm.cmd install
npm.cmd run build
Pop-Location

.\backend\.venv\Scripts\python.exe backend/manage.py migrate
.\backend\.venv\Scripts\python.exe backend/manage.py createsuperuser
```

Depois de configurar o ambiente e criar as contas, no Windows é possível iniciar a aplicação integrada com:

```powershell
.\iniciar.ps1
```

A aplicação fica disponível em:

- Interface web: `http://localhost:8000/`
- API: `http://localhost:8000/api/`
- Administração Django: `http://localhost:8000/admin/`

O script `iniciar.ps1` recompila o frontend, aplica as migrações e inicia o servidor Django. O PostgreSQL precisa estar em execução e o arquivo `.env` precisa estar configurado.

Para instruções completas, incluindo a configuração do PostgreSQL, comandos para Linux/macOS e criação de usuários Gestor e Motorista, consulte o guia de implementação.

## API disponível

As rotas abaixo correspondem à implementação identificada no backend atual.

| Método | Endpoint | Acesso | Descrição |
|---|---|---|---|
| `POST` | `/api/auth/login/` | Público | Autentica usuário e retorna tokens e dados básicos do perfil. |
| `POST` | `/api/auth/refresh/` | Conforme configuração JWT | Renova o token de acesso a partir do refresh token. |
| `GET` | `/api/health/` | Público | Estado da aplicação e do banco e commit implantado (homologação, FT-110). |
| `GET` | `/api/drivers/` | Gestor | Lista contas ativas com perfil Motorista. |
| `GET` | `/api/deliveries/` | Gestor e Motorista | Gestor consulta todas; Motorista consulta somente as próprias entregas atribuídas. |
| `POST` | `/api/deliveries/` | Gestor | Cadastra uma entrega. |
| `GET` | `/api/deliveries/{id}/` | Gestor e Motorista | Consulta uma entrega, respeitando o isolamento por Motorista. |
| `POST` | `/api/deliveries/{id}/update-status/` | Motorista atribuído | Recebe `{"status":"EM_TRANSPORTE"}` ou `{"status":"ENTREGUE"}` e retorna a entrega atualizada. |
| `GET` | `/api/cidades/` | Gestor e Motorista | Lista as 26 cidades da lista única (nome, UF, rótulo, slug e coordenadas), somente leitura. |
| `GET` | `/api/tipos-carga/` | Gestor e Motorista | Lista os tipos de carga com limite de temperatura, referência e fonte (somente leitura). |
| `GET` | `/api/deliveries/{id}/status-history/` | Gestor | Retorna `delivery_id`, `current_status` e `history` (eventos em ordem cronológica), sem permitir alteração. |
| `POST` | `/api/deliveries/{id}/assign-driver/` | Gestor | Atribui ou reatribui um Motorista à entrega; recusa com 400 se ela já estiver `ENTREGUE`. |

### Exemplo de cadastro de entrega

`origin_city` e `destination_city` são os `id` retornados por `GET /api/cidades/`; `cargo_type` é o `id` de `GET /api/tipos-carga/`; `departure_at` segue a RN-09 (entre agora + 1 h e agora + 5 dias):

```json
{
  "origin_city": 2,
  "destination_city": 1,
  "cargo_description": "Tomates para o atacado",
  "cargo_type": 1,
  "departure_at": "2026-12-05T08:00:00-03:00"
}
```

### Exemplo de atribuição de motorista

```json
{
  "driver_id": 3
}
```

A API utiliza JSON. Nas rotas protegidas, o cliente deve enviar o token de acesso no cabeçalho:

```text
Authorization: Bearer <access_token>
```

As operações de atualização e exclusão de entregas não estão habilitadas no `DeliveryViewSet` atual.

## Testes e qualidade

Os testes automatizados do backend estão distribuídos nos apps `accounts` e `deliveries`. Eles verificam aspectos como:

- autenticação e respostas para credenciais inválidas;
- autorização de operações conforme o perfil;
- cadastro e consulta de entregas;
- atribuição de motoristas;
- isolamento de dados entre motoristas;
- bloqueio de acesso a entregas não atribuídas ao usuário.

Para executar as verificações localmente, a partir da raiz:

```powershell
.\backend\.venv\Scripts\python.exe backend/manage.py check
.\backend\.venv\Scripts\python.exe backend/manage.py test --noinput

Push-Location frontend
npm.cmd run build
Pop-Location
```

Os testes do Django utilizam um banco de testes separado. O usuário PostgreSQL configurado para a execução local precisa ter permissão para criar o banco temporário de testes.

### Integração contínua

O workflow `.github/workflows/ci.yml` é executado em pushes para qualquer branch e em Pull Requests para a `main`, além de permitir execução manual.

| Job | O que verifica |
|---|---|
| `Backend - Django checks and tests` | Instala dependências, sobe PostgreSQL no runner, executa `manage.py check` e a suíte de testes do Django |
| `Frontend - build and tests` | Instala dependências e gera o build de produção (`tsc -b && vite build`); não há testes unitários de frontend configurados |
| `E2E - Cucumber/Cypress (@smoke)` | Sobe backend e frontend integrados e executa os cenários `@smoke`, `@FT-119` (desativação do fluxo manual), `@US-18` (mapa das rotas, com Google simulado), `@R1` (regressão da Sprint 1) e `@US-08` (Open-Meteo); publica relatório e capturas de falha como artefato |
| `Segurança - segredos fora do repositório` | Falha se houver chave do Google, chave privada, `.env` versionado ou URL de banco com senha |
| `Deploy - homologação (Render)` | Só em push na `main` e só depois que todos os jobs acima passam: dispara o deploy no Render e espera `/api/health/` responder com o commit implantado |

**Proteção da `main` (desde 04/11/2026):** alterações entram apenas por Pull Request, com 1 aprovação de outro integrante e os três jobs acima como checagens obrigatórias; as regras valem também para administradores. Detalhes em [`docs/devops/protecao-main.md`](docs/devops/protecao-main.md).

**Regressão do legado:** os antigos cenários CT-06, CT-07, CT-18 e CT-19 de cadastro/comparação manual foram substituídos pela verificação de corte da FT-119 (`@FT-119`).

**Homologação (FT-110):** cada integração na `main` com CI verde é implantada automaticamente no Render (plano gratuito). URL, segredos, configuração inicial, reprodução e rollback em [`docs/devops/homologacao.md`](docs/devops/homologacao.md).

O histórico do pipeline da Release 1 está em [`docs/releases/release-1/relatorio-pipeline.md`](docs/releases/release-1/relatorio-pipeline.md).

### Critérios de qualidade

A equipe deve acompanhar os critérios definidos no Plano de Qualidade, [Plano de Testes](docs/qa/planos-de-teste/) e Definition of Done (DoD). Uma issue não deve ser considerada concluída apenas porque o código foi implementado: os critérios de aceitação, evidências, testes e validação do responsável devem ser conferidos conforme o processo da equipe.

## Processo de desenvolvimento

O desenvolvimento é organizado em releases e sprints, com acompanhamento das atividades no Jira e versionamento no GitHub.

Fluxo recomendado:

1. Consultar a issue e os critérios de aceitação no Jira.
2. Criar uma branch a partir da `main`.
3. Implementar uma alteração relacionada à issue.
4. Executar os testes e verificações aplicáveis.
5. Abrir um Pull Request para a `main`, relacionando a issue.
6. Aguardar revisão e aprovação conforme as regras acordadas pela equipe.
7. Verificar a conclusão bem-sucedida da CI antes da integração.
8. Atualizar o Jira e registrar evidências e documentação pertinentes.

Convenções de branch, commits e Pull Requests estão descritas em [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Equipe e papéis

###  Release 1

| Integrante | Papel |
|---|---|
| José Araújo Agra Neto | Product Owner / DevOps |
| João Paulo de Araujo | Scrum Master |
| Lethycia Zenaide Queiroz Melo | QA |

### Release 2

| Integrante | Papel |
|---|---|
| João Paulo de Araujo | Product Owner / DevOps |
| Lethycia Zenaide Queiroz Melo | Scrum Master |
| José Araújo Agra Neto | QA |

### Release 3

| Integrante | Papel |
|---|---|
| Lethycia Zenaide Queiroz Melo | Product Owner  / DevOps |
| José Araújo Agra Neto | Scrum Master |
| João Paulo de Araujo | QA |

### Release 4

| Integrante | Papel |
|---|---|
| José Araújo Agra Neto | Product Owner / DevOps |
| João Paulo de Araujo | Scrum Master |
| Lethycia Zenaide Queiroz Melo | QA |
### Responsabilidades

- **Product Owner (PO):** define e prioriza os requisitos do produto, mantém o Product Backlog, esclarece dúvidas sobre as necessidades dos usuários e valida o incremento conforme os critérios de aceitação.
- **Scrum Master (SM):** facilita os eventos Scrum, acompanha o andamento da sprint, promove a comunicação da equipe e auxilia na identificação e remoção de impedimentos.
- **Quality Assurance (QA):** planeja e executa verificações de qualidade, acompanha os critérios de aceitação, registra defeitos e evidências e verifica correções e regressões.
- **DevOps:** apoia a infraestrutura e os ambientes de desenvolvimento, o versionamento, a integração contínua, os processos de build e a confiabilidade do fluxo de entrega.

Todos os integrantes podem colaborar com o desenvolvimento, revisão e validação das funcionalidades. A atribuição de um papel define responsabilidades principais na release, não impede a colaboração dos demais.

## Documentação complementar

- [Pendências por integrante para a apresentação](docs/sprints/sprint-4/pendencias-apresentacao.md) e [decisões de preparação do PO](docs/sprints/sprint-4/decisoes-po-pre-planning.md).
- [Preparação de PO e DevOps da Planning 4](docs/sprints/sprint-4/preparacao-po-devops.md): backlog, DoR, DoD, dependências e decisões para 01/12/2026.
- [Roteiro para apresentar na Planning](docs/sprints/sprint-4/roteiro-apresentacao-po-devops.md) e [plano de PO/DevOps da Release 3](docs/releases/release-3/plano-po-devops.md), com [linha de base de DevOps](docs/releases/release-3/linha-base-devops.md).
- [Ata da Planning 4](docs/sprints/sprint-4/ata-planning-sprint-4.md) e [métricas R1/R2 e ações de melhoria R3](docs/sprints/sprint-4/metricas-e-acoes.md): modelos e acompanhamento a completar com decisões e resultados reais.
- [Ata da Planning 5](docs/sprints/sprint-5/ata-planning-sprint-5.md): registro da reunião de 15/12/2026, com backlog aprovado, capacidade, Sprint Goal e alinhamento da DoD.

- [`README_IMPLEMENTACAO_SPRINT1.md`](README_IMPLEMENTACAO_SPRINT1.md): guia detalhado de instalação, configuração, execução, endpoints e implementação da Sprint 1.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): fluxo de contribuição, convenções de branches, commits e Pull Requests.
- [`docs/modelos/`](docs/modelos/): modelos de histórias de usuário, bugs e documentação relacionada.
- [`docs/sprints/`](docs/sprints/): registros de planejamento, revisão, retrospectiva, Definition of Done, métricas e impedimentos das sprints.
- [Sprint 0](docs/sprints/sprint-0/): [criação do projeto em 09/10](docs/sprints/sprint-0/ata-criacao-projeto-09-10-2026.md) e [avaliação das pendências do planejamento em 19/10](docs/sprints/sprint-0/ata-retrospectiva-19-10-2026.md). A sprint foi dedicada ao planejamento e à estruturação do projeto, sem implementação de funcionalidades.
- [Sprint 1](docs/sprints/sprint-1/): [preparação em 19/10](docs/sprints/sprint-1/ata-planejamento-retrospectiva-sprint-1.md), [Review](docs/sprints/sprint-1/ata-review.md), [Retrospectiva](docs/sprints/sprint-1/ata-retrospectiva.md), [conferência da DoD](docs/sprints/sprint-1/dod-sprint-1.md) e [métricas e impedimentos](docs/sprints/sprint-1/metricas-e-impedimentos.md).
- [Sprint 4 — documentos do PO](docs/sprints/sprint-4/conferencia-po-devops-review.md): [registro funcional e aceite](docs/sprints/sprint-4/aceite-po-sprint-4.md) e [validação de rotas/mapa](docs/sprints/sprint-4/roteiro-validacao-mapa-real.md).
- [Sprint 2](docs/sprints/sprint-2/): [retrospectiva](docs/sprints/sprint-2/fontes/ata-retrospectiva.typ), [Review](docs/sprints/sprint-2/fontes/ata-review.typ) e [métricas e impedimentos](docs/sprints/sprint-2/fontes/metricas-e-impedimentos.typ) em fontes Typst.
- [Retrospectiva da Release 1](docs/releases/release-1/ata-retrospectiva-release-1-feneme.md): registro retrospectivo da reunião de 03/11/2026, elaborado em 10/11/2026, com avaliação do feedback e encaminhamentos para a Release 2.
- [Relatório do pipeline da Release 1](docs/releases/release-1/relatorio-pipeline.md): histórico do CI de 06 a 29/10/2026, com execuções, limitações, situação da proteção da `main` e dos PRs, e comparação com a R2.
- [Conferência de PO/DevOps da Release 1](docs/releases/release-1/conferencia-po-devops-r1.md): regularização retrospectiva de 25/11/2026 (aceites, Q-03, Q-08, Q-09, ressalvas da FT-45/FT-55, tag `v1.0.0` e riscos R01/R02), sem alterar os registros de 29/10.
- [Release 2](docs/releases/release-2/): [release notes da `v2.0.0`](docs/releases/release-2/release-notes.md), [relatório do pipeline](docs/releases/release-2/relatorio-pipeline.md), [aceite do PO da Sprint 3](docs/releases/release-2/aceite-po-sprint-3.md) e [reavaliação dos riscos](docs/releases/release-2/riscos-residuais.md).
- [Planilha de Definition of Done](docs/Feneme_Definition_of_Done_Preenchida%20%285%29.xlsx): arquivo preservado, com referência à aba "DoD da Sprint" na conferência da Sprint 1.
- [`evidencias/`](evidencias/): registros e relatórios de evidências de validação.
- [Nova linha do produto (R2 a R4)](docs/produto/escopo-r3-r4.md): funcionalidades novas, catálogo de cargas, lista de cidades e regras RN-01 a RN-10.
- [Spikes das rotas e da comparação térmica](docs/produto/spikes-rotas-google.md): resultados de 13–14/11/2026 e scripts em [`scripts/spikes/`](scripts/spikes/).
- [Google Maps Platform](docs/devops/google-maps-platform.md): chaves, cotas, alertas e uso no CI.
- [Homologação](docs/devops/homologacao.md): deploy automatizado no Render, segredos, rollback e limitações do plano gratuito.
- [Consolidação da FT-135](docs/devops/ft-135-consolidacao-evidencias.md): fontes, métricas Q-08/Q-09, publicação da R2 e registro de incidentes sem misturar universos.

As atas de 09/10 e os dois registros da reunião de 19/10 foram **elaborados retrospectivamente em 10/11/2026**. Os registros de 19/10 descrevem o mesmo encontro, com referências cruzadas: avaliação das pendências da Sprint 0 e preparação da Sprint 1, sem afirmar uma cerimônia independente de Sprint Retrospective.

---

**Feneme — Release 3 · v3.0.0**
