from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import re


DATE_FMT = "%Y-%m-%d"
DATETIME_FMT = "%Y-%m-%d %H:%M:%S"


class RikAIError(ValueError):
    """Domain error for CLI operations."""


@dataclass
class PaperPaths:
    vault_dir: Path
    paper_dir: Path
    paper_file: Path
    summary_file: Path
    sections_dir: Path
    questions_file: Path
    insights_file: Path
    tasks_file: Path
    sessions_dir: Path
    assets_dir: Path
    source_pdf: Path


def now() -> datetime:
    return datetime.now()


def today_string() -> str:
    return now().strftime(DATE_FMT)


def datetime_string() -> str:
    return now().strftime(DATETIME_FMT)


def slugify(value: str) -> str:
    normalized = value.strip().lower()
    normalized = re.sub(r"[^\w\s-]", "", normalized)
    normalized = normalized.replace("_", "-")
    normalized = re.sub(r"[-\s]+", "-", normalized).strip("-")
    if not normalized:
        raise RikAIError("slug を生成できません。タイトルか slug を見直してください。")
    return normalized


def ensure_vault(vault_dir: Path) -> None:
    (vault_dir / "papers").mkdir(parents=True, exist_ok=True)
    (vault_dir / "indexes").mkdir(parents=True, exist_ok=True)
    (vault_dir / "concepts").mkdir(parents=True, exist_ok=True)


def build_paper_paths(vault_dir: Path, paper_id: str) -> PaperPaths:
    paper_dir = vault_dir / "papers" / paper_id
    return PaperPaths(
        vault_dir=vault_dir,
        paper_dir=paper_dir,
        paper_file=paper_dir / "paper.md",
        summary_file=paper_dir / "summary.md",
        sections_dir=paper_dir / "sections",
        questions_file=paper_dir / "questions.md",
        insights_file=paper_dir / "insights.md",
        tasks_file=paper_dir / "tasks.md",
        sessions_dir=paper_dir / "sessions",
        assets_dir=paper_dir / "assets",
        source_pdf=paper_dir / "source.pdf",
    )


def relative_link(base: Path, target: Path) -> str:
    return target.relative_to(base).as_posix()


def infer_paper_id(title: str | None, pdf_path: Path, slug: str | None, year: str | None) -> str:
    if slug:
        base = slugify(slug)
    elif title:
        base = slugify(title)
    else:
        base = slugify(pdf_path.stem)
    if year and not base.startswith(f"{year}-"):
        return f"{year}-{base}"
    return base
