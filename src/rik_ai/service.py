from __future__ import annotations

from pathlib import Path
import shutil

from rik_ai.domain import (
    PaperPaths,
    RikAIError,
    build_paper_paths,
    datetime_string,
    ensure_vault,
    infer_paper_id,
    relative_link,
    slugify,
    today_string,
)
from rik_ai.markdown_io import (
    append_under_heading,
    collect_section_lines,
    find_entry_heading,
    parse_frontmatter,
    remove_lines_containing,
    remove_entry_from_headings,
    section_contains_entry,
    replace_section,
    update_frontmatter,
    write_text,
)
from rik_ai.pdf_sections import ExtractedSectionDraft, ExtractedSectionSpec, extract_section_specs
from rik_ai.section_ids import assign_sentence_ids
from rik_ai.section_enrichment import (
    enrich_section_file,
    normalize_section_source_hyphenation_file,
    parse_section_document,
    render_section_document,
    transfer_section_annotations,
)
from rik_ai.templates import (
    build_insights_document,
    build_paper_document,
    build_questions_document,
    build_section_document,
    build_session_document,
    build_summary_document,
    build_tasks_document,
)
from rik_ai.validation import require_existing_paper, validate_workspace


DEFAULT_SECTION_SPECS: tuple[dict[str, object], ...] = (
    {"title": "Abstract", "section_order": 0, "section_id": "abstract", "subsections": []},
    {"title": "Introduction", "section_order": 1, "section_id": "introduction", "subsections": []},
    {"title": "Related Work", "section_order": 2, "section_id": "related-work", "subsections": []},
    {"title": "Methodology", "section_order": 3, "section_id": "methodology", "subsections": []},
    {"title": "Analysis", "section_order": 4, "section_id": "analysis", "subsections": []},
    {"title": "Experiments", "section_order": 5, "section_id": "experiments", "subsections": []},
    {"title": "Conclusion", "section_order": 6, "section_id": "conclusion", "subsections": []},
)


def require_paper(vault_dir: Path, paper_id: str) -> PaperPaths:
    paths = build_paper_paths(vault_dir, paper_id)
    require_existing_paper(paths, paper_id)
    return paths


def sync_paper_hub(paths: PaperPaths) -> None:
    unresolved = collect_section_lines(paths.questions_file, "## Open")
    unresolved.extend(collect_section_lines(paths.questions_file, "## Investigating"))
    todo = collect_section_lines(paths.tasks_file, "## Todo")
    unresolved = [line for line in unresolved if "疑問を追加する" not in line]
    todo = [line for line in todo if "次のアクションを追加する" not in line]

    replace_section(
        paths.paper_file,
        "## 未解決論点",
        "\n".join(unresolved or ["- [ ] 疑問を追加する"]),
    )
    replace_section(
        paths.paper_file,
        "## 次にやること",
        "\n".join(todo or ["- [ ] 次のアクションを追加する"]),
    )


def sync_section_links(paths: PaperPaths) -> None:
    current_lines = collect_section_lines(paths.paper_file, "## 関連ファイル")
    fixed_lines = [line for line in current_lines if "/sections/" not in line]
    section_lines: list[str] = []
    for section_path in sorted(paths.sections_dir.glob("*.md")):
        metadata = parse_frontmatter(section_path.read_text(encoding="utf-8"))
        title = str(metadata.get("title", section_path.stem))
        section_lines.append(
            f"- [[papers/{paths.paper_dir.name}/sections/{section_path.stem}|{title}]]"
        )
    replace_section(paths.paper_file, "## 関連ファイル", "\n".join(fixed_lines + section_lines))


def latest_session_file(sessions_dir: Path) -> str:
    sessions = sorted(path.name for path in sessions_dir.glob("*.md"))
    return sessions[-1] if sessions else "-"


def seed_initial_section_notes(
    vault_dir: Path,
    paper_id: str,
    extracted_specs: tuple[ExtractedSectionSpec, ...] | None = None,
) -> None:
    if extracted_specs:
        for spec in extracted_specs:
            add_section_note(
                vault_dir,
                paper_id,
                title=spec.title,
                section_order=spec.section_order,
                section_id=spec.section_id,
                subsections=[],
                source_session=None,
                mark_reading=False,
                rebuild_index_after=False,
                extracted_draft=spec.extracted_draft,
            )
        return

    for spec in DEFAULT_SECTION_SPECS:
        add_section_note(
            vault_dir,
            paper_id,
            title=str(spec["title"]),
            section_order=int(spec["section_order"]),
            section_id=str(spec["section_id"]),
            subsections=list(spec["subsections"]),
            source_session=None,
            mark_reading=False,
            rebuild_index_after=False,
            extracted_draft=None,
        )


