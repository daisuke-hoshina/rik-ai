from __future__ import annotations

from dataclasses import dataclass
import logging
from pathlib import Path
import re

from rik_ai.domain import slugify


LIGATURE_TRANSLATION = str.maketrans(
    {
        "ﬁ": "fi",
        "ﬂ": "fl",
        "ﬀ": "ff",
        "ﬃ": "ffi",
        "ﬄ": "ffl",
    }
)
TOP_LEVEL_HEADING_PATTERN = re.compile(r"^\s*(\d+)\.?\s+(.+)$")
ROMAN_TOP_LEVEL_HEADING_PATTERN = re.compile(r"^\s*([IVXLCDM]+)\.\s+(.+)$")
SUBSECTION_HEADING_PATTERN = re.compile(r"^\s*(\d+\.\d+(?:\.\d+)*)\s+.+")
SENTENCE_SPLIT_PATTERN = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(\"\'])")
WORD_HYPHEN_PATTERN = re.compile(r"(?<=\w)\s*-\s*(?=\w)")
LINE_BREAK_HYPHEN_PATTERN = re.compile(r"\b([A-Za-z]+)-[ \t]*\n[ \t]*([A-Za-z][A-Za-z]*)")
SPACED_HYPHEN_PATTERN = re.compile(r"\b([A-Za-z]+)-[ \t]+([A-Za-z][A-Za-z]*)")
HYPHENATED_WORD_PATTERN = re.compile(r"\b[A-Za-z]+-[A-Za-z]+\b")
FIGURE_CAPTION_START_PATTERN = re.compile(r"^\s*Figure\s+\d+[A-Za-z]?\s*:")
INLINE_CITATION_PATTERN = re.compile(r"\[[0-9,\-\s]+\]")
HEADING_WORD_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9'-]*")
MAX_TOP_LEVEL_SECTION_ORDER = 20
MAX_TITLECASE_TOP_LEVEL_WORDS = 8
ABBREVIATIONS = (
    "e.g.",
    "i.e.",
    "et al.",
    "Eq.",
    "Eqs.",
    "Fig.",
    "Figs.",
    "Sec.",
    "Secs.",
    "No.",
    "vs.",
)
STOP_SECTION_CANONS = {"references", "appendix", "appendices", "acknowledgments", "acknowledgements"}
CANONICAL_TITLES = {
    "abstract": "Abstract",
    "analysis": "Analysis",
    "background": "Background",
    "conclusion": "Conclusion",
    "conclusions": "Conclusions",
    "discussion": "Discussion",
    "evaluation": "Evaluation",
    "experiments": "Experiments",
    "introduction": "Introduction",
    "method": "Method",
    "methods": "Methods",
    "proposal": "Proposal",
    "references": "References",
    "relatedwork": "Related Work",
    "results": "Results",
}
HEADING_STOPWORDS = {
    "a",
    "an",
    "and",
    "as",
    "at",
    "by",
    "for",
    "from",
    "in",
    "of",
    "on",
    "or",
    "the",
    "to",
    "vs",
    "with",
}
SEMANTIC_HYPHEN_SECOND_PARTS = {
    "aware",
    "based",
    "boxed",
    "by",
    "creation",
    "domain",
    "driven",
    "embedding",
    "form",
    "generated",
    "grained",
    "hot",
    "level",
    "linear",
    "music",
    "of",
    "perceived",
    "quality",
    "range",
    "sequence",
    "song",
    "specific",
    "stage",
    "step",
    "term",
    "to",
    "track",
    "trained",
    "truth",
    "tuned",
    "unit",
}


@dataclass(frozen=True)
class ExtractedSubsection:
    heading: str | None
    sentences: tuple[str, ...]


@dataclass(frozen=True)
class ExtractedSectionDraft:
    subsections: tuple[ExtractedSubsection, ...]
    source_sentence_count: int


@dataclass(frozen=True)
class ExtractedSectionSpec:
    title: str
    section_order: int
    section_id: str
    extracted_draft: ExtractedSectionDraft


@dataclass(frozen=True)
class _SectionSegment:
    section_order: int
    heading: str
    lines: tuple[str, ...]


