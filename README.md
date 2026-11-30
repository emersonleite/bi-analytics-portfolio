# Portfólio de Business Intelligence & Analytics Engineering

> **Perfil:** Engenheiro de Software (6 anos de experiência) em transição estratégica para **Consultoria de BI & Analytics Engineering**, unindo engenharia de backend, modelagem dimensional, pipelines de dados e visualização executiva de ponta a ponta.

---

## 📊 Progresso Geral da Trilha

<!-- PROGRESS_START -->

**Progresso Total:** `4%` (`8 / 180h` concluídas • `1 / 17` tarefas)

`[█░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 4%`

| Fase       | Escopo                                                 | Carga Horária |  Previsão  | Status |
| :--------- | :----------------------------------------------------- | :-----------: | :--------: | :----: |
| **Fase 1** | Modelagem Dimensional, Data Warehouse & SQL Analítico  |      40h      | Dias 1–10  | `20%`  |
| **Fase 2** | Power BI Core, Linguagem M, DAX & Governança (RLS)     |      56h      | Dias 11–24 |  `0%`  |
| **Fase 3** | Engenharia de Dados com Python (APIs/ETL) & Qlik Sense |      30h      | Dias 25–32 |  `0%`  |
| **Fase 4** | Construção, Publicação & Documentação dos 3 Projetos   |      54h      | Dias 33–45 |  `0%`  |

<!-- PROGRESS_END -->

## 🖥️ Ambiente & Arquitetura Resumida

- **Stack Principal:** PostgreSQL, MySQL, SQL Server, Python (Requests, Pandas, SQLAlchemy), Microsoft Power BI (DAX Avançado, Linguagem M, Service), Qlik Sense e RLS.
- **Ambiente Linux + Power BI:** Execução de scripts e bancos via Docker/Linux, com prototipação no Figma e Power BI Desktop via Máquina Virtual Windows leve (KVM/Virt-Manager ou `dockurr/windows`).

---

## 📊 Vitrine de Projetos (Dashboards Interativos)

| Projeto                                   | Problema de Negócio Resolvido                                  | Stack Técnica                          |                                      Documentação                                      | Previsão |
| :---------------------------------------- | :------------------------------------------------------------- | :------------------------------------- | :------------------------------------------------------------------------------------: | :------: |
| **01. Intelligence Comercial & Varejo**   | Faturamento, metas, YoY/MoM, ticket médio e Curva ABC          | Python • PostgreSQL • Power BI (DAX)   |   [Ver Docs](./02-projetos-dashboards-powerbi/01-comercial-vendas-varejo/README.md)    |  Dia 36  |
| **02. Gestão Financeira & DRE Gerencial** | DRE dinâmica, margens, fluxo de caixa e aging de inadimplência | SQL • Power Query (M) • DAX Financeiro | [Ver Docs](./02-projetos-dashboards-powerbi/02-financeiro-dre-inadimplencia/README.md) |  Dia 41  |
| **03. Operacional, Estoque & Governança** | Giro de estoque, cobertura, pricing e controle de acesso RLS   | Star Schema • Power BI • RLS           | [Ver Docs](./02-projetos-dashboards-powerbi/03-operacional-estoque-pricing/README.md)  |  Dia 45  |

## 🗄️ Bases de Dados Públicas & Armazenamento Local

> **Política de Versionamento (Git):** Arquivos de dados brutos (`.csv`, `.xlsx`, `.parquet`) **não são versionados** no GitHub para manter o repositório leve e limpo (regra já configurada no `.gitignore`). O repositório contém apenas os scripts ETL de ingestão, modelos DDL, documentação e dashboards finais.

### Onde salvar os arquivos localmente

1. Salve os datasets baixados dentro da subpasta `data/` de cada projeto (ex: `02-projetos-dashboards-powerbi/01-comercial-vendas-varejo/data/`).
2. Para leitura direta pelo Power BI Desktop dentro da VM Windows, copie os arquivos necessários para a pasta compartilhada `./shared-files` do ambiente Docker (`\\host.lan\Data` no Windows).

### Fontes de Dados por Projeto

