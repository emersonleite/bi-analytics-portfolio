# Portfólio de Business Intelligence & Analytics Engineering

> **Perfil:** Engenheiro de Software (6 anos de experiência) em transição estratégica para **Consultoria de BI & Analytics Engineering**, unindo engenharia de backend, modelagem dimensional, pipelines de dados e visualização executiva de ponta a ponta.

---

## 📊 Progresso Geral da Trilha

<!-- PROGRESS_START -->
**Progresso Total:** `20%` (`36 / 180h` concluídas • `8 / 46` tarefas)

`[██████░░░░░░░░░░░░░░░░░░░░░░░░] 20%`

| Fase | Escopo | Carga Horária | Previsão | Status |
| :--- | :--- | :---: | :---: | :---: |
| **Fase 1** | Power BI Core, DAX & Analytics (`[DSA]` — 20 Capítulos) | 72h | Dias 1–18 | `39%` |
| **Fase 2** | Modelagem Dimensional & SQL Analítico (`[Externo]`) | 24h | Dias 19–24 | `33%` |
| **Fase 3** | DAX Avançado, RLS, Python ETL & Qlik (`[Externo]`) | 30h | Dias 25–32 | `0%` |
| **Fase 4** | Construção, Publicação & Documentação dos 3 Projetos | 54h | Dias 33–45 | `0%` |
<!-- PROGRESS_END -->

## 🖥️ Ambiente & Arquitetura Resumida

- **Stack Principal:** PostgreSQL, MySQL, SQL Server, Python (Requests, Pandas, SQLAlchemy), Microsoft Power BI (DAX Avançado, Linguagem M, Service), Qlik Sense e RLS.
- **Ambiente Linux + Power BI:** Execução de scripts e bancos via Docker/Linux, com prototipação no Figma e Power BI Desktop via Máquina Virtual Windows leve (KVM/Virt-Manager ou `dockurr/windows`).
- **Guia de configuração:** [Windows em VM Linux para usar o Power BI](./docs/guia-vm-windows-power-bi.md).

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

