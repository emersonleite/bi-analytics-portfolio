from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent

MANAGED_ROOTS = (
    "00-fundamentos-e-arquitetura",
    "01-etl-e-engenharia-bi",
    "02-projetos-dashboards-powerbi",
)

MAIN_READMES = {
    "00-fundamentos-e-arquitetura/README.md": """# Fase 1 e Fundamentos

Esta área reúne a trilha principal de Power BI e os fundamentos técnicos usados nas fases seguintes.

## Estrutura

- [`00-trilha-power-bi-dsa/`](./00-trilha-power-bi-dsa/) — trilha Microsoft Power BI da Data Science Academy.
- [`01-modelagem-dimensional-star-schema/`](./01-modelagem-dimensional-star-schema/) — modelagem dimensional e Star Schema.
- [`02-sql-avancado-e-performance/`](./02-sql-avancado-e-performance/) — SQL analítico e performance.
- [`03-dax-governanca-rls/`](./03-dax-governanca-rls/) — DAX avançado, governança e RLS.

## Critério de conclusão

- [ ] Conteúdos da trilha estudados.
- [ ] Laboratórios e mini-projetos executados.
- [ ] Evidências técnicas registradas.
- [ ] Conhecimentos aplicados nos projetos finais.
""",

    "01-etl-e-engenharia-bi/README.md": """# Engenharia de Dados e Integrações

Esta pasta reúne os temas técnicos que sustentam os pipelines e a preparação dos dados.

## Estrutura

- [`01-pipeline-python-apis/`](./01-pipeline-python-apis/) — APIs REST, Python, Pandas e SQLAlchemy.
- [`02-power-query-m-avancado/`](./02-power-query-m-avancado/) — Power Query M e fundamentos de carga no Qlik Sense.

## Entregáveis

- [ ] Pipelines ETL reproduzíveis.
- [ ] Transformações documentadas.
- [ ] Conexões com bancos locais.
- [ ] Scripts separados entre extração, transformação e carga.
""",

    "02-projetos-dashboards-powerbi/README.md": """# Projetos de Portfólio

Esta pasta contém os três projetos finais planejados no cronograma.

## Projetos

- [`01-comercial-vendas-varejo/`](./01-comercial-vendas-varejo/) — comercial, varejo e Curva ABC.
- [`02-financeiro-dre-inadimplencia/`](./02-financeiro-dre-inadimplencia/) — DRE, margens e inadimplência.
- [`03-operacional-estoque-pricing/`](./03-operacional-estoque-pricing/) — estoque, pricing e RLS.

Cada projeto deve conter:

- [ ] Arquitetura e origem dos dados.
- [ ] Scripts de ingestão ou preparação.
- [ ] Modelo semântico.
- [ ] Medidas DAX relevantes.
- [ ] Dashboard publicado.
- [ ] Documentação técnica e evidências.
""",
}

