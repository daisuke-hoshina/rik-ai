---
paper_id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
section_id: evaluation
section_order: 3
title: Evaluation
status: draft
coverage_status: manual_outline
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Evaluation

## 精読

### 3.1 Datasets

- 訓練は Harmonix `693` 曲と Isophonics `298` 曲。
- 評価は RWC-Pop-AIST `100` 曲と、SALAMI の `SA-Pop`、`SA-IA`、`SA-Two` 各 subset を使う。
- SALAMI では annotation `An1 / An2` と `Upper / Lower` の両レベルを使っている。
- 著者は、training set の典型的 segment duration は SALAMI の Upper annotation に近いと解釈している。

### 3.2 Segment detection from novelty score

- 推定 novelty score から boundary を出すときは、peak-to-mean ratio に基づく post-processing を使う。
- 平均窓は `20` 秒、threshold は `\tau = 1.35`、最小 inter-distance は `7` 秒。
- つまり network が直接 boundary list を吐くのではなく、continuous novelty curve を出し、最後に peak picking する構成。

### 3.3 Performance metrics

- 指標は Hit-Rate に基づく `HR3F` と `HR0.5F`。
- `mir_eval.segment.detection` を使い、track の start/end annotation は無視する `Trim=True` 設定。
- 著者は trimming を外すと RWC-Pop の平均値が `.713` から `.743` へ上がると述べており、評価設定の影響を明示している。

### 3.4 Comparison with previous works

- 比較対象は Grill and Schlüter、McCallum、Salamon、Wang、Buisson。
- ただし著者は、各先行研究で test-set 構成や annotation level が必ずしも一致しない点を丁寧に確認している。
- とくに SA-IA や SA-Two では、annotation 数や Upper/Lower の扱いが完全一致していないため、表の数値比較は directionally に読む必要がある。

### 3.5 Results and discussions

- RWC-Pop-AIST では `HR3F = .713` で、Grill and Schlüter の `.715` にほぼ並ぶ。
- 一方で `HR0.5F = .399` は既存法より低く、これは `0.5` 秒 hop の入力設計が境界時刻の精密推定を難しくしているためだと説明している。
- SA-Pop Upper では `HR3F = .631 / .624` で Wang 2021 の `.623` をわずかに上回る。
- SA-IA は Upper で `.520 / .511`、Lower で `.547 / .612`。条件差はあるが McCallum 2019 と competitive。
- SA-Two は Upper で `.521 / .530`、Lower で `.589 / .589` と、既存最良には届かない。
- SALAMI の Lower annotation で相対的に高いのは少し意外で、kernel size と segment duration の関係が影響している可能性が示唆されている。

### 3.6 Ablation study

- Transformer 層数 `N` の ablation では、全 test-set で `N > 0` が有効。RWC-Pop-AIST は `N = 3`、SALAMI 系は `N = 1` が最良。
- `\alpha` の ablation では joint optimization が決定的で、RWC-Pop-AIST の `HR3F` は `\alpha=0.5` で `.713`、`SSM-loss` のみ `\alpha=1` で `.154`、`novelty-loss` のみ `\alpha=0` で `.007`。
- kernel `K_\theta` の ablation では、固定 checkerboard より trainable kernel の方が明確に良い。RWC-Pop では random init と checkerboard init がほぼ同等、SALAMI 系では checkerboard init が有利。

### 3.7 Examples and reproducibility

- Figure 2 では learned kernel を可視化し、中央 kernel は classical checkerboard に近いが、他の kernel は異なる尺度や遷移パターンを捉えていると解釈している。
- Figure 3 では trained / untrained の `SSM` と novelty を比較し、両 loss を学習したときの改善を視覚的に示している。
- 再現用コードと dataset 情報は `https://github.com/geoffroypeeters/ssmnet_ISMIR2023` で公開。

## 全体の流れ

- Evaluation では dataset 条件、boundary の取り出し方、指標、先行研究比較、結果解釈、ablation、可視化例の順で進む。
- 特にこの section の読みどころは、単なる表の比較ではなく、`test-set のずれ` と `HR3F / HR0.5F のトレードオフ` を著者自身が丁寧に解釈している点。
