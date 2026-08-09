from __future__ import annotations

from rik_ai.markdown_io import render_frontmatter
from rik_ai.pdf_sections import ExtractedSectionDraft
from rik_ai.section_ids import template_sentence_id


def build_paper_document(frontmatter: dict[str, object], reason: str | None) -> str:
    body = f"""
# TL;DR

ここに一言要約を書く。

## なぜ読むのか

{reason or "ここに読む目的を書く。"}

## 現在の理解

ここに現時点での理解を書く。

## 未解決論点

- [ ] 疑問を追加する

## 関連ファイル

- [[summary]]
- [[questions]]
- [[insights]]
- [[tasks]]

## 次にやること

- [ ] 次のアクションを追加する
""".strip()
    return render_frontmatter(frontmatter) + "\n\n" + body


def build_summary_document(paper_id: str, title: str, today: str) -> str:
    return f"""
---
paper_id: paper-{paper_id}
title: {title}
created: {today}
updated: {today}
---

# 論文要約

## 何の問題を扱っているか

- 未記入

## 何が新規性か

- 未記入

## 方法の骨子

- 未記入

## 実験・結果の要点

- 未記入

## 制約や限界

- 未記入

## 自分なりの理解

- 未記入
""".strip()


def build_section_document(
    paper_id: str,
    section_id: str,
    section_order: int,
    title: str,
    today: str,
    subsections: list[str],
    source_session: str | None,
    extracted_draft: ExtractedSectionDraft | None = None,
) -> str:
    frontmatter: dict[str, object] = {
        "paper_id": f"paper-{paper_id}",
        "section_id": section_id,
        "section_order": section_order,
        "title": title,
        "status": "draft",
        "coverage_status": "source_unverified",
        "source_sentence_count": "unknown",
        "created": today,
        "updated": today,
    }
    if source_session:
        frontmatter["source_session"] = source_session
    if extracted_draft:
        frontmatter["coverage_status"] = "source_extracted_auto"
        frontmatter["source_sentence_count"] = str(extracted_draft.source_sentence_count)

    body = [f"# {title}", "", "## 精読", ""]
    if extracted_draft:
        extracted_subsections = list(extracted_draft.subsections)
        if len(extracted_subsections) == 1 and extracted_subsections[0].heading is None:
            for sentence_index, sentence in enumerate(extracted_subsections[0].sentences, start=1):
                sentence_id = template_sentence_id(section_order, None, 0, sentence_index)
                body.extend(
                    [
                        f"### 第{sentence_index}文",
                        f"sentence_id: {sentence_id}",
                        "",
                        f"> {sentence}",
                        "",
                        "日本語訳:",
                        "- 未記入",
                        "",
                        "解説:",
                        "要点:",
                        "- 未記入",
                        "",
                        "論文全体での役割:",
                        "- 未記入",
                        "",
                        "具体例・直感:",
                        "- 未記入",
                        "",
                        f"^{sentence_id}",
                        "",
                    ]
                )
        else:
            for subsection_index, subsection in enumerate(extracted_subsections, start=1):
                subsection_title = subsection.heading or f"subsection {subsection_index}"
                body.extend([f"### {subsection_title}", ""])
                for sentence_index, sentence in enumerate(subsection.sentences, start=1):
                    sentence_id = template_sentence_id(section_order, subsection_title, subsection_index, sentence_index)
                    body.extend(
                        [
                            f"#### 第{sentence_index}文",
                            f"sentence_id: {sentence_id}",
                            "",
                            f"> {sentence}",
                            "",
                            "日本語訳:",
                            "- 未記入",
                            "",
                            "解説:",
                            "要点:",
                            "- 未記入",
                            "",
                            "論文全体での役割:",
                            "- 未記入",
                            "",
                            "具体例・直感:",
                            "- 未記入",
                            "",
                            f"^{sentence_id}",
                            "",
                        ]
                    )
    elif subsections:
        for subsection_index, subsection in enumerate(subsections, start=1):
            sentence_id = template_sentence_id(section_order, subsection, subsection_index, 1)
            body.extend(
                [
                    f"### {subsection}",
                    "",
                    "#### 第1文",
                    f"sentence_id: {sentence_id}",
                    "",
                    "> 原文引用",
                    "",
                    "日本語訳:",
                    "ここに訳を書く。",
                    "",
                    "解説:",
                    "要点:",
                    "この文が何を主張しているかを書く。",
                    "",
                    "論文全体での役割:",
                    "この文がこの section / 論文全体でなぜ重要かを書く。",
                    "",
                    "具体例・直感:",
                    "具体例、比喩、前後文とのつながり、誤解しやすい点を書く。",
                    "",
                    f"^{sentence_id}",
                    "",
                ]
            )
    else:
        sentence_id = template_sentence_id(section_order, None, 0, 1)
        body.extend(
            [
                "### 第1文",
                f"sentence_id: {sentence_id}",
                "",
                "> 原文引用",
                "",
                "日本語訳:",
                "ここに訳を書く。",
                "",
                "解説:",
                "要点:",
                "この文が何を主張しているかを書く。",
                "",
                "論文全体での役割:",
                "この文がこの section / 論文全体でなぜ重要かを書く。",
                "",
                "具体例・直感:",
                "具体例、比喩、前後文とのつながり、誤解しやすい点を書く。",
                "",
                f"^{sentence_id}",
                "",
                ]
            )
    if extracted_draft:
        body.extend(["## 全体の流れ", "", "- PDF から原文を自動抽出した下書き。要整理。"])
    else:
        body.extend(["## 全体の流れ", "", "- 未記入"])
    return render_frontmatter(frontmatter) + "\n\n" + "\n".join(body)


def build_questions_document(paper_id: str, today: str) -> str:
    return f"""
---
paper_id: paper-{paper_id}
created: {today}
updated: {today}
---

# Questions

## Open

- [ ] 疑問を追加する

## Investigating

## Resolved

## Deferred
""".strip()


def build_insights_document(paper_id: str, today: str) -> str:
    return f"""
---
paper_id: paper-{paper_id}
created: {today}
updated: {today}
---

# Insights

## Insights

- 洞察を追加する
""".strip()


def build_tasks_document(paper_id: str, today: str) -> str:
    return f"""
---
paper_id: paper-{paper_id}
created: {today}
updated: {today}
---

# Tasks

## Todo

- [ ] 次のアクションを追加する

## Done
""".strip()


def build_session_document(
    paper_id: str,
    session_id: str,
    today: str,
    objective: str,
    discussed: list[str],
    learned: list[str],
    questions: list[str],
    insights: list[str],
    next_topics: list[str],
) -> str:
    body = [
        "---",
        f"paper_id: paper-{paper_id}",
        f"session_id: {session_id}",
        f"date: {today}",
        f"objective: {objective}",
        "---",
        "",
        "# セッション目的",
        "",
        objective,
        "",
        "## 話したこと",
        "",
    ]
    body.extend(f"- {item}" for item in discussed or ["未記入"])
    body.extend(["", "## 新しく分かったこと", ""])
    body.extend(f"- {item}" for item in learned or ["未記入"])
    body.extend(["", "## 新規疑問", ""])
    body.extend(f"- {item}" for item in questions or ["なし"])
    body.extend(["", "## 洞察・考察", ""])
    body.extend(f"- {item}" for item in insights or ["なし"])
    body.extend(["", "## 次回の論点", ""])
    body.extend(f"- {item}" for item in next_topics or ["未定"])
    return "\n".join(body)
