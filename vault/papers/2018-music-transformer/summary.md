---
paper_id: paper-2018-music-transformer
title: Music Transformer: Generating Music with Long-Term Structure
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- 音楽生成では、モチーフ、フレーズ、セクションの再帰のような長期的構造を保つことが重要である。
- しかし、長い系列を扱うとき、通常の Transformer は絶対位置表現に寄りすぎており、音楽で重要な相対的タイミングや相対的関係を十分に扱いにくい。
- 既存の relative attention も、長い楽曲系列では中間表現のメモリ計算量が大きく、実用上の制約が大きい。

## 何が新規性か

- symbolic music に対して relative attention 付き Transformer を本格的に適用し、長期構造をもつ生成に有効であることを示した。
- Shaw らの relative attention をそのまま使うのではなく、中間メモリを $O(L^2D)$ から $O(LD)$ に減らす memory-efficient な実装を提案した。
- 相対的な時間関係に加えて、場合によってはピッチなどの関係情報も attention に組み込めることを示し、音楽に合った帰納バイアスを与えている。

## 方法の骨子

- 基本方針は language modeling で、記号的音楽を離散トークン列として表現し、自己回帰的に生成する。
- JSB Chorales では 16 分音符グリッド上の4声コラールを系列化し、Piano-e-Competition では `NOTE_ON`、`NOTE_OFF`、`TIME_SHIFT`、`VELOCITY` からなる event-based 表現を使う。
- モデル本体は Transformer decoder で、relative positional self-attention により「どれだけ離れているか」を attention 計算に反映する。
- 提案の技術的核心は、$QE_r^\top$ を直接計算してから skewing によって relative index を absolute index に並べ替える実装であり、長い系列でも relative attention を現実的に使えるようにした。
- 追加実験として、global / local attention の比較や、メロディ条件付き伴奏生成の seq2seq 設定も検証している。

### memory-efficient relative attention の補足

- 欲しい相対位置スコアは $S_{\mathrm{rel}}[i,j] = \langle q_i, e_{j-i} \rangle$ であり、行 $i$ は query 位置、列 $j$ は key 位置、$e_{j-i}$ は相対距離 $j-i$ に対応する埋め込みである。
- 従来法では、各ペア $(i,j)$ について $R[i,j,:] = e_{j-i}$ を並べた $(L, L, D)$ の巨大テンソル $R$ を明示的に作ってから $S_{\mathrm{rel}}[i,j] = \langle q_i, R[i,j,:] \rangle$ を計算するため、中間メモリが $O(L^2D)$ になる。
- 提案法では $R$ を作らず、距離ごとの埋め込み表 $E_r$ に対して $A = QE_r^\top$ を直接計算する。すると $A[i,r] = \langle q_i, e_r \rangle$ となり、必要な内積値そのものはすでに得られている。
- ただし $A$ の列は key 位置 $j$ ではなく相対距離 $r$ で並んでいるため、そのままでは通常の attention logits $QK^\top$ と足し合わせられない。
- そこで $r = j - i$ の関係に従って $A$ を skewing で並べ替え、「absolute-by-relative」の表を「absolute-by-absolute」の $S_{\mathrm{rel}}$ に変換する。
- したがって本質は、「新しい値を計算し直す」ことではなく、「$QE_r^\top$ にすでにある値を正しい $j$ の位置へ移す」ことにある。
- この工夫で削減されるのは、あくまで $R$ という余分な $L \times L \times D$ の中間表現であり、attention 行列 $S_{\mathrm{rel}}$ や $QK^\top$ 自体の二次性が完全になくなるわけではない。

## 実験・結果の要点

- JSB Chorales では、relative attention によってベースライン Transformer より NLL が大きく改善し、生成サンプルでもタイミング格子やフレージングがより自然になった。
- Piano-e-Competition では、relative global attention を備えた Transformer がベースライン Transformer や LSTM 系より良い検証 NLL を示し、論文中でも state-of-the-art と位置づけられている。
- relative attention は、訓練時より長い長さへの一般化や、与えられたモチーフを保ちながら発展させる continuation でも有効だった。
- melody-conditioned accompaniment の設定でも、Relative Transformer は Baseline Transformer より良い条件付き NLL を示した。
- 人手評価でも、relative attention を入れた Transformer は baseline Transformer より統計的に有意に良いサンプル品質を示した。

## 制約や限界

- 提案法は relative attention の中間メモリを大きく削減するが、attention 自体の二次時間・二次メモリの性質が完全になくなるわけではない。
- 表現設計はデータセット依存であり、コラールとピアノ演奏では異なる serialization / discretization を使い分けているため、表現選択の影響は大きい。
- 人手評価では relative Transformer が baseline Transformer には勝つ一方、LSTM との差は条件によっては有意でない部分もあり、知覚品質ではまだ完全に決着していない。
- 実音楽と比べると生成結果にはまだ差があり、特により長いスパンでの自然さや音楽性には改善余地が残る。

## 自分なりの理解

- この論文の本質は「Transformer を音楽に使ったこと」だけでなく、「音楽で重要な相対関係を、長い系列でも扱える形にしたこと」にある。
- 音楽では絶対位置よりも、前の音からの距離、フレーズの戻り方、周期性のような relative な情報の方が本質的であり、そこに model bias を合わせたのが強い。
- 貢献はモデル設計と実装最適化の両方にまたがっており、relative attention を理論上よいアイデアにとどめず、実際に長い系列へ適用可能にした点が重要である。
- 後続の長文生成や長系列モデリングを見るうえでも、「表現したい関係」と「計算可能な実装」を両立させる好例として読む価値が高い。
