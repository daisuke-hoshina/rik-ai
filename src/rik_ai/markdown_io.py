from __future__ import annotations

from pathlib import Path
import tempfile
import re

from rik_ai.domain import RikAIError


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w",
        encoding="utf-8",
        dir=path.parent,
        delete=False,
        prefix=f".{path.name}.",
        suffix=".tmp",
    ) as handle:
        handle.write(content.rstrip() + "\n")
        temp_path = Path(handle.name)
    temp_path.replace(path)


def write_text(path: Path, content: str) -> None:
    atomic_write_text(path, content)


def parse_frontmatter(text: str) -> dict[str, object]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}

    data: dict[str, object] = {}
    index = 1
    current_key: str | None = None
    current_list: list[str] | None = None
    while index < len(lines):
        line = lines[index]
        if line.strip() == "---":
            break
        if line.startswith("  - ") and current_key and current_list is not None:
            current_list.append(line[4:].strip())
        elif ":" in line:
            key, raw_value = line.split(":", 1)
            key = key.strip()
            value = raw_value.strip()
            if value == "":
                current_key = key
                current_list = []
                data[key] = current_list
            else:
                current_key = key
                current_list = None
                data[key] = value
        index += 1
    return data


def render_frontmatter(data: dict[str, object]) -> str:
    lines = ["---"]
    for key, value in data.items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            for item in value:
                lines.append(f"  - {item}")
        else:
            lines.append(f"{key}: {value}")
    lines.append("---")
    return "\n".join(lines)


def update_frontmatter(path: Path, updates: dict[str, object]) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        raise RikAIError(f"{path} に frontmatter がありません。")

    end_index = 1
    while end_index < len(lines):
        if lines[end_index].strip() == "---":
            break
        end_index += 1

    current = parse_frontmatter(text)
    current.update(updates)
    body = "\n".join(lines[end_index + 1 :]).lstrip("\n")
    rendered = render_frontmatter(current)
    if body:
        rendered += "\n\n" + body.rstrip() + "\n"
    else:
        rendered += "\n"
    atomic_write_text(path, rendered)


def append_under_heading(path: Path, heading: str, entry: str) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    target = heading.strip()

    for index, line in enumerate(lines):
        if line.strip() == target:
            insert_at = index + 1
            while insert_at < len(lines) and lines[insert_at].strip() == "":
                insert_at += 1
            while insert_at < len(lines) and not lines[insert_at].startswith("## "):
                insert_at += 1

            new_lines = lines[:insert_at]
            if new_lines and new_lines[-1].strip() != "":
                new_lines.append("")
            new_lines.extend(entry.rstrip().splitlines())
            new_lines.append("")
            new_lines.extend(lines[insert_at:])
            atomic_write_text(path, "\n".join(new_lines))
            return

    text = text.rstrip() + "\n\n" + heading + "\n\n" + entry.rstrip() + "\n"
    atomic_write_text(path, text)


def replace_section(path: Path, heading: str, content: str) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    target = heading.strip()

    for index, line in enumerate(lines):
        if line.strip() == target:
            end = index + 1
            while end < len(lines) and not lines[end].startswith("## "):
                end += 1

            new_lines = lines[: index + 1]
            new_lines.append("")
            new_lines.extend(content.rstrip().splitlines())
            new_lines.append("")
            new_lines.extend(lines[end:])
            atomic_write_text(path, "\n".join(new_lines))
            return

    text = text.rstrip() + "\n\n" + heading + "\n\n" + content.rstrip() + "\n"
    atomic_write_text(path, text)


def collect_section_lines(path: Path, heading: str) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    target = heading.strip()

    for index, line in enumerate(lines):
        if line.strip() == target:
            items: list[str] = []
            cursor = index + 1
            while cursor < len(lines) and not lines[cursor].startswith("## "):
                current = lines[cursor].rstrip()
                if current.startswith("- "):
                    items.append(current)
                cursor += 1
            return items
    return []


def normalize_list_line(line: str) -> str:
    normalized = line.strip()
    normalized = re.sub(r"^- \[[ x]\]\s*", "", normalized)
    normalized = re.sub(r"^- ", "", normalized)
    normalized = re.sub(r"\s+_\(added: .*?\)_$", "", normalized)
    return normalized.strip().casefold()


def section_contains_entry(path: Path, heading: str, entry: str) -> bool:
    normalized_target = normalize_list_line(entry)
    for line in collect_section_lines(path, heading):
        if normalize_list_line(line) == normalized_target:
            return True
    return False


def find_entry_heading(path: Path, headings: list[str], entry: str) -> str | None:
    normalized_target = normalize_list_line(entry)
    for heading in headings:
        for line in collect_section_lines(path, heading):
            if normalize_list_line(line) == normalized_target:
                return heading
    return None


def remove_entry_from_headings(path: Path, headings: list[str], entry: str) -> bool:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    normalized_target = normalize_list_line(entry)
    current_heading = ""
    changed = False
    kept: list[str] = []

    for line in lines:
        if line.startswith("## "):
            current_heading = line.strip()
        if current_heading in headings and line.lstrip().startswith("- "):
            if normalize_list_line(line) == normalized_target:
                changed = True
                continue
        kept.append(line)

    if changed:
        atomic_write_text(path, "\n".join(kept))
    return changed


def remove_lines_containing(path: Path, snippets: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    filtered = [line for line in lines if all(snippet not in line for snippet in snippets)]
    compacted: list[str] = []
    previous_blank = False
    for line in filtered:
        is_blank = line.strip() == ""
        if is_blank and previous_blank:
            continue
        compacted.append(line)
        previous_blank = is_blank
    if compacted != lines:
        atomic_write_text(path, "\n".join(compacted))
