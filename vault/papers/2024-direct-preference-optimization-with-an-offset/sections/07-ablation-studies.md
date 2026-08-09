---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: ablation-studies
section_order: 7
title: Ablation Studies
status: complete
coverage_status: complete
source_sentence_count: 23
created: 2026-04-19
updated: 2026-04-19
---

# Ablation Studies

**7 Ablation Studies** は、「ODPO が良かったのは、たまたまではなく、設計 choices に意味があるのか」を確かめる節です。ここで著者は主に 2 つのことを調べています。

1. **offset の作り方 $f(\cdot)$ をどうするか**
2. **offset の強さを決める $\alpha$ をどうするか**

つまり、ODPO の改善が
**「どんな margin を入れるか」**
と
**「その margin をどれだけ強く効かせるか」**
にどう依存するかを見ています。7節の本文と Figure 4, Figure 6 がその中心です。 

## 精読

### 7.1 Ablation Studies Introduction

#### 第1-2文
sentence_id: sec07-subsection-1-01
> **“In this section, we investigate and ablate certain design decisions that were made in the experiments.”**

sentence_id: sec07-subsection-1-02
> **“Specifically, we investigate the effect of the offset hyperparameter $\alpha$, and the scaling function $f(\cdot)$ on the performance of ODPO.”**

**和訳**
この節では、実験で採用したいくつかの設計判断について調べ、ablation を行う。具体的には、著者らは offset hyperparameter $\alpha$ と、scaling function $f(\cdot)$ が ODPO の性能に与える影響を調べる。

**解説**
**ablation** というのは、ある部品や設定を変えてみて、その効果を切り分けて見ることです。
ここでは「ODPO が効いた」という結果だけでなく、
* その効き目は **log スケーリング** のおかげか
* あるいは **$\alpha$** の設定のおかげか
を分解して確かめています。つまり、単に「ODPO は良い」と言うのではなく、**どの設計が効いているのかを診断する節**です。

ODPO の offset は、前節の式(15)で
$$ \Delta r = \alpha \cdot f!\big(\mathrm{score}(x,y_w)-\mathrm{score}(x,y_l)\big) \tag{15} $$
と書かれていました。だから ODPO の性質は主に
* **$f$**: score差をどう変換するか (7.1節で検証)
* **$\alpha$**: その変換をどれくらい強く効かせるか (7.2節で検証)
で決まります。

^sec07-subsection-1-01
^sec07-subsection-1-02


### Ablating the scaling function

#### 第1-2文
sentence_id: sec07-ablating-the-scaling-function-01
> **“In our experiments, we scaled the reward difference between the preferred and dispreferred responses with a log function.”**

sentence_id: sec07-ablating-the-scaling-function-02
> **“To better understand the effect of this scaling function, we compare it to two other alternatives, (i) using the reward difference without scaling, i.e., setting $f(\cdot)$ to the identity function, and (ii) using the difference between log of reward values as the offset.”**

**和訳**
著者らの実験では、preferred response と dispreferred response の reward 差を log 関数でスケーリングしていた。この scaling function の効果をよりよく理解するために、著者らはそれを 2 つの別案と比較する。(i) reward 差をそのまま使う、すなわち $f(\cdot)$ を恒等関数にする方法、(ii) reward 値の log の差を offset とする方法、である。

**解説**
ここで比較する 3 つの offset は、Figure 4 に対応しています。

**(a) 論文の基本形**: $\Delta r = \log!\big(r(y_w)-r(y_l)\big)$
**(b) 各 reward を先に log にしてから引く**: $\Delta r = \log r(y_w) - \log r(y_l)$
**(c) まったくスケーリングしない**: $\Delta r = r(y_w)-r(y_l)$

この 3 つは似ているようで、かなり性質が違います。
* **(c) 差そのまま** は、大きい score gap をそのまま大きい margin にする
* **(b) log の差** は、絶対差よりも **比率** に近い感覚を持つ
* **(a) 差の log** は、差が大きいときの伸びを圧縮する

ここで一つ補足すると、(a) の $\log(r(y_w)-r(y_l))$ は、reward 差が 1 より小さいと負になります。すると ODPO の loss では $-\Delta r$ が正になるので、**僅差ペアには DPO より緩く、強いペアにはより厳しく**効くことになります。