| Projeto                       | Dataset Público                                 | Fonte / Link Direto                                                                                           | Escopo Utilizado                                                                                                  |
| :---------------------------- | :---------------------------------------------- | :------------------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------- |
| **01. Comercial & Varejo**    | Brazilian E-Commerce Public Dataset (Olist)     | [Acessar no Kaggle](https://kaggle.com)                                                                       | ~100 mil pedidos reais (9 tabelas relacionais) para modelagem Star Schema, YoY, MoM, Ticket Médio e Curva ABC.    |
| **02. Financeiro & DRE**      | Financial Sample Workbook + Credit Risk Dataset | [Microsoft Learn (Direto)](https://microsoft.com) • [Kaggle Receivables](https://kaggle.com)                  | Plano de contas gerencial, DRE matricial em DAX, margens, análise vertical/horizontal e _aging_ de inadimplência. |
| **03. Operacional & Estoque** | DataCo Smart Supply Chain Dataset               | [Acessar no Kaggle](https://kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis) | Custos, pricing, giro de estoque, cobertura por centro de distribuição e regras de acesso regional (RLS).         |

---

## 📅 Cronograma Detalhado das 4 Fases (180h / 45 Dias Úteis)

### Fase 1: Power BI Core, DAX & Analytics — `[DSA]` (72h)

> **Fonte:** [Data Science Academy — Microsoft Power BI Para Business Intelligence e Data Science](https://datascienceacademy.com.br). [Lista detalhada dos 20 capítulos e aulas](./docs/power-bi-dsa-trilha.md).

- **Dia 1 (4h):** `[DSA]` Cap. 01 (Introdução e Conceitos BI/DS) + Cap. 02 (Instalação, Interface e início do _Lab 1: Vendas Globais_) - [x]
- **Dia 2 (4h):** `[DSA]` Cap. 02 (Conclusão do _Lab 1: Filtros, Segmentação e Estilização_) - [x]
- **Dia 3 (4h):** `[DSA]` Cap. 03 (Modelagem, Cardinalidade 1:_, 1:1, _:* e início do *Lab 2: Vendas e Margem\*) - [x]
- **Dia 4 (4h):** `[DSA]` Cap. 03 (Conclusão do _Lab 2: M vs DAX, Waterfall, Treemap, KPI, Coluna Calculada e Margem_) - [x]
- **Dia 5 (4h):** `[DSA]` Cap. 04 (KPIs de Marketing + _Mini-Projeto 1_: Visão Cliente, Outliers, Medidas e Árvore Hierárquica) - [x]
- **Dia 6 (4h):** `[DSA]` Cap. 04 (Conclusão do _Mini-Projeto 1_: Campanhas de Marketing, Padrão por PDV e Formatação) - [x]
- **Dia 7 (4h):** `[DSA]` Cap. 05 (KPIs Comerciais + _Mini-Projeto 2_: Performance de Vendas, Narrativa Inteligente, Influenciadores e Menu) - [x]
- **Dia 8 (4h):** `[DSA]` Cap. 06 (KPIs de RH + _Mini-Projeto 3_: Tabela de Medidas, `CALCULATE`, `DIVIDE`, `AVERAGE` e Design com Transparência) - [ ]
- **Dia 9 (4h):** `[DSA]` Cap. 07 (KPIs de Logística + _Mini-Projeto 4_: Debug de Dashboard, Alteração de Fonte e Medidas de Entrega) - [ ]
- **Dia 10 (4h):** `[DSA]` Cap. 07 (Conclusão do _Mini-Projeto 4_: Top 5 Vendedores, Atrasos, Rating e Filtro via Medida DAX) - [ ]
- **Dia 11 (4h):** `[DSA]` Cap. 08 (KPIs Financeiros + _Mini-Projeto 5_: Pivot, Hierarquia de Data, Medidas Financeiras e Sumário) - [ ]
- **Dia 12 (4h):** `[DSA]` Cap. 09 (Contabilidade + _Lab 3_: Balanço Patrimonial com Visual de Matriz, Drill-Down e Barras na Matriz) - [ ]
- **Dia 13 (4h):** `[DSA]` Cap. 10 (Mercado de Ações + _Mini-Projeto 6_: Time Intelligence, Variação MoM e Narrativa Inteligente) - [ ]
- **Dia 14 (4h):** `[DSA]` Cap. 11 (Estatística Fundamental, Quiz Estatístico e Exercícios de Medidas de Posição e Dispersão) - [ ]
- **Dia 15 (4h):** `[DSA]` Cap. 12 (Limpeza de Dados, Duplicatas, Valores Ausentes e Outliers — _Lab 4_) + Cap. 13 (Engenharia de Atributos em Linguagem M — _Lab 5_) - [ ]
- **Dia 16 (4h):** `[DSA]` Cap. 14 (_Lab 6_: conexão ODBC e extração com SQL no Power BI) + Cap. 15 (**SQL Analytics**: `SELECT`, `LIMIT`, `DISTINCT`, `WHERE`, operadores, `BETWEEN`, `LIKE`, `IN`, `ORDER BY`, agregações (`MIN`, `MAX`, `AVG`, `COUNT`, `SUM`), `GROUP BY`, `JOIN`, `INSERT`, `UPDATE`, `DELETE` e consulta SQL no Power BI) - [ ]
- **Dia 17 (4h):** `[DSA]` Cap. 16 (_Lab 7_: Machine Learning com Python/Jupyter para Segmentação de Clientes e Publicação Online) - [ ]
- **Dia 18 (4h):** `[DSA]` Cap. 17 (_Lab 8_: Detecção de Anomalias em R) + Cap. 18 (_Lab 9_: Séries Temporais) + Cap. 19 (_Lab 10_: Power Platform) + Cap. 20 (Avaliação Final e Certificado) - [ ]

---

### Fase 2: Modelagem Dimensional & SQL Analítico — `[Externo]` (24h)

> **Fontes:** Livro _The Data Warehouse Toolkit_ (Ralph Kimball) • [Cursos Gratuitos DSA (SQL)](https://datascienceacademy.com.br) • [HackerRank SQL](https://hackerrank.com)
>
> **Continuidade do SQL:** o Cap. 15 da `[DSA]` cobre os fundamentos listados no Dia 16. Esta fase é um aprofundamento externo em CTEs, subqueries analíticas e _window functions_ — não substitui nem representa aulas do módulo da DSA.

- **Concluído (8h):** `[Alura]` Modelagem de dados: desenvolvendo o modelo lógico (`COURSE-3809`) - [x]
- **Dia 19 (4h):** `[Externo]` Modelagem Dimensional: Fato, Dimensão, Granularidade e _Star Schema_ vs _Snowflake_ — _Fonte: Livro The Data Warehouse Toolkit (Cap. 1)_ - [ ]
- **Dia 20 (4h):** `[Externo]` Modelagem Dimensional: _Surrogate Keys_, Dimensão Calendário (`dCalendario`) e _Slowly Changing Dimensions_ (SCD Tipos 1 e 2) — _Fonte: Livro The Data Warehouse Toolkit (Cap. 2)_ - [ ]
- **Dia 21 (4h):** `[Prática]` Desenho e implementação do Modelo Físico (DDL) do Projeto 01 (Olist) no PostgreSQL/Docker - [ ]
- **Dia 22 (4h):** `[Externo]` SQL Analítico: _Common Table Expressions_ (CTEs simples e recursivas) e Subqueries analíticas — _Fonte: Documentação PostgreSQL / HackerRank SQL_ - [ ]
- **Dia 23 (4h):** `[Externo]` SQL Analítico: _Window Functions_ (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `PARTITION BY`) — _Fonte: [PostgreSQL Window Functions Docs](https://postgresql.org) / LeetCode Database_ - [ ]
- **Dia 24 (4h):** `[Externo]` SQL Analítico: Funções de deslocamento e acumulados (`LAG`, `LEAD`, `SUM() OVER`) aplicadas a YoY/MoM — _Fonte: HackerRank SQL (Advanced Select & Aggregation)_ - [ ]

---

### Fase 3: DAX Avançado, Governança RLS, Python ETL & Qlik — `[Externo]` (30h)

> **Fontes:** [SQLBI Training](https://sqlbi.com) • [Microsoft Learn Power BI](https://microsoft.com) • [Qlik Continuous Classroom](https://qlik.com)

- **Dia 25 (4h):** `[Externo]` DAX Avançado: Contexto de Linha vs. Contexto de Filtro e transição de contexto com `CALCULATE` — _Fonte: [SQLBI — Introducing DAX (Gratuito)](https://sqlbi.com)_ - [ ]
- **Dia 26 (4h):** `[Externo]` DAX Avançado: Iteradores (`SUMX`, `AVERAGEX`), tabelas virtuais (`FILTER`, `VALUES`, `ALL`, `SUMMARIZE`) e DRE Dinâmica — _Fonte: [SQLBI Artigos](https://sqlbi.com) + busca "DRE dinâmica DAX Power BI"_ - [ ]
- **Dia 27 (4h):** `[Externo]` Governança e Segurança: Power BI Service, Workspaces, Apps e _Row-Level Security_ (RLS Estático e Dinâmico) — _Fonte: [Microsoft Learn — Segurança em nível de linha (RLS) no Power BI](https://microsoft.com)_ - [ ]
- **Dia 28 (4h):** `[Externo]` Python ETL: Extração de dados de APIs REST com `Requests` (paginação, autenticação e parsing JSON) — _Fonte: Documentação Oficial Requests / [Fundamentos Eng. Dados DSA](https://datascienceacademy.com.br)_ - [ ]
- **Dia 29 (4h):** `[Externo]` Python ETL: Limpeza, tipagem e transformação de dados tabulares com `Pandas` — _Fonte: Documentação Oficial Pandas_ - [ ]
- **Dia 30 (4h):** `[Externo]` Python ETL: Carga automatizada em Data Warehouse (PostgreSQL/MySQL) com `SQLAlchemy` e estruturação de logs — _Fonte: Documentação Oficial SQLAlchemy_ - [ ]
- **Dia 31 (3h):** `[Externo]` Qlik Sense: Arquitetura, Modelo Associativo e carga de dados — _Fonte: [Qlik Continuous Classroom (Trilha Business Analyst / Data Architect)](https://qlik.com)_ - [ ]
- **Dia 32 (3h):** `[Externo]` Qlik Sense: Conexões SQL, _Data Load Editor_ e criação de painel comparativo — _Fonte: [Qlik Help — Data Load Editor](https://qlik.com)_ - [ ]

---

### Fase 4: Construção, Publicação & Documentação dos 3 Projetos (54h)

- **Dia 33 (4.5h):** **Projeto 01 (Varejo/Olist)** — Script Python de ingestão dos 9 CSVs para o PostgreSQL + criação das tabelas Fato/Dimensão - [ ]
- **Dia 34 (4.5h):** **Projeto 01 (Varejo/Olist)** — Modelagem Star Schema no Power BI, `dCalendario` e medidas DAX (Faturamento, Ticket Médio, YoY/MoM) - [ ]
- **Dia 35 (4.5h):** **Projeto 01 (Varejo/Olist)** — Cálculo de Curva ABC em DAX e construção do layout executivo (Figma + Power BI) - [ ]
- **Dia 36 (4.5h):** **Projeto 01 (Varejo/Olist)** — Validação dos números via queries SQL, publicação e escrita do `README.md` técnico - [ ]
- **Dia 37 (4.5h):** **Projeto 02 (Financeiro/DRE)** — Modelagem do Plano de Contas Gerencial e base de recebíveis no SQL/Power Query (M) - [ ]
- **Dia 38 (4.5h):** **Projeto 02 (Financeiro/DRE)** — Construção da DRE matricial dinâmica em DAX (sinais contábeis, Análise Vertical e Horizontal) - [ ]
- **Dia 39 (4.5h):** **Projeto 02 (Financeiro/DRE)** — Cálculo de margens (Bruta, EBITDA, Líquida), fluxo de caixa e _aging_ de inadimplência - [ ]
- **Dia 40 (4.5h):** **Projeto 02 (Financeiro/DRE)** — Design do dashboard financeiro, testes de drill-down e documentação no GitHub - [ ]
- **Dia 41 (4.5h):** **Projeto 03 (Estoque/RLS)** — Modelagem Star Schema do dataset _DataCo Supply Chain_ (custos, estoque e centros de distribuição) - [ ]
- **Dia 42 (4.5h):** **Projeto 03 (Estoque/RLS)** — Medidas DAX de Giro de Estoque, Cobertura em dias, Ruptura e análise de _Pricing_ - [ ]
- **Dia 43 (4.5h):** **Projeto 03 (Estoque/RLS)** — Implementação e validação de regras de acesso regional via RLS (Gerente Regional vs. Diretoria) - [ ]
- **Dia 44 (4.5h):** **Projeto 03 (Estoque/RLS)** — Finalização visual, publicação e documentação completa do projeto - [ ]
- **Dia 45 (4.5h):** **Revisão Final de Portfólio** — Organização do repositório raiz no GitHub, revisão dos links dos dashboards publicados e preparação do pitch para entrevistas - [ ]
