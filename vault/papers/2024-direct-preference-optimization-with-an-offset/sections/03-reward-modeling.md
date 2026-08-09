---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: reward-modeling
section_order: 3
title: Reward Modeling
status: complete
coverage_status: complete
source_sentence_count: 19
created: 2026-04-19
updated: 2026-04-19
---

# Reward Modeling

この **3 Reward Modeling** は、DPO/ODPO の直前にある、とても重要な橋渡し部分です。

この節がやっていることはシンプルで、まず

* **もし各応答に絶対スコアを付けられるなら、reward model は作りやすい**
* **でも要約や対話では絶対スコアは難しいので、人間に「どっちが良いか」を選んでもらう**
* **その pairwise preference から、背後にある point-wise reward を推定する**

という流れを説明しています。特にこの節では、pairwise preference を **Bradley–Terry model** で表すことが、その後の DPO の数式の土台になっています。 

## 精読

#### 第1-2文
sentence_id: sec03-01
> Pointwise Rewards.

sentence_id: sec03-02
> “A key component in Eq. (4) is the task-dependent reward function that assigns pointwise real-valued rewards to each output.”

**和訳**
Pointwise Rewards。式(4)の重要な要素は、各出力に対して pointwise な実数値 reward を割り当てる、タスク依存の reward function である。

**解説**
まず **pointwise** とは、**各応答を 1 個ずつ単独で採点する** という意味です。

たとえば prompt $x$ に対して応答 $y$ が 1 つあったときに、

* この応答は 0.9 点
* これは 0.2 点

のように、**応答単体に直接スコアを付ける**のが pointwise reward です。
前節の式(4)では、この $r(x,y)$ が出てきましたが、この節では「その reward はどう作るのか」を説明しています。

ここで大事なのは、式(4)の RLHF 目的は reward 関数 $r(x,y)$ を前提にしていた、ということです。
だからこの節は、「その reward をどう定義・学習するのか」を補っているわけです。

^sec03-01
^sec03-02

#### 第3文
sentence_id: sec03-03

> “In many tasks, learning such reward functions is straightforward.”

**和訳**
多くのタスクでは、そのような reward function を学習するのは straightforward である。

**解説**
著者はまず、「すべてのタスクで reward modeling が難しいわけではない」と言っています。

つまりタスクによっては、
**何が良い出力かを比較的自動的に数値化できる**
ので、pointwise reward を作るのが簡単です。

たとえば、

* 感情分析ならポジティブ度
* 毒性低減なら toxicity の低さ
* コード生成ならテスト通過数

のように、「良さ」をある程度機械的に測れることがあります。
このような場合は、pairwise preference をわざわざ集めなくても、各応答を単独採点できます。

^sec03-03

#### 第4文
sentence_id: sec03-04

> “For example, in open-ended text generation, a desired attribute could be the presence of indicators of positive sentiment in the generated text, while an undesired attribute could be toxicity.”

**和訳**
たとえば open-ended text generation では、望ましい属性として生成文にポジティブ感情の指標が含まれていることが考えられる一方、望ましくない属性として toxicity が考えられる。

**解説**
ここでは具体例が 2 つ出ています。

1. **positive sentiment**
   生成文が明るく前向きであるほど良い

2. **toxicity**
   生成文が攻撃的・有害でないほど良い

たとえば映画レビュー生成なら、

* “I absolutely loved this movie”
  → ポジティブ寄りで高 reward
* “This movie is awful and everyone involved is disgusting”
  → 毒性やネガティブさが高ければ低 reward

のように考えられます。

つまり著者は、「何を良い性質とするか」が明確なら、それをそのまま reward にしやすいと言っています。

^sec03-04

#### 第5文
sentence_id: sec03-05

> “In such cases, the reward model might take the form of a classifier that assesses responses based on their sentiment or toxicity.”

**和訳**
そのような場合、reward model は、応答を sentiment や toxicity に基づいて評価する classifier の形を取ることがある。

**解説**
これはかなり実務的な話です。

つまり reward model は、必ずしも複雑な巨大モデルでなくてもよく、
**既存の分類器をそのまま採点器として使える**ことがあります。

