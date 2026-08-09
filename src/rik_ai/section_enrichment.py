from __future__ import annotations

from dataclasses import dataclass, replace
from difflib import SequenceMatcher
from pathlib import Path
import json
import os
import subprocess
import tempfile

from rik_ai.domain import RikAIError, today_string
from rik_ai.markdown_io import parse_frontmatter, update_frontmatter, write_text
from rik_ai.pdf_sections import normalize_extracted_hyphenation


PLACEHOLDER_VALUES = {
    "- 未記入",
    "未記入",
    "ここに訳を書く。",
    "この文が何を主張しているかを書く。",
    "この文がこの section / 論文全体でなぜ重要かを書く。",
    "具体例、比喩、前後文とのつながり、誤解しやすい点を書く。",
}


@dataclass(frozen=True)
class SentenceBlock:
    sentence_heading: str
    sentence_id: str
    source_lines: tuple[str, ...]
    translation_lines: tuple[str, ...]
    point_lines: tuple[str, ...]
    role_lines: tuple[str, ...]
    intuition_lines: tuple[str, ...]
    block_ref: str
    subsection_heading: str | None


@dataclass(frozen=True)
class RawPart:
    lines: tuple[str, ...]


@dataclass(frozen=True)
class SectionDocument:
    title: str
    parts: tuple[RawPart | SentenceBlock, ...]


@dataclass(frozen=True)
class SentenceAnnotation:
    sentence_id: str
    translation: str
    point: str
    role: str
    intuition: str


def normalize_section_source_hyphenation_file(section_path: Path) -> bool:
    document = parse_section_document(section_path.read_text(encoding="utf-8"))
    updated_parts: list[RawPart | SentenceBlock] = []
    changed = False

    for part in document.parts:
        if not isinstance(part, SentenceBlock):
            updated_parts.append(part)
            continue

        normalized_source = normalize_extracted_hyphenation("\n".join(part.source_lines))
        normalized_lines = tuple(normalized_source.splitlines())
        updated_part = replace(part, source_lines=normalized_lines)
        if updated_part != part:
            changed = True
        updated_parts.append(updated_part)

    if not changed:
        return False

    updated_document = SectionDocument(title=document.title, parts=tuple(updated_parts))
    write_text(section_path, render_section_document(updated_document))
    update_frontmatter(section_path, {"updated": today_string()})
    return True


def transfer_section_annotations(
    current_document: SectionDocument,
    refreshed_document: SectionDocument,
) -> SectionDocument:
    """Transfers existing annotations to corrected source blocks in subsection order."""
    current_groups = _group_sentence_blocks(current_document)
    refreshed_groups = _group_sentence_blocks(refreshed_document)
    annotation_sources: dict[str, SentenceBlock] = {}

    for group_index, refreshed_group in enumerate(refreshed_groups):
        if group_index >= len(current_groups):
            continue
        current_group = current_groups[group_index]
        unused_indices = set(range(len(current_group)))

        for refreshed_block in refreshed_group:
            refreshed_source = _source_text(refreshed_block)
            exact_index = next(
                (
                    index
                    for index in sorted(unused_indices)
                    if _source_text(current_group[index]) == refreshed_source
                ),
                None,
            )
            if exact_index is not None:
                annotation_sources[refreshed_block.sentence_id] = current_group[exact_index]
                unused_indices.remove(exact_index)
                continue

            candidates = [
                (
                    SequenceMatcher(
                        None,
                        refreshed_source,
                        _source_text(current_group[index]),
                    ).ratio(),
                    index,
                )
                for index in unused_indices
            ]
            if not candidates:
                continue
            similarity, closest_index = max(candidates)
            if similarity < 0.65:
                continue
            annotation_sources[refreshed_block.sentence_id] = current_group[closest_index]
            unused_indices.remove(closest_index)

    updated_parts: list[RawPart | SentenceBlock] = []
    for part in refreshed_document.parts:
        if not isinstance(part, SentenceBlock):
            updated_parts.append(part)
            continue
        source = annotation_sources.get(part.sentence_id)
        if source is None or _block_needs_enrichment(source):
            updated_parts.append(part)
            continue
        updated_parts.append(
            replace(
                part,
                translation_lines=source.translation_lines,
                point_lines=source.point_lines,
                role_lines=source.role_lines,
                intuition_lines=source.intuition_lines,
            )
        )

    return SectionDocument(title=refreshed_document.title, parts=tuple(updated_parts))