@dataclass(frozen=True)
class _TextFragment:
    text: str
    x: float
    y: float
    font_size: float


def extract_section_drafts(pdf_path: Path) -> dict[str, ExtractedSectionDraft]:
    return {
        spec.section_id: spec.extracted_draft
        for spec in extract_section_specs(pdf_path)
    }


def extract_section_specs(pdf_path: Path) -> tuple[ExtractedSectionSpec, ...]:
    try:
        from pypdf import PdfReader
    except ImportError:
        return ()

    logger = logging.getLogger("pypdf")
    previous_level = logger.level
    logger.setLevel(logging.ERROR)
    try:
        reader = PdfReader(str(pdf_path))
    except Exception:
        logger.setLevel(previous_level)
        return ()
    logger.setLevel(previous_level)

    page_texts: list[str] = []
    for page in reader.pages:
        try:
            text = extract_page_text(page)
        except Exception:
            text = ""
        page_texts.append(text)

    raw_text = "\n\n".join(page_texts).strip()
    if not raw_text:
        return ()
    return extract_section_specs_from_text(raw_text)


def extract_page_text(page: object) -> str:
    """Extracts page text while removing interleaved figure-caption blocks."""
    fragments: list[_TextFragment] = []

    def collect_fragment(
        text: str,
        _current_matrix: object,
        text_matrix: list[float],
        _font_dictionary: object,
        font_size: float,
    ) -> None:
        x = float(text_matrix[4])
        y = float(text_matrix[5])
        if x == 0.0 and y == 0.0:
            return
        fragments.append(_TextFragment(text=text, x=x, y=y, font_size=float(font_size)))

    try:
        page_text = page.extract_text(visitor_text=collect_fragment) or ""  # type: ignore[attr-defined]
    except TypeError:
        return page.extract_text() or ""  # type: ignore[attr-defined]

    for caption in _extract_figure_caption_blocks(fragments):
        page_text = page_text.replace(caption, "", 1)
    return page_text


def _extract_figure_caption_blocks(fragments: list[_TextFragment]) -> list[str]:
    captions: list[str] = []
    current_parts: list[str] = []
    caption_font_size = 0.0
    previous_y: float | None = None

    def flush() -> None:
        nonlocal current_parts, caption_font_size, previous_y
        if current_parts:
            captions.append("".join(current_parts))
        current_parts = []
        caption_font_size = 0.0
        previous_y = None

    for fragment in fragments:
        stripped = fragment.text.strip()
        starts_caption = bool(FIGURE_CAPTION_START_PATTERN.match(stripped))
        if starts_caption:
            flush()
            current_parts = [fragment.text]
            caption_font_size = fragment.font_size
            previous_y = fragment.y
            continue

        if not current_parts:
            continue

        vertical_gap = 0.0 if previous_y is None else previous_y - fragment.y
        body_text_resumes = bool(stripped) and (
            fragment.font_size > caption_font_size + 0.5
            or vertical_gap > max(caption_font_size * 2.2, 20.0)
        )
        if body_text_resumes:
            flush()
            continue

        current_parts.append(fragment.text)
        if stripped:
            previous_y = fragment.y

    flush()
    return captions


def extract_section_drafts_from_text(raw_text: str) -> dict[str, ExtractedSectionDraft]:
    return {
        spec.section_id: spec.extracted_draft
        for spec in extract_section_specs_from_text(raw_text)
    }


def extract_section_specs_from_text(raw_text: str) -> tuple[ExtractedSectionSpec, ...]:
    lines = _normalize_lines(raw_text)
    if not lines:
        return ()

    specs: list[ExtractedSectionSpec] = []
    used_section_ids: set[str] = set()
    abstract_lines, body_lines = _split_abstract(lines)
    if abstract_lines:
        abstract_draft = _build_section_draft(abstract_lines)
        if abstract_draft:
            specs.append(
                ExtractedSectionSpec(
                    title="Abstract",
                    section_order=0,
                    section_id="abstract",
                    extracted_draft=abstract_draft,
                )
            )
            used_section_ids.add("abstract")

    for segment in _split_numbered_sections(body_lines):
        draft = _build_section_draft(list(segment.lines))
        if not draft:
            continue
        base_section_id = slugify(segment.heading)
        section_id = _unique_section_id(base_section_id, used_section_ids)
        used_section_ids.add(section_id)
        specs.append(
            ExtractedSectionSpec(
                title=segment.heading,
                section_order=segment.section_order,
                section_id=section_id,
                extracted_draft=draft,
            )
        )

    return tuple(specs)


