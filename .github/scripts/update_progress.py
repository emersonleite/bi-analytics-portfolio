import re
from pathlib import Path

README_PATH = Path("README.md")

PHASES = [
    ("Fase 1", "### Fase 1:", 72),
    ("Fase 2", "### Fase 2:", 24),
    ("Fase 3", "### Fase 3:", 30),
    ("Fase 4", "### Fase 4:", 54),
]

CHECKBOX_PATTERN = re.compile(r"\[(?P<done>[ xX])\]")
HOURS_PATTERN = re.compile(r"\((?P<hours>\d+(?:\.\d+)?)h\)")


def make_bar(pct: int, width: int = 30) -> str:
    filled = round((pct / 100) * width)
    return f"[{'█' * filled}{'░' * (width - filled)}] {pct}%"


def parse_section(text: str):
    total_tasks = 0
    done_tasks = 0
    done_hours = 0
    total_hours = 0

    for line in text.splitlines():
        if "[ ]" not in line and "[x]" not in line and "[X]" not in line:
            continue
        checkbox = CHECKBOX_PATTERN.search(line)
        hours_match = HOURS_PATTERN.search(line)
        if not checkbox or not hours_match:
            continue
        done_flag = checkbox.group("done")
        hours = float(hours_match.group("hours"))
        total_tasks += 1
        total_hours += hours
        if done_flag.lower() == "x":
            done_tasks += 1
            done_hours += hours

    return done_tasks, total_tasks, done_hours, total_hours


def main():
    content = README_PATH.read_text(encoding="utf-8")

    total_done_tasks = 0
    total_all_tasks = 0
    total_done_hours = 0
    total_all_hours = 0

    phase_pcts = []
    for short_name, prefix, expected_hours in PHASES:
        start = content.find(prefix)
        if start == -1:
            phase_pcts.append(0)
            continue
        next_header = content.find("\n### ", start + len(prefix))
        next_hr = content.find("\n---", start + len(prefix))
        candidates = [pos for pos in (next_header, next_hr) if pos != -1]
        end = min(candidates) if candidates else len(content)
        section = content[start:end]

        d_tasks, t_tasks, d_hours, t_hours = parse_section(section)
        denom = expected_hours
        pct = round((d_hours / denom) * 100) if denom else 0

        total_done_tasks += d_tasks
        total_all_tasks += t_tasks
        total_done_hours += d_hours
        total_all_hours += denom
        phase_pcts.append(pct)

    overall_pct = round((total_done_hours / total_all_hours) * 100) if total_all_hours else 0
    bar = make_bar(overall_pct)

    def format_hours(value: int | float) -> str:
        numeric_value = float(value)
        if numeric_value.is_integer():
            return str(int(numeric_value))
        return str(numeric_value).rstrip("0").rstrip(".")

    done_hours_text = format_hours(total_done_hours)
    all_hours_text = format_hours(total_all_hours)

    new_block = f"""<!-- PROGRESS_START -->
**Progresso Total:** `{overall_pct}%` (`{done_hours_text} / {all_hours_text}h` concluídas • `{total_done_tasks} / {total_all_tasks}` tarefas)

`{bar}`

| Fase | Escopo | Carga Horária | Previsão | Status |
| :--- | :--- | :---: | :---: | :---: |
| **Fase 1** | Power BI Core, DAX & Analytics (`[DSA]` — 20 Capítulos) | 72h | Dias 1–18 | `{phase_pcts[0]}%` |
| **Fase 2** | Modelagem Dimensional & SQL Analítico (`[Externo]`) | 24h | Dias 19–24 | `{phase_pcts[1]}%` |
| **Fase 3** | DAX Avançado, RLS, Python ETL & Qlik (`[Externo]`) | 30h | Dias 25–32 | `{phase_pcts[2]}%` |
| **Fase 4** | Construção, Publicação & Documentação dos 3 Projetos | 54h | Dias 33–45 | `{phase_pcts[3]}%` |
<!-- PROGRESS_END -->"""

    if "<!-- PROGRESS_START -->" in content and "<!-- PROGRESS_END -->" in content:
        updated = re.sub(
            r"<!-- PROGRESS_START -->.*?<!-- PROGRESS_END -->",
            new_block,
            content,
            flags=re.DOTALL,
        )
    else:
        updated = re.sub(
            r"## 📊 Progresso Geral da Trilha.*?(?=\n---)",
            f"## 📊 Progresso Geral da Trilha\n\n{new_block}",
            content,
            count=1,
            flags=re.DOTALL,
        )

    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Progresso atualizado: {overall_pct}% ({total_done_hours}/{total_all_hours}h)")


if __name__ == "__main__":
    main()