| Projeto                       | Dataset Público                                 | Fonte / Link Direto                                                                          | Escopo Utilizado                                                                                                  |
| :---------------------------- | :---------------------------------------------- | :------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------- |
| **01. Comercial & Varejo**    | Brazilian E-Commerce Public Dataset (Olist)     | [Acessar no Kaggle](https://kaggle.com)                                                      | ~100 mil pedidos reais (9 tabelas relacionais) para modelagem Star Schema, YoY, MoM, Ticket Médio e Curva ABC.    |
| **02. Financeiro & DRE**      | Financial Sample Workbook + Credit Risk Dataset | [Microsoft Learn (Direto)](https://microsoft.com) • [Kaggle Receivables](https://kaggle.com) | Plano de contas gerencial, DRE matricial em DAX, margens, análise vertical/horizontal e _aging_ de inadimplência. |
| **03. Operacional & Estoque** | DataCo Smart Supply Chain Dataset               | [Acessar no Kaggle](https://kaggle.com)                                                      | Custos, pricing, giro de estoque, cobertura por centro de distribuição e regras de acesso regional (RLS).         |

---

## 📅 Cronograma Resumido das 4 Fases (180h / 45 Dias Úteis)

### Fase 1: Modelagem Dimensional, Data Warehouse & SQL Analítico (40h)

- **Dias 1–2 (8h):** [Modelagem de dados: desenvolvendo o modelo lógico](https://alura.com.br) (`COURSE-3809`) - [x]
- **Dias 3–4 (8h):** [Modelagem de dados: construindo o modelo físico](https://alura.com.br) (`COURSE-3811`) - [ ]
- **Dias 5–9 (20h):** [Engenharia de Dados: MySQL para Modelagem Multidimensional e Data Warehousing](https://alura.com.br) (`COURSE-5573`) - [ ]
- **Dia 10 (4h):** [Praticando SQL: Common Table Expressions](https://alura.com.br) (`COURSE-4441`) - [ ]

### Fase 2: Power BI Core, Linguagem M, DAX & Governança (56h)

- **Dias 11–12 (8h):** [Power Query: transformar e preparar dados para análises no Power BI](https://alura.com.br) (`COURSE-6066`) - [ ]
- **Dias 13–14 (6h):** [Power BI: modelagem de dados e relatórios interativos](https://alura.com.br) (`COURSE-6067`) - [ ]
- **Dias 15–16 (8h):** [Power BI e DAX: modelagem e criação de medidas](https://alura.com.br) (`COURSE-6451`) - [ ]
- **Dias 17–18 (8h):** [DAX Avançado: Inteligência Temporal e Métricas de Negócio](https://alura.com.br) (`COURSE-6476`) - [ ]
- **Dias 19–20 (10h):** [Power BI: análises de negócio com DAX e tabelas virtuais](https://alura.com.br) (`COURSE-6548`) - [ ]
- **Dias 21–22 (8h):** [Power BI: criação e customização de dashboards executivos](https://alura.com.br) (`COURSE-6744`) - [ ]
- **Dias 23–24 (8h):** [Power BI Service: Compartilhamento, Apps e Segurança RLS](https://alura.com.br) (`COURSE-6767`) - [ ]

### Fase 3: Engenharia de Dados com Python & Ecossistema Qlik (30h)

- **Dias 25–26 (8h):** [Python e APIs: conhecendo a biblioteca Requests](https://alura.com.br) (`COURSE-3053`) - [ ]
- **Dias 27–29 (12h):** [SQLAlchemy com Python: modelagem e consultas para análise de dados](https://alura.com.br) (`COURSE-5392`) - [ ]
- **Dias 30–32 (10h):** [Qlik Sense: conexões SQL](https://alura.com.br) (`COURSE-2412`) - [ ]

### Fase 4: Construção, Publicação & Documentação dos 3 Projetos (54h)

- **Dias 33–36 (18h):** Projeto 01 — Intelligence Comercial & Varejo (`02-projetos-dashboards-powerbi/01-comercial-vendas-varejo`) - [ ]
- **Dias 37–41 (18h):** Projeto 02 — Gestão Financeira & DRE Gerencial (`02-projetos-dashboards-powerbi/02-financeiro-dre-inadimplencia`) - [ ]
- **Dias 42–45 (18h):** Projeto 03 — Operacional, Estoque & Governança RLS (`02-projetos-dashboards-powerbi/03-operacional-estoque-pricing`) - [ ]

_(Nota: Para conferir o texto original completo com a estrutura de diretórios detalhada em ASCII e os blocos de comentário de progresso automatizado, consulte os arquivos do repositório)._
