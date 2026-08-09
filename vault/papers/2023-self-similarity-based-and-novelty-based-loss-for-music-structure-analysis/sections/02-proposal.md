---
paper_id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
section_id: proposal
section_order: 2
title: Proposal
status: draft
coverage_status: manual_outline
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Proposal

## 精読

では、**Section 2 Proposal** を、式は PDF に合わせて整えながら、一文ずつ丁寧に見ていきます。
この節の全体像は、

**入力パッチ $(X_i)$ → エンコーダ $f^\theta$ → 埋め込み $e_i^\theta$ → 推定 SSM $\hat S_{ij}^\theta$ → learned kernel $K^\theta$ → 推定 novelty $\hat n_i^\theta$ → 2つの loss を同時最適化**

です。図1もまさにこの流れを示しています。

### 2.1 Input data $(\{X_i\})$

> The inputs $(X_i)$ to our system are simple patches of Log-Mel-Spectrogram.

**日本語訳**
このシステムへの入力 $(X_i)$ は、Log-Mel-Spectrogram の単純なパッチです。

**解説**
ここでの $X_i$ は、曲全体をいきなり丸ごと入れるのではなく、**短い時間幅ごとに切り出した局所パッチ**です。
しかも入力特徴は複雑な hand-crafted 特徴ではなく、比較的標準的な **Log-Mel-Spectrogram** です。

つまり著者はまず、「入力特徴はなるべく素直にして、その上でモデル自身に構造に効く表現を学ばせよう」としています。

> We didn’t consider beat-synchronous features as in [25] given the non-reliability of beat estimation outside popular music.

**日本語訳**
[25] のような beat-synchronous 特徴は使いませんでした。というのも、ポピュラー音楽以外ではビート推定の信頼性が十分でないからです。

**解説**
**beat-synchronous** とは、「拍に合わせて時間軸を切る」やり方です。
これはポップスのように拍が安定した音楽では便利ですが、テンポ揺れや曖昧な拍を含む楽曲では誤差が入りやすいです。

著者はここで、MSA をより広く適用したいので、**ビート推定に依存しない時間ベースの入力**を選んでいます。
これはかなり実務的な判断です。

> Using librosa [34], we first computed Mel-spectrogram with 80 mel-bands, using a 92ms window length and 23ms hop size.

**日本語訳**
librosa [34] を用いて、まず 80 個の mel band を持つ Mel-spectrogram を計算しました。窓長は 92ms、ホップサイズは 23ms です。

**解説**
ここでは最初の時間周波数表現の作り方を説明しています。

- 周波数方向: 80 mel-band
- 短時間窓: 92ms
- フレーム間隔: 23ms

です。
23ms hop なので、元の Mel-spectrogram はかなり細かい時間分解能で計算されています。

> Those are then converted to log-amplitude using $\log(1 + 100 \cdot \mathrm{mel})$.

**日本語訳**
その後、それらを $\log(1 + 100 \cdot \mathrm{mel})$ を用いて対数振幅に変換します。

**解説**
これはダイナミックレンジ圧縮です。
スペクトログラムの値はそのままだと振幅差が大きすぎるので、log を取ることで扱いやすくしています。

$+1$ はゼロ対策、$100$ はスケーリングです。
要するに、**大きすぎる値を圧縮しつつ、小さい値もある程度見えるようにする**処理です。

> We then aggregate them (mean operator) over time to lead to a 0.1s hop size.

**日本語訳**
次に、それらを時間方向に平均化して、最終的に 0.1 秒のホップサイズになるように集約します。

**解説**
もともとの hop は 23ms でしたが、そのままだと時間方向に細かすぎて SSM が巨大になります。
そこで平均を取って、**0.1秒ごとのフレーム列**に粗くしています。

MSA では、音楽構造は数秒から十数秒単位で現れることが多いので、ここで少し粗くするのは自然です。

> The final $(X_i)$ are then patches of 40 successive frames (corresponding to 4s.) with a hop size of 5 frames (corresponding to 0.5s.).

**日本語訳**
最終的な $(X_i)$ は、40 フレーム連続分、つまり 4 秒に相当するパッチであり、5 フレーム、つまり 0.5 秒ごとにずらして切り出されます。

**解説**
ここが入力設計の核心です。

- 1フレーム = 0.1秒
- 40フレーム = 4秒
- 5フレーム hop = 0.5秒

つまり、**4秒幅の窓を 0.5 秒刻みでスライド**させて入力列を作っています。
各 $X_i$ は 4 秒ぶんの文脈を含んでいるので、1時刻1フレームよりも**局所的なパターン**を表しやすいです。

