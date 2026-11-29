from pathlib import Path

SUBREADMES = {
    "00-fundamentos-e-arquitetura/01-modelagem-dimensional-star-schema/README.md": """# 01. Modelagem Dimensional & Star Schema

> **Objetivo:** Documentar a arquitetura de dados analíticos (OLAP vs. OLTP), diagramas entidade-relacionamento e modelos multidimensionais (Star Schema e Snowflake) que sustentam os painéis de BI.

---

## 📚 Cursos da Alura Relacionados (36h)
- [ ] **Dias 1–2 (8h):** [Modelagem de dados: desenvolvendo o modelo lógico](https://cursos.alura.com.br/course/modelagem-dados-desenvolvendo-modelo-logico) (`COURSE-3809`)
- [ ] **Dias 3–4 (8h):** [Modelagem de dados: construindo o modelo físico](https://cursos.alura.com.br/course/modelagem-dados-construindo-modelo-fisico) (`COURSE-3811`)
- [ ] **Dias 5–9 (20h):** [Engenharia de Dados: MySQL para Modelagem Multidimensional e Data Warehousing](https://cursos.alura.com.br/course/engenharia-de-dados-mysql-para-modelagem-multidimensional-e-data-warehousing) (`COURSE-5573`)

---

## 🛠️ Entregáveis Esperados nesta Pasta
- [ ] Diagramas visuais (`.png` / `.drawio`) separando **Tabelas Fato** (eventos/métricas) e **Tabelas Dimensão** (contexto/hierarquias).
- [ ] Scripts DDL (`CREATE TABLE`, chaves primárias, chaves estrangeiras e *Surrogate Keys*) para criação do Data Warehouse.
- [ ] Documentação de granularidade e regras de *Slowly Changing Dimensions* (SCD Tipos 1 e 2).
""",

    "00-fundamentos-e-arquitetura/02-sql-avancado-e-performance/README.md": """# 02. SQL Avançado & Performance Analítica

> **Objetivo:** Reunir consultas analíticas otimizadas, *Views* de consumo para BI e técnicas de performance que evitam processamento pesado dentro das ferramentas de visualização.

---

## 📚 Cursos da Alura Relacionados (24h)
- [ ] **Dias 5–9 (20h):** [Engenharia de Dados: MySQL para Modelagem Multidimensional e Data Warehousing](https://cursos.alura.com.br/course/engenharia-de-dados-mysql-para-modelagem-multidimensional-e-data-warehousing) (`COURSE-5573`) *(Módulos de Consultas Analíticas, KPIs e Performance)*
- [ ] **Dia 10 (4h):** [Praticando SQL: Common Table Expressions](https://cursos.alura.com.br/course/sql-common-table-expressions) (`COURSE-4441`)

---

## 🛠️ Entregáveis Esperados nesta Pasta
- [ ] Consultas modularizadas utilizando **CTEs** (`WITH`) simples e múltiplas.
- [ ] Cálculos analíticos avançados com **Window Functions** (`RANK`, `DENSE_RANK`, `LAG`, `LEAD`, acumulados e médias móveis).
- [ ] Scripts de criação de **Views** otimizadas e análise de planos de execução (`EXPLAIN`) / indexação.
""",

    "00-fundamentos-e-arquitetura/03-governanca-e-rls/README.md": """# 03. Governança de Dados & Row-Level Security (RLS)

> **Objetivo:** Estabelecer padrões de segurança de acesso, compartilhamento corporativo e governança de modelos semânticos no Power BI Service.

---

## 📚 Cursos da Alura Relacionados (8h)
- [ ] **Dias 23–24 (8h):** [Power BI Service: Compartilhamento, Apps e Segurança RLS](https://cursos.alura.com.br/course/power-bi-service-compartilhamento-apps-seguranca-rls) (`COURSE-6767`)

---

## 🛠️ Entregáveis Esperados nesta Pasta
- [ ] Guia prático e capturas de tela da configuração de **RLS Estático e Dinâmico** (usando `USERPRINCIPALNAME()` em DAX).
- [ ] Estruturação de Workspaces, publicação de Apps e configuração de atualização agendada (*Scheduled Refresh*).
- [ ] Checklist de validação de permissões por perfil de usuário (ex: Diretoria vs. Gerente Regional).
""",

    "01-etl-e-engenharia-bi/01-pipeline-python-apis/README.md": """# 01. Pipelines ETL com Python & APIs REST

> **Objetivo:** Demonstrar capacidade de engenharia de software aplicada a dados: ingestão automatizada via APIs externas, limpeza/padronização e carga estruturada em banco SQL.

---

## 📚 Cursos da Alura Relacionados (20h)
- [ ] **Dias 25–26 (8h):** [Python e APIs: conhecendo a biblioteca Requests](https://cursos.alura.com.br/course/python-apis-conhecendo-biblioteca-requests) (`COURSE-3053`)
- [ ] **Dias 27–29 (12h):** [SQLAlchemy com Python: modelagem e consultas para análise de dados](https://cursos.alura.com.br/course/python-sql-integrando-banco-consultas) (`COURSE-5392`)

---

## 🛠️ Entregáveis Esperados nesta Pasta
- [ ] Scripts Python modulares para extração de dados via requisições HTTP/REST (`requests`) com tratamento de paginação e erros.
- [ ] Pipeline de transformação e sanitização de dados com **Pandas**.
- [ ] Camada de persistência em banco relacional (PostgreSQL/MySQL) usando **SQLAlchemy** com gestão segura de credenciais (`.env`).
""",

    "01-etl-e-engenharia-bi/02-power-query-m-avancado/README.md": """# 02. Power Query (Linguagem M) & Ecossistema Qlik

> **Objetivo:** Documentar transformações de dados no editor do Power Query, scripts reutilizáveis em linguagem M e fundamentos de carga SQL no ecossistema Qlik Sense.

---

## 📚 Cursos da Alura Relacionados (18h)
- [ ] **Dias 11–12 (8h):** [Power Query: transformar e preparar dados para análises no Power BI](https://cursos.alura.com.br/course/power-query-no-power-bi-limpeza-transformacao-e-preparacao-de-dados) (`COURSE-6066`)
- [ ] **Dias 30–32 (10h):** [Qlik Sense: conexões SQL](https://cursos.alura.com.br/course/qlik-sense-conexoes-sql) (`COURSE-2412`)

---

## 🛠️ Entregáveis Esperados nesta Pasta
- [ ] Script em **Linguagem M** para geração dinâmica de **Tabela Dimensão Calendário (`dCalendario`)** com feriados e colunas temporais.
- [ ] Funções customizadas e parametrização de conexões no Power Query.
- [ ] Notas técnicas sobre extração SQL e modelo associativo no Qlik Sense.
""",

    "02-projetos-dashboards-powerbi/01-comercial-vendas-varejo/README.md": """# Projeto 01 — Intelligence Comercial & Performance de Varejo

> **Objetivo:** Entregar uma solução ponta a ponta (Python + PostgreSQL + Power BI) para acompanhamento executivo de vendas, metas, sazonalidade e classificação de portfólio (Curva ABC).

---

## 📚 Cursos da Alura Aplicados neste Projeto
- [Power BI: modelagem de dados e relatórios interativos](https://cursos.alura.com.br/course/power-bi-modelagem-de-dados-e-relacionamentos) (`COURSE-6067` • 6h)
- [Power BI e DAX: modelagem e criação de medidas](https://cursos.alura.com.br/course/power-bi-dax-modelagem-criacao-medidas) (`COURSE-6451` • 8h)
- [DAX Avançado: Inteligência Temporal e Métricas de Negócio](https://cursos.alura.com.br/course/dax-avancado-inteligencia-temporal-metricas-negocio) (`COURSE-6476` • 8h)
- [Power BI: análises de negócio com DAX e tabelas virtuais](https://cursos.alura.com.br/course/power-bi-analises-negocio-dax-tabelas-virtuais) (`COURSE-6548` • 10h)

---

## 🛠️ Checklist de Entrega (Dias 33–36 • 18h)
- [ ] Pipeline Python ingerindo base comercial (ex: Olist E-Commerce) para banco PostgreSQL modelado em **Star Schema**.
- [ ] Medidas DAX de negócio: Faturamento Bruto/Líquido, Ticket Médio, YoY (`SAMEPERIODLASTYEAR`), MoM, YTD e **Curva ABC / Pareto**.
- [ ] Dashboard publicado no Power BI Service + documentação completa seguindo o [`docs/TEMPLATE_PROJETO_BI.md`](../../docs/TEMPLATE_PROJETO_BI.md).
""",

    "02-projetos-dashboards-powerbi/02-financeiro-dre-inadimplencia/README.md": """# Projeto 02 — Gestão Financeira, DRE Gerencial & Inadimplência

> **Objetivo:** Construir um painel financeiro corporativo com estrutura matricial de DRE (Demonstrativo do Resultado do Exercício), análise de margens, fluxo de caixa e *aging* de contas a receber.

---

## 📚 Cursos da Alura Aplicados neste Projeto
- [Power Query: transformar e preparar dados para análises no Power BI](https://cursos.alura.com.br/course/power-query-no-power-bi-limpeza-transformacao-e-preparacao-de-dados) (`COURSE-6066` • 8h)
- [Power BI e DAX: modelagem e criação de medidas](https://cursos.alura.com.br/course/power-bi-dax-modelagem-criacao-medidas) (`COURSE-6451` • 8h)
- [Power BI: criação e customização de dashboards executivos](https://cursos.alura.com.br/course/power-bi-criacao-customizacao-dashboards-executivos) (`COURSE-6744` • 8h)

---

## 🛠️ Checklist de Entrega (Dias 37–41 • 18h)
- [ ] Modelagem de Plano de Contas Gerencial com hierarquia de grupos, subgrupos e sinalizadores de receita/despesa.
- [ ] Medidas DAX financeiras: Receita Líquida, Custos Variáveis, Margem de Contribuição, EBITDA, Lucro Líquido e análise Vertical/Horizontal (`% AV` e `% AH`).
- [ ] Visão de Contas a Receber e Inadimplência por faixas de atraso (*Aging List*) + documentação técnica no padrão de consultoria.
""",

    "02-projetos-dashboards-powerbi/03-operacional-estoque-pricing/README.md": """# Projeto 03 — Operacional, Giro de Estoque, Pricing & Governança RLS

> **Objetivo:** Desenvolver um painel operacional para controle de estoque, cobertura, ruptura, análise de margem/pricing e aplicação de segurança de dados por perfil regional (RLS).

---

## 📚 Cursos da Alura Aplicados neste Projeto
- [Power BI: análises de negócio com DAX e tabelas virtuais](https://cursos.alura.com.br/course/power-bi-analises-negocio-dax-tabelas-virtuais) (`COURSE-6548` • 10h)
- [Power BI: criação e customização de dashboards executivos](https://cursos.alura.com.br/course/power-bi-criacao-customizacao-dashboards-executivos) (`COURSE-6744` • 8h)
- [Power BI Service: Compartilhamento, Apps e Segurança RLS](https://cursos.alura.com.br/course/power-bi-service-compartilhamento-apps-seguranca-rls) (`COURSE-6767` • 8h)

---

## 🛠️ Checklist de Entrega (Dias 42–45 • 18h)
- [ ] Indicadores operacionais: Giro de Estoque, Dias de Cobertura, Produtos sem Giro (Obsoletos), Markup e Margem por Categoria/SKU.
- [ ] Design executivo (UX/UI com layout estruturado, navegação por botões/bookmarks e *tooltips* personalizados).
- [ ] Regras de **Row-Level Security (RLS)** configuradas e testadas por gerente regional/centro de distribuição + documentação final.
"""
}


def main():
    root = Path(__file__).resolve().parent
    updated_count = 0
    for rel_path, content in SUBREADMES.items():
        path = root / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"Atualizado: {path}")
        updated_count += 1

    print(f"\nConcluído! {updated_count} arquivos README.md atualizados com sucesso.")


if __name__ == "__main__":
    main()