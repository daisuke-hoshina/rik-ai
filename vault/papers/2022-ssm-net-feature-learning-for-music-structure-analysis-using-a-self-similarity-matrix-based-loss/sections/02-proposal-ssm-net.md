---
paper_id: paper-2022-ssm-net-feature-learning-for-music-structure-analysis-using-a-self-similarity-matrix-based-loss
section_id: proposal-ssm-net
section_order: 2
title: Proposal: SSM-Net
status: draft
coverage_status: manual_curated
source_sentence_count: 12
created: 2026-04-19
updated: 2026-04-19
---

# Proposal: SSM-Net

## 精読

### 第1文
sentence_id: sec02-01

> Our SSM-net system is illustrated in Figure 1.

日本語訳:
提案する SSM-net システムを Figure 1 に示す。

解説:
要点:
この節は、入力表現、encoder、SSM の構成、損失関数という 4 つの要素を順に説明する導入になっている。

論文全体での役割:
方法節の入口として、全体アーキテクチャを参照させている。

具体例・直感:
1 つの beat-centered patch を encoder に通し、その埋め込み同士から曲全体の SSM を作る流れを見る図だと理解するとよい。

^sec02-01

### 第2文
sentence_id: sec02-02

> The inputs and architecture (but not the loss) of our system are inspired by McCallum's work [6] (but largely simplified).

日本語訳:
このシステムの入力とアーキテクチャは、損失関数を除いて McCallum [6] に着想を得ているが、大幅に単純化されている。

解説:
要点:
完全に新規のネットワークを作ったのではなく、既存の有力手法を簡略化した上で、損失設計を入れ替えている。

論文全体での役割:
既存法との連続性と、提案の新規性が主に loss 側にあることを同時に示している。

具体例・直感:
著者たちは「入力と encoder は妥当だったので活かし、監督のかけ方だけを task-aligned にした」と考えている。

^sec02-02

### 第3文
sentence_id: sec02-03

> Each audio track is represented as a temporal sequence of T audio features Xi which we denote as {Xi}i in {1...T} or {Xi} for short.

日本語訳:
各音楽トラックは、時間方向に並んだ $T$ 個の音響特徴 $X_i$ の系列として表され、これを ${X_i}_{i=1}^T$、あるいは単に ${X_i}$ と書く。

解説:
要点:
モデルの基本単位はフレームそのものではなく、beat に同期した局所パッチ $X_i$ である。

論文全体での役割:
この後の SSM が「各 beat-centered patch 間の類似度行列」であることの前提を置いている。

具体例・直感:
曲を beat ごとの小さな窓に切り、それぞれを埋め込みへ写像するイメージである。

^sec02-03

### 第4文
sentence_id: sec02-04

> Each patch represents 4 successive beats.

日本語訳:
各パッチは、連続する 4 beat を表現する。

解説:
要点:
1 点の入力でも 1 beat だけではなく、その前後を含む短いコンテキストを見ている。

論文全体での役割:
モデルが局所的な rhythmic / harmonic pattern を捉えられる理由を補っている。

具体例・直感:
1 小節程度の短い音型やコード変化を見て、現在位置の構造的役割を判断する設計である。

^sec02-04

### 第5文
sentence_id: sec02-05

> The inputs to our network are therefore patches Xi of CQT, each of size (72 frequencies, 4*16 sub-beats) and centered on a beat bi.

日本語訳:
したがってネットワークへの入力は CQT パッチ $X_i$ であり、そのサイズは `(72 frequencies, 4*16 sub-beats)`、中心は beat $b_i$ に置かれる。

解説:
要点:
著者らは 72 bins の CQT を使い、4 beat を 16 sub-beat ごとに細分した時間軸で表現している。

論文全体での役割:
入力テンソルの shape を具体化し、後段の 2D Conv が何を畳み込むのかを明確にしている。

具体例・直感:
周波数方向 72、時間方向 64 の画像のようなパッチを 2D Conv に入れる設計である。

^sec02-05

### 第6文
sentence_id: sec02-06

> The architecture of our encoder ftheta is illustrated in Figure 1. It comprises 3 consecutive blocks (L1, L2, L3) of a 2D convolution followed by a SELU activation, a 2D group normalization with 32 channels and a 2D max-pooling.

日本語訳:
encoder $f_\\theta$ の構成は Figure 1 に示されており、2D convolution、SELU 活性化、32 channels の 2D group normalization、2D max-pooling からなる 3 つの連続ブロック `(L1, L2, L3)` で構成される。

解説:
要点:
構成自体はかなり素直な CNN で、複雑な attention 機構などは使っていない。

論文全体での役割:
提案法の寄与が「複雑な backbone」ではなく「監督信号と学習設計」にあることを示している。

具体例・直感:
音高方向と時間方向の局所パターンを 2D Conv で圧縮しながら、最終的に 1 ベクトルへ要約する。

^sec02-06

### 第7文
sentence_id: sec02-07

> The output is then passed to a single Fully-Connected (FC) layer of 128 units with a SELU activation.

日本語訳:
その出力は、SELU 活性化付き 128 units の単一の Fully-Connected (FC) layer に送られる。

解説:
要点:
最終埋め込みは 128 次元に圧縮される。

論文全体での役割:
SSM を構成するための埋め込み次元を具体的に定めている。

具体例・直感:
CNN が抽出した局所特徴を、比較しやすい 128 次元ベクトルへまとめる段階である。