脚注 5 でも、著者は「homogeneity は frame level より pattern level にあると考える」と言っています。
つまり、「同じセクションらしさ」は瞬間値ではなく、**数秒単位のまとまり**として見たほうが捉えやすい、という考えです。

### 2.2 SSM-loss

> Given a sequence of inputs $(\{X_i\}_{i \in \{1,\dots,T\}})$, we apply the same encoder $f^\theta$ individually to each $X_i$ to obtain the corresponding sequence of embeddings $(\{e_i^\theta\}_{i \in \{1,\dots,T\}})$.

**日本語訳**
入力列 $(\{X_i\}_{i \in \{1,\dots,T\}})$ が与えられたとき、各 $X_i$ に同じエンコーダ $f^\theta$ を個別に適用して、対応する埋め込み列 $(\{e_i^\theta\}_{i \in \{1,\dots,T\}})$ を得ます。

**解説**
各 4 秒パッチ $X_i$ を、同じネットワーク $f^\theta$ で 128 次元程度のベクトルに変換する、ということです。
これで曲全体は、**時間ごとの埋め込み列**になります。

ここで重要なのは、すべての時刻に**同じ encoder を共有**していることです。
これにより、異なる時刻どうしの表現を比較できるようになります。

> Those are then L2-normalized.

**日本語訳**
それらはその後、L2 正規化されます。

**解説**
各埋め込みベクトルの長さを 1 にそろえる処理です。
こうすると、ベクトルの大きさではなく**向き**で類似性を比べやすくなります。

後で cosine 類似度系の式を使うためにも、この正規化は重要です。

> We can then easily construct an estimated SSM, $\hat S_{ij}^\theta$, using a distance/similarity/divergence $g$ between all pairs of projections:

**日本語訳**
すると、すべての埋め込みペア間の距離・類似度・ダイバージェンス $g$ を用いて、推定 SSM $\hat S_{ij}^\theta$ を簡単に構成できます。

**解説**
ここで SSM は、時刻 $i$ と時刻 $j$ の内容がどれだけ似ているかを並べた行列です。
つまり埋め込みが得られたら、**全時刻ペア比較**で SSM を作れます。

その一般形が次の式(1)です。

$$
\hat S_{ij}^{\theta}
=
g\left(e_i^\theta=f^\theta(X_i),\, e_j^\theta=f^\theta(X_j)\right),
\quad \forall i,j
\tag{1}
$$

> We use here a “scaled” cosine-similarity for $g$ which, because the embeddings are L2-normalized, reduces to

**日本語訳**
ここでは $g$ として「スケーリングされた cosine 類似度」を用いており、埋め込みが L2 正規化されているため、次の形に簡約されます。

$$
\hat S_{ij}^{\theta}
=
1 - \frac{1}{4}\lVert e_i^\theta - e_j^\theta \rVert_2^2
\in [0,1]
\tag{2}
$$

**解説**
この式は一見ユークリッド距離に見えますが、本質的には **cosine similarity を $[0,1]$ にスケールしたもの**です。

L2 正規化されたベクトル $a,b$ に対しては、

$$
\lVert a-b \rVert_2^2 = 2 - 2\cos(a,b)
$$

なので、

$$
1 - \frac{1}{4}\lVert a-b \rVert_2^2
=
\frac{1}{2} + \frac{1}{2}\cos(a,b)
$$

になります。
つまり、普通の cosine が $[-1,1]$ を取るのに対し、この式はそれを **$[0,1]$** に写しているだけです。

- 似ていれば 1 に近い
- 異なれば 0 に近い

という、SSM として扱いやすい形にしているわけです。

> It is then possible to compare $\hat S_{ij}^\theta$ to a ground-truth binary SSM, $S_{ij}$, derived from annotations.

**日本語訳**
これにより、推定された $\hat S_{ij}^\theta$ を、アノテーションから作られた ground-truth の二値 SSM $S_{ij}$ と比較できます。

**解説**
つまり、人手アノテーションから

- 同じセグメントラベルなら 1
- 違うラベルなら 0

という正解 SSM を作り、それに近づくように学習するわけです。

ここで面白いのは、**直接 boundary を当てる前に、まず SSM 自体を正しく作らせる**ことです。
これは「構造が見える表現」を学習させる段階だと言えます。

> We consider this as a multi-class (a set of $T^2$ binary classifications) problem and hence minimize the sum of Binary-Cross-Entropy (BCE) losses.

**日本語訳**
私たちはこれを多クラス問題、より正確には $T^2$ 個の二値分類の集合として捉え、そのため Binary Cross Entropy（BCE）損失の総和を最小化します。

**解説**
ここは少し言い方が紛らわしいですが、実際にやっているのは
**すべての $(i,j)$ ペアについて 0/1 を当てる問題**です。