^sec07-ablating-the-scaling-function-01
^sec07-ablating-the-scaling-function-02

#### 第3-8文
sentence_id: sec07-ablating-the-scaling-function-03
> **“We repeat the movie review generation experiment, where the goal is to generate movie reviews with a positive sentiment.”**

sentence_id: sec07-ablating-the-scaling-function-04
> **“For computational efficiency, we choose $|D_{\mathrm{HF}}| = 5000$.”**

sentence_id: sec07-ablating-the-scaling-function-05
> **“We vary $\beta$ between $\{0.1, 0.2, \ldots, 0.9\} \cup \{1,2,3,4,5\}$ and fine-tune $\pi_\theta$ with the aforementioned offsets.”**

sentence_id: sec07-ablating-the-scaling-function-06
> **“The results are depicted in Fig. 4.”**

sentence_id: sec07-ablating-the-scaling-function-07
> **“Overall, ODPO outperforms DPO with all three choices of the offset.”**

sentence_id: sec07-ablating-the-scaling-function-08
> **“However, there exist some notable differences between the three offsets.”**

**和訳**
著者らは、ポジティブ感情の映画レビューを生成することを目標とした movie review generation 実験を繰り返す。計算効率のために、著者らは $|D_{\mathrm{HF}}|=5000$ を選ぶ。著者らは $\beta$ を $\{0.1,0.2,\ldots,0.9\}\cup\{1,2,3,4,5\}$ で変化させ、上記の offset を用いて $\pi_\theta$ を fine-tune する。結果は Figure 4 に示されている。全体として、3 種類の offset のどれを使っても、ODPO は DPO を上回る。しかし、3 種類の offset の間にはいくつか顕著な違いがある。

**解説**
 ablation のために別のタスクを新しく用意したのではなく、**6.1 の設定の上で offset の違いだけを比較**しています。
$|D_{\mathrm{HF}}|=5000$ は 6.1 で **ODPO と DPO の差が最もはっきり出た条件**でもあるので、設計差を見るにはちょうどよい選択です。

3 種類の offset それぞれについて $\beta$ を sweep して点群を作り（Figure 4）、「この offset がよいのかどうか」を **reward–KL 曲線全体**で比べられます。
「log を使ったときだけ ODPO が効く」のではなく、**offset を導入するという発想自体が有効**だと分かります。しかし、著者が見たいのは「ODPO なら何でもよい」ではなく、**どんな offset 設計が最もよい trade-off を作るか**です。

^sec07-ablating-the-scaling-function-03
^sec07-ablating-the-scaling-function-04
^sec07-ablating-the-scaling-function-05
^sec07-ablating-the-scaling-function-06
^sec07-ablating-the-scaling-function-07
^sec07-ablating-the-scaling-function-08

#### 第9-12文
sentence_id: sec07-ablating-the-scaling-function-09
> **“Scaling the offset with the log function makes the model not diverge too far from $\pi_{\mathrm{SFT}}$, while achieving high rewards:”**

sentence_id: sec07-rewards-only-when-the-kl-between-and-sft-01
> **“While the models trained with log scaled offset (left plot) achieve high rewards (around 0.8) with KL of 0.4, models without log scaling reach to 0.8 rewards only when the KL between $\pi_\theta$ and $\pi_{\mathrm{SFT}}$ is around 1 (right plot).”**

sentence_id: sec07-rewards-only-when-the-kl-between-and-sft-02
> **“Scaling each reward value separately lies somewhere in between (middle plot).”**

**和訳**
offset を log 関数でスケーリングすると、モデルは $\pi_{\mathrm{SFT}}$ からあまり離れすぎずに、高い reward を達成できる。log-scaled offset で学習したモデル（左図）は、KL が 0.4 程度で reward 約 0.8 に達する一方、log スケーリングなしのモデル（右図）が reward 0.8 に達するのは、$\pi_\theta$ と $\pi_{\mathrm{SFT}}$ の KL が 1 前後になったときだけである。各 reward 値を別々にスケーリングする方法（中央図）は、その中間に位置する。

**解説**
これが 7.1 の結論です。3 方式の中では、**差の log を取る基本形が最もバランスがよい**ということです。ポイントは reward が高いだけではなく、**KL も抑えられている**ことです。

