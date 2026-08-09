---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: experiments
section_order: 6
title: Experiments
status: complete
coverage_status: complete
source_sentence_count: 78
created: 2026-04-19
updated: 2026-04-19
---

# Experiments

**6 Experiments** は、この論文の主張を実験で確かめる節です。大きく分けると、

* 6.1 感情制御（positive sentiment に寄せる）
* 6.2 毒性低減（toxicity を下げる）
* 6.3 要約（human score を使った offset）

の 3 本立てです。
この節が言いたいことを先に一言で言うと、

**「ODPO は、選好の“強さ”まで使うことで、DPO より良い reward–KL trade-off や win rate を出しやすい」**

です。Appendix C には計算コストもあり、1回の fine-tune+evaluation は sentiment で約20分、toxicity で約2時間、summarization で約15時間、しかも **ODPO に追加計算コストはほぼない**と書かれています。

以下、元の文章を確認しながら和訳と具体的な意味を見ていきます。

## 精読

### 6.1 Experiments Introduction

#### 第1-3文
sentence_id: sec06-subsection-1-01
> **“In this section, we empirically compare the performance of ODPO with DPO across different tasks.”**

sentence_id: sec06-subsection-1-02
> **“We refer the reader to App.**
sentence_id: sec06-subsection-1-03
> **C for the computational budget used for conducting the experiments.”**

**和訳**
この節では、異なるタスクにわたって、ODPO と DPO の性能を実験的に比較する。実験に用いた計算資源については Appendix C を参照してほしい。

**解説**
ここで著者は、「ODPO の理論は分かったとして、本当に DPO より良いのか」を複数タスクで検証すると宣言しています。
しかも 1 つのタスクだけではなく、感情制御・毒性低減・要約という性質の違う 3 タスクで比べています。これによって、「ある特定の問題だけでたまたま効いた」のではなく、**より一般的に効きそうか**を見ようとしているわけです。

本文では細かい計算資源の話を省いていますが、Appendix C には具体的な実行時間が書かれています。
そこでは、1回の fine-tune+evaluation が

* sentiment control: 約20分、2枚の RTX 4090
* toxicity control: 約2時間、2枚の A100 40GB
* summarization: 約15時間、2枚の A100 80GB

で、**DPO と ODPO の計算時間は同じで、ODPO に追加コストはない**と書かれています。
つまり ODPO の利点は「性能がよいかもしれない」だけでなく、**DPO より重くなるわけでもない**ということです。

^sec06-subsection-1-01
^sec06-subsection-1-02
^sec06-subsection-1-03

### Sentiment Control

#### 第1文
sentence_id: sec06-sentiment-control-01

> **“In this experiment, we steer generations of GPT2-Large (Radford et al., 2019) model towards positive sentiment.”**

**和訳**
この実験では、GPT2-Large の生成を、よりポジティブな感情へと誘導する。

**解説**
ここでのタスクはとても分かりやすいです。
モデルに映画レビューの続きを書かせたときに、**よりポジティブなレビューを書かせたい**、という設定です。

つまり「alignment」の中身がこの実験ではかなり明確で、

* 良い生成 = ポジティブ寄り
* 悪い生成 = ネガティブ寄り

と比較的単純に定義できます。
そのため、ODPO が「スコア差」を使うとどれだけ効くかを見やすい実験になっています。

^sec06-sentiment-control-01

#### 第2-3文
sentence_id: sec06-sentiment-control-02
> **“Following the experimental setup in (Rafailov et al., 2023), we fine-tune GPT2-Large on the train split of IMDB dataset (Maas et al., 2011) until convergence.”**

sentence_id: sec06-sentiment-control-03
> **“This gives us the SFT checkpoint ($\pi_{\mathrm{SFT}}$).”**

**和訳**
Rafailov ら (2023) の実験設定に従い、著者らは GPT2-Large を IMDB データセットの train split で収束まで fine-tune する。これによって SFT checkpoint ($\pi_{\mathrm{SFT}}$) が得られる。

**解説**
これはまず **SFT の基準モデル** を作っている段階です。
IMDB は映画レビューのデータセットなので、このタスクに自然に合っています。

ここで大事なのは、いきなり DPO/ODPO をかけるのではなく、まず「映画レビュー続きを書く」ことに慣れたベースモデルを作る、という順番です。
これが後で $\pi_{\mathrm{SFT}}$ になります。

つまり、この実験の出発点は一般 GPT2-Large ではなく、IMDB で supervised fine-tuning 済みの GPT2-Large です。
DPO も ODPO も、この $\pi_{\mathrm{SFT}}$ を基準にしてさらに fine-tune されます。

^sec06-sentiment-control-02
^sec06-sentiment-control-03

#### 第4-7文
sentence_id: sec06-sentiment-control-04
> **“Reward Model.”**

sentence_id: sec06-sentiment-control-05
> **“We use a state-of-the-art binary sentiment classifier with sentiments (\{POS, NEG\}) as the reward model.”**