def _group_sentence_blocks(document: SectionDocument) -> list[list[SentenceBlock]]:
    groups: list[list[SentenceBlock]] = []
    active_heading: str | None | object = object()
    for part in document.parts:
        if not isinstance(part, SentenceBlock):
            continue
        if not groups or part.subsection_heading != active_heading:
            groups.append([])
            active_heading = part.subsection_heading
        groups[-1].append(part)
    return groups


def _source_text(block: SentenceBlock) -> str:
    return " ".join(line.strip() for line in block.source_lines if line.strip())


def enrich_section_file(
    section_path: Path,
    *,
    model: str,
    overwrite: bool,
    chunk_size: int,
) -> bool:
    document = parse_section_document(section_path.read_text(encoding="utf-8"))
    blocks = [part for part in document.parts if isinstance(part, SentenceBlock)]
    target_blocks = [block for block in blocks if overwrite or _block_needs_enrichment(block)]
    if not target_blocks:
        return False

    annotations: dict[str, SentenceAnnotation] = {}
    for chunk in _chunked(target_blocks, chunk_size):
        for item in _generate_annotations(document.title, chunk, model):
            annotations[item.sentence_id] = item

    updated_parts: list[RawPart | SentenceBlock] = []
    changed = False
    for part in document.parts:
        if not isinstance(part, SentenceBlock):
            updated_parts.append(part)
            continue
        annotation = annotations.get(part.sentence_id)
        if annotation is None:
            updated_parts.append(part)
            continue
        updated_block = _apply_annotation(part, annotation, overwrite=overwrite)
        if updated_block != part:
            changed = True
        updated_parts.append(updated_block)

    if not changed:
        return False

    write_text(section_path, render_section_document(SectionDocument(title=document.title, parts=tuple(updated_parts))))
    update_frontmatter(section_path, {"updated": today_string()})
    return True


def parse_section_document(text: str) -> SectionDocument:
    lines = text.splitlines()
    metadata = parse_frontmatter(text)
    title = str(metadata.get("title", "Section"))

    parts: list[RawPart | SentenceBlock] = []
    raw_buffer: list[str] = []
    current_subsection: str | None = None
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if _is_subsection_heading(stripped):
            current_subsection = stripped[4:].strip()

        if _is_sentence_heading(stripped):
            if raw_buffer:
                parts.append(RawPart(lines=tuple(raw_buffer)))
                raw_buffer = []
            block, index = _parse_sentence_block(lines, index, current_subsection)
            parts.append(block)
            continue

        raw_buffer.append(line)
        index += 1

    if raw_buffer:
        parts.append(RawPart(lines=tuple(raw_buffer)))

    return SectionDocument(title=title, parts=tuple(parts))


def render_section_document(document: SectionDocument) -> str:
    lines: list[str] = []
    for part in document.parts:
        if isinstance(part, RawPart):
            lines.extend(part.lines)
            continue
        lines.extend(
            [
                part.sentence_heading,
                f"sentence_id: {part.sentence_id}",
                "",
                *[f"> {line}" if line else ">" for line in part.source_lines],
                "",
                "日本語訳:",
                *_normalize_field_output(part.translation_lines),
                "",
                "解説:",
                "要点:",
                *_normalize_field_output(part.point_lines),
                "",
                "論文全体での役割:",
                *_normalize_field_output(part.role_lines),
                "",
                "具体例・直感:",
                *_normalize_field_output(part.intuition_lines),
                "",
                part.block_ref,
            ]
        )
    return "\n".join(lines)


def _parse_sentence_block(
    lines: list[str],
    start: int,
    subsection_heading: str | None,
) -> tuple[SentenceBlock, int]:
    sentence_heading = lines[start].strip()
    index = start + 1
    sentence_id_line = lines[index].strip()
    if not sentence_id_line.startswith("sentence_id: "):
        raise RikAIError(f"sentence_id が見つかりません: {sentence_heading}")
    sentence_id = sentence_id_line.split(":", 1)[1].strip()
    index += 1

    while index < len(lines) and lines[index].strip() == "":
        index += 1

    source_lines: list[str] = []
    while index < len(lines) and lines[index].startswith(">"):
        source_lines.append(lines[index][1:].lstrip())
        index += 1

    while index < len(lines) and lines[index].strip() == "":
        index += 1
    if index >= len(lines) or lines[index].strip() != "日本語訳:":
        raise RikAIError(f"日本語訳 セクションが見つかりません: {sentence_id}")
    index += 1
    translation_lines, index = _collect_until_label(lines, index, "解説:")

    if index >= len(lines) or lines[index].strip() != "解説:":
        raise RikAIError(f"解説 セクションが見つかりません: {sentence_id}")
    index += 1
    if index >= len(lines) or lines[index].strip() != "要点:":
        raise RikAIError(f"要点 セクションが見つかりません: {sentence_id}")
    index += 1
    point_lines, index = _collect_until_label(lines, index, "論文全体での役割:")

    if index >= len(lines) or lines[index].strip() != "論文全体での役割:":
        raise RikAIError(f"論文全体での役割 セクションが見つかりません: {sentence_id}")
    index += 1
    role_lines, index = _collect_until_label(lines, index, "具体例・直感:")

    if index >= len(lines) or lines[index].strip() != "具体例・直感:":
        raise RikAIError(f"具体例・直感 セクションが見つかりません: {sentence_id}")
    index += 1
    intuition_lines, index = _collect_until_block_ref(lines, index)

    if index >= len(lines) or not lines[index].strip().startswith("^"):
        raise RikAIError(f"block reference が見つかりません: {sentence_id}")
    block_ref = lines[index].strip()
    index += 1

    return (
        SentenceBlock(
            sentence_heading=sentence_heading,
            sentence_id=sentence_id,
            source_lines=tuple(source_lines),
            translation_lines=tuple(translation_lines),
            point_lines=tuple(point_lines),
            role_lines=tuple(role_lines),
            intuition_lines=tuple(intuition_lines),
            block_ref=block_ref,
            subsection_heading=subsection_heading,
        ),
        index,
    )