def create_workspace(
    vault_dir: Path,
    pdf_path: Path,
    *,
    title: str | None,
    authors: list[str],
    year: str | None,
    url: str | None,
    reason: str | None,
    slug: str | None,
) -> PaperPaths:
    if not pdf_path.exists():
        raise RikAIError(f"PDF が見つかりません: {pdf_path}")

    ensure_vault(vault_dir)
    paper_id = infer_paper_id(title, pdf_path, slug, year)
    paths = build_paper_paths(vault_dir, paper_id)
    if paths.paper_dir.exists():
        raise RikAIError(f"既に同名の論文ワークスペースがあります: {paper_id}")

    paths.paper_dir.mkdir(parents=True, exist_ok=False)
    paths.sections_dir.mkdir()
    paths.sessions_dir.mkdir()
    paths.assets_dir.mkdir()
    shutil.copy2(pdf_path, paths.source_pdf)

    today = today_string()
    actual_title = title or pdf_path.stem
    paper_frontmatter: dict[str, object] = {
        "id": f"paper-{paper_id}",
        "title": actual_title,
        "authors": authors or ["Unknown"],
        "year": year or "unknown",
        "status": "unread",
        "tags": ["paper"],
        "source_pdf": "./source.pdf",
        "created": today,
        "updated": today,
    }
    if url:
        paper_frontmatter["url"] = url

    write_text(paths.paper_file, build_paper_document(paper_frontmatter, reason))
    write_text(paths.summary_file, build_summary_document(paper_id, actual_title, today))
    write_text(paths.questions_file, build_questions_document(paper_id, today))
    write_text(paths.insights_file, build_insights_document(paper_id, today))
    write_text(paths.tasks_file, build_tasks_document(paper_id, today))
    seed_initial_section_notes(vault_dir, paper_id, extract_section_specs(paths.source_pdf))

    rebuild_index(vault_dir)
    return paths


def rebuild_section_notes_from_source(vault_dir: Path, paper_id: str) -> list[Path]:
    paths = require_paper(vault_dir, paper_id)
    extracted_specs = extract_section_specs(paths.source_pdf)
    if not extracted_specs:
        raise RikAIError("source.pdf から section を抽出できませんでした。")

    for section_path in sorted(paths.sections_dir.glob("*.md")):
        section_path.unlink()

    created_paths: list[Path] = []
    for spec in extracted_specs:
        created_paths.append(
            add_section_note(
                vault_dir,
                paper_id,
                title=spec.title,
                section_order=spec.section_order,
                section_id=spec.section_id,
                subsections=[],
                source_session=None,
                mark_reading=False,
                rebuild_index_after=False,
                extracted_draft=spec.extracted_draft,
            )
        )

    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    rebuild_index(vault_dir)
    return created_paths


def add_section_note(
    vault_dir: Path,
    paper_id: str,
    *,
    title: str,
    section_order: int,
    section_id: str | None,
    subsections: list[str],
    source_session: str | None,
    mark_reading: bool = True,
    rebuild_index_after: bool = True,
    extracted_draft: ExtractedSectionDraft | None = None,
) -> Path:
    paths = require_paper(vault_dir, paper_id)
    paths.sections_dir.mkdir(exist_ok=True)

    resolved_section_id = slugify(section_id or title)
    filename = f"{section_order:02d}-{resolved_section_id}.md"
    section_path = paths.sections_dir / filename
    if section_path.exists():
        raise RikAIError(f"既に同名の section ノートがあります: {relative_link(vault_dir, section_path)}")

    section_text = build_section_document(
        paper_id,
        resolved_section_id,
        section_order,
        title,
        today_string(),
        subsections,
        source_session,
        extracted_draft,
    )
    write_text(section_path, section_text)

    sync_section_links(paths)

    updates: dict[str, object] = {"updated": today_string()}
    if mark_reading:
        updates["status"] = "reading"
    update_frontmatter(paths.paper_file, updates)
    if rebuild_index_after:
        rebuild_index(vault_dir)
    return section_path