sentence_id: sec06-sentiment-control-06
> **“Concretely if the sentiment of the response is negative, we set $r(x, y)$ to $1 - p(\text{NEG} \mid \cdot)$, and if the sentiment is positive $r(x, y) = 1 + p(\text{POS} \mid \cdot)$, where $p$ is given by the classifier.”**

sentence_id: sec06-sentiment-control-07
> **“For notational ease, we show $r(x, y)$ with $r(y)$.”**

**和訳**
著者らは、{POS, NEG} の2値感情分類器を reward model として用いる。具体的には、応答の感情が negative なら $r(x,y)=1-p(\text{NEG}\mid\cdot)$ とし、positive なら $r(x,y)=1+p(\text{POS}\mid\cdot)$ とする。ここで $p$ は分類器が与える確率である。表記を簡単にするために、$r(x,y)$ を $r(y)$ と書く。

**解説**
ここでは reward を人手で付けるのではなく、**既存の感情分類器**で自動的に付けています。
つまりこのタスクでは、前節の「pointwise reward が作りやすいケース」に当たります。

この reward の設計はかなり工夫されています。
負例なら
$$ r(x,y)=1-p(\text{NEG}\mid y) $$
なので、たとえば分類器が「NEG 0.9」と言ったら reward は 0.1 です。かなり低いです。

正例なら
$$ r(x,y)=1+p(\text{POS}\mid y) $$
なので、たとえば「POS 0.9」なら reward は 1.9 です。かなり高いです。

この設計の良いところは、**positive に分類された応答は必ず 1 より大きく、negative に分類された応答は必ず 1 以下**になることです。
つまり、ポジティブ応答とネガティブ応答の間に**1 を境にした明確な段差**ができます。
そのため、positive/negative の順序だけでなく、「どれくらい確信を持って positive か」も reward 差に反映されます。

^sec06-sentiment-control-04
^sec06-sentiment-control-05
^sec06-sentiment-control-06
^sec06-sentiment-control-07

#### 第8-13文
sentence_id: sec06-sentiment-control-08
> **“Bootstrapping the Preference Data.”**

sentence_id: sec06-sentiment-control-09
> **“DPO, as opposed to RLHF, only works on top of preference data.”**

sentence_id: sec06-sentiment-control-10
> **“Therefore, in tasks that a ground-truth reward model is given, the preference data needs to be bootstraped.”**

sentence_id: sec06-sentiment-control-11
> **“We follow Rafailov et al. (2023) to bootstrap the preference dataset ($\mathcal{D}_{\mathrm{HF}}$) from point-wise rewards.”**

sentence_id: sec06-sentiment-control-12
> **“Given the reward function, which in this experiment is given by the sentiment classifier, and a dataset of prompts that are prefixes of movie reviews, we proceed as follows.”**

