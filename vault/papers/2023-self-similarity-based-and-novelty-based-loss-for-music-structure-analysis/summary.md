---
paper_id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
title: Self-Similarity-Based and Novelty-based Loss for Music Structure Analysis
created: 2026-04-19
updated: 2026-04-19
---

# 論文要約

## 何の問題を扱っているか

- 音楽構造解析 `Music Structure Analysis (MSA)` のうち、主に audio からの segment boundary detection を扱う。
- 曲を複数のセグメントへ分けるとき、従来は `novelty`、`homogeneity`、`repetition` といった仮定に基づいて `SSM` や checkerboard novelty kernel を設計していたが、その各要素を教師あり学習へどう落とすかが課題。
- 特に「どの特徴が構造を表すかは曲ごとに違う」という点から、曲固有の文脈に応じた特徴学習も問題設定に含めている。

## 何が新規性か

- この論文の工夫は大きく 2 本柱で、1 つは `SSM-loss` と `novelty-loss` による task-aligned な学習、もう 1 つは Self-Attention を使った `relative feature learning` である。
- 推定 embedding から得られる `SSM` を、注釈由来の ground-truth `SSM` に直接合わせる `SSM-loss` を導入している。
- 推定 `SSM` に対して main diagonal 上で学習可能 kernel を畳み込み、得られる novelty score を ground-truth novelty score に一致させる `novelty-loss` を導入している。
- `SSM-loss` と `novelty-loss` を別々に使うのではなく、$L_\theta = \alpha L_\theta^{SSM} + (1-\alpha)L_\theta^{nov}$ として joint optimization している。
- `MSA` の特徴は曲依存であるという立場から、Self-Attention により `relative-to-a-track` な特徴学習を行う点を明示的に打ち出している。
- これは単なる encoder 強化ではなく、「同じ局所パッチでも、その曲の中で前後とどう関係するかで構造上の意味が変わる」という task-specific な仮説をモデルに入れている、という点で方法上の工夫になっている。

## 方法の骨子

- 入力は Log-Mel spectrogram から切り出した 4 秒長の patch `{X_i}` で、hop は 0.5 秒。
- 各 patch を 5 段の CNN と `N` 個の Transformer Encoder block に通し、`128` 次元の `L2` 正規化 embedding $e_i^\theta$ を得る。
- 推定自己類似行列は

$$
\hat S_{ij}^\theta = 1 - \frac{1}{4}\lVert e_i^\theta - e_j^\theta \rVert_2^2 \in [0,1]
$$

  として構築する。
- `SSM-loss` は、注釈セグメントから作る binary ground-truth `S_{ij}` に対する重み付き BCE。正例が少ないので、正例比率から求める $\lambda$ で class imbalance を補正している。
- `novelty-loss` は、推定 `SSM` に対し $41 \times 41$ の learned kernel $K_\theta$ を main diagonal に沿って適用し、得られた novelty score $\hat n_i^\theta$ を境界時刻から作る ground-truth novelty $n_i$ に合わせる BCE。
- Transformer Self-Attention は「同じ patch でも周辺文脈が違えば、構造を示す手掛かりも変わる」という仮定のために使われる。
- モデルは `N=0` から `N=3` までで約 `268K` から `567K` パラメータと比較的軽量。

## 実験・結果の要点

- 訓練には Harmonix の 693 曲と Isophonics の 298 曲を使い、評価は RWC-Pop-AIST と SALAMI の `SA-Pop`、`SA-IA`、`SA-Two` 各 subset で行う。
- 主要指標は boundary detection の `HR3F` と `HR0.5F`。
- 最良設定では RWC-Pop-AIST で `HR3F = .713` を達成し、Grill and Schlüter の `.715` とほぼ同等。
- SA-Pop の Upper annotation では `HR3F = .631 / .624` で Wang らの `.623` をわずかに上回る。
- SA-IA では Upper で `.520 / .511`、Lower で `.547 / .612`。McCallum らとの厳密比較は dataset 条件差があるが、少なくとも competitive。
- SA-Two では Upper で `.521 / .530`、Lower で `.589 / .589` と、Wang / Salamon / Buisson / Grill には及ばない。
- ablation では $\alpha=0.5$ の joint optimization が圧倒的に有効で、RWC-Pop-AIST の `HR3F` は $\alpha=0.5$ で `.713`、`SSM-loss` のみ $\alpha=1$ で `.154`、`novelty-loss` のみ $\alpha=0$ で `.007`。
- kernel $K_\theta$ を固定 checkerboard のままにするより、学習させた方が一貫して良い。

## 制約や限界

- 入力 hop が 0.5 秒と粗いため、境界位置の高精度推定には弱く、`HR0.5F` が低い。
- ground-truth `SSM` は同一ラベルなら `1`、それ以外は `0` の binary 扱いなので、verse A / verse B のような「近いが同一ではない」関係を表せない。
- 評価は主に boundary detection であり、segment labeling は `SSM` の見やすさから可能性を示すに留まる。
- SALAMI は訓練にも validation にも使っていないため、ある subset では既存法に届かない。

## 自分なりの理解

- この論文の核は、「MSA に効く表現を generic に学ぶ」のではなく、「最終的に欲しい中間構造 `SSM` と novelty をそのまま教師信号にする」ことにある。
- つまり end-to-end ではあるが、真っ黒なブラックボックスではなく、古典的な `SSM -> novelty` pipeline の意味論を保ったまま学習可能化している。
- もう 1 つの核は `relative feature learning` で、Self-Attention の役割も一般的な性能改善ではなく、「どの音響特徴が構造差として効くかは曲によって違う」という task-specific な仮説に結びついている。
- なのでこの論文は、「SSM / novelty を直接教師にする工夫」と「曲相対の表現を作る工夫」の両方で成り立っている、と捉えるのが自然。