def sync_section_sentence_ids(vault_dir: Path, paper_id: str) -> list[Path]:
    paths = require_paper(vault_dir, paper_id)
    updated_paths: list[Path] = []

    for section_path in sorted(paths.sections_dir.glob("*.md")):
        text = section_path.read_text(encoding="utf-8")
        metadata = parse_frontmatter(text)
        try:
            section_order = int(str(metadata.get("section_order")))
        except (TypeError, ValueError):
            continue

        updated_text = assign_sentence_ids(text, section_order)
        if updated_text.strip() == text.strip():
            continue

        write_text(section_path, updated_text)
        update_frontmatter(section_path, {"updated": today_string()})
        updated_paths.append(section_path)

    if updated_paths:
        update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
        rebuild_index(vault_dir)
    return updated_paths


def normalize_section_source_hyphenation(vault_dir: Path, paper_id: str) -> list[Path]:
    paths = require_paper(vault_dir, paper_id)
    updated_paths: list[Path] = []

    for section_path in sorted(paths.sections_dir.glob("*.md")):
        if normalize_section_source_hyphenation_file(section_path):
            updated_paths.append(section_path)

    if updated_paths:
        update_frontmatter(paths.paper_file, {"updated": today_string()})
        rebuild_index(vault_dir)
    return updated_paths


def refresh_section_source(
    vault_dir: Path,
    paper_id: str,
    *,
    section_id: str,
) -> Path:
    paths = require_paper(vault_dir, paper_id)
    matching_specs = [
        spec
        for spec in extract_section_specs(paths.source_pdf)
        if spec.section_id == section_id
    ]
    if not matching_specs:
        raise RikAIError(f"source.pdf に section_id={section_id} が見つかりません。")
    spec = matching_specs[0]

    matching_paths = []
    for section_path in sorted(paths.sections_dir.glob("*.md")):
        metadata = parse_frontmatter(section_path.read_text(encoding="utf-8"))
        if str(metadata.get("section_id")) == section_id:
            matching_paths.append(section_path)
    if not matching_paths:
        raise RikAIError(f"section_id={section_id} の既存ノートが見つかりません。")

    section_path = matching_paths[0]
    current_text = section_path.read_text(encoding="utf-8")
    current_metadata = parse_frontmatter(current_text)
    refreshed_text = build_section_document(
        paper_id,
        spec.section_id,
        spec.section_order,
        spec.title,
        today_string(),
        [],
        str(current_metadata.get("source_session")) if current_metadata.get("source_session") else None,
        spec.extracted_draft,
    )
    refreshed_document = transfer_section_annotations(
        parse_section_document(current_text),
        parse_section_document(refreshed_text),
    )
    write_text(section_path, render_section_document(refreshed_document))
    update_frontmatter(
        section_path,
        {
            "created": current_metadata.get("created", today_string()),
            "updated": today_string(),
            "status": current_metadata.get("status", "draft"),
        },
    )
    sync_section_links(paths)
    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    rebuild_index(vault_dir)
    return section_path


def enrich_section_notes(
    vault_dir: Path,
    paper_id: str,
    *,
    section_id: str | None,
    model: str,
    overwrite: bool,
    chunk_size: int,
) -> list[Path]:
    paths = require_paper(vault_dir, paper_id)
    updated_paths: list[Path] = []

    for section_path in sorted(paths.sections_dir.glob("*.md")):
        metadata = parse_frontmatter(section_path.read_text(encoding="utf-8"))
        if section_id and str(metadata.get("section_id")) != section_id:
            continue
        changed = enrich_section_file(
            section_path,
            model=model,
            overwrite=overwrite,
            chunk_size=chunk_size,
        )
        if changed:
            updated_paths.append(section_path)

    if updated_paths:
        update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
        rebuild_index(vault_dir)
    return updated_paths


