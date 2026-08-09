from __future__ import annotations

from pathlib import Path
import re

from rik_ai.domain import PaperPaths, RikAIError
from rik_ai.markdown_io import parse_frontmatter


REQUIRED_PAPER_FILES = (
    "paper.md",
    "summary.md",
    "questions.md",
    "insights.md",
    "tasks.md",
)

REQUIRED_FRONTMATTER_KEYS = {
    "paper.md": {"id", "title", "authors", "year", "status", "source_pdf", "created", "updated"},
    "summary.md": {"paper_id", "title", "created", "updated"},
    "questions.md": {"paper_id", "created", "updated"},
    "insights.md": {"paper_id", "created", "updated"},
    "tasks.md": {"paper_id", "created", "updated"},
}

REQUIRED_HEADINGS = {
    "paper.md": {"# TL;DR", "## なぜ読むのか", "## 現在の理解", "## 未解決論点", "## 関連ファイル", "## 次にやること"},
    "summary.md": {"# 論文要約", "## 何の問題を扱っているか", "## 何が新規性か", "## 方法の骨子", "## 実験・結果の要点", "## 制約や限界", "## 自分なりの理解"},
    "questions.md": {"# Questions", "## Open", "## Investigating", "## Resolved", "## Deferred"},
    "insights.md": {"# Insights", "## Insights"},
    "tasks.md": {"# Tasks", "## Todo", "## Done"},
}

WIKILINK_PATTERN = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
REQUIRED_SESSION_FRONTMATTER_KEYS = {"paper_id", "session_id", "date", "objective"}
REQUIRED_SESSION_HEADINGS = {"# セッション目的", "## 話したこと", "## 新しく分かったこと", "## 新規疑問", "## 洞察・考察", "## 次回の論点"}
REQUIRED_SECTION_FRONTMATTER_KEYS = {
    "paper_id",
    "section_id",
    "section_order",
    "title",
    "status",
    "coverage_status",
    "source_sentence_count",
    "created",
    "updated",
}
REQUIRED_SECTION_HEADINGS = {"## 精読", "## 全体の流れ"}
SECTION_SENTENCE_HEADING_PATTERN = re.compile(r"^(#{3,4}) 第(\d+)文$")
SECTION_PLACEHOLDER_SNIPPETS = (
    "原文引用",
    "ここに訳を書く。",
    "この文が何を主張しているかを書く。",
    "この文がこの section / 論文全体でなぜ重要かを書く。",
    "具体例、比喩、前後文とのつながり、誤解しやすい点を書く。",
    "- 未記入",
)
FENCED_CODE_BLOCK_PATTERN = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_PATTERN = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")
MATH_INLINE_CODE_PATTERNS = (
    re.compile(r"\\[A-Za-z]+"),
    re.compile(r"\^"),
    re.compile(r"\bO\([^`]+\)"),
    re.compile(r"\b(?:[A-Za-z]|[A-Z]{1,3})_(?:\{[^`]+\}|[A-Za-z0-9:+-]+)\b"),
    re.compile(r"\((?:[A-Z][A-Za-z0-9]*\s*,\s*)+[A-Z][A-Za-z0-9]*\)"),
)


def require_existing_paper(paths: PaperPaths, paper_id: str) -> None:
    if not paths.paper_dir.exists():
        raise RikAIError(f"論文ワークスペースが見つかりません: {paper_id}")


def validate_section_note(section_path: Path, expected_paper_ref: str) -> list[str]:
    errors: list[str] = []
    relative_path = f"sections/{section_path.name}"
    text = section_path.read_text(encoding="utf-8")
    metadata = parse_frontmatter(text)
    if not metadata:
        return [f"missing_frontmatter: {relative_path}"]

    missing_keys = REQUIRED_SECTION_FRONTMATTER_KEYS - set(metadata.keys())
    for key in sorted(missing_keys):
        errors.append(f"missing_frontmatter_key: {relative_path}:{key}")

    if metadata.get("paper_id") != expected_paper_ref:
        errors.append(f"paper_id_mismatch: {relative_path}:{metadata.get('paper_id')} != {expected_paper_ref}")

    title = str(metadata.get("title", section_path.stem))
    expected_title_heading = f"# {title}"
    if expected_title_heading not in text:
        errors.append(f"missing_heading: {relative_path}:{expected_title_heading}")
    for heading in sorted(REQUIRED_SECTION_HEADINGS):
        if heading not in text:
            errors.append(f"missing_heading: {relative_path}:{heading}")

    try:
        section_order = int(str(metadata.get("section_order")))
    except (TypeError, ValueError):
        errors.append(f"invalid_section_order: {relative_path}:{metadata.get('section_order')}")
    else:
        expected_prefix = f"{section_order:02d}-"
        if not section_path.name.startswith(expected_prefix):
            errors.append(f"section_order_mismatch: {relative_path}:{section_order}")

    numbering_errors, captured_sentence_count = validate_sentence_numbering(text)
    errors.extend(f"{code}: {relative_path}:{detail}" for code, detail in numbering_errors)

    status = str(metadata.get("status", "draft"))
    coverage_status = str(metadata.get("coverage_status", "source_unverified"))
    source_sentence_count_raw = str(metadata.get("source_sentence_count", "unknown"))
    if status == "complete":
        for snippet in SECTION_PLACEHOLDER_SNIPPETS:
            if snippet in text:
                errors.append(f"section_placeholder_remaining: {relative_path}:{snippet}")
        if coverage_status != "complete":
            errors.append(f"section_coverage_unverified: {relative_path}:{coverage_status}")
        if source_sentence_count_raw.isdigit():
            expected_sentence_count = int(source_sentence_count_raw)
            if captured_sentence_count != expected_sentence_count:
                errors.append(
                    f"sentence_coverage_incomplete: {relative_path}:{captured_sentence_count}/{expected_sentence_count}"
                )
        else:
            errors.append(f"missing_source_sentence_count: {relative_path}:{source_sentence_count_raw}")

    errors.extend(_validate_math_rendering(text, relative_path))
    return errors


