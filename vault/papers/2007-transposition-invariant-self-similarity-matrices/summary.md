---
paper_id: paper-2007-transposition-invariant-self-similarity-matrices
title: Transposition-Invariant Self-Similarity Matrices
created: 2026-04-19
updated: 2026-04-19
---

# 論文要約

## 何の問題を扱っているか

- 音楽音響の反復構造を可視化・抽出するために使われる self-similarity matrix は、同じメロディやセクションが別の調に移調されて再現される場合、その対応をうまく捉えにくい。
- 特にクラシック音楽のように、再現部で主題が別のキーに移るケースでは、通常の self-similarity matrix だけでは「同じ構造だが調が違う」反復を見落としやすい。
- 本論文は、この「移調をまたいだ反復構造」を音響特徴から検出し、後段の audio structure analysis に使える形で表現することを目的にしている。

## 何が新規性か

- 12 種類の半音移調を別々に扱うのではなく、すべての移調を 1 つの self-similarity matrix の中に統合した `transposition-invariant self-similarity matrix` を導入した点が中心的な新規性。
- どの位置同士が「何半音ずれた関係で最も似ているか」を記録する `transposition index matrix` も併せて導入し、似ているだけでなく harmonic relation まで保持できるようにした。
- これにより、従来のように各移調ごとに別々に path extraction と clustering をしてから後で統合するのではなく、1 回の統合的な処理で構造解析を進められるようにしている。

## 方法の骨子

- 音声を 12 次元の chroma feature 列 $V=(v_1, \dots, v_N)$ に変換し、局所コスト $c(v,w)=1-\langle v,w\rangle$ に基づいて通常の self-similarity matrix $S$ を作る。
- chroma vector の cyclic shift が「半音単位の移調」に対応することを使い、各移調量 $i$ に対して $\sigma^i(S)$ を定義する。
- 各座標 $(n,m)$ について 12 通りの移調版のコストの最小値を取ることで、移調不変な self-similarity matrix $\sigma_{\min}(S)$ を構成する。
- あわせて、その最小値を与えた移調量を `transposition index matrix` $I$ に保存し、「似ている」だけでなく「何半音ずれているか」も追跡する。
- audio structure analysis では、$\sigma_{\min}(S)$ から off-diagonal path を取り出し、それらの類似区間ペアを clustering して、相互に似ているセグメント群へまとめる。

## 実験・結果の要点

- Beethoven のピアノソナタ “Tempest” の例では、通常の self-similarity matrix では見えにくかった、再現部で移調されて現れる second theme の対応関係を検出できた。
- Zager & Evans の “In the Year 2525” の例では、8 回繰り返される chorus のうち、移調された反復も含めて 1 つのまとまりとして捉えられることを示した。
- 著者らは、この統合的な扱いにより、全体アルゴリズムの効率が上がるだけでなく、similarity group を作る clustering も安定化すると述べている。
- 定量的な大規模ベンチマークを示す論文というより、可視化例と構造抽出例を通じて「移調を吸収した表現が実際に有効である」ことを示す論文である。

## 制約や限界

- 実験は主に具体例ベースのデモンストレーションで、近年のベンチマーク的な定量比較ほど厳密な評価設定ではない。
- 扱っている不変性は主に半音単位の移調であり、著者自身も major/minor の切り替わりのような、より一般的な modulation への拡張は未解決課題だとしている。
- 手法の有効性は chroma feature、コスト設計、path extraction、clustering に依存しており、これらの前処理や後処理が不安定だと最終結果も影響を受ける。

## 自分なりの理解

- 通常の self-similarity matrix は「同じ和声進行が同じキーで出てくる」場合には強いが、「同じ役割のセクションが別キーで再登場する」場合には弱い。本論文はこの弱点を、chroma の cyclic shift を使って正面から解決している。
- 直感的には、「12 個の移調版 similarity matrix を別々に眺める」のではなく、「各点でいちばん合う移調を自動で選んだ 1 枚の地図」を作っていると理解すると分かりやすい。
- そのため、この論文の貢献は単なる可視化の工夫ではなく、後段の structure analysis が扱いやすい中間表現を設計した点にある。
