---
paper_id: paper-2025-segment-factorized-full-song-generation-on-symbolic-piano-music
title: Segment-Factorized Full-Song Generation on Symbolic Piano Music
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- symbolic piano music の full-song 生成では、長い系列を効率よく生成しながら、曲全体の構造的一貫性や主題のまとまりを保つことが難しい。
- 既存の `WholeSong` は全曲構造を扱える一方、diffusion に基づくため segment ごとの生成コストが高く、対話的な利用には遅い。
- また、人間の作曲のように「必要な文脈だけを選んで参照しながら、任意の順序で曲を埋めていく」生成の仕方をどうモデル化するかが課題になっている。
- さらに、section-level の対応が取れても、曲全体として自然な展開感や phrase-level transition を保つことは別の難しさとして残る。

## 何が新規性か

- 楽曲全体を structure で定義された segment に分解し、segment 単位で全曲生成を因子分解する `Segmented Full-Song Model (SFS)` を提案している。
- すべての過去トークンを見る代わりに、`Left` `Right` `Seed` `Ref` という 4 種類の重要文脈だけを token-level で参照し、さらに既生成 segment 全体は global vision module で圧縮して与える点が新しい。
- 生成順を時系列固定にせず、ユーザが与えた構造や seed に基づいて任意順序で segment を生成できるため、人間の作曲フローに近い。
- モデルを web interface に載せ、piano-roll 上で人間とAIが反復的に共作できる体験まで含めて示している。
- `WholeSong` のような構造志向の先行法を踏まえつつ、文脈を一様な conditioning space に押し込まず、役割別の参照文脈として明示化した点が本質的な改良だと読める。

## 方法の骨子

- 入力として、各 segment の開始小節・終了小節・ラベルからなる楽曲構造を与える。推論時には、必要に応じて短い seed segment も与えられる。
- 構造は `(start, end, label)` の明示変数として保持され、生成順は曲中順ではなく任意順に並べ替えて扱われる。
- 各 target segment は、最寄りの左隣 `Left`、右隣 `Right`、曲の主題を担う `Seed`、同ラベルの参照 segment `Ref`、そして既生成 segment 全体の要約を条件として autoregressive に生成される。
- 音楽表現には 1/8 beat 解像度の frame-based tokenization を使い、各 note token を `pitch` `velocity` `duration` の 3 要素に分けて扱う。
- アーキテクチャは 2 要素からなり、既生成部分を bar-level embedding に圧縮する global vision encoder `G` と、そこに context を組み合わせて次 segment を出力する Transformer generator `P` を用いる。
- 学習では segment 順序の全 permutation を使うため、推論時にはユーザ指定の任意順序で segment を埋められる。

## 実験・結果の要点

- 学習データは社内収集の pop piano performance で、訓練 32,090 曲、評価 3,615 曲を用いている。
- 比較対象は、構造条件なしの flat Transformer と、先行法 `WholeSong` である。
- 客観評価では 45 曲を対象に `Structureness Indicator (SI)` を短・中・長距離で測定し、SFS は short / mid では僅差だが、特に long-range SI で `WholeSong` をやや上回った。
- 主観評価では 16 サンプル、44 人の参加者による評価を行い、SFS は `WholeSong` よりも seed への追従性と全体品質で高いスコアを示した。
- 推論速度は `2.03 beat/sec` で、`WholeSong` の `0.197 beat/sec` に対して約 10 倍高速であり、リアルタイム生成や streaming 出力が可能だと述べている。
- 一方で `Overall quality` だけを見ると flat model の方が高く、著者はその理由を forward generation による局所的な fluency に求めている。

## 制約や限界

- 実データと比べるとまだ大きな品質差があり、full-song generation 自体には改善余地が大きい。
- 生成された各 segment は主題的には整合していても、phrase 間の滑らかな遷移や、intro から chorus へ向かうような全体的な盛り上がりは弱い場合がある。
- 著者自身も、segment 間の接続だけでなく、曲全体で各 phrase をどう発展させるかを導く higher-level planning mechanism が今後必要だとしている。
- また、この枠組みはユーザまたは前処理から与えられる楽曲構造に依存する。
- 付録の segmentation algorithm にも限界があり、verse / chorus のような semantic label は付かず、連続して繰り返される同一 segment を別個には識別できない。
- したがって、`segment-level に正しい` ことと `音楽として自然に展開する` ことは別であり、ここが今後の主要なボトルネックとして残っている。

## 自分なりの理解

- この論文の核は、「全履歴をそのまま見る長系列モデル」でも「重い階層 diffusion」でもなく、構造に基づいて本当に必要な文脈だけを選び出すことにある。
- `Left` `Right` `Seed` `Ref` の設計は、人間が作曲時に局所遷移、主題、反復対応を見ながら書く感覚をかなり素直にモデル化している。
- つまり SFS は、Transformer の速度と扱いやすさを保ちつつ、segment-level memory を明示的に持ち込むことで whole-song coherence を確保しようとする実践的な設計だと理解した。
- ただし、この論文の主眼は `構造条件付き生成の方法` にあり、`その構造制御が本当に効いているかをどう厳密に検証するか` までは深く踏み込んでいない。
- 研究上の観点では、`WholeSong` を構造条件付き full-song generation の中核先行法と見なし、SFS はそれを `役割別文脈設計` と `高速化` の方向に拡張した発展形として読むのが自然である。
- その上で、SFS 自身が higher-level planning の必要性を認めている点は、section-level plan の controllability と、そのさらに上の planning を切り分けて考えるうえで重要だと感じた。