def validate_sentence_numbering(text: str) -> tuple[list[tuple[str, str]], int]:
    errors: list[tuple[str, str]] = []
    expected_numbers: dict[str, int] = {"<root>": 1}
    seen_sentences: dict[str, int] = {"<root>": 0}
    current_group = "<root>"
    captured_sentence_count = 0

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("### ") and not SECTION_SENTENCE_HEADING_PATTERN.match(line):
            current_group = line[4:].strip()
            expected_numbers.setdefault(current_group, 1)
            seen_sentences.setdefault(current_group, 0)
            continue

        match = SECTION_SENTENCE_HEADING_PATTERN.match(line)
        if not match:
            continue

        level, number_text = match.groups()
        if level == "###":
            group = "<root>"
        else:
            group = current_group
            expected_numbers.setdefault(group, 1)
            seen_sentences.setdefault(group, 0)

        number = int(number_text)
        expected = expected_numbers[group]
        if number != expected:
            errors.append(("sentence_number_gap", f"{group}: expected 第{expected}文, found 第{number}文"))
            expected_numbers[group] = number + 1
        else:
            expected_numbers[group] = expected + 1
        seen_sentences[group] += 1
        captured_sentence_count += 1

    return errors, captured_sentence_count


def validate_workspace(paths: PaperPaths) -> list[str]:
    errors: list[str] = []
    expected_paper_ref = f"paper-{paths.paper_dir.name}"
    for filename in REQUIRED_PAPER_FILES:
        path = paths.paper_dir / filename
        if not path.exists():
            errors.append(f"missing_file: {path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        metadata = parse_frontmatter(text)
        if not metadata:
            errors.append(f"missing_frontmatter: {path.name}")
            continue
        missing_keys = REQUIRED_FRONTMATTER_KEYS[filename] - set(metadata.keys())
        for key in sorted(missing_keys):
            errors.append(f"missing_frontmatter_key: {path.name}:{key}")
        if filename == "paper.md":
            if metadata.get("id") != expected_paper_ref:
                errors.append(f"id_mismatch: {path.name}:{metadata.get('id')} != {expected_paper_ref}")
        else:
            if metadata.get("paper_id") != expected_paper_ref:
                errors.append(f"paper_id_mismatch: {path.name}:{metadata.get('paper_id')} != {expected_paper_ref}")
        for heading in sorted(REQUIRED_HEADINGS[filename]):
            if heading not in text:
                errors.append(f"missing_heading: {path.name}:{heading}")
        errors.extend(_validate_math_rendering(text, path.name))

    if not paths.sessions_dir.exists():
        errors.append("missing_dir: sessions")
    if not paths.assets_dir.exists():
        errors.append("missing_dir: assets")
    if not paths.source_pdf.exists():
        errors.append("missing_file: source.pdf")

    if paths.sessions_dir.exists():
        for session_path in sorted(paths.sessions_dir.glob("*.md")):
            text = session_path.read_text(encoding="utf-8")
            metadata = parse_frontmatter(text)
            if not metadata:
                errors.append(f"missing_frontmatter: sessions/{session_path.name}")
                continue
            missing_keys = REQUIRED_SESSION_FRONTMATTER_KEYS - set(metadata.keys())
            for key in sorted(missing_keys):
                errors.append(f"missing_frontmatter_key: sessions/{session_path.name}:{key}")
            if metadata.get("paper_id") != expected_paper_ref:
                errors.append(
                    f"paper_id_mismatch: sessions/{session_path.name}:{metadata.get('paper_id')} != {expected_paper_ref}"
                )
            expected_session_id = session_path.stem
            if metadata.get("session_id") != expected_session_id:
                errors.append(
                    f"session_id_mismatch: sessions/{session_path.name}:{metadata.get('session_id')} != {expected_session_id}"
                )
            for heading in sorted(REQUIRED_SESSION_HEADINGS):
                if heading not in text:
                    errors.append(f"missing_heading: sessions/{session_path.name}:{heading}")
            errors.extend(_validate_math_rendering(text, f"sessions/{session_path.name}"))

    if paths.sections_dir.exists():
        for section_path in sorted(paths.sections_dir.glob("*.md")):
            errors.extend(validate_section_note(section_path, expected_paper_ref))
    else:
        errors.append("missing_dir: sections")

    if paths.paper_file.exists():
        paper_text = paths.paper_file.read_text(encoding="utf-8")
        for target in WIKILINK_PATTERN.findall(paper_text):
            normalized = target.split("/")[0]
            if normalized == "summary" and not paths.summary_file.exists():
                errors.append("broken_wikilink: summary")
            elif normalized == "questions" and not paths.questions_file.exists():
                errors.append("broken_wikilink: questions")
            elif normalized == "insights" and not paths.insights_file.exists():
                errors.append("broken_wikilink: insights")
            elif normalized == "tasks" and not paths.tasks_file.exists():
                errors.append("broken_wikilink: tasks")
    return errors


def _validate_math_rendering(text: str, relative_path: str) -> list[str]:
    stripped = FENCED_CODE_BLOCK_PATTERN.sub("", text)
    errors: list[str] = []
    for match in INLINE_CODE_PATTERN.finditer(stripped):
        snippet = match.group(1).strip()
        if any(pattern.search(snippet) for pattern in MATH_INLINE_CODE_PATTERNS):
            errors.append(f"math_should_use_markdown: {relative_path}:`{snippet}`")
    return errors