つまり 1 個の大きな分類というより、

- $(1,1)$ は同類か
- $(1,2)$ は同類か
- $(1,3)$ は同類か
- …

という **ペアごとの二値分類**を全部まとめて最適化しています。

> However, given the unbalancing between the two classes in $S_{ij}$ (which contains much more 0 than 1), we used a weighting factor $\lambda$ computed as the percentage of positive values in $S_{ij}$.

**日本語訳**
しかし、$S_{ij}$ では 1 より 0 のほうがずっと多く、クラス不均衡があるため、$S_{ij}$ における正例の割合として計算される重み係数 $\lambda$ を用います。

**解説**
SSM では、ランダムな時刻ペアの多くは「別セグメント」なので 0 です。
したがって、そのまま BCE をかけると、モデルは **0 を当てるだけでかなり損失を減らせてしまう** 危険があります。

そこでクラス不均衡補正が必要になります。

> The lower $\lambda$ is, the more we put emphasis on positive $(S_{ij}=1)$ examples:

**日本語訳**
$\lambda$ が小さいほど、正例 $(S_{ij}=1)$ をより重視することになります。

**解説**
実際の損失は次です。

$$
L_{\mathrm{SSM}}^\theta
=
-\frac{1}{T^2}
\sum_{i,j=1}^{T}
\Big[
(1-\lambda)\,S_{ij}\log(\hat S_{ij}^\theta)
+
\lambda\,(1-S_{ij})\log(1-\hat S_{ij}^\theta)
\Big]
\tag{3}
$$

もし正例が少ないなら $\lambda$ は小さくなります。
すると正例項の係数 $(1-\lambda)$ は大きくなり、負例項の係数 $\lambda$ は小さくなります。

たとえば $\lambda=0.1$ なら、

- 正例側重み: $0.9$
- 負例側重み: $0.1$

です。
つまり **レアな 1 をちゃんと学べるように補正**しています。

> Since the computation of the SSM $\hat S_{ij}^\theta$ is differentiable w.r.t. to the embeddings $(\{e_i^\theta\})$, we can compute $\partial L_{\mathrm{SSM}}^\theta / \partial \theta$:

**日本語訳**
SSM $\hat S_{ij}^\theta$ の計算は埋め込み $\{e_i^\theta\}$ に関して微分可能なので、$\partial L_{\mathrm{SSM}}^\theta / \partial \theta$ を計算できます。

**解説**
これは「SSM を通して encoder まで誤差を逆伝播できる」という意味です。
重要なのは、SSM を単なる可視化として使っているのではなく、**学習可能な中間表現**として使っている点です。

その chain rule が式(4)です。

$$
\frac{\partial L_{\mathrm{SSM}}^\theta}{\partial \theta}
=
\sum_{i,j=1}^{T}
\frac{\partial L_{\mathrm{SSM}}^\theta}{\partial \hat S_{ij}^{\theta}}
\left(
\frac{\partial \hat S_{ij}^{\theta}}{\partial e_i^\theta}\frac{\partial e_i^\theta}{\partial \theta}
+
\frac{\partial \hat S_{ij}^{\theta}}{\partial e_j^\theta}\frac{\partial e_j^\theta}{\partial \theta}
\right)
\tag{4}
$$

これは要するに、

- loss が SSM に依存し、
- SSM が embedding に依存し、
- embedding が encoder parameter $\theta$ に依存する

ので、**SSM loss から encoder を学習できる**、ということです。

> We can then use standard gradient-descent algorithms to optimize $\theta$ which will jointly optimize $f^\theta$ for all the $X_i$.

**日本語訳**
したがって、標準的な勾配降下法を使って $\theta$ を最適化でき、その結果として全ての $X_i$ に対する $f^\theta$ が同時に最適化されます。

**解説**
ここで言いたいのは、特別な非微分最適化は不要で、**普通の深層学習の学習フレームワークでそのまま学習できる**ということです。

> Optimizing directly $\hat S_{ij}^\theta$ has relationship with Metric Learning / Contrastive Learning in which the A,P,N are chosen based on their similarity (such as in Wang et al. [27]).

**日本語訳**
$\hat S_{ij}^\theta$ を直接最適化することは、A・P・N を類似性に基づいて選ぶ Metric Learning / Contrastive Learning と関係しています。

**解説**
ここで A, P, N は普通は

- Anchor
- Positive
- Negative

です。
contrastive / triplet loss では、典型的には「似たものを近づけ、違うものを遠ざける」学習をします。

この論文も本質的には似ていますが、次の文で違いが述べられます。

> In comparison, we consider here simultaneously all possible pairs of time as A,P,N.