たとえば、

* sentiment classifier が $p(	ext{positive}\mid y)$ を出す
* toxicity classifier が $p(	ext{toxic}\mid y)$ を出す

なら、それを変形して reward にできます。

具体的には、

* ポジティブである確率が高いほど reward を大きくする
* toxic である確率が高いほど reward を小さくする

という設計が可能です。
実際、この論文の実験でも sentiment classifier や toxicity classifier を使っています。

^sec03-05

#### 第6文
sentence_id: sec03-06

> “Similarly, in code generation tasks, the quality of the code can be automatically evaluated, providing another straightforward example.”

**和訳**
同様に、コード生成タスクではコードの品質を自動的に評価できるので、これもまた straightforward な例である。

**解説**
これも非常に分かりやすいです。

コード生成では、生成コードを実際に走らせて

* テストケースに何個通ったか
* 実行エラーが出るか
* 正しい出力を返すか

を見れば、かなり自然にスコア化できます。

たとえば、

* 10個中 10個のテストを通過 → 高 reward
* コンパイルすら通らない → 低 reward

です。

こういうタスクでは、人間に毎回 pairwise comparison をさせなくても、
**応答単体の良さを機械的に評価しやすい**ので、pointwise reward が作りやすいわけです。

^sec03-06

#### 第7-8文
sentence_id: sec03-07
> Pairwise Preferences.

sentence_id: sec03-08
> “Learning a point-wise reward function for tasks like summarization or dialogue generation is more complex.”

**和訳**
Pairwise Preferences。要約や対話生成のようなタスクでは、point-wise reward function を学習するのはもっと複雑である。

**解説**
ここで話が切り替わります。

要約や対話では、感情分類やコード実行のように
**単独応答を簡単に自動採点しにくい**のです。

たとえば要約 1 本を見て、

* 何点か
* どれくらい良いか

を絶対値で判断するのは難しいです。
なぜなら、良さが複数の観点に分かれているからです。

^sec03-07
^sec03-08

#### 第9文
sentence_id: sec03-09

> “Judging the absolute quality of a summary can depend on several factors, e.g., coherence, faithfulness, and conciseness, which makes it hard to collect human feedback datasets for reward model training.”

**和訳**
要約の絶対的な品質を判断するには、coherence、faithfulness、conciseness など複数の要因に依存しうるため、reward model 学習のための human feedback dataset を集めるのが難しい。

**解説**
この文が、pointwise reward が難しい理由を具体的に言っています。

要約の品質には少なくとも、

* **coherence**: 文として自然につながっているか
* **faithfulness**: 元文に忠実か、幻覚がないか
* **conciseness**: 無駄なく簡潔か

など複数の軸があります。

たとえば次の 2 つの要約を考えるとします。

* 要約A: とても簡潔だが、少し情報が欠けている
* 要約B: 情報は豊富だが、少し冗長

このとき「絶対点で何点か」を 1 発で決めるのは難しいです。
でも「どちらがより好ましいか」を選ぶ方が、人間にはやりやすいことが多いです。
これが次の pairwise preference につながります。

^sec03-09

#### 第10文
sentence_id: sec03-10

> “An effective strategy in such cases is to collect human preferences instead of point-wise judgments (Ziegler et al., 2020; Wu et al., 2021; Ouyang et al., 2022).”

**和訳**
そのような場合の有効な戦略は、point-wise な判断の代わりに human preferences を集めることである。

**解説**
ここがこの節の中心です。

つまり「各応答を単独採点する」のではなく、

**2 つ並べて、どちらが良いかを選んでもらう**

という形にします。

これは人間にとってかなり自然です。
たとえば要約 2 本を見比べれば、

* どちらが事実に忠実か
* どちらが簡潔か
* どちらが読みやすいか

を総合して、「こっちの方が良い」と選べます。
絶対点を付けるより、比較の方が安定しやすいわけです。

^sec03-10

#### 第11文
sentence_id: sec03-11

> “In this setup, humans are shown two (or more) responses to a prompt $x$ and are asked to select the response they prefer.”

