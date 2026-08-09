from __future__ import annotations

import re


SENTENCE_ID_LINE_PATTERN = re.compile(r"^sentence_id:\s+\S+\s*$")
BLOCK_REF_PATTERN = re.compile(r"^\^sec\d{2}(?:-[A-Za-z0-9-]+)+\s*$")
NUMBERED_SUBSECTION_PATTERN = re.compile(r"^(\d+(?:\.\d+)+)\b")
PARAGRAPH_SENTENCE_PATTERN = re.compile(r"^第(\d+)段落 第(\d+)文$")
PARAGRAPH_INTRO_PATTERN = re.compile(r"^第(\d+)段落 導入文$")
CONTRIBUTION_PATTERN = re.compile(r"^貢献(\d+)$")
PLAIN_SENTENCE_PATTERN = re.compile(r"^第(\d+)文$")


def sentence_id_prefix(section_order: int) -> str:
    return f"sec{section_order:02d}"


def template_sentence_id(section_order: int, subsection: str | None, subsection_index: int, sentence_index: int) -> str:
    prefix = sentence_id_prefix(section_order)
    if subsection:
        token = subsection_token(subsection, subsection_index)
        return f"{prefix}-{token}-{sentence_index:02d}"
    return f"{prefix}-{sentence_index:02d}"


def assign_sentence_ids(text: str, section_order: int) -> str:
    lines = [
        line
        for line in text.splitlines()
        if not SENTENCE_ID_LINE_PATTERN.match(line) and not BLOCK_REF_PATTERN.match(line)
    ]

    result: list[str] = []
    current_subsection_token: str | None = None
    subsection_index = 0
    active_block: list[str] | None = None
    active_id: str | None = None

    def flush_block() -> None:
        nonlocal active_block, active_id
        if active_block is None or active_id is None:
            return
        trimmed = list(active_block)
        while trimmed and trimmed[-1].strip() == "":
            trimmed.pop()
        result.append(trimmed[0])
        result.append(f"sentence_id: {active_id}")
        if len(trimmed) > 1:
            result.extend(trimmed[1:])
        if result and result[-1].strip() != "":
            result.append("")
        result.append(f"^{active_id}")
        result.append("")
        active_block = None
        active_id = None

    for line in lines:
        if line.startswith("### "):
            heading = line[4:].strip()
            if is_sentence_heading_text(heading):
                flush_block()
                active_id = sentence_id_for_heading(section_order, heading, 3, current_subsection_token)
                active_block = [line]
                continue

            flush_block()
            subsection_index += 1
            current_subsection_token = subsection_token(heading, subsection_index)
            result.append(line)
            continue

        if line.startswith("#### "):
            heading = line[5:].strip()
            if is_sentence_heading_text(heading):
                flush_block()
                active_id = sentence_id_for_heading(section_order, heading, 4, current_subsection_token)
                active_block = [line]
                continue

            flush_block()
            result.append(line)
            continue

        if line.startswith("## ") or line.startswith("# "):
            flush_block()
            result.append(line)
            continue

        if active_block is not None:
            active_block.append(line)
        else:
            result.append(line)

    flush_block()
    return "\n".join(result)


def is_sentence_heading_text(heading: str) -> bool:
    return bool(
        PARAGRAPH_SENTENCE_PATTERN.match(heading)
        or PARAGRAPH_INTRO_PATTERN.match(heading)
        or CONTRIBUTION_PATTERN.match(heading)
        or PLAIN_SENTENCE_PATTERN.match(heading)
        or heading == "導入文"
        or heading.endswith("節導入")
    )


def sentence_id_for_heading(
    section_order: int,
    heading: str,
    level: int,
    current_subsection_token: str | None,
) -> str:
    prefix = sentence_id_prefix(section_order)

    paragraph_sentence_match = PARAGRAPH_SENTENCE_PATTERN.match(heading)
    if paragraph_sentence_match:
        paragraph, sentence = paragraph_sentence_match.groups()
        return f"{prefix}-p{int(paragraph)}-{int(sentence):02d}"

    paragraph_intro_match = PARAGRAPH_INTRO_PATTERN.match(heading)
    if paragraph_intro_match:
        paragraph = paragraph_intro_match.group(1)
        return f"{prefix}-p{int(paragraph)}-intro"

    contribution_match = CONTRIBUTION_PATTERN.match(heading)
    if contribution_match:
        return f"{prefix}-contrib-{int(contribution_match.group(1))}"

    plain_sentence_match = PLAIN_SENTENCE_PATTERN.match(heading)
    if plain_sentence_match:
        sentence = int(plain_sentence_match.group(1))
        if level == 4 and current_subsection_token:
            return f"{prefix}-{current_subsection_token}-{sentence:02d}"
        return f"{prefix}-{sentence:02d}"

    if heading == "導入文" or heading.endswith("節導入"):
        return f"{prefix}-intro"

    if current_subsection_token and level == 4:
        return f"{prefix}-{current_subsection_token}-01"
    return f"{prefix}-note"


def subsection_token(title: str, subsection_index: int) -> str:
    numbered_match = NUMBERED_SUBSECTION_PATTERN.match(title)
    if numbered_match:
        return numbered_match.group(1).replace(".", "-")

    lowered = title.casefold()
    if "導入" in title or "intro" in lowered:
        return "intro"

    ascii_chunks = re.findall(r"[a-z0-9]+", lowered)
    if ascii_chunks:
        return "-".join(ascii_chunks)

    return f"sub{subsection_index:02d}"