**日本語訳**
これに対して本研究では、すべての時刻ペアを同時に A, P, N として考えます。

**解説**
つまり triplet を一部サンプリングするのではなく、**曲内の全ペア相互作用を一度に使う**のです。
これはかなり重要です。

SSM 自体が「全時刻どうしの関係」を表すので、その生成を直接学習するなら、全ペアを見たほうが自然です。

> This is actually in line with the fact that we aim at learning features relative to a track (see part 2.4) and we therefore need to consider simultaneously the interaction between all projections $(\{e_i^\theta\})$.

**日本語訳**
これは、私たちが曲に対して相対的な特徴を学習したいという目的（2.4 節）とも整合的であり、そのためにすべての埋め込み $\{e_i^\theta\}$ の相互作用を同時に考える必要があります。

**解説**
ここで 2.4 の relative feature learning につながります。
「ある時刻が何者か」は、その曲全体の中での位置づけで決まるので、局所的 triplet だけでなく、**曲全体の関係網**を使うべきだ、という主張です。

### 2.3 Novelty-loss

> We propose to learn the kernels $K^\theta$ such that when convolved with the estimated SSM $\hat S_{ij}^\theta$ (see eq.(2)) along its main diagonal the resulting estimated novelty score $\hat n_i^\theta$ approximate a ground-truth novelty score $n_i$.

**日本語訳**
私たちは、推定 SSM $\hat S_{ij}^\theta$（式(2)）の主対角線に沿って畳み込んだときに、得られる推定 novelty score $\hat n_i^\theta$ が ground-truth novelty score $n_i$ に近づくようなカーネル $K^\theta$ を学習します。

**解説**
ここで novelty は、**境界らしさ**です。
SSM の主対角線の近くを見ると、境界の前後で「ブロックの様子」が切り替わるので、そこに checkerboard 的な反応が出ます。

この論文は、その境界検出カーネルを固定せず、**データから学習する**ようにしています。

> This kernel convolution can be simply implemented as an extra convolution layer (without bias) on top of the estimated SSM $\hat S_{ij}^\theta$ with a sigmoid output activation.

**日本語訳**
このカーネル畳み込みは、推定 SSM $\hat S_{ij}^\theta$ の上に、バイアスなしの追加の畳み込み層と sigmoid 出力活性化を置くことで、単純に実装できます。

**解説**
つまり novelty 検出器は、特別なアルゴリズムではなく、**SSM を入力とする CNN の最後の 1 層**みたいな形で実装できる、ということです。

- SSM を画像のように見る
- 境界らしいパターンに反応するフィルタを当てる
- sigmoid で boundary-likeliness にする

という流れです。

> We then define the novelty-loss as

**日本語訳**
そして novelty-loss を次のように定義します。

$$
L_{\mathrm{nov}}^\theta
=
\frac{1}{T}\sum_{i=1}^{T}
\mathrm{BCE}(\hat n_i^\theta, n_i)
\tag{5}
$$

**解説**
これは各時刻について、

- 推定 novelty $\hat n_i^\theta$
- 正解 novelty $n_i$

を BCE で比べて平均しているだけです。

つまりこの loss は、**境界時刻では高く、非境界では低く**なるように学習する局所的な目的です。
前の SSM-loss が「曲全体の構造整合性」を見るのに対し、こちらは「境界検出性能」に直接効く目的だと考えると分かりやすいです。

### 2.4 Relative feature learning

> In previous works dealing with feature learning for MSA it is assumed that, once trained, the network $f^\theta$ always projects a given segment $X_i$ in the same way whatever its surrounding context.

**日本語訳**
従来の MSA の特徴学習では、いったん学習が終われば、ネットワーク $f^\theta$ は与えられたセグメント $X_i$ を、その周辺文脈に関係なく常に同じように射影すると仮定されています。

**解説**
これは普通の encoder の自然な前提です。
同じ入力なら、前後に何があるかに関係なく同じ表現になる、という考えです。

でも著者は、MSA ではそれでは足りないと言います。

> We advocate here that for the task of MSA the projection of $X_i$ should depend on its context.

**日本語訳**
本論文では、MSA のタスクにおいては $X_i$ の射影はその文脈に依存すべきだと主張します。

**解説**
これがこの論文の概念的にいちばん面白い点です。
同じ 4 秒断片でも、**その曲のどの流れの中に現れたか**で意味が変わる、という考えです。

> The motivation for doing so is that the features that highlight the temporal structure of a music track usually depend on the track itself.

**日本語訳**
その理由は、音楽トラックの時間構造を際立たせる特徴は、通常その曲自体に依存するからです。

