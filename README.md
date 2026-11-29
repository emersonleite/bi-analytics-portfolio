# Portfólio de Business Intelligence & Analytics Engineering

> **Perfil:** Engenheiro de Software (6 anos de experiência) em transição estratégica para **Consultoria de BI & Engenharia de Analytics**, unindo engenharia de backend, modelagem dimensional, pipelines de dados e visualização executiva de ponta a ponta.

---

## 📈 Rastreador de Progresso (Atualizado Automaticamente)

<!-- PROGRESS_START -->

**Progresso Geral:** `░░░░░░░░░░░░░░░░░░░░░░░░` **0.0%** (0h / 152h concluídas • 0/14 entregas)

| Fase                                                       | Progresso           |  Horas   |
| :--------------------------------------------------------- | :------------------ | :------: |
| Fase 1: Arquitetura de Dados & SQL Analítico (Dias 1 a 10  | `░░░░░░░░░░░░░░` 0% | 0h / 40h |
| Fase 2: Power BI Core, Linguagem M & DAX (Dias 11 a 21     | `░░░░░░░░░░░░░░` 0% | 0h / 44h |
| Fase 3: Diferenciais Dev & Ecossistema Qlik (Dias 22 a 24  | `░░░░░░░░░░░░░░` 0% | 0h / 12h |
| Fase 4: Construção & Publicação do Portfólio (Dias 25 a 38 | `░░░░░░░░░░░░░░` 0% | 0h / 56h |

<!-- PROGRESS_END -->

_(Marque os checkboxes `[x]` abaixo e faça push — ou clique direto na interface web do GitHub — para atualizar a barra automaticamente.)_

---

## 🎯 Objetivo do Projeto

Este repositório documenta minha trilha prática de especialização e portfólio aplicado em **Business Intelligence**, estruturado sob a ótica de projetos reais de consultoria: **extração e tratamento de dados (ETL), modelagem dimensional (Star Schema), regras de negócio (DAX/SQL), governança (RLS) e storytelling visual**.

---

## 🏗️ Arquitetura do Repositório

```text
bi-analytics-portfolio/
├── .github/
│   ├── scripts/update_progress.py              # Automação de cálculo de horas e progresso
│   └── workflows/update-progress.yml           # GitHub Action para atualizar o README
├── 00-fundamentos-e-arquitetura/
│   ├── 01-modelagem-dimensional-star-schema/   # Diagramas Fato/Dimensão e granularidade
│   ├── 02-sql-avancado-e-performance/          # Views, CTEs, Window Functions e índices
│   └── 03-governanca-e-rls/                    # Row-Level Security e boas práticas
├── 01-etl-e-engenharia-bi/
│   ├── 01-pipeline-python-apis/                # Ingestão via APIs e tratamento com Pandas
│   └── 02-power-query-m-avancado/              # Transformações e carga incremental
├── 02-projetos-dashboards-powerbi/
│   ├── 01-comercial-vendas-varejo/             # Pipeline Python + SQL + KPIs Comerciais
│   ├── 02-financeiro-dre-inadimplencia/        # DRE Gerencial, Fluxo de Caixa e Contas a Receber
│   └── 03-operacional-estoque-pricing/         # Giro de Estoque, Margem e Segurança (RLS)
└── docs/
    └── TEMPLATE_PROJETO_BI.md                  # Documentação padrão de consultoria
```

---

## 📊 Vitrine de Projetos (Dashboards Interativos)

| Projeto                                 | Domínio de Negócio                                     | Stack Técnica                                     |                                      Documentação                                      |   Painel Ao Vivo   |
| :-------------------------------------- | :----------------------------------------------------- | :------------------------------------------------ | :------------------------------------------------------------------------------------: | :----------------: |
| **01. Intelligence Comercial & Varejo** | Faturamento, Metas, YoY, MoM e Curva ABC               | Python (Pandas/API) • PostgreSQL • Power BI (DAX) |   [Ver Docs](./02-projetos-dashboards-powerbi/01-comercial-vendas-varejo/README.md)    | _Previsão: Dia 28_ |
| **02. Gestão Financeira & DRE**         | DRE Gerencial, Margens, Fluxo de Caixa e Inadimplência | SQL Server • Power Query (M) • DAX Financeiro     | [Ver Docs](./02-projetos-dashboards-powerbi/02-financeiro-dre-inadimplencia/README.md) | _Previsão: Dia 33_ |
| **03. Operacional, Estoque & RLS**      | Giro de Estoque, Pricing e Governança por Regional     | Star Schema • Power BI • Row-Level Security (RLS) | [Ver Docs](./02-projetos-dashboards-powerbi/03-operacional-estoque-pricing/README.md)  | _Previsão: Dia 38_ |

---

## 📅 Cronograma de Execução (38 Dias Úteis | 4h/dia = 152h)

_Nota: Cronograma otimizado para perfil com experiência prévia em desenvolvimento de software, eliminando módulos introdutórios de lógica e programação básica._

### Fase 1: Arquitetura de Dados & SQL Analítico (Dias 1 a 10 — 40h)

- **Dias 1 a 6 (24h)** — **Formação Modelagem de Dados (Alura)**
  - [ ] Modelagem Conceitual e Lógica: entidades, relacionamentos e normalização (8h)
  - [ ] Modelagem Física e Dimensional: **Star Schema**, Tabelas Fato, Dimensões e Granularidade + entregável em `00-fundamentos-e-arquitetura/01` (16h)
- **Dias 7 a 10 (16h)** — **SQL Avançado para Analytics (SQL Server / PostgreSQL - Alura)**
  - [ ] Consultas analíticas com **CTEs**, **Window Functions** (`RANK`, `LAG`, `LEAD`, acumulados) e subqueries (8h)
  - [ ] Criação de **Views** otimizadas para consumo em BI, índices e planos de execução + entregável em `00-fundamentos-e-arquitetura/02` (8h)

### Fase 2: Power BI Core, Linguagem M & DAX (Dias 11 a 21 — 44h)

- **Dias 11 a 13 (12h)** — **Formação Power BI (Alura - Trilha Acelerada)**
  - [ ] Fluxo completo: ETL no Power Query, relacionamento de tabelas, medidas básicas e publicação no Power BI Service (12h)
- **Dias 14 a 18 (20h)** — **Formação Dominando o Power BI: M & DAX (Alura)**
  - [ ] Linguagem M avançada, parâmetros e consumo de APIs no Power Query + scripts em `01-etl-e-engenharia-bi/02` (8h)
  - [ ] Contexto de linha vs. contexto de filtro, `CALCULATE`, `FILTER` e Inteligência de Tempo (`SAMEPERIODLASTYEAR`, `DATESYTD`) (12h)
- **Dias 19 a 21 (12h)** — **DataViz, UX e Governança (Alura)**
  - [ ] Storytelling com dados, hierarquia visual, navegação por botões e tooltips dinâmicos (6h)
  - [ ] Implementação de **Row-Level Security (RLS)** estático e dinâmico + guia em `00-fundamentos-e-arquitetura/03` (6h)

### Fase 3: Diferenciais Dev & Ecossistema Qlik (Dias 22 a 24 — 12h)

- **Dia 22 (4h)** — **Python para ETL & Automação de Dados (Alura)**
  - [ ] Extração de APIs REST (`requests`), tratamento com **Pandas** e carga em banco SQL + pipeline em `01-etl-e-engenharia-bi/01` (4h)
- **Dias 23 e 24 (8h)** — **Formação Qlik Sense: Módulos Essenciais (Alura)**
  - [ ] _Qlik Sense: conhecendo a ferramenta_ e _Qlik Sense: conexões SQL_ — compreensão do motor associativo e scripts de carga (8h)

### Fase 4: Construção & Publicação do Portfólio (Dias 25 a 38 — 56h)

- **Dias 25 a 28 (16h)** — **Projeto 01: Pipeline Python + BI Comercial**
  - [ ] Ingestão via API/dataset público -> Banco SQL (Star Schema) -> Dashboard Comercial publicado na web + documentação (16h)
- **Dias 29 a 33 (20h)** — **Projeto 02: Dashboard Financeiro & DRE Gerencial**
  - [ ] Modelagem de plano de contas, medidas DAX para estrutura de DRE, análise de inadimplência e fluxo de caixa + documentação (20h)
- **Dias 34 a 38 (20h)** — **Projeto 03: Painel Operacional com RLS & Revisão Final**
  - [ ] Construção do painel de estoque/pricing com filtros de segurança por perfil (RLS), revisão final e pitch técnico (20h)

---

## 🛠️ Stack & Competências Aplicadas

- **Engenharia & Bancos de Dados:** SQL Server, PostgreSQL, MySQL, Python (Pandas, Requests, SQLAlchemy), APIs REST.
- **Modelagem & Arquitetura:** Modelagem Dimensional (Star Schema / Snowflake), ETL/ELT, Data Warehousing, Governança e RLS.
- **Visualização & BI:** Microsoft Power BI (DAX, Power Query M, Power BI Service), Qlik Sense (fundamentos), Data Storytelling & UX.