def _collect_until_label(lines: list[str], start: int, label: str) -> tuple[list[str], int]:
    index = start
    collected: list[str] = []
    while index < len(lines):
        if lines[index].strip() == label:
            break
        collected.append(lines[index])
        index += 1
    return _trim_blank_edges(collected), index


def _collect_until_block_ref(lines: list[str], start: int) -> tuple[list[str], int]:
    index = start
    collected: list[str] = []
    while index < len(lines):
        if lines[index].strip().startswith("^"):
            break
        collected.append(lines[index])
        index += 1
    return _trim_blank_edges(collected), index


def _trim_blank_edges(lines: list[str]) -> list[str]:
    start = 0
    end = len(lines)
    while start < end and lines[start].strip() == "":
        start += 1
    while end > start and lines[end - 1].strip() == "":
        end -= 1
    return lines[start:end]


def _normalize_field_output(lines: tuple[str, ...]) -> list[str]:
    normalized = list(lines)
    if not normalized:
        return ["- 未記入"]
    return normalized


def _is_sentence_heading(line: str) -> bool:
    return line.startswith("### 第") or line.startswith("#### 第")


def _is_subsection_heading(line: str) -> bool:
    return line.startswith("### ") and not _is_sentence_heading(line)


def _block_needs_enrichment(block: SentenceBlock) -> bool:
    return any(
        _is_placeholder_lines(lines)
        for lines in (
            block.translation_lines,
            block.point_lines,
            block.role_lines,
            block.intuition_lines,
        )
    )


def _is_placeholder_lines(lines: tuple[str, ...]) -> bool:
    if not lines:
        return True
    normalized = "\n".join(line.strip() for line in lines if line.strip())
    return normalized in PLACEHOLDER_VALUES


def _chunked(items: list[SentenceBlock], size: int) -> list[list[SentenceBlock]]:
    if size <= 0:
        raise RikAIError("chunk_size は 1 以上で指定してください。")
    return [items[index : index + size] for index in range(0, len(items), size)]


def _apply_annotation(block: SentenceBlock, annotation: SentenceAnnotation, *, overwrite: bool) -> SentenceBlock:
    return SentenceBlock(
        sentence_heading=block.sentence_heading,
        sentence_id=block.sentence_id,
        source_lines=block.source_lines,
        translation_lines=_replace_lines(block.translation_lines, annotation.translation, overwrite),
        point_lines=_replace_lines(block.point_lines, annotation.point, overwrite),
        role_lines=_replace_lines(block.role_lines, annotation.role, overwrite),
        intuition_lines=_replace_lines(block.intuition_lines, annotation.intuition, overwrite),
        block_ref=block.block_ref,
        subsection_heading=block.subsection_heading,
    )


def _replace_lines(current: tuple[str, ...], value: str, overwrite: bool) -> tuple[str, ...]:
    if not overwrite and not _is_placeholder_lines(current):
        return current
    cleaned = [line.rstrip() for line in value.splitlines() if line.strip()]
    return tuple(cleaned or ("- 未記入",))


