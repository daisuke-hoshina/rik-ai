from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from rik_ai.core import add_question, add_section_note, add_session, add_task, check_workspace, create_workspace, enrich_auto_extracted_section_notes, enrich_section_notes, paper_status, rebuild_index, rebuild_section_notes_from_source, sync_section_sentence_ids, update_summary_sections
from rik_ai.markdown_io import update_frontmatter
from rik_ai.pdf_sections import ExtractedSectionDraft, ExtractedSectionSpec, ExtractedSubsection, extract_page_text, extract_section_specs_from_text
from rik_ai.section_enrichment import SectionDocument, SentenceAnnotation, SentenceBlock, normalize_section_source_hyphenation_file, parse_section_document, render_section_document, transfer_section_annotations


class CoreWorkflowTests(unittest.TestCase):
    def test_section_document_parser_round_trips(self) -> None:
        text = (
            "---\n"
            "paper_id: paper-sample\n"
            "section_id: abstract\n"
            "section_order: 0\n"
            "title: Abstract\n"
            "status: draft\n"
            "coverage_status: source_extracted_auto\n"
            "source_sentence_count: 1\n"
            "created: 2026-04-18\n"
            "updated: 2026-04-18\n"
            "---\n\n"
            "# Abstract\n\n"
            "## 精読\n\n"
            "### 第1文\n"
            "sentence_id: sec00-01\n\n"
            "> Example source sentence.\n\n"
            "日本語訳:\n"
            "- 未記入\n\n"
            "解説:\n"
            "要点:\n"
            "- 未記入\n\n"
            "論文全体での役割:\n"
            "- 未記入\n\n"
            "具体例・直感:\n"
            "- 未記入\n\n"
            "^sec00-01\n\n"
            "## 全体の流れ\n\n"
            "- PDF から原文を自動抽出した下書き。要整理。\n"
        )

        document = parse_section_document(text)
        rendered = render_section_document(document)

        self.assertEqual(rendered, text.rstrip("\n"))

    def test_extract_section_specs_from_text_preserves_paper_structure(self) -> None:
        raw_text = (
            "Sample Paper\n\n"
            "ABSTRACT\n"
            "This is the abstract. It introduces the paper.\n\n"
            "1 INTRODUCTION\n"
            "This is the introduction. It motivates the problem.\n\n"
            "2 BACKGROUND\n"
            "This is prior work.\n\n"
            "3 METHOD\n"
            "3.1 Relative Attention\n"
            "This is the method. It uses relative attention.\n\n"
            "4 EXPERIMENTS\n"
            "The experiments show improvements.\n\n"
            "5 CONCLUSION\n"
            "We conclude the paper.\n\n"
            "REFERENCES\n"
        )

        specs = extract_section_specs_from_text(raw_text)

        self.assertEqual(
            [spec.title for spec in specs],
            ["Abstract", "Introduction", "Background", "Method", "Experiments", "Conclusion"],
        )
        self.assertEqual([spec.section_order for spec in specs], [0, 1, 2, 3, 4, 5])
        self.assertEqual([spec.section_id for spec in specs], ["abstract", "introduction", "background", "method", "experiments", "conclusion"])
        self.assertEqual(specs[0].extracted_draft.source_sentence_count, 2)
        self.assertEqual(specs[3].extracted_draft.subsections[0].heading, "Relative Attention")
        self.assertEqual(specs[3].extracted_draft.source_sentence_count, 2)

    def test_extract_section_specs_from_text_supports_roman_headings_and_inline_abstract(self) -> None:
        raw_text = (
            "JOURNAL OF LATEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 1\n"
            "Abstract—This is the abstract. It introduces the paper.\n\n"
            "I. I NTRODUCTION\n"
            "This is the introduction.\n\n"
            "II. R ELATED WORK\n"
            "This is related work.\n\n"
            "III. M ETHOD\n"
            "This is the method.\n\n"
            "IV. C ONCLUSION\n"
            "We conclude the paper.\n"
        )

        specs = extract_section_specs_from_text(raw_text)

        self.assertEqual(
            [spec.title for spec in specs],
            ["Abstract", "Introduction", "Related Work", "Method", "Conclusion"],
        )
        self.assertEqual([spec.section_order for spec in specs], [0, 1, 2, 3, 4])
        self.assertEqual(specs[0].extracted_draft.source_sentence_count, 2)
        self.assertEqual(specs[1].extracted_draft.source_sentence_count, 1)

    def test_extract_page_text_removes_interleaved_figure_caption(self) -> None:
        class FakePage:
            def extract_text(self, visitor_text=None):
                fragments = (
                    ("Word representations (Hsiao et al., 2021b), or ABC\n", 70.0, 69.0, 10.9),
                    ("Figure 1: Converting musical scores to piano tokens.\n", 306.0, 659.0, 10.0),
                    ("(a) Example musical score.\n", 306.0, 647.0, 10.0),
                    ("notation representations. The sequence length continues.\n", 306.0, 546.0, 10.9),
                )
                if visitor_text:
                    for text, x, y, font_size in fragments:
                        visitor_text(text, None, [1.0, 0.0, 0.0, 1.0, x, y], None, font_size)
                return "".join(text for text, _, _, _ in fragments)

        extracted = extract_page_text(FakePage())

        self.assertEqual(
            extracted,
            "Word representations (Hsiao et al., 2021b), or ABC\n"
            "notation representations. The sequence length continues.\n",
        )

    def test_extract_section_specs_from_text_merges_wrapped_subsection_heading(self) -> None:
        raw_text = (
            "Sample Paper\n\n"
            "ABSTRACT\n"
            "This is the abstract.\n\n"
            "1 INTRODUCTION\n"
            "This is the introduction.\n\n"
            "3 METHOD\n"
            "3.3 Hierarchical Anchored Cyclic Generation\n"
            "Framework\n"
            "We propose the framework.\n\n"
            "4 CONCLUSION\n"
            "We conclude.\n"
        )

        specs = extract_section_specs_from_text(raw_text)
        method = next(spec for spec in specs if spec.section_id == "method")

        self.assertEqual(
            method.extracted_draft.subsections[0].heading,
            "Hierarchical Anchored Cyclic Generation Framework",
        )
        self.assertEqual(
            method.extracted_draft.subsections[0].sentences,
            ("We propose the framework.",),
        )

    def test_extract_section_specs_from_text_normalizes_line_break_hyphenation(self) -> None:
        raw_text = (
            "Sample Paper: Long-Sequence Generation\n\n"
            "ABSTRACT\n"
            "This develop-\n"
            "ment uses an autoregres-\n"
            "sive model for long-\n"
            "sequence generation with a fine-\n"
            "tuned multi-\n"
            "hot representation and ground-\n"
            "truth labels. It pro-\n"
            "31470\n\n"
            "vides stable output across a page break.\n\n"
            "1 INTRODUCTION\n"
            "The introduction.\n"
        )

        specs = extract_section_specs_from_text(raw_text)

        self.assertEqual(
            specs[0].extracted_draft.subsections[0].sentences,
            (
                "This development uses an autoregressive model for long-sequence generation "
                "with a fine-tuned multi-hot representation and ground-truth labels.",
                "It provides stable output across a page break.",
            ),
        )

    def test_normalize_section_source_hyphenation_preserves_annotations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            section_path = Path(tmp) / "00-abstract.md"
            section_path.write_text(
                "---\n"
                "paper_id: paper-sample\n"
                "section_id: abstract\n"
                "section_order: 0\n"
                "title: Abstract\n"
                "status: draft\n"
                "coverage_status: source_extracted_auto\n"
                "source_sentence_count: 1\n"
                "created: 2026-08-04\n"
                "updated: 2026-08-04\n"
                "---\n\n"
                "# Abstract\n\n"
                "## 精読\n\n"
                "### 第1文\n"
                "sentence_id: sec00-01\n\n"
                "> This develop- ment improves long- sequence generation.\n\n"
                "日本語訳:\n"
                "この開発は長系列生成を改善する。\n\n"
                "解説:\n"
                "要点:\n"
                "既存の注釈。\n\n"
                "論文全体での役割:\n"
                "問題設定。\n\n"
                "具体例・直感:\n"
                "直感的な説明。\n\n"
                "^sec00-01\n\n"
                "## 全体の流れ\n\n"
                "- 下書き。\n",
                encoding="utf-8",
            )

            changed = normalize_section_source_hyphenation_file(section_path)
            updated = section_path.read_text(encoding="utf-8")

            self.assertTrue(changed)
            self.assertIn("> This development improves long-sequence generation.", updated)
            self.assertIn("この開発は長系列生成を改善する。", updated)
            self.assertIn("既存の注釈。", updated)

    def test_transfer_section_annotations_matches_corrected_source(self) -> None:
        current_block = SentenceBlock(
            sentence_heading="#### 第1文",
            sentence_id="sec03-method-01",
            source_lines=("Common representations use ABC Figure 1: Caption.",),
            translation_lines=("既存の訳。",),
            point_lines=("既存の要点。",),
            role_lines=("既存の役割。",),
            intuition_lines=("既存の直感。",),
            block_ref="^sec03-method-01",
            subsection_heading="Method",
        )
        refreshed_block = SentenceBlock(
            sentence_heading="#### 第1文",
            sentence_id="sec03-method-01",
            source_lines=("Common representations use ABC notation representations.",),
            translation_lines=("- 未記入",),
            point_lines=("- 未記入",),
            role_lines=("- 未記入",),
            intuition_lines=("- 未記入",),
            block_ref="^sec03-method-01",
            subsection_heading="Method",
        )

        transferred = transfer_section_annotations(
            SectionDocument(title="Method", parts=(current_block,)),
            SectionDocument(title="Method", parts=(refreshed_block,)),
        )
        updated_block = transferred.parts[0]

        self.assertIsInstance(updated_block, SentenceBlock)
        self.assertEqual(updated_block.translation_lines, ("既存の訳。",))
        self.assertEqual(updated_block.point_lines, ("既存の要点。",))

    def test_extract_section_specs_from_text_supports_dotted_headings_without_promoting_footnotes(self) -> None:
        raw_text = (
            "Sample Paper\n\n"
            "ABSTRACT\n"
            "This is the abstract. It introduces the paper.\n\n"
            "1. INTRODUCTION\n"
            "This is the introduction. It motivates the problem.\n\n"
            "1 We reduced the sampling rate of the features by a factor 8: McCallum\n"
            "divides each beat into 128 sub-beats while we only use 16 sub-beats.\n"
            "2 The CQTs are computed using librosa [9]. We used 72 log-\n"
            "frequencies ranging from C1 to C7.\n"
            "3 The beat positions{bi} are computed using madmom [10] [11].\n"
            "4 using constrained agglomerative clustering and median aggregation.\n\n"
            "2. PROPOSAL: SSM-NET\n"
            "This section describes the method.\n\n"
            "3. EV ALUA TION\n"
            "The experiments show improvements.\n\n"
            "4. REFERENCES\n"
            "[1] Prior work.\n"
        )

        specs = extract_section_specs_from_text(raw_text)

        self.assertEqual(
            [spec.title for spec in specs],
            ["Abstract", "Introduction", "Proposal: SSM-NET", "Evaluation"],
        )
        self.assertEqual([spec.section_order for spec in specs], [0, 1, 2, 3])
        self.assertEqual([spec.section_id for spec in specs], ["abstract", "introduction", "proposal-ssm-net", "evaluation"])
        self.assertTrue(all("madmom" not in spec.title.lower() for spec in specs))
        self.assertTrue(all("sampling rate" not in spec.title.lower() for spec in specs))

    def test_extract_section_specs_from_text_does_not_promote_numbered_equation(self) -> None:
        raw_text = (
            "Sample Paper\n\n"
            "ABSTRACT\n"
            "This is the abstract.\n\n"
            "3 METHOD\n"
            "The training objective is computed as:\n"
            "4 (Lvoc + Lbass + Ldrums + Lother) .(7)\n"
            "The model is trained stage-wise.\n\n"
            "4 EXPERIMENTS\n"
            "The experiments show improvements.\n"
        )

        specs = extract_section_specs_from_text(raw_text)

        self.assertEqual(
            [spec.title for spec in specs],
            ["Abstract", "Method", "Experiments"],
        )
        method = next(spec for spec in specs if spec.section_id == "method")
        self.assertTrue(
            any(
                "The model is trained stage-wise." in sentence
                for sentence in method.extracted_draft.subsections[0].sentences
            )
        )

    def test_workspace_and_session_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            paths = create_workspace(
                vault,
                pdf,
                title="Attention Is All You Need",
                authors=["Ashish Vaswani", "Noam Shazeer"],
                year="2017",
                url="https://arxiv.org/abs/1706.03762",
                reason="Transformer を理解するため",
                slug=None,
            )

            self.assertTrue(paths.paper_file.exists())
            self.assertTrue(paths.sections_dir.exists())
            self.assertTrue((vault / "indexes" / "papers.md").exists())
            self.assertTrue((paths.sections_dir / "00-abstract.md").exists())
            self.assertTrue((paths.sections_dir / "01-introduction.md").exists())
            self.assertTrue((paths.sections_dir / "02-related-work.md").exists())
            self.assertTrue((paths.sections_dir / "03-methodology.md").exists())
            self.assertTrue((paths.sections_dir / "04-analysis.md").exists())
            self.assertTrue((paths.sections_dir / "05-experiments.md").exists())
            self.assertTrue((paths.sections_dir / "06-conclusion.md").exists())

            add_question(vault, "2017-attention-is-all-you-need", body="位置エンコーディングはなぜ必要か", status="Open")
            add_question(vault, "2017-attention-is-all-you-need", body="位置エンコーディングはなぜ必要か", status="Open")
            add_question(vault, "2017-attention-is-all-you-need", body="位置エンコーディングはなぜ必要か", status="Resolved")
            add_task(vault, "2017-attention-is-all-you-need", body="エンコーダ層を確認する", done=False)
            add_task(vault, "2017-attention-is-all-you-need", body="エンコーダ層を確認する", done=True)
            session = add_session(
                vault,
                "2017-attention-is-all-you-need",
                objective="導入を理解する",
                discussed=["問題設定", "Transformer の概要"],
                learned=["RNN を使わない"],
                questions=["自己注意の計算量はどこで効くか"],
                insights=["実装時は系列長がボトルネックになる"],
                next_topics=["エンコーダ層を確認する"],
            )
            self.assertTrue(session.exists())

            update_summary_sections(
                vault,
                "2017-attention-is-all-you-need",
                {"tldr": "自己注意を中心にした系列モデル。", "problem": "系列モデリングの並列化が課題。", "novelty": None, "method": None, "results": None, "limitations": None, "understanding": "自己注意が中心である。"},
            )

            status = paper_status(vault, "2017-attention-is-all-you-need")
            self.assertIn("sections: 7", status)
            self.assertIn("draft_sections: 7", status)
            self.assertIn("sessions: 1", status)
            self.assertIn("validation_errors: 0", status)
            self.assertIn("latest_session:", status)

            index_path = rebuild_index(vault)
            self.assertIn("attention-is-all-you-need", index_path.read_text(encoding="utf-8"))
            self.assertEqual(check_workspace(vault, "2017-attention-is-all-you-need"), [])
            paper_text = paths.paper_file.read_text(encoding="utf-8")
            self.assertIn("自己注意を中心にした系列モデル。", paper_text)
            self.assertEqual(paper_text.count("位置エンコーディングはなぜ必要か"), 0)
            questions_text = (vault / "papers" / "2017-attention-is-all-you-need" / "questions.md").read_text(encoding="utf-8")
            self.assertNotIn("疑問を追加する", questions_text)
            self.assertIn("## Resolved", questions_text)
            self.assertEqual(questions_text.count("位置エンコーディングはなぜ必要か"), 1)
            tasks_text = (vault / "papers" / "2017-attention-is-all-you-need" / "tasks.md").read_text(encoding="utf-8")
            self.assertEqual(tasks_text.count("エンコーダ層を確認する"), 1)
            self.assertNotIn("次のアクションを追加する", tasks_text)
            self.assertIn("## Done", tasks_text)

    def test_workspace_uses_extracted_section_specs_when_available(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            extracted_specs = (
                ExtractedSectionSpec(
                    title="Abstract",
                    section_order=0,
                    section_id="abstract",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(ExtractedSubsection(heading=None, sentences=("Abstract sentence one.", "Abstract sentence two.")),),
                        source_sentence_count=2,
                    ),
                ),
                ExtractedSectionSpec(
                    title="Model",
                    section_order=3,
                    section_id="model",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(ExtractedSubsection(heading="Relative Attention", sentences=("Method sentence one.",)),),
                        source_sentence_count=1,
                    ),
                ),
            )

            with patch("rik_ai.service.extract_section_specs", return_value=extracted_specs):
                paths = create_workspace(
                    vault,
                    pdf,
                    title="Sample Paper",
                    authors=["Alice"],
                    year="2026",
                    url=None,
                    reason=None,
                    slug=None,
                )

            abstract_text = (paths.sections_dir / "00-abstract.md").read_text(encoding="utf-8")
            model_text = (paths.sections_dir / "03-model.md").read_text(encoding="utf-8")

            self.assertIn("coverage_status: source_extracted_auto", abstract_text)
            self.assertIn("source_sentence_count: 2", abstract_text)
            self.assertIn("> Abstract sentence one.", abstract_text)
            self.assertIn("### 第1文", abstract_text)
            self.assertIn("^sec00-01", abstract_text)
            self.assertFalse((paths.sections_dir / "01-introduction.md").exists())
            self.assertIn("title: Model", model_text)
            self.assertIn("### Relative Attention", model_text)
            self.assertIn("#### 第1文", model_text)
            self.assertIn("> Method sentence one.", model_text)
            self.assertIn("^sec03-relative-attention-01", model_text)

    def test_enrich_section_notes_fills_placeholders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            extracted_specs = (
                ExtractedSectionSpec(
                    title="Abstract",
                    section_order=0,
                    section_id="abstract",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(
                            ExtractedSubsection(
                                heading=None,
                                sentences=("Music relies on repetition.", "Structure emerges over time."),
                            ),
                        ),
                        source_sentence_count=2,
                    ),
                ),
            )

            with patch("rik_ai.service.extract_section_specs", return_value=extracted_specs):
                paths = create_workspace(
                    vault,
                    pdf,
                    title="Sample Paper",
                    authors=["Alice"],
                    year="2026",
                    url=None,
                    reason=None,
                    slug=None,
                )

            annotations = [
                SentenceAnnotation(
                    sentence_id="sec00-01",
                    translation="音楽は反復に依存する。",
                    point="反復が音楽構造の基礎だと述べている。",
                    role="論文の問題設定を導入している。",
                    intuition="サビやモチーフの再登場を思い浮かべると分かりやすい。",
                ),
                SentenceAnnotation(
                    sentence_id="sec00-02",
                    translation="構造は時間の中で立ち現れる。",
                    point="音楽の長期構造を考える必要性を示している。",
                    role="後続のモデル提案へ橋渡ししている。",
                    intuition="短い音の並びではなく、曲全体の流れを見る感覚に近い。",
                ),
            ]

            with patch("rik_ai.section_enrichment._generate_annotations", return_value=annotations):
                updated_paths = enrich_section_notes(
                    vault,
                    "2026-sample-paper",
                    section_id="abstract",
                    model="gpt-4.1-mini",
                    overwrite=False,
                    chunk_size=12,
                )

            self.assertEqual(updated_paths, [paths.sections_dir / "00-abstract.md"])
            updated_text = (paths.sections_dir / "00-abstract.md").read_text(encoding="utf-8")
            self.assertIn("音楽は反復に依存する。", updated_text)
            self.assertIn("反復が音楽構造の基礎だと述べている。", updated_text)
            self.assertIn("論文の問題設定を導入している。", updated_text)
            self.assertIn("サビやモチーフの再登場を思い浮かべると分かりやすい。", updated_text)
            self.assertNotIn("日本語訳:\n- 未記入", updated_text)

    def test_enrich_auto_extracted_section_notes_skips_manual_sections(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            extracted_specs = (
                ExtractedSectionSpec(
                    title="Abstract",
                    section_order=0,
                    section_id="abstract",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(ExtractedSubsection(heading=None, sentences=("Abstract sentence one.",)),),
                        source_sentence_count=1,
                    ),
                ),
            )

            with patch("rik_ai.service.extract_section_specs", return_value=extracted_specs):
                paths = create_workspace(
                    vault,
                    pdf,
                    title="Sample Paper",
                    authors=["Alice"],
                    year="2026",
                    url=None,
                    reason=None,
                    slug=None,
                )

            manual_path = add_section_note(
                vault,
                "2026-sample-paper",
                title="Appendix",
                section_order=6,
                section_id=None,
                subsections=["A.1 Notes"],
                source_session=None,
            )

            annotations = [
                SentenceAnnotation(
                    sentence_id="sec00-01",
                    translation="要約文の訳。",
                    point="要約文の要点。",
                    role="要約文の役割。",
                    intuition="要約文の直感。",
                ),
            ]

            with patch("rik_ai.section_enrichment._generate_annotations", return_value=annotations):
                updated_paths = enrich_auto_extracted_section_notes(
                    vault,
                    "2026-sample-paper",
                    model="gpt-4.1-mini",
                    overwrite=False,
                    chunk_size=12,
                )

            self.assertEqual(updated_paths, [paths.sections_dir / "00-abstract.md"])
            manual_text = manual_path.read_text(encoding="utf-8")
            self.assertIn("> 原文引用", manual_text)
            self.assertIn("ここに訳を書く。", manual_text)

    def test_rebuild_section_notes_from_source_replaces_existing_sections(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            initial_specs = (
                ExtractedSectionSpec(
                    title="Abstract",
                    section_order=0,
                    section_id="abstract",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(ExtractedSubsection(heading=None, sentences=("Initial abstract.",)),),
                        source_sentence_count=1,
                    ),
                ),
            )

            rebuilt_specs = (
                ExtractedSectionSpec(
                    title="Abstract",
                    section_order=0,
                    section_id="abstract",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(ExtractedSubsection(heading=None, sentences=("Rebuilt abstract.",)),),
                        source_sentence_count=1,
                    ),
                ),
                ExtractedSectionSpec(
                    title="Introduction",
                    section_order=1,
                    section_id="introduction",
                    extracted_draft=ExtractedSectionDraft(
                        subsections=(ExtractedSubsection(heading=None, sentences=("Rebuilt introduction.",)),),
                        source_sentence_count=1,
                    ),
                ),
            )

            with patch("rik_ai.service.extract_section_specs", return_value=initial_specs):
                paths = create_workspace(
                    vault,
                    pdf,
                    title="Sample Paper",
                    authors=["Alice"],
                    year="2026",
                    url=None,
                    reason=None,
                    slug=None,
                )

            old_path = paths.sections_dir / "00-abstract.md"
            self.assertTrue(old_path.exists())

            with patch("rik_ai.service.extract_section_specs", return_value=rebuilt_specs):
                created_paths = rebuild_section_notes_from_source(vault, "2026-sample-paper")

            self.assertEqual(
                created_paths,
                [
                    paths.sections_dir / "00-abstract.md",
                    paths.sections_dir / "01-introduction.md",
                ],
            )
            abstract_text = (paths.sections_dir / "00-abstract.md").read_text(encoding="utf-8")
            intro_text = (paths.sections_dir / "01-introduction.md").read_text(encoding="utf-8")
            self.assertIn("> Rebuilt abstract.", abstract_text)
            self.assertIn("> Rebuilt introduction.", intro_text)
            paper_text = paths.paper_file.read_text(encoding="utf-8")
            self.assertIn("[[papers/2026-sample-paper/sections/01-introduction|Introduction]]", paper_text)

    def test_section_note_template_includes_subsection_headings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            paths = create_workspace(
                vault,
                pdf,
                title="Sample Paper",
                authors=["Alice"],
                year="2026",
                url=None,
                reason=None,
                slug=None,
            )

            section_path = add_section_note(
                vault,
                "2026-sample-paper",
                title="Appendix",
                section_order=6,
                section_id=None,
                subsections=[
                    "A.1 補足実験",
                    "A.2 実装メモ",
                ],
                source_session="2026-04-15-02",
            )

            self.assertEqual(section_path, paths.sections_dir / "06-appendix.md")
            section_text = section_path.read_text(encoding="utf-8")
            self.assertIn("### A.1 補足実験", section_text)
            self.assertIn("### A.2 実装メモ", section_text)
            self.assertIn("#### 第1文", section_text)
            self.assertIn("sentence_id: sec06-a-1-01", section_text)
            self.assertIn("^sec06-a-1-01", section_text)
            self.assertIn("sentence_id: sec06-a-2-01", section_text)
            self.assertIn("^sec06-a-2-01", section_text)
            self.assertIn("要点:", section_text)
            self.assertIn("論文全体での役割:", section_text)
            self.assertIn("具体例・直感:", section_text)
            self.assertIn("status: draft", section_text)
            self.assertIn("coverage_status: source_unverified", section_text)
            self.assertIn("source_sentence_count: unknown", section_text)
            self.assertIn("source_session: 2026-04-15-02", section_text)
            paper_text = paths.paper_file.read_text(encoding="utf-8")
            self.assertIn("[[papers/2026-sample-paper/sections/06-appendix|Appendix]]", paper_text)

    def test_sync_section_sentence_ids_backfills_existing_notes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            paths = create_workspace(
                vault,
                pdf,
                title="Sample Paper",
                authors=["Alice"],
                year="2026",
                url=None,
                reason=None,
                slug=None,
            )

            section_path = paths.sections_dir / "03-methodology.md"
            section_path.write_text(
                "---\n"
                "paper_id: paper-2026-sample-paper\n"
                "section_id: methodology\n"
                "section_order: 3\n"
                "title: Methodology\n"
                "status: draft\n"
                "coverage_status: source_unverified\n"
                "source_sentence_count: unknown\n"
                "created: 2026-04-16\n"
                "updated: 2026-04-16\n"
                "---\n\n"
                "# Methodology\n\n"
                "## 精読\n\n"
                "### 3.1 Definition of Hierarchical Music Languages\n\n"
                "#### 第1文\n\n"
                "> sentence one\n\n"
                "日本語訳:\n"
                "訳1\n\n"
                "解説:\n"
                "解説1\n\n"
                "#### 第2文\n\n"
                "> sentence two\n\n"
                "日本語訳:\n"
                "訳2\n\n"
                "解説:\n"
                "解説2\n\n"
                "## 全体の流れ\n\n"
                "- 未記入\n",
                encoding="utf-8",
            )

            updated_paths = sync_section_sentence_ids(vault, "2026-sample-paper")
            self.assertEqual(updated_paths, [section_path])

            updated_text = section_path.read_text(encoding="utf-8")
            self.assertIn("sentence_id: sec03-3-1-01", updated_text)
            self.assertIn("^sec03-3-1-01", updated_text)
            self.assertIn("sentence_id: sec03-3-1-02", updated_text)
            self.assertIn("^sec03-3-1-02", updated_text)

    def test_check_workspace_detects_incomplete_complete_section(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            paths = create_workspace(
                vault,
                pdf,
                title="Sample Paper",
                authors=["Alice"],
                year="2026",
                url=None,
                reason=None,
                slug=None,
            )

            section_path = paths.sections_dir / "00-abstract.md"
            update_frontmatter(
                section_path,
                {
                    "status": "complete",
                    "coverage_status": "complete",
                    "source_sentence_count": "2",
                },
            )

            errors = check_workspace(vault, "2026-sample-paper")
            self.assertTrue(
                any(item.startswith("section_placeholder_remaining: sections/00-abstract.md") for item in errors)
            )
            self.assertIn("sentence_coverage_incomplete: sections/00-abstract.md:1/2", errors)

    def test_check_workspace_detects_broken_session_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            paths = create_workspace(
                vault,
                pdf,
                title="Sample Paper",
                authors=["Alice"],
                year="2026",
                url=None,
                reason=None,
                slug=None,
            )
            broken_session = paths.sessions_dir / "2026-04-15-01.md"
            broken_session.write_text(
                "---\n"
                "paper_id: paper-wrong-id\n"
                "session_id: wrong-session-id\n"
                "date: 2026-04-15\n"
                "objective: broken\n"
                "---\n\n"
                "# セッション目的\n\n"
                "broken\n",
                encoding="utf-8",
            )

            errors = check_workspace(vault, "2026-sample-paper")
            self.assertTrue(any(item.startswith("paper_id_mismatch: sessions/2026-04-15-01.md") for item in errors))
            self.assertTrue(any(item.startswith("session_id_mismatch: sessions/2026-04-15-01.md") for item in errors))
            self.assertTrue(any(item.startswith("missing_heading: sessions/2026-04-15-01.md") for item in errors))

    def test_concurrent_cli_writes_do_not_drop_questions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdf = root / "sample.pdf"
            pdf.write_bytes(b"%PDF-1.4\n%dummy\n")
            vault = root / "vault"

            create_workspace(
                vault,
                pdf,
                title="Concurrent Paper",
                authors=["Alice"],
                year="2026",
                url=None,
                reason=None,
                slug=None,
            )

            repo_root = Path(__file__).resolve().parents[1]
            env = os.environ.copy()
            env["PYTHONPATH"] = str(repo_root / "src")

            commands = [
                [
                    sys.executable,
                    "-m",
                    "rik_ai.cli",
                    "--vault",
                    str(vault),
                    "question",
                    "add",
                    "2026-concurrent-paper",
                    "question one",
                ],
                [
                    sys.executable,
                    "-m",
                    "rik_ai.cli",
                    "--vault",
                    str(vault),
                    "question",
                    "add",
                    "2026-concurrent-paper",
                    "question two",
                ],
                [
                    sys.executable,
                    "-m",
                    "rik_ai.cli",
                    "--vault",
                    str(vault),
                    "question",
                    "add",
                    "2026-concurrent-paper",
                    "question three",
                ],
            ]

            processes = [subprocess.Popen(cmd, cwd=repo_root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for cmd in commands]
            results = [process.communicate(timeout=10) for process in processes]
            for process, (_, stderr) in zip(processes, results):
                self.assertEqual(process.returncode, 0, stderr)

            questions_text = (vault / "papers" / "2026-concurrent-paper" / "questions.md").read_text(encoding="utf-8")
            self.assertIn("question one", questions_text)
            self.assertIn("question two", questions_text)
            self.assertIn("question three", questions_text)


if __name__ == "__main__":
    unittest.main()
