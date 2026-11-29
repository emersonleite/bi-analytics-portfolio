# 01. Modelagem Dimensional & Star Schema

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