def _generate_annotations(
    section_title: str,
    blocks: list[SentenceBlock],
    model: str,
) -> list[SentenceAnnotation]:
    api_key = os.environ.get("OPENAI_API_KEY")
    prompt_payload = [
        {
            "sentence_id": block.sentence_id,
            "subsection": block.subsection_heading or "",
            "source": " ".join(line.strip() for line in block.source_lines if line.strip()),
        }
        for block in blocks
    ]

    if api_key:
        try:
            from openai import OpenAI
        except ImportError:
            payload = _generate_annotations_with_codex(section_title, prompt_payload, model)
        else:
            client = OpenAI(api_key=api_key)
            schema = _annotation_response_format()
            response = client.responses.create(
                model=model,
                input=[
                    {
                        "role": "system",
                        "content": _annotation_system_prompt(),
                    },
                    {
                        "role": "user",
                        "content": (
                            f"section title: {section_title}\n"
                            "以下の各文について JSON を返してください。\n"
                            f"{json.dumps(prompt_payload, ensure_ascii=False)}"
                        ),
                    },
                ],
                text={"format": schema},
                max_output_tokens=6000,
            )
            raw_output = response.output_text
            if not raw_output:
                raise RikAIError("モデル応答が空でした。")
            payload = json.loads(raw_output)
    else:
        payload = _generate_annotations_with_codex(section_title, prompt_payload, model)

    annotations = [
        SentenceAnnotation(
            sentence_id=str(item["sentence_id"]),
            translation=str(item["translation"]).strip(),
            point=str(item["point"]).strip(),
            role=str(item["role"]).strip(),
            intuition=str(item["intuition"]).strip(),
        )
        for item in payload.get("items", [])
    ]
    expected_ids = {block.sentence_id for block in blocks}
    actual_ids = {item.sentence_id for item in annotations}
    if expected_ids != actual_ids:
        raise RikAIError(f"モデル応答の sentence_id が不一致です: expected={sorted(expected_ids)} actual={sorted(actual_ids)}")
    return annotations


def _annotation_system_prompt() -> str:
    return (
        "あなたは論文精読ノートを作るアシスタントです。"
        "各英文に対して、自然な日本語訳と、論文理解に役立つ短い説明を日本語で返してください。"
        "translation は忠実な訳、point はその文の主張、role は section/論文全体での役割、"
        "intuition は具体例や直感的な理解を簡潔に述べてください。"
        "数式・計算量・テンソル shape・添字付き表現は必ず Markdown/Obsidian 数式として "
        "`$...$` または `$$...$$` を使って書いてください。"
        "`x_t`、`E_r`、`O(n^2)`、`(B, T, D)` のような数学表現をバッククォートで囲ってはいけません。"
        "バッククォートは `MusicLM`、`paper_id`、ファイルパス、CLI コマンドのような識別子だけに使ってください。"
        "出力は必ず JSON にしてください。"
    )


def _annotation_response_format() -> dict[str, object]:
    return {
        "type": "json_schema",
        "name": "section_sentence_annotations",
        "strict": True,
        "schema": _annotation_schema(),
    }


def _annotation_schema() -> dict[str, object]:
    return {
        "type": "object",
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "sentence_id": {"type": "string"},
                        "translation": {"type": "string"},
                        "point": {"type": "string"},
                        "role": {"type": "string"},
                        "intuition": {"type": "string"},
                    },
                    "required": ["sentence_id", "translation", "point", "role", "intuition"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["items"],
        "additionalProperties": False,
    }


def _generate_annotations_with_codex(
    section_title: str,
    prompt_payload: list[dict[str, str]],
    model: str,
) -> dict[str, object]:
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        schema_path = tmp_path / "annotation_schema.json"
        output_path = tmp_path / "annotation_output.json"
        schema_path.write_text(json.dumps(_annotation_schema(), ensure_ascii=False), encoding="utf-8")

        prompt = (
            f"section title: {section_title}\n"
            f"{_annotation_system_prompt()}\n"
            "Return JSON only.\n"
            f"{json.dumps({'items': prompt_payload}, ensure_ascii=False)}"
        )
        cmd = [
            "codex",
            "exec",
            "--skip-git-repo-check",
            "--ephemeral",
            "--sandbox",
            "read-only",
            "--color",
            "never",
            "--output-schema",
            str(schema_path),
            "-o",
            str(output_path),
            "-m",
            model,
            prompt,
        ]

        try:
            subprocess.run(
                cmd,
                check=True,
                capture_output=True,
                text=True,
            )
        except FileNotFoundError as exc:
            raise RikAIError("codex CLI が見つかりません。") from exc
        except subprocess.CalledProcessError as exc:
            stderr = (exc.stderr or "").strip()
            raise RikAIError(f"codex exec に失敗しました: {stderr or exc}") from exc

        if not output_path.exists():
            raise RikAIError("codex exec の出力ファイルが見つかりません。")
        return json.loads(output_path.read_text(encoding="utf-8"))