def enrich_auto_extracted_section_notes(
    vault_dir: Path,
    paper_id: str,
    *,
    model: str,
    overwrite: bool,
    chunk_size: int,
) -> list[Path]:
    paths = require_paper(vault_dir, paper_id)
    updated_paths: list[Path] = []

    for section_path in sorted(paths.sections_dir.glob("*.md")):
        metadata = parse_frontmatter(section_path.read_text(encoding="utf-8"))
        if str(metadata.get("coverage_status")) != "source_extracted_auto":
            continue
        changed = enrich_section_file(
            section_path,
            model=model,
            overwrite=overwrite,
            chunk_size=chunk_size,
        )
        if changed:
            updated_paths.append(section_path)

    if updated_paths:
        update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
        rebuild_index(vault_dir)
    return updated_paths


def next_session_id(sessions_dir: Path) -> str:
    prefix = today_string()
    candidates = sorted(sessions_dir.glob(f"{prefix}-*.md"))
    sequence = len(candidates) + 1
    return f"{prefix}-{sequence:02d}"


def add_session(
    vault_dir: Path,
    paper_id: str,
    *,
    objective: str,
    discussed: list[str],
    learned: list[str],
    questions: list[str],
    insights: list[str],
    next_topics: list[str],
) -> Path:
    paths = require_paper(vault_dir, paper_id)
    errors = validate_workspace(paths)
    if errors:
        raise RikAIError("workspace validation failed: " + ", ".join(errors))

    session_id = next_session_id(paths.sessions_dir)
    session_path = paths.sessions_dir / f"{session_id}.md"
    session_text = build_session_document(
        paper_id,
        session_id,
        today_string(),
        objective,
        discussed,
        learned,
        questions,
        insights,
        next_topics,
    )
    write_text(session_path, session_text)

    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    for question in questions:
        add_question(vault_dir, paper_id, body=question, status="Open")
    for insight in insights:
        add_insight(vault_dir, paper_id, body=insight)
    for next_topic in next_topics:
        add_task(vault_dir, paper_id, body=next_topic, done=False)

    sync_paper_hub(paths)
    rebuild_index(vault_dir)
    return session_path


def add_question(vault_dir: Path, paper_id: str, *, body: str, status: str) -> bool:
    paths = require_paper(vault_dir, paper_id)
    valid_status = {"Open", "Investigating", "Resolved", "Deferred"}
    if status not in valid_status:
        raise RikAIError(f"question status は {', '.join(sorted(valid_status))} のいずれかです。")
    entry = f"- [{'x' if status == 'Resolved' else ' '}] {body} _(added: {today_string()})_"
    headings = ["## Open", "## Investigating", "## Resolved", "## Deferred"]
    target_heading = f"## {status}"
    existing_heading = find_entry_heading(paths.questions_file, headings, entry)
    if existing_heading == target_heading:
        return False
    if existing_heading:
        remove_entry_from_headings(paths.questions_file, headings, entry)

    append_under_heading(
        paths.questions_file,
        target_heading,
        entry,
    )
    remove_lines_containing(paths.questions_file, ["疑問を追加する"])
    update_frontmatter(paths.questions_file, {"updated": today_string()})
    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    sync_paper_hub(paths)
    rebuild_index(vault_dir)
    return True


def add_insight(vault_dir: Path, paper_id: str, *, body: str) -> bool:
    paths = require_paper(vault_dir, paper_id)
    entry = f"- {body} _(added: {today_string()})_"
    if section_contains_entry(paths.insights_file, "## Insights", entry):
        return False
    append_under_heading(
        paths.insights_file,
        "## Insights",
        entry,
    )
    remove_lines_containing(paths.insights_file, ["洞察を追加する"])
    update_frontmatter(paths.insights_file, {"updated": today_string()})
    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    rebuild_index(vault_dir)
    return True


def add_task(vault_dir: Path, paper_id: str, *, body: str, done: bool) -> bool:
    paths = require_paper(vault_dir, paper_id)
    heading = "## Done" if done else "## Todo"
    checkbox = "x" if done else " "
    entry = f"- [{checkbox}] {body} _(added: {today_string()})_"
    task_headings = ["## Todo", "## Done"]
    existing_heading = find_entry_heading(paths.tasks_file, task_headings, entry)
    if existing_heading == heading:
        return False
    if existing_heading:
        remove_entry_from_headings(paths.tasks_file, task_headings, entry)
    append_under_heading(
        paths.tasks_file,
        heading,
        entry,
    )
    remove_lines_containing(paths.tasks_file, ["次のアクションを追加する"])
    update_frontmatter(paths.tasks_file, {"updated": today_string()})
    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    sync_paper_hub(paths)
    rebuild_index(vault_dir)
    return True