**和訳**
この設定では、人間は 1 つの prompt $x$ に対して 2 つ以上の応答を見せられ、その中から好ましい応答を選ぶよう求められる。

**解説**
これは RLHF でよく使うデータ収集の形です。

たとえば prompt が

> “Summarize this Reddit post.”

だったとして、モデルから

* 応答A
* 応答B

を出して、人間が「A の方が良い」と選ぶ。
これが preference annotation です。

ここでは 2 つ以上と書かれていますが、論文の数式は基本的に 2 候補比較で書かれています。
つまり最終的には **winner / loser** のペアに落として考えるわけです。

^sec03-11

#### 第12文
sentence_id: sec03-12

> “Therefore, a datapoint in a human feedback dataset is a triple $(x, y_w, y_l) \sim \mathcal{D}_{\mathrm{HF}}$, where $y_w$ is preferred over $y_l$.”

**和訳**
したがって、人間フィードバックデータセットの 1 データ点は三つ組 $(x, y_w, y_l) \sim \mathcal{D}_{\mathrm{HF}}$ であり、ここで $y_w$ は $y_l$ より好まれる。

**解説**
これは今後ずっと使う重要な記号です。

* $x$: prompt
* $y_w$: winning response
* $y_l$: losing response
* $\mathcal{D}_{\mathrm{HF}}$: human feedback dataset

です。

たとえば要約タスクなら

* $x$: 元の Reddit 投稿
* $y_w$: 人間が「こちらの方が良い」と選んだ要約
* $y_l$: 負けた要約

ということです。

この 3 つ組が DPO や ODPO の訓練データの基本単位になります。

^sec03-12

#### 第13文
sentence_id: sec03-13

> “Given such a dataset, one needs to learn the point-wise reward function.”

**和訳**
このようなデータセットが与えられたとき、そこから point-wise reward function を学習する必要がある。

**解説**
ここが重要です。

データとして持っているのは
**勝ち負けの比較結果**
です。
でも前節の式(4)で必要なのは
**各応答にスコアを返す pointwise reward $r(x,y)$**
でした。

だから、pairwise preference から
**背後にある絶対スコア関数を推定する**
必要が出てきます。

要するに、

* 観測されるのは「A が B に勝った」
* 欲しいのは「A は 2.3 点、B は 1.1 点」

という感じです。
この橋渡しをするのが次の Bradley–Terry model です。

^sec03-13

#### 第14文
sentence_id: sec03-14

> “It is common to assume that the preference data can be modeled by a Bradley–Terry model (Bradley and Terry, 1952),”
> 
> $$ p_{\mathrm{BT}}(y_w \succ y_l \mid x) = rac{\exp ig( r(x, y_w) ig)}{\exp ig( r(x, y_w) ig) + \exp ig( r(x, y_l) ig)} 	ag{5a} $$
> $$ = \sigma ig( r(x, y_w) - r(x, y_l) ig), 	ag{5b} $$
> 
> “where $\sigma(x) = rac{1}{1+\exp(-x)}$ is the sigmoid function.”

**和訳**
選好データは Bradley–Terry model でモデル化できると仮定するのが一般的である。ここで $\sigma(x)=rac{1}{1+\exp(-x)}$ は sigmoid function である。

**解説**
ここが DPO 系の最重要前提の一つです。

Bradley–Terry model は、2 候補の勝敗確率を、それぞれの「強さ」の差で表す古典モデルです。

この論文では、その「強さ」が reward $r(x,y)$ です。
つまり、

* reward が高い応答ほど勝ちやすい
* 2 応答の reward 差が大きいほど、勝敗はより確実になる

と考えます。

これは直感にも合っています。
少しだけ良い要約なら勝率は 55% くらいかもしれないし、
明らかに良い要約なら 95% くらいで選ばれるだろう、という感じです。

この式はとても重要です。意味は、

**「$y_w$ が $y_l$ に勝つ確率は、2 つの reward の差で決まる」**

ということです。

特に (5b) の形にすると、見やすくなります。

* $r(x,y_w)-r(x,y_l)$ が大きく正
  → $\sigma$ は 1 に近い
  → $y_w$ がほぼ確実に選ばれる