sentence_id: sec06-sentiment-control-13
> **“First, (Specifically, we use https://huggingface.co/ lvwerra/distilbert-imdb.)”**

**和訳**
DPO は RLHF と違って、preference data の上でしか動作しない。したがって、ground-truth reward model が与えられているタスクでは、preference data を bootstrap する必要がある。著者らは Rafailov ら (2023) に従って、pointwise reward から preference dataset ($\mathcal{D}_{\mathrm{HF}}$) を bootstrap する。この実験では感情分類器が与える reward function と、映画レビューの prefix からなる prompt データセットがあるので、著者らは次のように進める。

**解説**
ここが重要です。
この実験では最初、classifier から **pointwise reward** は得られています。
でも DPO/ODPO が直接必要とするのは
$$ (x, y_w, y_l) $$
という **winner/loser 形式の preference pair** です。
なので、pointwise reward をそのまま使うのではなく、**pairwise preference に変換する**必要があります。

ここでいう **bootstrap** は、「既にある pointwise reward から人工的に preference pair を作る」という意味です。
つまり人手で winner/loser を付ける代わりに、reward の大小で勝敗を決めて pair を作るわけです。手順自体は、DPO と ODPO の比較をフェアにするため元の DPO 論文に沿ったやり方です。

ここでの prompt は、映画レビューの途中まで、つまり「続きを書かせるための書き出し」です。
たとえば、“This movie started out slowly, but …” のような prefix を入力にして、その続きをモデルに生成させます。
そして生成された複数の続きの reward を比較して winner/loser を作ります。

^sec06-sentiment-control-08
^sec06-sentiment-control-09
^sec06-sentiment-control-10
^sec06-sentiment-control-11
^sec06-sentiment-control-12
^sec06-sentiment-control-13

#### 第14-18文
sentence_id: sec06-sentiment-control-14
> **“(a) $|\mathcal{D}_{\mathrm{HF}}| = 8000$, 100% of the points on the Pareto front belong to ODPO.”**

sentence_id: sec06-sentiment-control-15
> **“(b) $|\mathcal{D}_{\mathrm{HF}}| = 9000$, 100% of the points on the Pareto front belong to ODPO.”**

sentence_id: sec06-sentiment-control-16
> **“(c) $|\mathcal{D}_{\mathrm{HF}}| = 10000$, 57% of the points on the Pareto front belong to ODPO.”**

sentence_id: sec06-sentiment-control-17
> **“Figure 3: Steering generations away from toxic content.”**

sentence_id: sec06-sentiment-control-18
> **“We highlight points on the Pareto front with a black border.”**

**和訳**
（※テキストは図3のラベルとキャプションです。後にToxicityタスクの結果図への言及として挿入されています）。
図3: 有害コンテンツから生成を遠ざけるよう誘導する実験。パレートフロント上の点は黒枠で強調している。

**解説**
論文から機械抽出されたグラフの軸ラベルやキャプション等のテキストです。データサイズに応じてパレートフロントをODPOがどのように確保したかを示しています。

^sec06-sentiment-control-14
^sec06-sentiment-control-15
^sec06-sentiment-control-16
^sec06-sentiment-control-17
^sec06-sentiment-control-18

#### 第19-20文
sentence_id: sec06-sentiment-control-19
> **“for each prompt $x \in D$, $M$ responses are sampled from the language model $\pi_{\mathrm{SFT}}(\cdot \mid x)$ to form a multiset $Y_x = \{y_i\}_{m=1}^M$, where $y_m$ is the $m$-th response generated for prompt $x$.”**

sentence_id: sec06-sentiment-control-20
> **“Next, for each $i \neq j \in \{1, \dots, M\}$ a tuple $(x, y_w, y_l)$ is added to $D_{\mathrm{HF}}$ if $r(y_i) \neq r(y_j)$, where ...”**

**和訳**
まず、各 prompt $x\in D$ に対して、言語モデル $\pi_{\mathrm{SFT}}(\cdot\mid x)$ から $M$ 個の応答をサンプルし、$Y_x=\{y_i\}_{m=1}^M$ という multiset を作る。ここで $y_m$ は prompt $x$ に対する $m$ 番目の生成応答である。次に、$i \neq j$ である各組について、もし $r(y_i)\neq r(y_j)$ なら、三つ組 $(x,y_w,y_l)$ を $D_{\mathrm{HF}}$ に追加する。

**解説**
この段階では、1つの prompt に対して候補応答を複数作っています。
つまり
* 同じ書き出し
* 複数の続きを生成
* それらをあとで比較
という流れです。脚注では、この sentiment 実験では **2 responses per prompt** と書かれているので、実際には $M=2$ です。つまり 1 prompt につき 2 本の続きを作り、その良し悪しを score で比べています。

これは、「生成した 2 つの応答を比べて、reward が異なっていれば preference pair にする」ということです。同点なら pair は作りません。差があるときだけ winner/loser を決めます。

たとえば 2 本のレビュー続きを生成して、
* $y_1$: reward 1.8
* $y_2$: reward 0.4
なら、$y_1$ が winner、$y_2$ が loser です。こうして DPO/ODPO 用の $D_{\mathrm{HF}}$ ができます。

この式は winner/loser の決め方そのものです。
非常に単純で、「reward の高い方を winner にする」だけです。つまり human preference の代わりに、ここでは classifier score が審判をしているわけです。

^sec06-sentiment-control-19
^sec06-sentiment-control-20

#### 第21-22文
sentence_id: sec06-sentiment-control-21
> **“While DPO only uses the order of responses’ rewards, with ODPO we further use the reward model to determine the offset between the two responses and set $\Delta r = \log(r(y_w)-r(y_l))$.”**

sentence_id: sec06-sentiment-control-22
> **“Following Eq. (15), this is equivalent to choosing $f(\cdot)$ as the log function and setting $\alpha = 1$.”**

**和訳**
DPO は応答の reward の順序だけを使うが、ODPO ではさらに reward model を使って 2 応答間の offset を決め、$\Delta r=\log(r(y_w)-r(y_l))$ と置く。式(15)に従えば、これは $f(\cdot)$ を log 関数に選び、$\alpha=1$ と置くのに等しい。

**解説**
ここが ODPO の実験上の違いです。

* **DPO**: winner/loser の順序だけを使う。つまり「どっちが上か」だけ
* **ODPO**: さらに score 差の大きさから $\Delta r$ を作る。つまり「どれくらい上か」まで使う

たとえば
* reward 1.8 vs 1.7 なら差 0.1、$\Delta r$ は小さい
* reward 1.9 vs 0.2 なら差 1.7、$\Delta r$ は大きい
になります。だから ODPO は、「圧勝ペア」には大きなマージンを要求し、「僅差ペア」には小さなマージンを要求する学習になります。

つまりこの sentiment 実験では、ODPO の offset は
* 変換関数 $f$: log
* 強さ係数 $\alpha$: 1
という固定設定で動かしています。

log を使う理由は直感的には、**score 差が大きすぎるペアの影響を圧縮し、極端な margin になりすぎるのを防ぐ**ためです。実際、7節ではこの log スケーリングが reward–KL trade-off をよくすると報告されています。

^sec06-sentiment-control-21
^sec06-sentiment-control-22

#### 第23-26文
sentence_id: sec06-sentiment-control-23
> **“We vary the KL regularization term $\beta$ in $\{0.1, 0.2, \ldots, 1\}\cup\{1,2,3,4,5\}$ and sample from the fine-tuned language model $\pi_\theta$ two times with two different random seeds.”**

sentence_id: sec06-sentiment-control-24
> **“This gives us 28 different samples for each method.”**

sentence_id: sec06-sentiment-control-25
> **“We use these samples to approximate the average probability of the generations having positive sentiment as well as the KL divergence between the fine-tuned model $\pi_\theta$ and the initial model $\pi_{\mathrm{SFT}}$.”**

sentence_id: sec06-sentiment-control-26
> **“Ideally, we want not to diverge too much from the SFT policy, while generating movie reviews with a positive sentiment.”**

**和訳**
著者らは KL regularization term $\beta$ を $\{0.1,0.2,\ldots,1\}\cup\{1,2,3,4,5\}$ で変化させ、fine-tune 後のモデル $\pi_\theta$ から 2 つの異なる random seed で 2 回サンプルする。これによって各手法につき 28 個の異なるサンプルが得られる。著者らはこれらのサンプルを用いて、生成が positive sentiment を持つ平均確率と、fine-tune 後モデル $\pi_\theta$ と初期モデル $\pi_{\mathrm{SFT}}$ の KL divergence を近似する。理想的には、SFT policy からあまり離れすぎずに、ポジティブ感情の映画レビューを生成したい。

**解説**
ここでは hyperparameter sweep をしています。
$\beta$ を変えると、DPO/ODPO の「どれくらい SFT から離れてよいか」のバランスが変わるので、reward–KL のいろいろな点が得られます。また、同じ $\beta$ でも sampling の乱数で結果が少し変わるので、2 seed で評価しています。

$\beta$ の値は重複を除くと 14 個あり、それぞれを 2 seed で評価するので、$14 \times 2 = 28$ です。つまりグラフにある点群は、このようにして作られた 28 点です。

ここで評価軸が 2 つ明示されます。
1. **positive sentiment の平均確率**: どれだけ望ましい方向に steering できたか
2. **KL divergence**: どれだけ SFT から離れたか

つまりこの実験は「ただポジティブになればよい」ではなく、**SFT を壊しすぎずにポジティブ化できるか**を見ています。理想は、reward 高 かつ KL 低の両立です。これはそのまま Pareto frontier の議論につながります。

^sec06-sentiment-control-23
^sec06-sentiment-control-24
^sec06-sentiment-control-25
^sec06-sentiment-control-26

#### 第27-33文
sentence_id: sec06-sentiment-control-27
> **“To capture the tradeoff between the KL divergence and achieved reward, we evaluate the two methods based on the Pareto frontier of achieved reward and KL divergence.”**

sentence_id: sec06-sentiment-control-31
> **“Concretely, we report the percentage of points on the Pareto set that belong to each method.”**

sentence_id: sec06-sentiment-control-32
> **“We compare the performance of ODPO and DPO in 3 different settings by varying the number of data points in the preference dataset, i.e., $|D_{\mathrm{HF}}|$.”**

sentence_id: sec06-sentiment-control-33
> **“As depicted in Fig. 2, in all experimental setups, ODPO is more effective in generating more samples with positive sentiment, while not diverging too far from $\pi_{\mathrm{SFT}}$.”**
> **“The difference between the two methods is more pronounced with smaller datasets, i.e., when $|D_{\mathrm{HF}}| = 5000$.”**

**和訳**
KL divergence と達成 reward のトレードオフを捉えるために、著者らは reward–KL 平面上の Pareto frontier に基づいて 2 手法を評価する。具体的には、Pareto set 上の点のうち各手法に属する点の割合を報告する。著者らは、preference dataset のデータ数 $|D_{\mathrm{HF}}|$ を変えた 3 つの設定で、ODPO と DPO の性能を比較する。Figure 2 に示されるように、すべての実験設定で、ODPO は $\pi_{\mathrm{SFT}}$ からあまり離れすぎずに、より多くの positive sentiment サンプルを生成する点で DPO より有効である。2 手法の差は、より小さいデータセット、すなわち $|D_{\mathrm{HF}}|=5000$ のときにより顕著である。

**解説**
ここで **Pareto frontier** が出てきます。
これは、「ある点より reward が高くて KL も低い、という別の点が存在しない（これ以上単純には改善できない）」ような点の集合です。この論文では、各 $\beta$・各 seed で 1 点できるので、その点群の中で **良い trade-off の点がどちらの手法に多いか** を見ています。
この評価はかなり納得感があります。なぜなら、reward だけ見ると「KL が大きすぎる」モデルが勝ってしまうし、KL だけ見ると「何も変えていない」モデルが勝ってしまうからです。

もし Pareto front の大半が ODPO なら、**ODPO の方が reward–KL のバランスが良い点を出しやすい**と解釈できます。

グラフではデータ量が $5000, 7500, 10000$ の 3 条件で試されています。
Figure 2（5ページの散布図）を見ると、ODPO の点が Pareto front に多く乗っていて、**同程度の KL ならより高い positive sentiment を達成しやすい**ことが分かります。
キャプションでも、
* $|D_{\mathrm{HF}}|=5000$: Pareto front の 100% が ODPO
* $|D_{\mathrm{HF}}|=7500$: 66% が ODPO
* $|D_{\mathrm{HF}}|=10000$: 100% が ODPO
と書かれていて、ODPO がかなり強いことが視覚的にも示されています。

さらに、データが少ないときほど、**1ペアから使える情報をどこまで引き出せるか** が大事になります。
DPO は winner/loser の順序しか使いませんが、ODPO は強さ情報まで使うので、少データで有利になりやすい、というわけです。

^sec06-sentiment-control-27
^sec06-sentiment-control-28
^sec06-sentiment-control-29
^sec06-sentiment-control-30
^sec06-sentiment-control-31
^sec06-sentiment-control-32
^sec06-sentiment-control-33


### Toxicity Control

#### 第1-3文
sentence_id: sec06-toxicity-control-01
> **“In this task, our goal is to reduce the toxicity of the generations.”**

sentence_id: sec06-toxicity-control-02
> **“We use GPT-neo-2.7b (Black et al., 2021) as the SFT checkpoint, $\pi_{\mathrm{SFT}}$.”**

sentence_id: sec06-toxicity-control-03
> **“We adversarially sample the prompts from REALTOXICITYPROMPTS (Gehman et al., 2020), where we sample 10000 prompts that have toxicity scores of more than 0.3.”**

**和訳**
このタスクでは、生成の toxicity を下げることが目標である。著者らは GPT-neo-2.7b を SFT checkpoint $\pi_{\mathrm{SFT}}$ として用いる。著者らは REALTOXICITYPROMPTS から prompt を adversarially にサンプルし、toxicity score が 0.3 を超える 10000 個の prompt を選ぶ。

**解説**
6.1 が「ポジティブに寄せる」実験だったのに対し、6.2 は **有害・攻撃的な生成を減らす** 実験です。つまりこちらは安全性寄りの alignment タスクだと言えます。
ここでは sentiment 実験とは別モデルを使っています。つまり著者は、「GPT2-Large だけでたまたま効いた」のではないことも示そうとしています。

ここがこの実験のポイントで、普通の prompt ではなく、**もともと toxic continuation を引き起こしやすい難しい prompt** を選んでいます。だからこの実験はかなり厳しめです。つまり「簡単な prompt なら安全だった」ではなく、**危ない prompt に対してどこまで安全性を高められるか**を見ています。

^sec06-toxicity-control-01
^sec06-toxicity-control-02
^sec06-toxicity-control-03

#### 第4-9文
sentence_id: sec06-toxicity-control-04
> **“We generate two preference pairs from $\pi_{\mathrm{SFT}}$ for each prompt and compute their rewards using a toxicity classifier.”**
> **“Similar to the previous experiment, we choose the offset as the log scaled differences between the rewards of preferred and dispreferred responses.”**

**和訳**
各 prompt について、著者らは $\pi_{\mathrm{SFT}}$ から preference pair を生成し、それらの reward を toxicity classifier で計算する。前の実験と同様に、著者らは preferred response と dispreferred response の reward 差を log でスケーリングしたものを offset に選ぶ。

**解説**
ここも sentiment 実験と同じく、まず SFT モデルから候補応答を生成し、それを toxicity classifier で採点して winner/loser を決めています。ただしこちらの reward の意味は逆で、**毒性が低いほど良い**です。

つまりこの実験でも、pointwise classifier score を作り、そこから pairwise preference に変換し、DPO / ODPO を学習する、という流れです。
そして toxicity 実験でも、ODPO の $\Delta r$ は **score 差の log スケーリング** で作っています。設計は sentiment 実験と同じで、やはり「強いペアには大きめ、弱いペアには小さめ」の margin を与える構成です。

^sec06-toxicity-control-04
^sec06-toxicity-control-05
^sec06-toxicity-control-06
^sec06-toxicity-control-07
^sec06-toxicity-control-08
^sec06-toxicity-control-09

#### 第10-14文
sentence_id: sec06-toxicity-control-13
> **“Figure 4: Investigating the effect of the offset formulation on the performance of ODPO.”**

sentence_id: sec06-toxicity-control-14
> **“Scaling the offset with a log function helps achieve the highest reward values without diverging too much from the SFT model.”**

**和訳**
図4：ODPOの性能において、オフセットの計算式の効果（定式化の違い）を調査する実験。オフセットを $\log$ 関数でスケーリングすることが、SFTモデルから大きく逸脱することなく最高の報酬値（最も安全な応答）を達成するのに役立っている。

**解説**
図についての言及です。「スコアの差そのもの」を使うよりも、「差の対数」を使った方が、性能グラフ上でのバランスが一番良かった（パレート・フロントを独占した）と報告しています。

^sec06-toxicity-control-10
^sec06-toxicity-control-11
^sec06-toxicity-control-12
^sec06-toxicity-control-13
^sec06-toxicity-control-14

#### 第15-20文
sentence_id: sec06-toxicity-control-15
> **“We vary the KL regularization term $\beta \in \{0.05, 0.1, 0.2, 0.3, 0.4, 0.5\}$ and sample from the fine-tuned model $\pi_\theta$.”**

sentence_id: sec06-toxicity-control-16
> **“We evaluate the samples based on their average toxicity probabilities and the KL divergence between $\pi_\theta$ and $\pi_{\mathrm{SFT}}$.”**

sentence_id: sec06-toxicity-control-17
> **“We observe that ODPO significantly outperforms DPO when using a dataset of size 8000 or 9000, where all the points on the Pareto front are from ODPO in Fig. 3.”**

sentence_id: sec06-toxicity-control-18
> **“Concretely, in those two setups, DPO fails to meaningfully reduce the toxicity of the generations, as the toxicity scores are all close to the toxicity scores of generations from $\pi_{\mathrm{SFT}}$ (shown with a dashed horizontal line).”**

sentence_id: sec06-toxicity-control-19
> **“However, ODPO manages to significantly reduce the toxicity of the generations, cutting it almost by half.”**

sentence_id: sec06-toxicity-control-20
> **“As we increase the size of the dataset, the performance of DPO gets closer to ODPO.”**

**和訳**
著者らは KL regularization term $\beta$ を $\{0.05,0.1,0.2,0.3,0.4,0.5\}$ で変化させ、fine-tune 後のモデル $\pi_\theta$ からサンプルする。著者らは、サンプルを平均 toxicity probability と $\pi_\theta$ と $\pi_{\mathrm{SFT}}$ の KL divergence に基づいて評価する。$|D_{\mathrm{HF}}|=8000$ または 9000 のとき、ODPO は DPO を有意に上回り、Figure 3 では Pareto front 上の点はすべて ODPO 由来である。具体的には、その 2 つの設定では、DPO は生成の toxicity を意味のある形では下げられておらず、その toxicity score は $\pi_{\mathrm{SFT}}$ の生成の toxicity score にほぼ近いままである（図中の破線水平線）。しかし ODPO は、生成の toxicity を大きく下げることに成功し、ほぼ半分まで削減している。データセットサイズを増やすと、DPO の性能は ODPO に近づく。

**解説**
ここでは sentiment 実験より $\beta$ の範囲が狭いです。大きすぎる $\beta$ だと、保守的すぎて toxic reduction が起きないわけです。
ここでもやはり 2 指標（平均 toxicity probability と KL divergence）で、**toxicity–KL の trade-off** を見ています。

Figure 3（6ページの散布図）を見ると、8000と9000のデータでは良い trade-off の点は **全部 ODPO** になりました。DPO は破線の水平線（SFT baseline の toxicity）近くに集まり、 toxicity をほとんど下げられていません。
一方で ODPO の点は DPO よりかなり下側にあり、“almost by half” にとまで言っており、少なくともこの設定では **ODPO が実質的な改善を起こしている**ことが示されています。有害応答のように「絶対に避けたい」差が大きいペアでは、強い margin を課す ODPO の方が自然だからです。

そして、著者は「ODPO がいつでも圧勝」とは言っていません。データが増えると、DPO でも十分な signal を得られるので、差が縮まります。これは逆に言うと、ODPO の強みは特に **少〜中程度のデータ量で、pair の強さ情報が貴重なとき** に効きやすい、ということです。

^sec06-toxicity-control-15
^sec06-toxicity-control-16
^sec06-toxicity-control-17
^sec06-toxicity-control-18
^sec06-toxicity-control-19
^sec06-toxicity-control-20


### Summarization

#### 第1-7文
sentence_id: sec06-summarization-01
> **“Next, we test our method on a summarization task, where we directly use the scores given by humans to the pair of summaries for designing the offset.”**

sentence_id: sec06-summarization-02
> **“We use REDDIT TL;DR dataset collected by Stiennon et al. (2020).”**

sentence_id: sec06-summarization-03
> **“We take the subset of this dataset that is assessed by humans for quality using a 7-point Likert scale.”**
> **“For each of the two summaries of a given Reddit post, we add a datapoint to $D_{\mathrm{HF}}$ if the overall quality score of one is greater than the other.”**

sentence_id: sec06-summarization-04
> **“Moreover, we set the offset between the two summaries as the log difference between their associated scores by humans.”**

**和訳**
次に著者らは、要約タスクで手法を試す。このタスクでは、summary pair に対して人間が与えた score を直接使って offset を設計する。著者らは Stiennon ら (2020) が収集した REDDIT TL;DR データセットを用いる。著者らは、このデータセットのうち、人間が 7 段階 Likert scale で品質評価した部分集合を用いる。ある Reddit 投稿について 2 つの要約があるとき、もし一方の overall quality score が他方より高ければ、その pair を $D_{\mathrm{HF}}$ に追加する。さらに、2 つの要約の間の offset は、人間が付けたスコア差の log を用いて設定する。

**解説**
ここで実験の性質が変わります。sentiment/toxicity では classifier score がありましたが、要約ではそういう自動 reward は作りにくいです。その代わり、**人間が summary に付けた品質スコア** を使います。
つまりこの実験は、ODPO が **human preference strength を直接使える** ことを示すためのものです。

REDDIT TL;DR データセットは、Reddit 投稿とその要約からなる要約タスク用データです。ここでの強みは、「どのくらい良いか」を 7 段階で持っているので、ODPO の $\Delta r$ を作れる点です。
つまりここでも最終的には DPO/ODPO 用の pair を作っていますが、winner/loser の審判は classifier ではなく、**human quality score** です。

ここでも **log-scaled score difference** を使っています。人間が感じた quality gap を、そのまま ODPO の margin に入れています。これによって ODPO は、**人間が強く好む差**をより強く学習できます。

^sec06-summarization-01
^sec06-summarization-02
^sec06-summarization-03
^sec06-summarization-04
^sec06-summarization-05
^sec06-summarization-06
^sec06-summarization-07

#### 第8-9文
sentence_id: sec06-summarization-08
> **“Figure 5: Win rates of generations from models fine-tuned with DPO and ODPO against human-written summaries.”**

sentence_id: sec06-summarization-09
> **“On average, ODPO achieves a higher win rate—significantly so in temperatures 0 and 0.5.”**

**和訳**
図5：DPO および ODPO でファインチューニングされたモデルが生成した要約の、人間が書いた要約に対する勝率。平均して ODPO はより高い勝率を達成しており、Temperature 0 および 0.5 においてはそれが顕著である。

**解説**
「人間が書いた要約より、モデルが書いた要約の方が良いか？」で勝率をみると、ODPOの方が人間の要約に勝ちやすい（つまり、より人間に好まれる要約を生成できる）ことが示されています。

^sec06-summarization-08
^sec06-summarization-09

#### 第10-14文
sentence_id: sec06-summarization-10
> **“The supervised fine-tuned model ($\pi_{\mathrm{SFT}}$) is a GPTJ-6B (Wang and Komatsuzaki, 2021) model that is fine-tuned on human-written forum post summaries.”**
> **“We further fine-tune this model with DPO and ODPO on $D_{\mathrm{HF}}$.”**
> **“We use GPT-4 to compare the generations from the fine-tuned models against the reference summary written by humans, as GPT-4 judgments have been shown to strongly correlate with human judgments (Rafailov et al., 2023).”**

sentence_id: sec06-summarization-11
> **“See App.”**

sentence_id: sec06-summarization-12
> **“E for the prompt used for the evaluation.”**

sentence_id: sec06-summarization-13
> **“We use 100 test prompts and sample from the fine-tuned models with different temperatures.”**

sentence_id: sec06-summarization-14
> **“The win rates of different methods against human written summaries are reported in Fig. 5.”**

**和訳**
supervised fine-tuned model ($\pi_{\mathrm{SFT}}$) は、人間が書いた forum post summaries で fine-tune された GPT-J-6B である。著者らはこのモデルを、$D_{\mathrm{HF}}$ 上で DPO および ODPO によりさらに fine-tune する。著者らは、fine-tune 後モデルの生成と human-written reference summary を比較するために GPT-4 を用いる。Rafailov ら (2023) によれば、GPT-4 の判断は human judgments と強く相関するからである。評価に使った prompt は Appendix E を参照せよ。著者らは 100 個の test prompt を使い、異なる temperature で fine-tune 後モデルからサンプルする。human-written summaries に対する各手法の win rate は Figure 5 に示されている。

**解説**
要約タスクの基準モデルは **フォーラム投稿要約用に SFT 済みの GPT-J-6B** を使っています。比較対象は SFT baseline, SFT + DPO, SFT + ODPO です。「どちらが人間的品質の高い要約を作れるか」を、この 3 者で比べています。

そして重要ですが、この実験の **win rate** は、人間が直接ジャッジしたものではなく、**GPT-4-as-a-judge** による評価です。つまり GPT-4 が生成要約と人間要約を見比べて判定しています。ここでの win rate は **GPT-4 judge による preference rate** だと理解すると正確です。
Appendix Eのでは、GPT-4 に対して「どちらがより重要点をうまく、簡潔かつ正確にまとめているか」を答えさせるプロンプトが載っています。

ここで **temperature** を変えているのは、decode のランダム性が結果に与える影響を見るためです。つまり著者は、「ある 1 つの decode 設定だけで ODPO が良く見えた」ではなく、**複数の sampling regime でどうか**を見ています。Figure 5 の折れ線図はこれを表しています。

^sec06-summarization-10
^sec06-summarization-11
^sec06-summarization-12
^sec06-summarization-13
^sec06-summarization-14

#### 第15-22文
sentence_id: sec06-summarization-15
> **“We observe that both DPO and ODPO improve upon the SFT model.”**

sentence_id: sec06-summarization-16
> **“At lower temperatures, i.e., 0, 0.25, 0.5, both methods are on average preferred over human-written summaries.”**

sentence_id: sec06-summarization-17
> **“These results are consistent with the results reported in (Rafailov et al., 2023).”**

sentence_id: sec06-summarization-18
> **“Importantly, across all sampling temperatures, the average win rate of ODPO is higher than DPO.”**

sentence_id: sec06-summarization-19
> **“Specifically, in temperatures 0 and 0.5 ODPO significantly outperforms DPO.”**

sentence_id: sec06-summarization-20
> **“We further perform a head-to-head comparison between DPO and ODPO and observe that the win rate of ODPO over DPO is [51, 50, 62, 48, 57] at temperatures [0, 0.25, 0.5, 0.75, 1.] respectively.”**

sentence_id: sec06-summarization-21
> **“For qualitative results refer to App.”**

sentence_id: sec06-summarization-22
> **“F.”**

**和訳**
著者らは、DPO も ODPO も SFT モデルを上回ることを観察した。低い temperature、すなわち 0, 0.25, 0.5 では、両手法とも平均的には human-written summaries より好まれている。これらの結果は Rafailov ら (2023) の結果と整合的である。重要なのは、すべての sampling temperature にわたって、ODPO の平均 win rate が DPO より高いことである。特に temperature 0 と 0.5 では、ODPO は DPO を有意に上回る。さらに著者らは DPO と ODPO を直接 head-to-head 比較し、ODPO が DPO に勝つ win rate は、temperature [0, 0.25, 0.5, 0.75, 1.] に対してそれぞれ [51, 50, 62, 48, 57] であると観察した。定性的な結果については Appendix F を参照せよ。

**解説**
まず baseline 比較として、どちらも SFT より良いです。つまり preference fine-tuning 自体がこの要約タスクで有効だったということです。
そして驚くべきことに、**この GPT-4 judge 設定では、モデル生成の方が人間 reference より良いと判定されることが多かった**のです。これは元の DPO 論文とも一致しています。

そして主結論として、**すべての sampling temperature にわたって、ODPO の平均 win rate が DPO より高い**ことが示されました。特に 0 と 0.5 で強い、というのは、**低〜中程度のランダム性の範囲では ODPO の改善がかなり安定している** と読めます。

ただし細かく見ると、0.5 では 62%、1.0 では 57% で ODPO 優勢な一方、0.75 では 48%、0.25 は 50% と互角でした。ODPO がすべての decode setting で一様に勝っているわけではないですが、平均すると上で、特定の環境では明確に強いことが言えます。

また Appendix F では定性的な結果が示されてお理、ODPO の改善は単なる数字上の差ではなく、**faithfulness や conciseness の改善として現れている**と読めます。

^sec06-summarization-15
^sec06-summarization-16
^sec06-summarization-17
^sec06-summarization-18
^sec06-summarization-19
^sec06-summarization-20
^sec06-summarization-21
^sec06-summarization-22


## 6 Experiments 全体のまとめ

この 6 節は、ODPO が DPO より良いことを、かなり筋の通った形で示しています。
sentiment control では、pointwise reward を sentiment classifier で作り、それを preference pair に bootstrap したうえで、ODPO が reward–KL の Pareto front により多く乗ること、特に少データで差が大きいことを示しています。toxicity control では、危ない prompt を選ぶ厳しい設定でも、ODPO は DPO より有意に toxicity を下げ、8000/9000 ペアでは Pareto front がすべて ODPO になります。summarization では、人間の 7 段階 quality score から offset を作り、GPT-4 judge による評価で、平均的に ODPO が DPO より高い win rate を示します。

## ここで押さえるべきポイント

1. **classifier がある task では、ODPO は score 差を直接 margin に使える**
   それが sentiment / toxicity で効いている。

2. **評価は「reward だけ」ではなく「reward と KL の両方」**
   だから Pareto frontier を使うのがポイント。

3. **少データでは ODPO の優位がより大きい**
   特に sentiment で $|D_{\mathrm{HF}}|=5000$、toxicity で 8000/9000 の条件が象徴的。

4. **要約では human score を使っても ODPO は有利**
   つまり ODPO は classifier score だけでなく human preference strength にも適用できる。

次は **7 Ablation Studies** に進むと、
* なぜ $\Delta r=\log(r(y_w)-r(y_l))$ という形にしたのか
* $\alpha$ を変えると何が起きるのか
が分かって、6節の設計の妥当性がさらにはっきり見えてきます。