def update_summary_sections(vault_dir: Path, paper_id: str, sections: dict[str, str]) -> None:
    paths = require_paper(vault_dir, paper_id)
    mapping = {
        "tldr": "# TL;DR",
        "problem": "## 何の問題を扱っているか",
        "novelty": "## 何が新規性か",
        "method": "## 方法の骨子",
        "results": "## 実験・結果の要点",
        "limitations": "## 制約や限界",
        "understanding": "## 自分なりの理解",
    }
    for key, value in sections.items():
        if value:
            if key == "tldr":
                replace_section(paths.paper_file, mapping[key], value)
            else:
                replace_section(paths.summary_file, mapping[key], value)
    update_frontmatter(paths.summary_file, {"updated": today_string()})
    update_frontmatter(paths.paper_file, {"updated": today_string(), "status": "reading"})
    if sections.get("understanding"):
        replace_section(paths.paper_file, "## 現在の理解", sections["understanding"])
    rebuild_index(vault_dir)


def rebuild_index(vault_dir: Path) -> Path:
    ensure_vault(vault_dir)
    index_path = vault_dir / "indexes" / "papers.md"
    paper_dirs = sorted((vault_dir / "papers").glob("*"))

    lines = [
        "---",
        f"generated: {datetime_string()}",
        "---",
        "",
        "# Papers Index",
        "",
        "| Paper ID | Title | Year | Status | Updated |",
        "| --- | --- | --- | --- | --- |",
    ]

    for paper_dir in paper_dirs:
        paper_file = paper_dir / "paper.md"
        if not paper_file.exists():
            continue
        metadata = parse_frontmatter(paper_file.read_text(encoding="utf-8"))
        lines.append(
            "| {paper_id} | [[papers/{paper_id}/paper|{title}]] | {year} | {status} | {updated} |".format(
                paper_id=paper_dir.name,
                title=metadata.get("title", paper_dir.name),
                year=metadata.get("year", "-"),
                status=metadata.get("status", "-"),
                updated=metadata.get("updated", "-"),
            )
        )

    if len(lines) == 7:
        lines.extend(["| - | - | - | - | - |", "", "まだ論文は登録されていません。"])
    write_text(index_path, "\n".join(lines))
    return index_path


def list_session_files(sessions_dir: Path) -> list[str]:
    return sorted(path.name for path in sessions_dir.glob("*.md"))


def list_section_files(sections_dir: Path) -> list[Path]:
    return sorted(sections_dir.glob("*.md"))


def paper_status(vault_dir: Path, paper_id: str) -> str:
    paths = require_paper(vault_dir, paper_id)
    metadata = parse_frontmatter(paths.paper_file.read_text(encoding="utf-8"))
    sessions = list_session_files(paths.sessions_dir)
    sections = list_section_files(paths.sections_dir)
    draft_sections = 0
    for section_path in sections:
        section_meta = parse_frontmatter(section_path.read_text(encoding="utf-8"))
        if str(section_meta.get("status", "draft")) != "complete":
            draft_sections += 1
    validation_errors = validate_workspace(paths)
    lines = [
        f"paper_id: {paper_id}",
        f"title: {metadata.get('title', '-')}",
        f"status: {metadata.get('status', '-')}",
        f"updated: {metadata.get('updated', '-')}",
        f"sections: {len(sections)}",
        f"draft_sections: {draft_sections}",
        f"sessions: {len(sessions)}",
        f"latest_session: {latest_session_file(paths.sessions_dir)}",
        f"questions_file: {relative_link(vault_dir, paths.questions_file)}",
        f"insights_file: {relative_link(vault_dir, paths.insights_file)}",
        f"tasks_file: {relative_link(vault_dir, paths.tasks_file)}",
        f"validation_errors: {len(validation_errors)}",
    ]
    if validation_errors:
        lines.extend(f"- {item}" for item in validation_errors)
    return "\n".join(lines)


def check_workspace(vault_dir: Path, paper_id: str) -> list[str]:
    paths = require_paper(vault_dir, paper_id)
    return validate_workspace(paths)
