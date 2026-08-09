# 1. 設計サマリ

- 本システムは、論文読解の会話を local-first な Markdown 資産へ変換する CLI-first の知識レイヤーとして設計する。
- 最優先する設計思想は `Markdown-first`、`append-first`、`human-editable`、`Git-friendly` の 4 点である。
- MVP では独自 UI や DB を持たず、Obsidian と coding agent の間で一貫したファイル構造と更新規約を提供する。

# 2. 前提と仮定

- 前提
  - 対話 UI は既存の LLM coding agent desktop app を使う。
  - 閲覧 UI は Obsidian を使う。
  - 正本はローカル Markdown と PDF であり、クラウドは補助に留める。
- 仮定
  - 1 論文につき 1 ディレクトリを割り当てる。
  - MVP では高度な PDF 解析は行わず、メタ情報は CLI 引数または後編集で補う。
  - 主な利用者は個人または少人数で、同時編集競合は Git ベースで吸収する。
- 妥当性
  - 企画書の制約と一致し、依存を増やさず最短で価値検証できるため。

# 3. MVP 技術方針

- 採用技術
  - 実装言語: Python
  - CLI: `argparse`
  - データ形式: Markdown + frontmatter
  - テスト: `unittest`
- Python を採用する理由
  - ローカル自動化、ファイル操作、CLI 実装が軽い。
  - coding agent からの呼び出しやスクリプト連携がしやすい。
  - 標準ライブラリだけでも MVP を成立させやすい。
- TypeScript を採用しない理由
  - Node.js 前提のセットアップが増える。
  - Markdown ファイル操作主体の MVP では、型の恩恵より運用コストが先に立ちやすい。
- 採用しないもの
  - DB 正本
  - ベクターストア
  - 独自 GUI
  - クラウド同期中心設計

# 4. 推奨アーキテクチャ

- レイヤー構成
  - CLI 層: コマンド解釈、stdout/stderr、exit code 制御
  - Application Service 層: ユースケース実行、複数ファイル更新の調停
  - Markdown IO 層: frontmatter 解析、見出し更新、atomic write
  - Template 層: 初期 Markdown の定義
  - Validation 層: 必須ファイル・frontmatter の簡易チェック
  - Domain 層: `paper_id`、日付、パス規約、業務エラー
- 現在のモジュール対応
  - [src/rik_ai/cli.py](/Users/daisuke/MyDocuments/GitHub/rik-ai/src/rik_ai/cli.py:1)
  - [src/rik_ai/service.py](/Users/daisuke/MyDocuments/GitHub/rik-ai/src/rik_ai/service.py:1)
  - [src/rik_ai/markdown_io.py](/Users/daisuke/MyDocuments/GitHub/rik-ai/src/rik_ai/markdown_io.py:1)
  - [src/rik_ai/templates.py](/Users/daisuke/MyDocuments/GitHub/rik-ai/src/rik_ai/templates.py:1)
  - [src/rik_ai/validation.py](/Users/daisuke/MyDocuments/GitHub/rik-ai/src/rik_ai/validation.py:1)
  - [src/rik_ai/domain.py](/Users/daisuke/MyDocuments/GitHub/rik-ai/src/rik_ai/domain.py:1)
- 責務分離の意図
  - CLI 変更と Markdown 更新ロジックを分離し、将来の MCP サーバー化でも再利用しやすくする。

# 5. ディレクトリ構成とファイル責務

- 推奨 repo 構成

```text
repo/
  src/rik_ai/
  tests/
  docs/
  vault/
    papers/
    indexes/
    concepts/
```

- 論文ワークスペース

```text
vault/
  papers/
    2026-attention-is-all-you-need/
      source.pdf
      paper.md
      summary.md
      sections/
        00-abstract.md
        01-introduction.md
        02-related-work.md
        03-methodology.md
        04-analysis.md
        05-experiments.md
        06-conclusion.md
      questions.md
      insights.md
      tasks.md
      sessions/
        2026-04-15-01.md
      assets/
```

- 命名規則
  - `paper-id`: `year-title-slug` を基本とする。例: `2017-attention-is-all-you-need`
  - ディレクトリ名: `paper-id` と同一
  - セッションファイル名: `YYYY-MM-DD-XX.md`
  - タイトル変更時も `paper-id` は固定し、frontmatter の `title` だけ更新する
  - PDF 差し替え時も `source.pdf` の固定パスを維持する

# 6. Markdown / frontmatter スキーマ案

- `paper.md`
  - frontmatter: `id`, `title`, `authors`, `year`, `status`, `tags`, `source_pdf`, `created`, `updated`, 任意で `url`
  - 本文: TL;DR、読む理由、現在の理解、未解決論点、関連ファイル、次アクション
- `summary.md`
  - frontmatter: `paper_id`, `title`, `created`, `updated`
  - 本文: 問題設定、新規性、方法、結果、限界、自分の理解
- `sections/*.md`
  - frontmatter: `paper_id`, `section_id`, `section_order`, `title`, `status`, `coverage_status`, `source_sentence_count`, `created`, `updated`, 任意で `source_session`
  - 本文: `## 精読`、必要に応じて `### 2.1 ...` のような sub section 見出し、文ごとの引用・日本語訳・解説、`sentence_id:`、Obsidian block reference、`## 全体の流れ`
  - 数式、テンソル shape、確率表記は Obsidian 互換の LaTeX math syntax で記述し、inline は `$...$`、独立式は `$$...$$` を使う
  - 各文の `解説` は原則として「要点」「論文全体での役割」「具体例・直感」の 3 要素を含め、1 文要約だけで終わらせない
  - `paper init` 時に `Abstract`、`Introduction`、`Related Work`、`Methodology`、`Analysis`、`Experiments`、`Conclusion` の標準ファイルを自動生成する
  - 初期生成時は `status: draft` / `coverage_status: source_unverified` とし、source に対する文単位 coverage が未確認であることを明示する
  - 文単位参照は `sec03-3-1-07` のような stable ID を使い、`sentence_id:` と `^sec03-3-1-07` の両方を埋め込む