def _normalize_lines(raw_text: str) -> list[str]:
    normalized = normalize_extracted_hyphenation(raw_text.translate(LIGATURE_TRANSLATION))
    result: list[str] = []
    for raw_line in normalized.splitlines():
        line = WORD_HYPHEN_PATTERN.sub("-", raw_line)
        line = re.sub(r"\s+", " ", line).strip()
        if not line:
            result.append("")
            continue
        result.append(line)
    while result and result[0] == "":
        result.pop(0)
    while result and result[-1] == "":
        result.pop()
    return result


def normalize_extracted_hyphenation(text: str) -> str:
    """Joins PDF line-break hyphenation while retaining semantic compounds."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    known_hyphenated_words = {
        match.group(0).casefold()
        for match in HYPHENATED_WORD_PATTERN.finditer(normalized)
    }

    def replace_word_break(match: re.Match[str]) -> str:
        left, right = match.groups()
        hyphenated = f"{left}-{right}"
        preserve_hyphen = (
            right[0].isupper()
            or hyphenated.casefold() in known_hyphenated_words
            or right.casefold() in SEMANTIC_HYPHEN_SECOND_PARTS
        )
        return hyphenated if preserve_hyphen else f"{left}{right}"

    normalized = LINE_BREAK_HYPHEN_PATTERN.sub(replace_word_break, normalized)
    return SPACED_HYPHEN_PATTERN.sub(replace_word_break, normalized)


def _split_abstract(lines: list[str]) -> tuple[list[str], list[str]]:
    abstract_index = -1
    first_body_index = len(lines)
    abstract_lines: list[str] = []
    for index, line in enumerate(lines):
        canonical = _canonicalize(line)
        if canonical.startswith("abstract") and abstract_index < 0:
            abstract_index = index
            inline_abstract = _extract_inline_abstract_text(line)
            if inline_abstract:
                abstract_lines.append(inline_abstract)
            continue
        if abstract_index >= 0 and _is_top_level_heading(line):
            first_body_index = index
            break

    if abstract_index < 0:
        return [], lines
    abstract_lines.extend(lines[abstract_index + 1 : first_body_index])
    return abstract_lines, lines[first_body_index:]


def _split_numbered_sections(lines: list[str]) -> list[_SectionSegment]:
    headings: list[tuple[int, int, str]] = []
    stop_indices: set[int] = set()
    for index, line in enumerate(lines):
        canonical = _canonicalize(_clean_heading(line))
        if canonical in STOP_SECTION_CANONS:
            stop_indices.add(index)
            continue
        if _is_top_level_heading(line):
            headings.append((index, _extract_top_level_order(line), _normalize_title(_clean_heading(line))))

    segments: list[_SectionSegment] = []
    for heading_index, (start, section_order, heading) in enumerate(headings):
        end = len(lines)
        if heading_index + 1 < len(headings):
            end = headings[heading_index + 1][0]
        earlier_stop_indices = [index for index in stop_indices if start < index < end]
        if earlier_stop_indices:
            end = min(earlier_stop_indices)
        section_lines = [line for line in lines[start + 1 : end] if line.strip()]
        if not section_lines:
            continue
        segments.append(
            _SectionSegment(
                section_order=section_order,
                heading=heading,
                lines=tuple(section_lines),
            )
        )
    return segments


def _build_section_draft(lines: list[str]) -> ExtractedSectionDraft | None:
    subsection_blocks = _split_subsection_blocks(lines)
    extracted_subsections: list[ExtractedSubsection] = []
    sentence_count = 0
    for heading, block_lines in subsection_blocks:
        sentences = tuple(_split_sentences(_join_paragraphs(block_lines)))
        if not sentences:
            continue
        sentence_count += len(sentences)
        extracted_subsections.append(ExtractedSubsection(heading=heading, sentences=sentences))

    if not extracted_subsections or sentence_count == 0:
        return None
    return ExtractedSectionDraft(subsections=tuple(extracted_subsections), source_sentence_count=sentence_count)


def _split_subsection_blocks(lines: list[str]) -> list[tuple[str | None, list[str]]]:
    blocks: list[tuple[str | None, list[str]]] = []
    current_heading: str | None = None
    current_lines: list[str] = []

    def flush() -> None:
        nonlocal current_lines
        cleaned = [line for line in current_lines if line.strip() and not _is_noise_line(line)]
        if cleaned:
            blocks.append((current_heading, cleaned))
        current_lines = []

    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            current_lines.append("")
            index += 1
            continue
        if _is_probable_subsection_heading(line):
            flush()
            heading_line = line
            if index + 1 < len(lines) and _is_heading_continuation_line(lines[index + 1]):
                heading_line = f"{line} {lines[index + 1]}"
                index += 1
            current_heading = _normalize_title(_clean_heading(heading_line))
            index += 1
            continue
        current_lines.append(line)
        index += 1

    flush()
    if not blocks:
        return [(None, [line for line in lines if line.strip()])]
    return blocks


def _join_paragraphs(lines: list[str]) -> list[str]:
    paragraphs: list[str] = []
    current_parts: list[str] = []

    def flush() -> None:
        nonlocal current_parts
        if not current_parts:
            return
        paragraph = normalize_extracted_hyphenation(" ".join(current_parts).strip())
        if paragraph:
            paragraphs.append(paragraph)
        current_parts = []

    for line in lines:
        if not line.strip():
            flush()
            continue
        if _is_noise_line(line):
            continue
        current_parts.append(line)
    flush()
    return paragraphs


def _split_sentences(paragraphs: list[str]) -> list[str]:
    sentences: list[str] = []
    for paragraph in paragraphs:
        protected = paragraph
        replacements: dict[str, str] = {}
        for index, abbreviation in enumerate(ABBREVIATIONS):
            placeholder = f"__ABBR_{index}__"
            if abbreviation in protected:
                protected = protected.replace(abbreviation, placeholder)
                replacements[placeholder] = abbreviation
        chunks = SENTENCE_SPLIT_PATTERN.split(protected)
        restored = [chunk.strip() for chunk in chunks if chunk.strip()]
        for chunk in restored:
            for placeholder, abbreviation in replacements.items():
                chunk = chunk.replace(placeholder, abbreviation)
            cleaned = _clean_sentence(chunk)
            if cleaned:
                sentences.append(cleaned)
    return sentences


def _is_top_level_heading(line: str) -> bool:
    stripped = line.strip()
    if re.search(r"\(\d+\)\s*$", stripped):
        return False
    match = TOP_LEVEL_HEADING_PATTERN.match(stripped)
    if match:
        return (
            int(match.group(1)) <= MAX_TOP_LEVEL_SECTION_ORDER
            and _looks_like_top_level_heading_text(match.group(2))
        )

    roman_match = ROMAN_TOP_LEVEL_HEADING_PATTERN.match(stripped)
    if not roman_match:
        return False
    return (
        _roman_to_int(roman_match.group(1)) <= MAX_TOP_LEVEL_SECTION_ORDER
        and _looks_like_top_level_heading_text(roman_match.group(2))
    )


def _is_probable_subsection_heading(line: str) -> bool:
    stripped = line.strip()
    if not SUBSECTION_HEADING_PATTERN.match(stripped):
        return False
    return len(stripped.split()) <= 14


def _is_heading_continuation_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or len(stripped) > 80 or stripped.endswith((".", ":", ";", "?", "!")):
        return False
    words = HEADING_WORD_PATTERN.findall(stripped)
    if not 1 <= len(words) <= 4:
        return False
    return all(word[0].isupper() or word.casefold() in HEADING_STOPWORDS for word in words)


def _looks_like_top_level_heading_text(text: str) -> bool:
    stripped = _collapse_spaced_heading_tokens(text).strip()
    if not stripped:
        return False
    if len(stripped) > 120:
        return False
    if stripped.endswith("."):
        return False
    if re.search(r"[.!?]\s+[A-Z]", stripped):
        return False

    words = HEADING_WORD_PATTERN.findall(stripped)
    if not words:
        return False

    if not any(char.islower() for char in stripped if char.isalpha()):
        return True

    if INLINE_CITATION_PATTERN.search(stripped):
        return False

    if len(words) == 1:
        return words[0][0].isupper()

    if len(words) > MAX_TITLECASE_TOP_LEVEL_WORDS:
        return False

    capitalized_word_count = 0
    for word in words:
        lower_word = word.lower()
        if word[0].isupper() or word.isupper():
            capitalized_word_count += 1
            continue
        if lower_word in HEADING_STOPWORDS:
            continue
        return False

    return capitalized_word_count >= 2


def _clean_heading(line: str) -> str:
    stripped = re.sub(r"^\s*(?:\d+(?:\.\d+)*|[IVXLCDM]+)\.?\s*", "", line).strip()
    stripped = _collapse_spaced_heading_tokens(stripped)
    stripped = re.sub(r"\s+([.,:;!?])", r"\1", stripped)
    stripped = re.sub(r"\s+", " ", stripped)
    while re.search(r"\b([A-Z]) ([A-Z]{2,})\b", stripped):
        stripped = re.sub(r"\b([A-Z]) ([A-Z]{2,})\b", r"\1\2", stripped)
    return stripped or line.strip()


def _normalize_title(text: str) -> str:
    canonical = _canonicalize(text)
    if canonical in CANONICAL_TITLES:
        return CANONICAL_TITLES[canonical]
    if not re.search(r"[A-Z]", text) or re.search(r"[a-z]", text):
        return text
    return " ".join(_normalize_title_token(token) for token in text.split())


def _normalize_title_token(token: str) -> str:
    if re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)+", token):
        parts = token.split("-")
        if all(part.isdigit() or len(part) <= 3 for part in parts):
            return token
    return token.title()


def _clean_sentence(text: str) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    cleaned = cleaned.replace(" ,", ",").replace(" .", ".")
    return cleaned


def _is_noise_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return True
    if re.fullmatch(r"\d+", stripped):
        return True
    if stripped.startswith("JOURNAL OF LATEX CLASS FILES"):
        return True
    if stripped.startswith("arXiv:") or stripped.startswith("https://") or stripped.startswith("http://"):
        return True
    return False


def _canonicalize(line: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", line.casefold())


def _extract_top_level_order(line: str) -> int:
    stripped = line.strip()
    match = TOP_LEVEL_HEADING_PATTERN.match(stripped)
    if match:
        return int(match.group(1))

    roman_match = ROMAN_TOP_LEVEL_HEADING_PATTERN.match(stripped)
    if roman_match:
        return _roman_to_int(roman_match.group(1))

    raise ValueError(f"invalid top-level heading: {line}")


def _extract_inline_abstract_text(line: str) -> str | None:
    match = re.match(r"^\s*abstract\s*[-—:]\s*(.+)$", line, flags=re.IGNORECASE)
    if not match:
        return None
    text = match.group(1).strip()
    return text or None


def _collapse_spaced_heading_tokens(text: str) -> str:
    tokens = text.split()
    if not tokens:
        return text

    collapsed: list[str] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if (
            len(token) == 1
            and token.isupper()
            and index + 1 < len(tokens)
            and re.match(r"^[A-Z][A-Za-z-]*$", tokens[index + 1])
        ):
            collapsed.append(token + tokens[index + 1])
            index += 2
            continue
        collapsed.append(token)
        index += 1
    return " ".join(collapsed)


def _roman_to_int(value: str) -> int:
    numerals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    previous = 0
    for char in reversed(value.upper()):
        current = numerals[char]
        if current < previous:
            total -= current
        else:
            total += current
            previous = current
    return total


def _unique_section_id(base_section_id: str, used_section_ids: set[str]) -> str:
    if base_section_id not in used_section_ids:
        return base_section_id
    suffix = 2
    while f"{base_section_id}-{suffix}" in used_section_ids:
        suffix += 1
    return f"{base_section_id}-{suffix}"