^sec02-07

### 第8文
sentence_id: sec02-08

> The output is then L2-normalized and constitutes the embedding etheta i = ftheta(Xi). For comparison the original McCallum [6] network has 1,280,768 parameters while ours has 348,400.

日本語訳:
その出力はさらに $L_2$ 正規化され、埋め込み $e_i^\\theta = f_\\theta(X_i)$ となる。比較のために述べると、元の McCallum [6] のネットワークは 1,280,768 パラメータだが、本手法は 348,400 パラメータである。

解説:
要点:
$L_2$ 正規化によって cosine similarity をそのまま距離として使いやすくしつつ、モデル規模もかなり削っている。

論文全体での役割:
計算効率の主張を定量的に支えている。

具体例・直感:
同じ系列の発想を保ちながら、かなり軽量な encoder に落としていることが分かる。

^sec02-08

### 第9文
sentence_id: sec02-09

> We then obtain the corresponding sequence of embeddings {etheta i} = ftheta({Xi}) and can easily construct an estimated SSM using a distance/similarity g function between all pairs of projections.

日本語訳:
こうして得た埋め込み系列 ${e_i^\\theta} = f_\\theta({X_i})$ から、すべてのペアのあいだの距離または類似度関数 $g$ を用いて、推定 SSM を容易に構成できる。

解説:
要点:
曲全体の SSM は、各 beat patch の埋め込み間の pairwise similarity を並べた行列として定義される。

論文全体での役割:
入力系列から最終監督対象である $\\hat{S}_{ij}^\\theta$ へどうつながるかを述べている。

具体例・直感:
時刻 $i$ と $j$ の音楽的役割が近ければ $\\hat{S}_{ij}$ を高く、違えば低くしたい。

^sec02-09

### 第10文
sentence_id: sec02-10

> g is here a simple cosine-similarity which we scale to [0, 1].

日本語訳:
ここで $g$ として用いるのは単純な cosine similarity であり、値域が `[0, 1]` になるようにスケーリングする。

解説:
要点:
埋め込みが $L_2$ 正規化されているので、cosine similarity をそのまま安定に使える。論文では $\\hat{S}_{ij}^\\theta = 1 - \\frac{1}{4}\\lVert e_i^\\theta - e_j^\\theta \\rVert_2^2$ として表している。

論文全体での役割:
推定 SSM の具体的な数式定義を与えている。

具体例・直感:
同じセクションに属する beat どうしは埋め込みが近くなり、SSM 上で明るいブロックができることを期待している。

^sec02-10

### 第11文
sentence_id: sec02-11

> It is then possible to compare the estimated SSM to a ground-truth binary SSM and formulate the objective as a set of T squared binary classifications optimized with Binary-Cross-Entropy losses. We compensate the class unbalancing by using a weighting factor lambda computed as the percentage of 1 values in Sij.

日本語訳:
こうして得た推定 SSM は ground-truth の二値 SSM と比較でき、目的関数は $T^2$ 個の二値分類を Binary-Cross-Entropy で最適化する形に書ける。さらに、$S_{ij}$ における 1 の割合から重み $\\lambda$ を計算し、クラス不均衡を補正する。

解説:
要点:
正例は「同じ構造ラベルに属する pair」、負例は「異なる構造ラベルに属する pair」である。曲全体の pair を全部見るため、かなり task-aligned な損失になっている。

論文全体での役割:
triplet loss の代わりに使う主たる学習目標を定義している。

具体例・直感:
曲内の離れた 2 点でも、同じ chorus なら正例になる。局所近傍だけでなく、曲全体の反復構造を直接使える点が強い。

^sec02-11

### 第12文
sentence_id: sec02-12

> Since the computation of the SSM is differentiable w.r.t. the embeddings, we can back-propagate the loss to the encoder parameters. We minimize the loss using MAD-GRAD with a learning rate of 5x10^-4, a weight decay of 10^-2 and early-stopping. To generate the ground-truth SSM, we rely on the homogeneity assumption and set Sij = 1 when label(seg(ti)) equals label(seg(tj)).

日本語訳:
SSM の計算は埋め込みに関して微分可能なので、損失を encoder のパラメータまで逆伝播できる。学習には MAD-GRAD を用い、learning rate は $5 \\times 10^{-4}$、weight decay は $10^{-2}$、early-stopping を使う。ground-truth SSM は homogeneity assumption に基づいて作り、$label(seg(t_i)) = label(seg(t_j))$ のとき $S_{ij} = 1$ とする。

解説:
要点:
学習は標準的な end-to-end 最適化として回せる一方、正解 SSM 側には「同じラベルなら内部は一様に似ている」とみなす近似が入っている。

論文全体での役割:
実際の学習手順と、教師信号 $S_{ij}$ の作り方をまとめて締めている。

具体例・直感:
1 つの verse 区間の中では、先頭付近の beat と末尾付近の beat も同じラベルなら一律に似ていると置く。これは簡潔だが、verse 内部の微細な違いを潰す近似でもある。

^sec02-12

## 全体の流れ

- Proposal 節では、beat-centered CQT patch を入力とする軽量 CNN encoder を定義し、その埋め込みから推定 SSM を構成して ground-truth SSM に直接一致させる BCE 学習として定式化している。
- 重要なのは、backbone よりもむしろ `SSM を直接教師にすること` と `曲全体の pairwise relationship を一度に学習すること` にある。