**解説**
これは非常に納得しやすいです。
構造を見分ける手掛かりは曲ごとに違います。

ある曲では和声変化が重要かもしれないし、別の曲では音色変化や編成変化が効くかもしれません。
だから「絶対的に決まった特徴」より、**その曲に合わせて相対的に効く特徴**が望ましい、というわけです。

> For example, if the instrumentation or the timbre remains constant over the track, the structure may arise from variation of the harmonic content;

**日本語訳**
たとえば、曲全体を通して楽器編成や音色がほぼ一定なら、構造は和声内容の変化から現れるかもしれません。

**解説**
つまり、音色では区切れない曲では、**コード進行や和声の切り替わり**が境界の手掛かりになります。

> in other cases, it will be the opposite.

**日本語訳**
別の曲では、その逆になることもあります。

**解説**
つまり和声はほとんど一定でも、音色や編成が変わることで構造が立つ曲もある、ということです。
この短い一文で、「MSA に効く特徴は固定ではない」という主張を補強しています。

> Therefore, feature learning for MSA should be made relative-to-a-track.

**日本語訳**
したがって、MSA のための特徴学習は、曲ごとに相対的なものとして行われるべきです。

**解説**
ここで relative-to-a-track というキーワードが出ます。
これは「全楽曲共通の絶対表現」だけではなく、**その曲の中で何が重要かを反映する表現**を作るべきだ、という意味です。

> To let each feature $X_i$ “know” about surrounding times features $\{X_1 \dots X_{i-1}, X_{i+1} \dots X_T\}$ we introduce layers of Self-Attention (SA) [35] in our encoder.

**日本語訳**
各特徴 $X_i$ が周辺時刻の特徴 $\{X_1 \dots X_{i-1}, X_{i+1} \dots X_T\}$ を「知る」ことができるようにするため、エンコーダに Self-Attention（SA）層 [35] を導入します。

**解説**
これで各時刻の表現は、他時刻を参照しながら更新されます。
つまり $X_i$ の最終表現は、**曲全体の中での相対的位置づけ**を含むようになります。

脚注 6 も重要で、著者は
**SSM-loss だけでは relative feature は作れず、それを担うのは Self-Attention だ**
と明言しています。
ここはかなり大事です。SSM を再現するだけでは、「曲内文脈を参照した表現」までは自動的に保証されない、ということです。

### 2.5 Network architecture $f^\theta$

> The architecture of the encoder $f^\theta$ is given in Figure 1.

**日本語訳**
エンコーダ $f^\theta$ の構造は図1に示されています。

**解説**
図1を見ると、流れはかなり明快です。

1. 各 $X_i$ を CNN で処理
2. その系列を Transformer Encoder に通す
3. 埋め込み列から SSM を作る
4. SSM から novelty を作る
5. 2つの loss を同時に逆伝播する

という設計です。

> It is made of a succession of 5 consecutive convolution blocks followed by $N$ blocks of Transformer-Encoder.

**日本語訳**
このエンコーダは、5 個連続の convolution block と、その後に続く $N$ 個の Transformer Encoder block から構成されます。

**解説**
つまり前半は **局所スペクトログラム処理**、後半は **時間列としての文脈統合**です。
CNN で各パッチ内部のパターンを捉え、Transformer でパッチ間関係を捉える、という役割分担です。

> Each convolution block is made of a 2D convolution followed by a PReLU [36] activation and a 2D max-pooling.

**日本語訳**
各 convolution block は、2D 畳み込み、PReLU [36] 活性化、2D max-pooling から構成されます。

**解説**
かなり標準的な CNN ブロックです。
PReLU は ReLU の変種で、負側の傾きを学習可能にしたものです。

> The kernel size $(k_f, k_t)$, the number of channels $n_c$ and pooling size $(p_f, p_t)$ of each layer are the following: layer-1: $(5,5)$ $n_c=32$ $(2,2)$, layer-2: $(5,5)$ $32$ $(2,2)$, layer-3: $(5,5)$ $64$ $(2,2)$, layer-4: $(5,5)$ $64$ $(2,2)$, layer-5: $(5,2)$ $128$ $(5,2)$.

**日本語訳**
各層のカーネルサイズ $(k_f, k_t)$、チャネル数 $n_c$、プーリングサイズ $(p_f, p_t)$ は次の通りです。
layer-1: $(5,5)$, $n_c=32$, $(2,2)$
layer-2: $(5,5)$, $32$, $(2,2)$
layer-3: $(5,5)$, $64$, $(2,2)$
layer-4: $(5,5)$, $64$, $(2,2)$
layer-5: $(5,2)$, $128$, $(5,2)$

