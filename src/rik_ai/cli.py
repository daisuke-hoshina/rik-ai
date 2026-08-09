from __future__ import annotations

import argparse
from contextlib import nullcontext
from pathlib import Path
import sys

from rik_ai.core import (
    RikAIError,
    add_insight,
    add_question,
    add_section_note,
    add_session,
    add_task,
    check_workspace,
    create_workspace,
    enrich_auto_extracted_section_notes,
    enrich_section_notes,
    normalize_section_source_hyphenation,
    paper_status,
    refresh_section_source,
    rebuild_section_notes_from_source,
    rebuild_index,
    sync_section_sentence_ids,
    update_summary_sections,
)
from rik_ai.locking import vault_write_lock


def csv_list(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="paper",
        description="論文読解ナレッジ資産化システムの CLI",
    )
    parser.add_argument(
        "--vault",
        default="vault",
        help="Markdown vault のルートディレクトリ。デフォルトは ./vault",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="論文ワークスペースを初期化します")
    init_parser.add_argument("pdf_path", help="元になる PDF ファイルのパス")
    init_parser.add_argument("--title", help="論文タイトル")
    init_parser.add_argument("--authors", help="著者名をカンマ区切りで指定")
    init_parser.add_argument("--year", help="発行年")
    init_parser.add_argument("--url", help="論文 URL")
    init_parser.add_argument("--reason", help="なぜ読むのか")
    init_parser.add_argument("--slug", help="論文ディレクトリ名を明示指定")
    init_parser.add_argument(
        "--skip-section-enrich",
        action="store_true",
        help="取り込み直後の sentence-by-sentence section 自動補完を無効にします",
    )
    init_parser.add_argument(
        "--section-enrich-model",
        default="gpt-4.1-mini",
        help="init 後の section 自動補完で利用する OpenAI モデル",
    )
    init_parser.add_argument(
        "--section-enrich-chunk-size",
        type=int,
        default=12,
        help="init 後の section 自動補完で 1 回に処理する文数",
    )

    session_parser = subparsers.add_parser("session", help="セッション関連の操作")
    session_subparsers = session_parser.add_subparsers(dest="session_command", required=True)
    session_add_parser = session_subparsers.add_parser("add", help="セッションノートを追加します")
    session_add_parser.add_argument("paper_id")
    session_add_parser.add_argument("--objective", required=True)
    session_add_parser.add_argument("--discussed", help="話した論点をカンマ区切りで指定")
    session_add_parser.add_argument("--learned", help="新しく分かったことをカンマ区切りで指定")
    session_add_parser.add_argument("--questions", help="新規疑問をカンマ区切りで指定")
    session_add_parser.add_argument("--insights", help="洞察をカンマ区切りで指定")
    session_add_parser.add_argument("--next-topics", help="次回の論点をカンマ区切りで指定")

    question_parser = subparsers.add_parser("question", help="疑問関連の操作")
    question_subparsers = question_parser.add_subparsers(dest="question_command", required=True)
    question_add_parser = question_subparsers.add_parser("add", help="疑問を追加します")
    question_add_parser.add_argument("paper_id")
    question_add_parser.add_argument("body")
    question_add_parser.add_argument(
        "--status",
        default="Open",
        choices=["Open", "Investigating", "Resolved", "Deferred"],
    )

    insight_parser = subparsers.add_parser("insight", help="洞察関連の操作")
    insight_subparsers = insight_parser.add_subparsers(dest="insight_command", required=True)
    insight_add_parser = insight_subparsers.add_parser("add", help="洞察を追加します")
    insight_add_parser.add_argument("paper_id")
    insight_add_parser.add_argument("body")

    task_parser = subparsers.add_parser("task", help="タスク関連の操作")
    task_subparsers = task_parser.add_subparsers(dest="task_command", required=True)
    task_add_parser = task_subparsers.add_parser("add", help="タスクを追加します")
    task_add_parser.add_argument("paper_id")
    task_add_parser.add_argument("body")
    task_add_parser.add_argument("--done", action="store_true")

    summary_parser = subparsers.add_parser("summary", help="要約関連の操作")
    summary_subparsers = summary_parser.add_subparsers(dest="summary_command", required=True)
    summary_update_parser = summary_subparsers.add_parser("update", help="要約を更新します")
    summary_update_parser.add_argument("paper_id")
    summary_update_parser.add_argument("--tldr")
    summary_update_parser.add_argument("--problem")
    summary_update_parser.add_argument("--novelty")
    summary_update_parser.add_argument("--method")
    summary_update_parser.add_argument("--results")
    summary_update_parser.add_argument("--limitations")
    summary_update_parser.add_argument("--understanding")

    section_parser = subparsers.add_parser("section", help="section ノート関連の操作")
    section_subparsers = section_parser.add_subparsers(dest="section_command", required=True)
    section_add_parser = section_subparsers.add_parser("add", help="section ノートを追加します")
    section_add_parser.add_argument("paper_id")
    section_add_parser.add_argument("--title", required=True, help="section タイトル")
    section_add_parser.add_argument("--order", required=True, type=int, help="論文内の section 順序")
    section_add_parser.add_argument("--section-id", help="section_id を明示指定")
    section_add_parser.add_argument(
        "--subsection",
        action="append",
        default=[],
        help="sub section 見出しを追加します。複数ある場合はこのオプションを繰り返してください。",
    )
    section_add_parser.add_argument("--source-session", help="分割元セッション ID")
    section_sync_ids_parser = section_subparsers.add_parser(
        "sync-ids",
        help="section ノートの文単位 sentence ID と block reference を同期します",
    )
    section_sync_ids_parser.add_argument("paper_id")
    section_normalize_hyphens_parser = section_subparsers.add_parser(
        "normalize-source-hyphens",
        help="PDF の改行由来で分割された原文単語を結合します",
    )
    section_normalize_hyphens_parser.add_argument("paper_id")
    section_refresh_source_parser = section_subparsers.add_parser(
        "refresh-source",
        help="PDF から section 原文を再抽出し、既存の訳と解説を引き継ぎます",
    )
    section_refresh_source_parser.add_argument("paper_id")
    section_refresh_source_parser.add_argument("--section-id", required=True)
    section_enrich_parser = section_subparsers.add_parser(
        "enrich",
        help="section ノートの日本語訳と解説を OpenAI API で生成します",
    )
    section_enrich_parser.add_argument("paper_id")
    section_enrich_parser.add_argument("--section-id", help="特定の section_id だけ更新します")
    section_enrich_parser.add_argument("--model", default="gpt-4.1-mini", help="利用する OpenAI モデル")
    section_enrich_parser.add_argument("--overwrite", action="store_true", help="既存の説明も上書きします")
    section_enrich_parser.add_argument("--chunk-size", type=int, default=12, help="1 回の API 呼び出しで処理する文数")
    section_rebuild_parser = section_subparsers.add_parser(
        "rebuild-from-source",
        help="source.pdf から sections/ を sentence-by-sentence で再生成します",
    )
    section_rebuild_parser.add_argument("paper_id")
    section_rebuild_parser.add_argument(
        "--skip-enrich",
        action="store_true",
        help="再生成後の日本語訳・解説自動補完を無効にします",
    )
    section_rebuild_parser.add_argument("--model", default="gpt-4.1-mini", help="利用する OpenAI モデル")
    section_rebuild_parser.add_argument("--overwrite", action="store_true", help="既存の説明も上書きします")
    section_rebuild_parser.add_argument("--chunk-size", type=int, default=12, help="1 回の API 呼び出しで処理する文数")

    index_parser = subparsers.add_parser("index", help="インデックス関連の操作")
    index_subparsers = index_parser.add_subparsers(dest="index_command", required=True)
    index_rebuild_parser = index_subparsers.add_parser("rebuild", help="論文インデックスを再生成します")
    index_rebuild_parser.add_argument("--quiet", action="store_true")

    status_parser = subparsers.add_parser("status", help="論文の状態を表示します")
    status_parser.add_argument("paper_id")

    check_parser = subparsers.add_parser("check", help="論文ワークスペースの整合性を確認します")
    check_parser.add_argument("paper_id")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    vault_dir = Path(args.vault).expanduser().resolve()
    write_commands = {"init", "session", "question", "insight", "task", "summary", "section", "index"}

    try:
        with vault_write_lock(vault_dir) if args.command in write_commands else nullcontext():
            if args.command == "init":
                paths = create_workspace(
                    vault_dir,
                    Path(args.pdf_path).expanduser().resolve(),
                    title=args.title,
                    authors=csv_list(args.authors),
                    year=args.year,
                    url=args.url,
                    reason=args.reason,
                    slug=args.slug,
                )
                print(f"created: {paths.paper_dir}")
                if not args.skip_section_enrich:
                    try:
                        updated_paths = enrich_auto_extracted_section_notes(
                            vault_dir,
                            paths.paper_dir.name,
                            model=args.section_enrich_model,
                            overwrite=False,
                            chunk_size=args.section_enrich_chunk_size,
                        )
                    except RikAIError as exc:
                        print(f"warn: section auto-enrich skipped: {exc}", file=sys.stderr)
                    else:
                        if updated_paths:
                            print(f"auto-enriched: {len(updated_paths)} section files")
                return 0

            if args.command == "session" and args.session_command == "add":
                session_path = add_session(
                    vault_dir,
                    args.paper_id,
                    objective=args.objective,
                    discussed=csv_list(args.discussed),
                    learned=csv_list(args.learned),
                    questions=csv_list(args.questions),
                    insights=csv_list(args.insights),
                    next_topics=csv_list(args.next_topics),
                )
                print(f"created: {session_path}")
                return 0

            if args.command == "question" and args.question_command == "add":
                changed = add_question(vault_dir, args.paper_id, body=args.body, status=args.status)
                print(f"{'updated' if changed else 'noop'}: {args.paper_id} questions")
                return 0

            if args.command == "insight" and args.insight_command == "add":
                changed = add_insight(vault_dir, args.paper_id, body=args.body)
                print(f"{'updated' if changed else 'noop'}: {args.paper_id} insights")
                return 0

            if args.command == "task" and args.task_command == "add":
                changed = add_task(vault_dir, args.paper_id, body=args.body, done=args.done)
                print(f"{'updated' if changed else 'noop'}: {args.paper_id} tasks")
                return 0

            if args.command == "summary" and args.summary_command == "update":
                sections = {
                    "tldr": args.tldr,
                    "problem": args.problem,
                    "novelty": args.novelty,
                    "method": args.method,
                    "results": args.results,
                    "limitations": args.limitations,
                    "understanding": args.understanding,
                }
                if not any(sections.values()):
                    raise RikAIError("summary-update では少なくとも 1 つの項目を指定してください。")
                update_summary_sections(vault_dir, args.paper_id, sections)
                print(f"updated: {args.paper_id} summary")
                return 0

            if args.command == "section" and args.section_command == "add":
                section_path = add_section_note(
                    vault_dir,
                    args.paper_id,
                    title=args.title,
                    section_order=args.order,
                    section_id=args.section_id,
                    subsections=args.subsection,
                    source_session=args.source_session,
                )
                print(f"created: {section_path}")
                return 0

            if args.command == "section" and args.section_command == "sync-ids":
                updated_paths = sync_section_sentence_ids(vault_dir, args.paper_id)
                if updated_paths:
                    print(f"updated: {len(updated_paths)} section files")
                else:
                    print(f"noop: {args.paper_id} section sentence ids")
                return 0

            if args.command == "section" and args.section_command == "normalize-source-hyphens":
                updated_paths = normalize_section_source_hyphenation(vault_dir, args.paper_id)
                if updated_paths:
                    print(f"updated: {len(updated_paths)} section files")
                else:
                    print(f"noop: {args.paper_id} section source hyphens")
                return 0

            if args.command == "section" and args.section_command == "refresh-source":
                section_path = refresh_section_source(
                    vault_dir,
                    args.paper_id,
                    section_id=args.section_id,
                )
                print(f"updated: {section_path}")
                return 0

            if args.command == "section" and args.section_command == "enrich":
                updated_paths = enrich_section_notes(
                    vault_dir,
                    args.paper_id,
                    section_id=args.section_id,
                    model=args.model,
                    overwrite=args.overwrite,
                    chunk_size=args.chunk_size,
                )
                if updated_paths:
                    print(f"updated: {len(updated_paths)} section files")
                else:
                    print(f"noop: {args.paper_id} section enrich")
                return 0

            if args.command == "section" and args.section_command == "rebuild-from-source":
                created_paths = rebuild_section_notes_from_source(vault_dir, args.paper_id)
                print(f"updated: {len(created_paths)} section files")
                if not args.skip_enrich:
                    try:
                        updated_paths = enrich_auto_extracted_section_notes(
                            vault_dir,
                            args.paper_id,
                            model=args.model,
                            overwrite=args.overwrite,
                            chunk_size=args.chunk_size,
                        )
                    except RikAIError as exc:
                        print(f"warn: section auto-enrich skipped: {exc}", file=sys.stderr)
                    else:
                        if updated_paths:
                            print(f"auto-enriched: {len(updated_paths)} section files")
                return 0

            if args.command == "index" and args.index_command == "rebuild":
                index_path = rebuild_index(vault_dir)
                if not args.quiet:
                    print(f"updated: {index_path}")
                return 0

            if args.command == "status":
                print(paper_status(vault_dir, args.paper_id))
                return 0

            if args.command == "check":
                errors = check_workspace(vault_dir, args.paper_id)
                if errors:
                    for item in errors:
                        print(item, file=sys.stderr)
                    return 1
                print(f"ok: {args.paper_id}")
                return 0

            parser.error("unknown command")
            return 2
    except RikAIError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
