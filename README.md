# rik-ai

`rik-ai` は、論文読解の会話をローカル Markdown 資産へ変換するための CLI-first な MVP です。企画書にある「local knowledge layer」を、Obsidian と coding agent の間に置くことを前提にしています。

技術設計メモは [docs/technical-design.md](/Users/daisuke/MyDocuments/GitHub/rik-ai/docs/technical-design.md:1) にまとめています。

## できること

- `vault/` 配下に論文ごとのワークスペースを初期化
- `paper init` 時に PDF の top-level 見出し構成を抽出し、その構成に合わせて `sections/` を生成
- 抽出できた section では原文下書きも自動で `sections/` に反映
- `paper section enrich` で各文の日本語訳と解説を OpenAI API で生成
- `paper.md`、`summary.md`、`questions.md`、`insights.md`、`tasks.md`、`sections/` を自動生成
- `sections/` には `Abstract` から `Conclusion` までの標準 section ファイルを最初から作成
- section ノートは初期状態で `draft` として作成し、coverage 未確認であることを明示
- 各文に `sentence_id` と Obsidian block reference を付け、短い ID で参照できる
- セッションノートを `sessions/` に追記
- sub section 見出しつきの section ノートを `sections/` に追加
- 疑問、洞察、タスク、要約をコマンドで更新
- 重複追記を避けながら知識オブジェクトへ昇格
- 論文一覧インデックスを `vault/indexes/papers.md` に再生成
- 重複時は `noop:` を返し、agent から結果を判別しやすい

## セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## コマンド

### 論文ワークスペースを作る

```bash
paper init ./path/to/paper.pdf \
  --title "Attention Is All You Need" \
  --authors "Ashish Vaswani,Noam Shazeer" \
  --year 2017 \
  --url "https://arxiv.org/abs/1706.03762" \
  --reason "Transformer の原点を理解するため"

# デフォルトでは、抽出できた section について
# sentence-by-sentence の日本語訳・解説も自動で補完する

# 自動補完を止めたいとき
paper init ./path/to/paper.pdf \
  --title "Attention Is All You Need" \
  --authors "Ashish Vaswani,Noam Shazeer" \
  --year 2017 \
  --skip-section-enrich
```

### セッション記録を追加する

```bash
paper session add 2017-attention-is-all-you-need \
  --objective "導入と全体像を理解する" \
  --discussed "問題設定,アーキテクチャ概要" \
  --learned "RNN を使わない,自己注意が中心" \
  --questions "位置エンコーディングはなぜ必要か" \
  --insights "系列長が長いと計算量が効く" \
  --next-topics "Encoder block の詳細"
```

### section ノートを作る

```bash
paper section add 2017-attention-is-all-you-need \
  --title "Related Work" \
  --order 2 \
  --subsection "2.1 音楽学における音楽構造" \
  --subsection "2.2 深層音楽生成における音楽構造モデリング" \
  --subsection "2.3 全曲生成に関連する深層生成手法"

paper section sync-ids 2017-attention-is-all-you-need
```

### section ノートの訳と解説を生成する

```bash
paper section enrich 2017-attention-is-all-you-need
paper section enrich 2017-attention-is-all-you-need --section-id abstract
paper section enrich 2017-attention-is-all-you-need --model gpt-4.1-mini --chunk-size 12

# PDF の改行で develop- ment のように分割された原文だけを補正する
paper section normalize-source-hyphens 2017-attention-is-all-you-need

# PDF 抽出順を修正した後、既存の訳・解説を保って特定 section の原文を再抽出する
paper section refresh-source 2017-attention-is-all-you-need --section-id methodology

# source.pdf から sections/ を sentence-by-sentence で作り直す
paper section rebuild-from-source 2017-attention-is-all-you-need
paper section rebuild-from-source 2017-attention-is-all-you-need --skip-enrich
```

### 疑問・洞察・タスクを更新する

```bash
paper question add 2017-attention-is-all-you-need "Multi-head にする利点は何か"
paper insight add 2017-attention-is-all-you-need "実装時は mask 周りのバグに注意が必要"
paper task add 2017-attention-is-all-you-need "PyTorch で self-attention を再実装する"
```

### 要約を更新する

```bash
paper summary update 2017-attention-is-all-you-need \
  --tldr "Self-attention を中心に系列依存を扱う論文。" \
  --problem "系列モデリングを並列化しつつ性能を出すことが課題。" \
  --method "自己注意ベースの encoder-decoder を採用。" \
  --understanding "Attention を中心に系列依存を扱う設計だと理解した。"
```

### インデックス再生成と状態確認

```bash
paper index rebuild
paper status 2017-attention-is-all-you-need
paper check 2017-attention-is-all-you-need
```

## 生成される構成

```text
vault/
  papers/
    2017-attention-is-all-you-need/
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
      assets/
  indexes/
    papers.md
  concepts/
```

## 設計上の方針

- Markdown を正本にする
- append-first でセッション履歴を残す
- Obsidian で辿りやすい単純なリンク構造にする
- 人間が手編集しても復旧しやすい plain text を保つ
- 見出し単位更新と atomic write で Markdown を壊しにくくする
- `paper check` で frontmatter・見出し・基本リンクの不整合を検出する
- `paper check` は完成済み section の placeholder 残りや文数 coverage 不一致も検出する
- `paper check` はセッションノートの `paper_id` / `session_id` 整合も確認する
- 書き込み系コマンドは vault ロックで直列化し、同時更新で知識が落ちにくいようにする