* 差が 0
  → $\sigma(0)=0.5$
  → 五分五分

* 差が大きく負
  → $y_w$ が選ばれる確率は低い

です。

### 数字で見ると

たとえば

* $r(x,y_w)=3$
* $r(x,y_l)=1$

なら差は 2 です。
このとき

$$ \sigma(2)pprox 0.88 $$

なので、$y_w$ が選ばれる確率は約 88% です。
かなり自然な挙動です。

逆に差が 0.1 なら

$$ \sigma(0.1)pprox 0.525 $$

で、ほんの僅差です。
つまり Bradley–Terry は、**選好の強さ** まで自然に表せます。
ここが後で「DPO は順序しか使わない」「ODPO は強さも使いたい」という議論に接続します。

sigmoid は実数を 0〜1 の確率に押し込む関数です。

* 入力が大きく正 → 1 に近づく
* 0 → 0.5
* 大きく負 → 0 に近づく

なので、reward 差を「勝率」に変換するのにちょうどよいのです。

^sec03-14

#### 第15文
sentence_id: sec03-15

> “Assuming that $\mathcal{D}_{\mathrm{HF}} \sim p_{\mathrm{BT}}$, we can train a reward model $r_\phi$, parameterized by $\phi$, as a binary classifier that maximizes the following log-likelihood”
> 
> $$ \mathbb{E} ig[ \log \sigma ig( r_\phi(x, y_w) - r_\phi(x, y_l) ig) ig], 	ag{6} $$
> 
> “where the expectation is over $(x, y_w, y_l) \sim \mathcal{D}_{\mathrm{HF}}$.”

**和訳**
$\mathcal{D}_{\mathrm{HF}}$ が $p_{\mathrm{BT}}$ に従うと仮定すると、パラメータ $\phi$ を持つ reward model $r_\phi$ を、次の対数尤度を最大化する binary classifier として学習できる。ここで期待値は $(x, y_w, y_l) \sim \mathcal{D}_{\mathrm{HF}}$ 上で取られる。

**解説**
ここで「pairwise preference から reward model をどう学習するか」が出ます。

考え方はこうです。

* 入力: $(x, y_w, y_l)$
* 出力: 「$y_w$ が勝つ確率」

これを Bradley–Terry の式でモデル化し、その観測データの尤度を最大化するように $r_\phi$ を学習します。

binary classifier と言っているのは、
本質的には

* 勝ち / 負け
* preferred / dispreferred

の 2 値分類をしているからです。

ただし普通の分類器と違って、直接クラス確率を出すのではなく、
まず各応答に reward $r_\phi(x,y)$ を付け、その差から勝率を作ります。

式(6)の意味はかなり直感的です。

各データ点について、

* reward model が $y_w$ に $y_l$ より高いスコアを付けるほど
* 差 $r_\phi(x,y_w)-r_\phi(x,y_l)$ が大きくなる
* sigmoid は 1 に近づく
* $\log$ 尤度も大きくなる

ので、学習は
**勝った応答の reward を負けた応答より高くする**
方向に進みます。

とても直感的に言うと、この学習は

**「人間が選んだ勝者に、敗者より高い点を付ける採点器を作れ」**

ということです。

### 具体例

ある prompt に対して人間が

* $y_w$: 事実に忠実で簡潔な要約
* $y_l$: 少し hallucination がある要約

を選んだとします。

すると学習は、reward model に対して

$$ r_\phi(x,y_w) > r_\phi(x,y_l) $$

となるよう圧力をかけます。
これを多くのデータで繰り返すと、「人間が好む応答ほど高スコアを出す reward model」ができる、というわけです。

つまり学習は、human feedback dataset に含まれるすべての比較ペアに対して平均的によくなるように行います。

1 ペアだけでなく、たくさんの

* prompt
* winner
* loser

を使って、一般的に人間の好みを再現する reward model を作るということです。

^sec03-15

#### 第16文
sentence_id: sec03-16

> “Intuitively, the reward function should assign higher reward values to the responses that are preferred by humans.”

**和訳**
直感的には、reward function は人間に好まれる応答に対してより高い reward 値を割り当てるべきである。