SUB_READMES = {
    "00-fundamentos-e-arquitetura/00-trilha-power-bi-dsa/README.md": """# Trilha Microsoft Power BI — DSA

> Referência principal da Fase 1. Dias 1–18, com carga de 72 horas.

## Conteúdo completo

Consulte [`docs/power-bi-dsa-trilha.md`](../../docs/power-bi-dsa-trilha.md) para a relação detalhada dos 20 capítulos, tipos de conteúdo, status e durações.

## Distribuição

- Dias 1–4: instalação, interface, modelagem e DAX básico.
- Dias 5–10: mini-projetos de marketing, comercial, RH, logística e finanças.
- Dias 11–13: contabilidade e mercado de ações.
- Dia 14: estatística e medidas de posição/dispersão (Cap. 11).
- Dia 15: limpeza de dados (Cap. 12) e engenharia de atributos em Linguagem M (Cap. 13).
- Dia 16: conexão com bancos via ODBC (Cap. 14) e SQL Analytics da DSA (Cap. 15): `SELECT`, filtros, ordenação, agregações, `GROUP BY`, `JOIN`, operações de escrita e consulta no Power BI.
- Dias 17–18: Machine Learning, detecção de anomalias, séries temporais e Power Platform.

## Evidências

- [ ] Dashboard do Lab 1 — Vendas Globais.
- [ ] Dashboard do Lab 2 — Vendas e Margem.
- [ ] Mini-projetos 1–6.
- [ ] Laboratórios 3–10.
- [ ] Avaliação final e certificado.
""",

    "00-fundamentos-e-arquitetura/01-modelagem-dimensional-star-schema/README.md": """# 01. Modelagem Dimensional e Star Schema

## Escopo

- Dias 19–21 da trilha principal.
- Fatos, dimensões, granularidade e relações.
- Star Schema versus Snowflake.
- Surrogate keys e Slowly Changing Dimensions.
- DDL físico do Projeto 01 no PostgreSQL.

## Entregáveis

- [ ] Diagrama Entidade-Relacionamento.
- [ ] Diagrama Star Schema.
- [ ] Documentação de granularidade.
- [ ] Scripts DDL das tabelas fato e dimensão.
- [ ] Definição das dimensões de calendário e SCD.
""",

    "00-fundamentos-e-arquitetura/02-sql-avancado-e-performance/README.md": """# 02. SQL Avançado e Performance

## Escopo

- Dias 22–24 da trilha principal.
- Common Table Expressions.
- Subqueries analíticas.
- Window Functions.
- Funções de deslocamento e acumulados.

## Entregáveis

- [ ] CTEs simples e recursivas.
- [ ] Consultas com `ROW_NUMBER`, `RANK` e `DENSE_RANK`.
- [ ] Consultas com `LAG`, `LEAD` e `SUM() OVER`.
- [ ] Consultas aplicadas a análises YoY e MoM.
- [ ] Comparação de planos de execução quando aplicável.
""",

    "00-fundamentos-e-arquitetura/03-dax-governanca-rls/README.md": """# 03. DAX Avançado e Governança

## Escopo

- Dias 25–27 da trilha principal.
- Contextos de linha e filtro.
- `CALCULATE` e iteradores.
- Tabelas virtuais.
- Workspaces, apps e Row-Level Security.

## Entregáveis

- [ ] Medidas com contexto de filtro explícito.
- [ ] Medidas com iteradores.
- [ ] Exemplos de tabelas virtuais.
- [ ] Modelo de DRE dinâmica.
- [ ] Cenários de RLS estático e dinâmico.
""",

    "01-etl-e-engenharia-bi/01-pipeline-python-apis/README.md": """# 01. Pipeline Python e APIs

## Escopo

- Dias 28–30 da trilha principal.
- Extração de APIs REST com Requests.
- Limpeza e transformação com Pandas.
- Carga em PostgreSQL ou MySQL com SQLAlchemy.

## Entregáveis

- [ ] Script de extração com paginação e tratamento de erros.
- [ ] Script de transformação e tipagem.
- [ ] Script de carga em banco relacional.
- [ ] Logs e configurações reproduzíveis.
- [ ] Documento com dependências e execução.
""",

    "01-etl-e-engenharia-bi/02-power-query-m-avancado/README.md": """# 02. Power Query M e Qlik Sense

## Escopo

- Dia 31–32 da trilha principal.
- Linguagem M no Power Query.
- Arquitetura e modelo associativo do Qlik Sense.
- Conexões SQL e Data Load Editor.

## Entregáveis

- [ ] Funções ou consultas M reutilizáveis.
- [ ] Dimensão calendário gerada em M.
- [ ] Conexão SQL documentada no Qlik Sense.
- [ ] Dashboard comparativo no Qlik Sense.
""",

    "02-projetos-dashboards-powerbi/01-comercial-vendas-varejo/README.md": """# Projeto 01 — Comercial e Varejo

## Objetivo

Entregar uma solução ponta a ponta com Python, PostgreSQL e Power BI para análise comercial, varejo e Curva ABC.

## Cronograma

- Dia 33: script Python para ingerir os 9 CSVs no PostgreSQL e criar tabelas fato/dimensão.
- Dia 34: Star Schema no Power BI, dimensão calendário e medidas de faturamento, ticket médio, YoY e MoM.
- Dia 35: Curva ABC em DAX e layout executivo no Figma/Power BI.
- Dia 36: validação por SQL, publicação no Power BI Service e documentação técnica.

## Entregáveis

- [ ] Ingestão dos dados Olist ou conjunto equivalente.
- [ ] Modelo Star Schema no PostgreSQL e no Power BI.
- [ ] Medidas de faturamento, ticket médio, YoY, MoM e Curva ABC.
- [ ] Dashboard executivo publicado.
- [ ] README técnico e validação SQL dos números.
""",

    "02-projetos-dashboards-powerbi/02-financeiro-dre-inadimplencia/README.md": """# Projeto 02 — Financeiro e DRE

## Objetivo

Construir DRE dinâmica, margens, fluxo de caixa e análise de inadimplência.

## Cronograma

- Dia 37: plano de contas gerencial e base de recebíveis no SQL/Power Query M.
- Dia 38: DRE matricial dinâmica em DAX com sinais contábeis e análise vertical/horizontal.
- Dia 39: margens bruta, EBITDA e líquida, fluxo de caixa e aging.
- Dia 40: design financeiro, testes de drill-down e documentação no GitHub.

## Entregáveis

- [ ] Plano de contas gerencial.
- [ ] Base de recebíveis preparada.
- [ ] DRE dinâmica em DAX.
- [ ] Margens, fluxo de caixa e aging.
- [ ] Dashboard publicado e documentação técnica.
""",

    "02-projetos-dashboards-powerbi/03-operacional-estoque-pricing/README.md": """# Projeto 03 — Operacional, Estoque e RLS

## Objetivo

Construir painel operacional de estoque, cobertura, ruptura, pricing e governança por região.

## Cronograma

- Dia 41: Star Schema do DataCo Supply Chain para custos, estoque e centros de distribuição.
- Dia 42: DAX para giro de estoque, cobertura, ruptura e pricing.
- Dia 43: implementação e validação de RLS estático ou dinâmico por região.
- Dia 44: finalização visual, publicação e documentação completa.
- Dia 45: revisão final do portfólio, links publicados e preparação do pitch.

## Entregáveis

- [ ] Modelo Star Schema de estoque e centros de distribuição.
- [ ] Medidas de giro, cobertura e ruptura.
- [ ] Medidas de pricing e margem.
- [ ] RLS estático ou dinâmico validado.
- [ ] Dashboard publicado e documentação técnica.
""",
}