**解説**
前半 4 層は比較的対称的で、最後の layer-5 で強く潰して最終表現を作っています。
周波数方向・時間方向を少しずつ圧縮しながら、チャネル数を 32 → 64 → 128 と増やしていく設計です。

> The output of the last convolutional blocks has dimension $(1,1)$ with $n_c=128$ channels and is flattened to a 128-dim vector.

**日本語訳**
最後の convolution block の出力は $(1,1)$ サイズで、$n_c=128$ チャネルを持ち、それを平坦化して 128 次元ベクトルにします。

**解説**
つまり CNN 部分の最後では、各パッチ $X_i$ は **128 次元の局所表現**になります。
これが後段 Transformer への入力です。

> Each input $X_i$ is independently projected using the convolutional blocks.

**日本語訳**
各入力 $X_i$ は、convolution block を用いて独立に射影されます。

**解説**
まず CNN は各パッチ単体を見ます。
この段階ではまだ、他時刻との関係は入っていません。

> These outputs are then considered as a temporal sequence which is fed to $N$ blocks of Transformer Encoder (each made up of a SA layer with 8 heads, skip-connection, a normalization layer and two fully-connected layers with an internal dimension of 128).

**日本語訳**
それらの出力は時間列として扱われ、$N$ 個の Transformer Encoder block に入力されます。各 block は、8 ヘッドの Self-Attention 層、skip-connection、正規化層、内部次元 128 の 2 つの全結合層から構成されます。

**解説**
ここで初めて各時刻が互いを見ます。
つまり CNN が「局所音響パターン抽出」、Transformer が「曲全体の相対関係付与」です。

> The outputs are then passed to a tanh and L2-normalized.

**日本語訳**
その出力はさらに tanh を通され、L2 正規化されます。

**解説**
tanh で値域を整えた後に長さ 1 にそろえ、SSM 計算に適した安定な埋め込みにしています。

> They form a sequence of embeddings $(\{e_i^\theta\}_{i\in\{1,\dots,T\}})$ with $e_i^\theta \in \mathbb{R}^{128}$ which are used to compute $\hat S_{ij}^\theta$.

**日本語訳**
これらは $e_i^\theta \in \mathbb{R}^{128}$ を満たす埋め込み列 $(\{e_i^\theta\}_{i\in\{1,\dots,T\}})$ を成し、$\hat S_{ij}^\theta$ の計算に使われます。

**解説**
最終的な構造表現は 128 次元です。
この 128 次元ベクトル列どうしの全ペア比較で SSM ができます。

> The size of the kernels $K^\theta$ is fixed to $(41,41)$ which roughly corresponds to 20s.

**日本語訳**
カーネル $K^\theta$ のサイズは $(41,41)$ に固定されており、これはおおよそ 20 秒に相当します。

**解説**
入力 hop は 0.5 秒なので、41 ステップは約 20.5 秒です。
つまり novelty kernel は、境界の前後およそ 10 秒ずつ程度を見て、「ここでまとまりが切り替わっているか」を判断することになります。

> The kernels $K^\theta$ are either initialized randomly or initialized with checkerboard kernels similar to the ones of [32].

**日本語訳**
カーネル $K^\theta$ は、ランダム初期化するか、[32] の checkerboard kernel に類似したものから初期化されます。

**解説**
Foote 型 novelty detection の古典的 checkerboard kernel を初期値として使える、ということです。
つまり完全にゼロからではなく、**既存知識を初期値に埋め込む**こともできます。

> In this case, checkerboard kernels have the same size $(41,41)$ but are damped with Gaussian function with different $\sigma$ (randomly chosen in the range $[3s,5s]$).

**日本語訳**
この場合、checkerboard kernel は同じ $(41,41)$ サイズですが、異なる $\sigma$ を持つ Gaussian 関数で減衰されます。$\sigma$ は $[3s,5s]$ の範囲からランダムに選ばれます。

**解説**
これは核の中心付近を強調し、遠くをなだらかに弱めるような設計です。
固定 checkerboard を少し柔らかくした初期値だと考えるとよいです。

> We used 3 different kernels $K^\theta$ which are then combined using $(1\times1)$ convolution.

**日本語訳**
私たちは 3 種類の異なるカーネル $K^\theta$ を用い、それらを $(1\times1)$ 畳み込みで結合します。

**解説**
これは、1 個の境界パターンだけでなく、**複数の境界パターン検出器**を持たせるということです。
最後に 1×1 畳み込みで混ぜることで、「どの kernel の反応をどれだけ使うか」を学習できます。

> The diagonal of the resulting feature-map then goes to a sigmoid activation and is considered as the estimated novelty $\hat n_i^\theta$.