* **左図: 差の log**: 比較的小さな KL で高 reward に届きます。
* **右図: 差そのまま**: 同じ reward を得るのに もっと大きな KL が必要です。

つまり、差をそのまま使うと margin が強すぎて、**モデルを大きく動かさないと reward が上がらない**と解釈できます。一方、差の log を使うと、大きな差を圧縮できるので、**必要以上に SFT から離れずに済む**のだと考えられます。
difference of logs (中央図) は、raw difference よりは極端になりにくいですが、difference の log ほど「僅差ペアを緩く扱う」効果は強くないため、trade-off も中間になります。

^sec07-ablating-the-scaling-function-09
^sec07-rewards-only-when-the-kl-between-and-sft-01
^sec07-rewards-only-when-the-kl-between-and-sft-02
^sec07-rewards-only-when-the-kl-between-and-sft-03


### Ablating the offset hyperparameter

#### 第1-5文
sentence_id: sec07-ablating-the-offset-hyperparameter-01
> **“In the previous experiment, we set $\alpha = 1$.”**

sentence_id: sec07-ablating-the-offset-hyperparameter-02
> **“To understand the effect of enforcing an offset in the loss function we experiment with different values of $\alpha$.”**

sentence_id: sec07-ablating-the-offset-hyperparameter-03
> **“Repeating the movie review experiment, we vary $\alpha \in \{0.0, 0.1, 0.2, 0.3, 0.5, 0.8, 1.0\}$ and set the offset to $\Delta r = \alpha \log(r(y_w)-r(y_l))$.”**

sentence_id: sec07-ablating-the-offset-hyperparameter-04
> **“Note that when $\alpha = 0$ ODPO loss is exactly equal to DPO loss.”**

sentence_id: sec07-ablating-the-offset-hyperparameter-05
> **“After fine-tuning $\pi_\theta$ on a dataset of size 7500 with the ODPO loss Eq. (7c) (with $\beta = 0.5$), we sample from the models two times with two different random seeds and report the results in Fig. 6.”**

**和訳**
前の実験では、著者らは $\alpha=1$ と置いていた。loss function の中で offset を課す強さの効果を理解するために、著者らは $\alpha$ の異なる値で実験する。映画レビュー実験を再び用いて、著者らは $\alpha \in \{0.0,0.1,0.2,0.3,0.5,0.8,1.0\}$ を変化させ、offset を $\Delta r = \alpha \log(r(y_w)-r(y_l))$ と置く。$\alpha=0$ のとき、ODPO loss は DPO loss と完全に等しいことに注意せよ。著者らは、サイズ 7500 のデータセットで、$\beta=0.5$ のもと ODPO loss 式(7c) を使って $\pi_\theta$ を fine-tune し、その後 2 つの異なる random seed で 2 回サンプルして、Figure 6 に結果を示す。

**解説**
ここで話題が $f(\cdot)$ から $\alpha$ に移り、**margin の形は固定して、その“強さ”だけを変えると何が起きるか**を見ます。
$\alpha$ は、かなり直感的には **global margin knob** です。つまり $\alpha$ は **ODPO をどれだけ DPO から引き離すか**を決めるノブだと思えばよいです。

特に $\alpha=0$ なら $\Delta r=0$ なので、$L_{\mathrm{ODPO}}$ はそのまま $L_{\mathrm{DPO}}$ になります。
つまりこの sweep は、**DPO $\to$ 弱い ODPO $\to$ 強い ODPO** を連続的に見る実験です。

Figure 6 では、data size は7500で固定、$\beta$ も0.5で固定し、変えるのは $\alpha$ だけです。

^sec07-ablating-the-offset-hyperparameter-01
^sec07-ablating-the-offset-hyperparameter-02
^sec07-ablating-the-offset-hyperparameter-03
^sec07-ablating-the-offset-hyperparameter-04
^sec07-ablating-the-offset-hyperparameter-05

#### 第6-8文
sentence_id: sec07-ablating-the-offset-hyperparameter-06
> **“We observe that higher values of $\alpha$ can lead to higher reward values at the expense of diverging from the SFT model.”**