def write_readme(rel_path: str, content: str, dry_run: bool) -> bool:
    path = ROOT / rel_path
    rendered = content.strip() + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == rendered:
        print(f"OK: {rel_path}")
        return False
    if dry_run:
        print(f"CRIAR/ATUALIZAR: {rel_path}")
        return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(rendered, encoding="utf-8")
    print(f"Atualizado: {rel_path}")
    return True


def prune_orphan_readmes(expected: set[str], dry_run: bool) -> int:
    removed = 0
    for managed_root in MANAGED_ROOTS:
        root = ROOT / managed_root
        if not root.exists():
            continue
        for path in root.rglob("README.md"):
            rel_path = path.relative_to(ROOT).as_posix()
            if rel_path not in expected:
                if dry_run:
                    print(f"REMOVER ÓRFÃO: {rel_path}")
                else:
                    path.unlink()
                    print(f"Removido: {rel_path}")
                removed += 1
    return removed


def prune_empty_directories(dry_run: bool) -> int:
    removed = 0
    for managed_root in MANAGED_ROOTS:
        root = ROOT / managed_root
        if not root.exists():
            continue
        directories = sorted(
            (path for path in root.rglob("*") if path.is_dir()),
            key=lambda path: len(path.parts),
            reverse=True,
        )
        for directory in directories:
            try:
                has_entries = any(directory.iterdir())
            except (FileNotFoundError, PermissionError):
                continue
            if not has_entries:
                if dry_run:
                    print(f"REMOVER PASTA VAZIA: {directory.relative_to(ROOT).as_posix()}")
                else:
                    directory.rmdir()
                    print(f"Removida pasta vazia: {directory.relative_to(ROOT).as_posix()}")
                removed += 1
    return removed


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Regenera a estrutura de pastas e READMEs alinhada ao cronograma principal."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostra as alterações sem criar, atualizar ou remover arquivos.",
    )
    parser.add_argument(
        "--no-prune",
        action="store_false",
        dest="prune",
        help="Mantém READMEs órfãos e pastas vazias dentro das áreas gerenciadas.",
    )
    parser.set_defaults(prune=True)
    args = parser.parse_args()

    readmes = {**MAIN_READMES, **SUB_READMES}
    expected = set(readmes)
    changed = 0

    for rel_path, content in readmes.items():
        changed += write_readme(rel_path, content, args.dry_run)

    removed = 0
    if args.prune:
        removed = prune_orphan_readmes(expected, args.dry_run)
        removed += prune_empty_directories(args.dry_run)

    if args.dry_run:
        print(f"\nPrévia concluída: {changed} alteração(ões), {removed} remoção(ões).")
    else:
        print(f"\nConcluído: {changed} README(s) criado(s)/atualizado(s).")
        if args.prune:
            print(f"{removed} README(s)/pasta(s) vazio(s) removido(s).")


if __name__ == "__main__":
    main()
