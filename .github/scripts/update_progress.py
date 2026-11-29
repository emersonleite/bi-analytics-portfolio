import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README_PATH = ROOT / "README.md"

CHECKBOX_RE = re.compile(r"^\s*-\s*\[(x|X| )\]\s*(.+)$")
HOURS_RE = re.compile(r"\((\d+)h\)")


def render_bar(pct: float, width: int = 24) -> str:
    filled = int(round((pct / 100.0) * width))
    return "█" * filled + "░" * (width - filled)


def main() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    lines = content.splitlines()

    total_tasks = 0
    done_tasks = 0
    total_hours = 0
    done_hours = 0

    phase_stats = {}
    current_phase = None

    for line in lines:
        if line.startswith("### Fase "):
            current_phase = line.replace("### ", "").strip()
            phase_stats[current_phase] = {"done": 0, "total": 0, "done_h": 0, "total_h": 0}
            continue

        match = CHECKBOX_RE.match(line)
        if match:
            checked = match.group(1).lower() == "x"
            text = match.group(2)
            h_match = HOURS_RE.search(text)
            hours = int(h_match.group(1)) if h_match else 0

            total_tasks += 1
            total_hours += hours
            if checked:
                done_tasks += 1
                done_hours += hours

            if current_phase:
                phase_stats[current_phase]["total"] += 1
                phase_stats[current_phase]["total_h"] += hours
                if checked:
                    phase_stats[current_phase]["done"] += 1
                    phase_stats[current_phase]["done_h"] += hours

    pct = (done_hours / total_hours * 100.0) if total_hours > 0 else (
        (done_tasks / total_tasks * 100.0) if total_tasks > 0 else 0.0
    )
    bar = render_bar(pct)

    summary_lines = [
        "<!-- PROGRESS_START -->",
        f"**Progresso Geral:** `{bar}` **{pct:.1f}%** ({done_hours}h / {total_hours}h concluídas • {done_tasks}/{total_tasks} entregas)",
        "",
        "| Fase | Progresso | Horas |",
        "| :--- | :--- | :---: |",
    ]

    for phase_name, st in phase_stats.items():
        p_pct = (st["done_h"] / st["total_h"] * 100.0) if st["total_h"] > 0 else 0.0
        p_bar = render_bar(p_pct, width=14)
        short_name = phase_name.split("—")[0].strip()
        summary_lines.append(
            f"| {short_name} | `{p_bar}` {p_pct:.0f}% | {st['done_h']}h / {st['total_h']}h |"
        )

    summary_lines.append("<!-- PROGRESS_END -->")
    new_block = "\n".join(summary_lines)

    pattern = re.compile(r"<!-- PROGRESS_START -->.*?<!-- PROGRESS_END -->", re.DOTALL)
    if pattern.search(content):
        updated = pattern.sub(new_block, content)
    else:
        updated = content

    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Progresso atualizado: {pct:.1f}% ({done_hours}h/{total_hours}h)")


if __name__ == "__main__":
    main()