**解説**
この一文が、この節全体の最も本質的な要約です。

つまり reward model の役割は、
**人間の preference ordering を数値スコアとして再現すること**
です。

ここで注意したいのは、「正解ラベルを当てる」ことが目的ではなく、
**人間の“好みの順序”をスコア化する**ことが目的だ、という点です。

^sec03-16

#### 第17文
sentence_id: sec03-17

> “The estimated reward function is then plugged into Eq. (4) to enable policy estimation.”

**和訳**
推定された reward function は、その後 policy estimation を可能にするために式(4)へ代入される。

**解説**
ここで 2 節と 3 節がつながります。

2 節の式(4)は

$$ J_{\mathrm{RL}}(	heta) = \mathbb{E}[r(x,y)] - eta D_{\mathrm{KL}}(\pi_	heta || \pi_{\mathrm{SFT}}) $$

でした。
でもそこでは reward $r(x,y)$ が未定義でした。
3 節で reward model $r_\phi$ を学習したことで、ようやくその式に具体的な reward を入れられるようになります。 

つまり流れは

1. pairwise human preferences を集める
2. それから reward model $r_\phi$ を学習する
3. その $r_\phi$ を使って式(4)の RLHF 最適化をする

です。
ここでいう policy estimation は、その reward の下で言語モデル $\pi_	heta$ を良くしていくことです。

^sec03-17

#### 第18文
sentence_id: sec03-18

> “It is often the case that directly optimizing Eq. (4) is complex and resource-intensive.”

**和訳**
しかし多くの場合、式(4)を直接最適化することは複雑で計算資源も多く必要とする。

**解説**
ここで著者は、従来 RLHF の弱点に戻っています。

今見た流れは理屈としては自然ですが、実際には

* reward model を学習する必要がある
* さらに PPO などで policy optimization する必要がある
* ハイパーパラメータ調整も重い

ので、全体としてかなり大変です。

つまりこの節は、reward modeling を説明しつつ、同時に
**「だから DPO のような直接法が魅力的になる」**
という伏線も張っています。

^sec03-18

#### 第19文
sentence_id: sec03-19

> “Next, we will elaborate on an alternative method to using RLHF that has demonstrated comparable or even superior effectiveness to PPO.”

**和訳**
次に、RLHF の代替であり、PPO と同等あるいはそれ以上の有効性を示している方法について詳しく述べる。

**解説**
ここで次節 4 DPO への導入になっています。

つまり著者の流れは、

* まず RLHF の標準形を説明する
* そのために必要な reward modeling を説明する
* でもそのフルパイプラインは重い
* そこで DPO を出す

という構成です。

この 3 節があるからこそ、4 節で
**「reward model を明示的に学習せずに、preference data を直接使う」**
という DPO の妙が理解しやすくなります。

^sec03-19

## この節の要点をまとめると

この 3 節は、reward には 2 つの入り口があると説明しています。
1 つは各応答を単独採点する **pointwise reward** で、sentiment、toxicity、code execution のように自動評価しやすいタスクでは扱いやすい。もう 1 つは **pairwise preference** で、要約や対話のように絶対評価が難しいタスクでは、人間に 2 応答を比較させる方が現実的です。そこで Bradley–Terry model により「勝つ確率 = reward 差の sigmoid」と置き、式(6)で reward model $r_\phi$ を学習します。そしてその推定 reward を式(4)の RLHF 目的に入れる、というのがこの節の骨格です。 

## 特にここで押さえるべき3点

**1. pointwise reward は“単独採点”**
各応答に直接スコアを付ける。classifier やテスト実行で作りやすい。

**2. pairwise preference は“比較で選ぶ”**
要約や対話では絶対採点が難しいので、$(x, y_w, y_l)$ 形式の比較データを集める。

**3. Bradley–Terry が橋渡しをする**
pairwise の勝敗から、背後にある pointwise reward を学習できる。これが DPO の数式の直接の前提になる。

---

次は **4 Direct Preference Optimization** に入ると、今の Bradley–Terry と式(4)がどうつながって、なぜ reward model を明示的に学習しなくても DPO loss が書けるのか、が見えてきます。