- `questions.md`
  - frontmatter: `paper_id`, `created`, `updated`
  - 本文: `Open`、`Investigating`、`Resolved`、`Deferred`
- `insights.md`
  - frontmatter: `paper_id`, `created`, `updated`
  - 本文: 洞察を時系列で追記
- `tasks.md`
  - frontmatter: `paper_id`, `created`, `updated`
  - 本文: `Todo` と `Done`
- `sessions/*.md`
  - frontmatter: `paper_id`, `session_id`, `date`, `objective`
  - 本文: 話したこと、新しく分かったこと、新規疑問、洞察、次回の論点
- `indexes/papers.md`
  - frontmatter: `generated`
  - 本文: 論文一覧テーブル
- 意図
  - 構造は見出し単位でゆるく固定し、本文は人が自由に編集できる余地を残す。

# 7. CLI 仕様案

- コマンド一覧
  - `paper init <pdf-path>`
  - `paper section add <paper-id>`
  - `paper section sync-ids <paper-id>`
  - `paper session add <paper-id>`
  - `paper question add <paper-id> <body>`
  - `paper insight add <paper-id> <body>`
  - `paper task add <paper-id> <body>`
  - `paper summary update <paper-id>`
  - `paper index rebuild`
  - `paper status <paper-id>`
  - `paper check <paper-id>`
- 引数 / オプション
  - 共通: `--vault <path>`
  - `init`: `--title`, `--authors`, `--year`, `--url`, `--reason`, `--slug`
  - `section add`: `--title`, `--order`, `--section-id`, `--subsection`, `--source-session`
  - `section sync-ids`: `paper-id` の全 section に sentence ID と block reference を backfill する
  - `session add`: `--objective`, `--discussed`, `--learned`, `--questions`, `--insights`, `--next-topics`
  - `question add`: `--status`
  - `task add`: `--done`
  - `summary update`: `--problem`, `--novelty`, `--method`, `--results`, `--limitations`, `--understanding`
- stdout / stderr / exit code
  - 成功時は stdout に `created:` または `updated:` を出す
  - 実際に変更がなかった場合は stdout に `noop:` を出す
  - 業務エラーは stderr に `error:` を出し `exit code 2`
  - `check` で不整合があれば stderr に列挙し `exit code 1`
- 例

```bash
paper init ./papers/attention.pdf --title "Attention Is All You Need" --year 2017
paper section add 2017-attention-is-all-you-need --title "Related Work" --order 2 --subsection "2.1 音楽学における音楽構造"
paper session add 2017-attention-is-all-you-need --objective "導入を理解する"
paper check 2017-attention-is-all-you-need
```

# 8. 更新アルゴリズム案

- `session add`
  1. 対象ワークスペースを検証する
  2. `sessions/YYYY-MM-DD-XX.md` を append-first で新規作成する
  3. セッションから抽出した疑問を `questions.md` に昇格する
  4. 洞察を `insights.md` に昇格する
  5. 次回の論点を `tasks.md` に昇格する
  6. `paper.md` のハブ情報と `indexes/papers.md` を同期する
- `summary update`
  1. 指定セクションだけを書き換える
  2. `summary.md` と `paper.md` の `updated` を更新する
  3. `understanding` 指定時は `paper.md` の現在理解にも反映する
- 重複の扱い
  - 疑問、洞察、タスクは追記前に正規化比較し、同一内容の二重登録を避ける
- 安全な書き込み
  - すべて一時ファイル経由の atomic write とする
  - frontmatter と本文の責務を分け、見出し単位で更新する
  - `paper check` で frontmatter 必須キー、必須見出し、基本リンク、セッションの `paper_id` / `session_id` を検証する
  - section が `status: complete` の場合は placeholder 残り、文見出し番号の欠番、`source_sentence_count` との不一致を検出する
  - 書き込み系 CLI は vault 単位のロックで直列化し、複数 agent / 複数プロセスからの同時更新で変更が落ちるのを防ぐ
- 失敗時
  - 書き込み前バリデーションに失敗したら中断する
  - 途中失敗でも temp file 置換前なら既存ファイルは壊さない

# 9. テスト方針

- 単体テスト
  - `paper-id` 生成
  - frontmatter 解析 / 描画
  - 見出し単位の追記 / 置換
  - validation
- 結合テスト
  - `init -> session add -> summary update -> status -> check`
  - 生成される Markdown と index の整合
- スナップショットテスト
  - Markdown テンプレートには有効
  - ただし日付のような可変値は固定注入して比較する
- Git diff 観点
  - 見出し単位更新で差分が最小になることを重視する

# 10. リスクと対策

- 破壊的更新
  - atomic write と見出し単位更新で抑える
- ファイル散逸
  - `paper-id` と固定パス規約で抑える
- スキーマ逸脱
  - `paper check` と `status` の validation 表示で早期検出する
- 人手編集との競合
  - append-first を優先し、全面再生成を避ける
- 重複知識
  - MVP では手動レビュー前提とし、自動 dedupe は将来拡張へ回す