sentence_id: sec07-ablating-the-offset-hyperparameter-07
> **“Lower values of $\alpha$ on average lead to lower reward values.”**

sentence_id: sec07-ablating-the-offset-hyperparameter-08
> **“On the Pareto front of the Fig. 6, points with the highest rewards are associated with models trained with $\alpha = 1$, while points with lower $D_{\mathrm{KL}}$ are fine-tuned with smaller $\alpha$ values.”**

sentence_id: sec07-rewards-only-when-the-kl-between-and-sft-04
> **“The offset is set to $\Delta r = \alpha \log(r(y_w) - r(y_l))$.”**

sentence_id: sec07-rewards-only-when-the-kl-between-and-sft-05
> **“The highest rewards are associated with models trained with $\alpha = 1$, while smaller $\alpha$ leads to lower $D_{\mathrm{KL}}$.”**

**和訳**
著者らは、$\alpha$ が大きいほど、SFT モデルからより離れる代わりに、より高い reward に到達しうることを観察した。$\alpha$ の低い値は、平均するとより低い reward につながる。Figure 6 の Pareto front 上では、最も高い reward を持つ点は $\alpha=1$ で学習したモデルに対応し、一方でより低い $D_{\mathrm{KL}}$ の点は、より小さい $\alpha$ で fine-tune したモデルに対応する。

**解説**
これが Figure 6 の基本トレードオフです。
$\alpha$ を大きくするということは、stronger margin を課すということなので、モデルは winner/loser 差をより強く押し広げます。その結果、

* reward は上がりやすい
* でも KL も大きくなりやすい

わけです。つまり $\alpha$ はまさに **reward–KL trade-off を動かすノブ**です。

逆に $\alpha$ を小さくすると、ODPO は DPO に近づき、margin pressure が弱くなります。だからモデルは SFT に近いままになりやすいですが、その分 reward 改善も小さくなりがちです。
この意味で、$\alpha$ を小さくすると「安全だが攻めない」、大きくすると「攻めるが離れやすい」と考えると分かりやすいです。

Figure 6 を見ると、
* **$\alpha=1$** 付近の点が high-reward 側
* **小さい $\alpha$** の点が low-KL 側
に来ています。つまり $\alpha$ は、**Pareto front 上でどこを取りに行くか**を決める実務的なハイパーパラメータです。
著者は 6節の主実験では $\alpha=1$ を使っていますが、7.2 はそれが「high-reward を狙う」選択であることを示しています。

^sec07-ablating-the-offset-hyperparameter-06
^sec07-ablating-the-offset-hyperparameter-07
^sec07-ablating-the-offset-hyperparameter-08
^sec07-rewards-only-when-the-kl-between-and-sft-04
^sec07-rewards-only-when-the-kl-between-and-sft-05


## 7節全体のまとめ

この 7 節は、ODPO の設計 choice のうち **offset の形** と **offset の強さ** を分解して見ています。
7.1 では、3 つの offset 形式を比べた結果、どれも DPO よりは良いが、**$\Delta r=\log(r(y_w)-r(y_l))$** が最も良い reward–KL trade-off を示し、高 reward を達成しつつ SFT からの逸脱を抑えられると結論づけています。7.2 では、$\alpha$ を 0 から 1 まで動かすと、$\alpha$ が大きいほど reward は上がりやすい一方で KL も大きくなり、逆に $\alpha$ が小さいほど保守的になることを示しています。要するに、**log スケーリングが形として良く、$\alpha$ はその aggressiveness を調整するノブ**だと分かります。 

## ここで押さえるべきポイント

1. **ODPO の改善は offset を入れたこと自体だけでなく、その作り方にも依存する**
   3 種類とも DPO よりよいが、最良は差の log。
2. **$\log(r(y_w)-r(y_l))$ が良いのは、強いペアは押し、弱いペアは緩めるからだと解釈できる**
   これは式(7c)と Figure 4 を合わせると見えてくるポイントです。
3. **$\alpha$ は reward–KL trade-off を動かすノブ**
   $\alpha=1$ は high-reward 側、小さい $\alpha$ は low-KL 側。

次は **8 Related Work** に進むと、ODPO が DPO・SLiC・RRHF などとどう違うのかが整理できます。
