---
paper_id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
section_id: introduction
section_order: 1
title: Introduction
status: draft
coverage_status: manual_outline
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Introduction

## 精読

### 問題設定

- 著者は `MSA` を、`segment boundary estimation` と `segment labeling` を含むタスクとして定義し、本論文では audio ベースの解析を扱う。
- `MSA` は MIR の初期からある古典的課題だが、音楽構造そのものの定義が多面的・階層的・部分的に主観的であるため、いまでも難しい。
- 難しさの本質は、「何をもって同じ構造とみなすか」が一意ではなく、annotation も評価軸も揺れやすい点にある。

### 主要仮定

- 境界検出やラベリングの背後には `novelty`、`homogeneity`、`repetition` の三つの仮定があり、さらに文献 [15] では `regularity` も加えられている。
- 直感的には、「大きな変化があるところで区切れそう」「同一区間内は似ていそう」「離れた場所でも同じセクションは繰り返されそう」という前提である。
- この論文は、これらの仮定を hand-crafted pipeline として使うのではなく、教師あり loss の形に埋め込む方向へ進めている。

### 関連研究の整理

- 著者は過去研究を三期に分ける。`HC features + HC detector`、`HC features + DL detector`、`DL features + HC detector` である。
- Foote 型 novelty kernel や SSM に基づく古典法、CNN による boundary detection、Triplet Loss で特徴を学ぶ McCallum 2019、supervised metric learning の Wang 2021、階層表現の Buisson 2022、pretrained encoder 再利用の Salamon 2021 が主要比較対象として整理される。
- 本論文の位置づけは `DL detection system applied to DL audio features` であり、ただし Triplet Loss ではなく `SSM` と novelty を直接監督する点が差分。

### この論文の立ち位置

- 提案は二段構えで、まず embedding から推定 `SSM` を作って ground-truth `SSM` に合わせ、次にその推定 `SSM` から novelty score を出して boundary supervision をかける。
- ここでいう新規性は、MSA に意味のある中間表現をそのまま学習目標にしていることと、Self-Attention による `relative feature learning` を入れていること。
- `1.2 Proposal and paper organization` では、Section 2 で入力・二つの loss・relative feature learning・network architecture・training を説明し、Section 3 で大規模評価を行うと予告している。

## 全体の流れ

- Introduction ではまず `MSA` の難しさを述べ、その難しさが annotation と feature design に直結していることを説明する。
- 次に既存研究を taxonomy で整理し、本論文が `DL features + DL detector` へ移るための設計として読めるように位置づけている。
