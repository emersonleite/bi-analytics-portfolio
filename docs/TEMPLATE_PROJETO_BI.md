# [Nome do Projeto de BI]

> **Domínio:** [Comercial / Financeiro / Operacional] | **Ferramentas:** [Python, SQL Server/PostgreSQL, Power BI] | **Link Ao Vivo:** [Inserir URL Pública do Power BI]

---

## 1. Contexto de Negócio & Levantamento de Requisitos
* **Problema de negócio:** Qual dor do cliente ou diretoria este painel resolve?
* **Público-alvo:** Quem toma decisão usando este relatório (Diretoria, Gerência Comercial, Controladoria)?
* **Principais perguntas respondidas:**
  1. [Pergunta 1 — ex: Qual foi o faturamento real vs. meta por regional no acumulado do ano?]
  2. [Pergunta 2 — ex: Quais clientes concentram 80% da inadimplência acima de 30 dias?]

---

## 2. Arquitetura da Solução (Ponta a Ponta)
```text
[Fonte de Dados / API / ERP] 
        │
        ▼ (Extração & Tratamento: Python / Power Query M)
[Banco Relacional / Staging]
        │
        ▼ (Modelagem Dimensional: Star Schema)
[Camada Semântica & Medidas DAX]
        │
        ▼ (Visualização & Governança: Power BI + RLS)
[Dashboard Executivo Publicado]
```

---

## 3. Modelagem Dimensional (Star Schema)
* **Tabela(s) Fato:** `fVendas` / `fLancamentosFinanceiros` (granularidade: nível de item de pedido / lançamento contábil).
* **Tabelas Dimensão:** `dCalendario`, `dClientes`, `dProdutos`, `dVendedores`, `dPlanoContas`.
* *(Inserir imagem do diagrama de relacionamentos do Power BI aqui)*

---

## 4. Dicionário de KPIs & Medidas DAX Principais

| Indicador (KPI) | Regra de Negócio | Fórmula DAX |
| :--- | :--- | :--- |
| **Faturamento Bruto** | Soma total das vendas faturadas | `SUM(fVendas[ValorTotal])` |
| **Faturamento YoY (%)** | Variação percentual vs. mesmo período do ano anterior | `DIVIDE([Faturamento] - [Faturamento LY], [Faturamento LY])` |
| **Margem Líquida (%)** | Lucro líquido dividido pela receita líquida | `DIVIDE([Lucro Liquido], [Receita Liquida])` |

---

## 5. Governança, Performance & Segurança (RLS)
* **Otimização:** Remoção de colunas não utilizadas, tipos de dados ajustados e redução de cardinalidade.
* **Row-Level Security (RLS):** Regra `[Regional] = USERPRINCIPALNAME()` aplicada para restringir visualização por gestor.