**日本語訳**
その結果得られた feature-map の対角成分を sigmoid 活性化に通し、それを推定 novelty $\hat n_i^\theta$ とみなします。

**解説**
novelty は各時刻 $i$ に対応するスカラーなので、最終的には主対角線上の値列を取り出しています。
SSM が time-time 行列なので、境界の判定も自然に対角近傍から読み出すことになります。

> Our architecture remains lightweight with a number of parameters ranging from 268K to 567K depending on the number of Transformer Encoder blocks (from $N=0$ to 3).

**日本語訳**
このアーキテクチャは軽量であり、Transformer Encoder block の数 $N=0$ から 3 に応じて、パラメータ数は 268K から 567K の範囲です。

**解説**
かなり小さいモデルです。
ここは論文上重要で、「重厚な巨大モデルで勝った」のではなく、**SSM と novelty というタスク整合的な設計**によって性能を出していることを示したいのだと思います。

### 2.6 Training

> We train our network by minimizing jointly the two losses defined by eq. (3) and eq. (5):

**日本語訳**
私たちは、式(3) と式(5) で定義された 2 つの損失を同時に最小化することでネットワークを学習します。

$$
L^\theta
=
\alpha L_{\mathrm{SSM}}^\theta
+
(1-\alpha)L_{\mathrm{nov}}^\theta
\tag{6}
$$

**解説**
ここで $\alpha$ は 2 つの目的のバランス係数です。

- $L_{\mathrm{SSM}}^\theta$: 構造全体が見える表現を作る
- $L_{\mathrm{nov}}^\theta$: 境界位置を当てる

です。
つまりこのモデルは、**global structure reconstruction** と **local boundary detection** を両立させようとしています。

> We used the ADAM optimizer with a learning rate of 0.001, used early-stopping monitoring $L^\theta$ on the validation data with a patience of 50 and a maximum of 500 epochs.

**日本語訳**
最適化には学習率 0.001 の ADAM を用い、検証データ上の $L^\theta$ を監視して early stopping を行いました。patience は 50、最大 500 epoch です。

**解説**
かなり標準的な訓練設定です。
監視対象は最終損失 $L^\theta$ 全体であり、SSM と novelty の両方を含んだ総合目的でモデル選択しています。

> Considering that we need the whole sequence of embeddings $(\{e_i^\theta\})$ of a track to compute $\hat S_{ij}^\theta$ and get the gradients $\partial L^\theta/\partial \theta$, the mini-batch-size $m$ is here defined as the number of tracks.

**日本語訳**
$\hat S_{ij}^\theta$ を計算して $\partial L^\theta/\partial \theta$ を得るためには、1 曲ぶんの埋め込み列 $\{e_i^\theta\}$ 全体が必要なので、ここでの mini-batch-size $m$ はトラック数として定義されます。

**解説**
ここは実装上かなり重要です。
普通の音声モデルのようにフレームや短い断片をバラバラにバッチ化するのではなく、**曲単位でまとめて処理する必要がある**のです。

なぜなら SSM は時系列全体の全ペア比較だからです。
部分列だけでは完全な $\hat S_{ij}^\theta$ を作れません。

> We used a value of $m=10$ tracks.

**日本語訳**
$m=10$ 曲を用いました。

**解説**
つまり 1 バッチが 10 曲です。
SSM はメモリ消費が大きいので、このようなバッチ定義は自然です。

### 2.6.1 Generating ground-truth for training

#### Ground-truth SSM

> The ground-truth SSM, $S_{ij}$, is constructed using annotated segments (start and end time) and their associated labels.

**日本語訳**
ground-truth SSM $S_{ij}$ は、アノテーションされたセグメントの開始時刻・終了時刻と、それに対応するラベルを用いて構成されます。

**解説**
つまり正解 SSM は、人手で付けられた構造アノテーションから作ります。

> We rely on the homogeneity assumption, i.e. we suppose that all times $t_i$ that fall within a segment are identical since they share the same label.

**日本語訳**
私たちは homogeneity 仮定に依拠しており、すなわち同じセグメント内に属する全ての時刻 $t_i$ は、同じラベルを共有するので同一であると仮定します。

**解説**
ここでは「同じセグメントの内部は一様」とみなしています。
もちろん実際の音楽ではセグメント内でも変化はありますが、学習用 ground-truth としては**ブロック構造**を作る簡略化です。

> If we denote by $\mathrm{seg}(t_i)$ the segment $t_i$ belongs to and by $\mathrm{label}(\mathrm{seg}(t_i))$ its label, we assign the value $S_{ij}=1$ if $\mathrm{label}(\mathrm{seg}(t_i)) = \mathrm{label}(\mathrm{seg}(t_j))$ and 0 otherwise.

**日本語訳**
$t_i$ が属するセグメントを $\mathrm{seg}(t_i)$、そのラベルを $\mathrm{label}(\mathrm{seg}(t_i))$ と書くとき、
$\mathrm{label}(\mathrm{seg}(t_i)) = \mathrm{label}(\mathrm{seg}(t_j))$ なら $S_{ij}=1$、そうでなければ 0 を割り当てます。

**解説**
とても明快です。
「同じラベル同士かどうか」で SSM の正解値を決めています。

たとえば A メロと 2 番 A メロが同じラベルなら、その対応部分は SSM 上で 1 になります。
その結果、ground-truth SSM は**ブロック＋繰り返し対応**を持つ行列になります。

> Note that we could relax this identity constraint to allow representing similarity between labels (for example using an edit distance between labels).

**日本語訳**
なお、この同一性制約は緩めることもでき、たとえばラベル間の類似性を表すために edit distance を使うことも考えられます。

**解説**
ここは面白い拡張案です。
今は「完全に同じラベルなら 1、違えば 0」の二値ですが、実際には

- verse A
- verse B

のように、完全一致ではないが近い関係もあります。
それを連続値や部分類似で表現してもよい、という話です。

> This is for example important for RWC-POP dataset, where labels denotes some proximities (verse A and verse B) but are here considered as different.

**日本語訳**
これはたとえば RWC-POP データセットで重要です。そこでは verse A と verse B のように近い関係を表すラベルがありますが、本研究ではそれらを異なるものとして扱っています。

**解説**
つまり現在の ground-truth は、**近縁ラベルを厳しく切り分けすぎている可能性**があります。
これは評価にも学習にも影響しうる点です。

> Also, it could be important to consider the case of non-homogeneity of the repetitions and create a ground-truth $S_{ij}$ made of “sub-diagonals” rather than “blocks”.

**日本語訳**
さらに、繰り返しが完全には一様でない場合を考慮して、“ブロック” ではなく “部分対角線” からなる ground-truth $S_{ij}$ を作ることも重要かもしれません。

**解説**
これは非常に重要な観点です。
いまの ground-truth は「同じセグメントラベルなら全部 1」という**ブロック塗りつぶし**ですが、実際の反復はもっと局所的・部分的かもしれません。

この発想は、あなたが見ている SSM の **対角線パターン** にもかなり近いです。
つまり著者自身も、「真の構造は単純な block matrix ではないかもしれない」と認識しています。

#### Ground-truth novelty

> The ground-truth novelty score, $n_i$, is also constructed using the annotated segments (start and end time).

**日本語訳**
ground-truth novelty score $n_i$ もまた、アノテーションされたセグメントの開始時刻・終了時刻を使って構成されます。

**解説**
こちらは SSM 用の正解ではなく、境界時刻用の正解信号です。

> We set $n_i$ to 1 when segment changes at time $i$, 0 otherwise.

**日本語訳**
時刻 $i$ でセグメントが変化するなら $n_i=1$、そうでなければ 0 とします。

**解説**
つまり理想的には、境界だけが 1 のスパイク列です。

> As proposed by [37] we smooth over time the boundary annotations by applying a low-pass filter with a triangular-shape $\{0.25, 0.5, 1, 0.5, 0.25\}$.

**日本語訳**
[37] に従い、境界アノテーションには時間方向の平滑化を行い、三角形状の low-pass filter $\{0.25, 0.5, 1, 0.5, 0.25\}$ を適用します。

**解説**
これはとても自然な処理です。
境界は人手アノテーションでも数フレームずれることがあり、モデル側も完全一致だけを要求されると厳しすぎます。

そこで、真の境界を中心にして

- 1 ステップ離れたところも 0.5
- 2 ステップ離れたところも 0.25

のようにして、**近くなら部分点を与える**形にします。
これは onset detection などでもよくある考え方で、MSA の境界学習にもかなり理にかなっています。

## 全体の流れ

### Section 2 の要点まとめ

この節の本質は、次の 4 点です。

1. **入力は 4 秒の Log-Mel パッチを 0.5 秒刻みで切ったもの**
2. **エンコーダは CNN + Self-Attention で、曲相対の表現を学ぶ**
3. **学習目標は 2 つある**

   - 正しい SSM を再現する $L_{\mathrm{SSM}}^\theta$
   - 正しい境界 novelty を出す $L_{\mathrm{nov}}^\theta$
4. **ground-truth も構造ラベルから SSM と novelty の両方を作る**

つまりこの論文は、単に「境界を直接当てる」のではなく、
**構造が見える中間表現（SSM）をちゃんと作らせた上で、そこから境界を読む**
という二段構えになっています。
