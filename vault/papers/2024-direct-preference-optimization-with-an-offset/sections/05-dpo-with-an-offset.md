---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: dpo-with-an-offset
section_order: 5
title: DPO with an Offset
status: complete
coverage_status: complete
source_sentence_count: 41
created: 2026-04-19
updated: 2026-04-19
---

# DPO with an Offset

この **5 DPO with an Offset** は、この論文のいちばん新規性がある部分です。ここでは、**DPO は「winner が loser より上ならよい」だけだったのに対し、ODPO は「winner は loser より $\Delta r$ だけ上であるべき」と要求する**、という発想が数式化されます。なお、PDF のパースでは `brθ` と見えている記号は、見やすさのため以下では **$\bar r_\theta(x,y)$** と書きます。

## 精読

### ODPO の基本アイデア

#### 第1文
sentence_id: sec05-subsection-1-01

> **“The intuition behind ODPO is simple: we want the estimated reward for the preferred response to be larger than the estimated reward for the dispreferred response, by an offset that is a function of the actual reward differences assigned to the two responses.”**

**和訳**
ODPO の直感は単純である。好まれた応答の estimated reward が、好まれなかった応答の estimated reward より大きくあってほしいのだが、その差は、2 応答に割り当てられた実際の reward 差に基づく offset を持つべきだ、ということである。

**解説**
ここが ODPO の核心です。

DPO では、ざっくり
$$ \bar r_\theta(x,y_w) > \bar r_\theta(x,y_l) $$
であればよかったです。
つまり **勝者が敗者を少しでも上回ればよい**、という考え方でした。

ODPO ではそれを強めて、
$$ \bar r_\theta(x,y_w) - \bar r_\theta(x,y_l) > \Delta r $$
を目指します。
つまり **「勝つだけではなく、どれくらい差をつけて勝つべきか」** を要求します。

ここで重要なのは、$\Delta r$ がモデル内部の量ではなく、**外部から得られる“本当の差”の情報**で決まることです。たとえば、

* sentiment classifier のスコア差
* toxicity score の差
* 人間が付けた Likert スコア差

などです。
つまり ODPO は、**モデルが感じている差**ではなく、**外部評価が示す差**を margin として持ち込みます。

たとえば要約Aが 5点、要約Bが 4点なら「少しだけ上」、要約Aが 7点、要約Bが 2点なら「かなり上」です。DPO はどちらも単なる winner/loser の 1 ペアですが、ODPO は後者の方により大きな gap を要求します。これは非常に自然な拡張です。

^sec05-subsection-1-01

#### 第2文
sentence_id: sec05-subsection-1-02

> **“To begin our exposition of ODPO, we first discuss the connection between the Bradley–Terry model and Gumbel random variables, which we then use to construct the loss function for ODPO.”**

**和訳**
ODPO の説明を始めるにあたり、まず Bradley–Terry model と Gumbel 確率変数の関係を議論し、それを使って ODPO の loss function を構成する。

**解説**
ここで著者は、いきなり ODPO loss を出すのではなく、まず **Bradley–Terry を「ノイズ付き効用比較」として見直す** ところから始めます。

なぜ Gumbel を出すのかというと、Bradley–Terry の
$$ \sigma(\text{score difference}) $$
という形は、**各候補に Gumbel ノイズを足したあとで、どちらが大きいかを見る確率**としても表せるからです。
この見方を使うと、DPO の「winner が loser より上」を、ODPO の「winner が loser より $\Delta r$ だけ上」に自然に拡張できます。

^sec05-subsection-1-02

### Theorem 1: Bradley–Terry は「Gumbel ノイズ付き比較」と同じ

#### 第3-5文
sentence_id: sec05-subsection-1-03
> **“Theorem 1.**

sentence_id: sec05-subsection-1-04
> **Let $y_w$ and $y_l$ be two responses to a prompt $x$, and let $\bar r_\theta(x, y_w)$ and $\bar r_\theta(x, y_l)$ be their associated estimated rewards.**

sentence_id: sec05-subsection-1-05
> **Finally, let $R_w \sim \mathrm{Gumbel}(\bar r_\theta(x, y_w), 1)$ and $R_l \sim \mathrm{Gumbel}(\bar r_\theta(x, y_l), 1)$ be Gumbel random variables.”**

**和訳**
定理1。$y_w, y_l$ を prompt $x$ に対する 2 つの応答とし、$\bar r_\theta(x,y_w), \bar r_\theta(x,y_l)$ をそれぞれの estimated reward とする。さらに、$R_w \sim \mathrm{Gumbel}(\bar r_\theta(x,y_w),1), R_l \sim \mathrm{Gumbel}(\bar r_\theta(x,y_l),1)$ を Gumbel 確率変数とする。

**解説**
ここでは各応答に対して、

* 決定論的なスコア $\bar r_\theta(x,y)$
* そこにランダムな Gumbel ノイズを足した値 $R$

を考えています。

直感的には、

* $y_w$ の「本来の強さ」 = $\bar r_\theta(x,y_w)$
* $y_l$ の「本来の強さ」 = $\bar r_\theta(x,y_l)$

だけれども、人間の選好は完全決定論ではなく少し揺らぐ。
その揺らぎを Gumbel ノイズで表していると思えばよいです。

^sec05-subsection-1-03
^sec05-subsection-1-04
^sec05-subsection-1-05

#### 第6文
sentence_id: sec05-subsection-1-06

> **“Then, we have,**
> **$$ P(R_w - R_l > 0) = p_{BT}(y_w \succ y_l \mid x) = \sigma(\Delta \bar r_\theta), \tag{11} $$**
> **where $p_{BT}(y_w \succ y_l \mid x)$ is a Bradley–Terry model Eq. (5a) parameterized by $\bar r_\theta(x, y_w)$ and $\bar r_\theta(x, y_l)$, and $\Delta \bar r_\theta \stackrel{\mathrm{def}}{=} \bar r_\theta(x, y_w) - \bar r_\theta(x, y_l)$ is the difference between the estimated rewards.”**

**和訳**
すると、$R_w-R_l>0$ である確率は、Bradley–Terry の勝率 $p_{BT}(y_w \succ y_l \mid x)$ に等しく、$\sigma(\Delta \bar r_\theta)$ になる。
ここで $p_{BT}(y_w \succ y_l \mid x)$ は、$\bar r_\theta(x,y_w)$ と $\bar r_\theta(x,y_l)$ をパラメータとする Bradley–Terry model であり、$\Delta \bar r_\theta$ は estimated reward の差である。

**解説**
これが定理1の本体です。
意味は、

**「winner の noisy utility が loser の noisy utility を上回る確率」が、そのまま Bradley–Terry の勝率に一致する**
ということです。

すごく直感的に言うと、

* DPO / Bradley–Terry の見方
  → winner が loser に勝つ確率は sigmoid(score差)

* Gumbel の見方
  → 各候補にノイズを足して比較したとき、winner が勝つ確率は同じ sigmoid(score差)

です。
つまり、**Bradley–Terry は「ノイズ付き最大値選択」のモデルとして解釈できる**わけです。

具体例で言うと、もし
$$ \bar r_\theta(x,y_w)=3,\quad \bar r_\theta(x,y_l)=1 $$
なら差は 2 なので、
$$ P(R_w>R_l)=\sigma(2)\approx 0.88 $$
です。
「winner がだいたい 88% の確率で勝つ」という解釈になります。差が大きいほど勝率が上がるのは自然です。

また、大事なのは、比較に効くのは individual reward の絶対値ではなく、**差 $\Delta \bar r_\theta$** だけだということです。
つまり、winner が 10 点で loser が 8 点でも、winner が 3 点で loser が 1 点でも、差が同じ 2 なら Bradley–Terry 的な勝率は同じです。
この「差だけが効く」という性質が、そのまま ODPO の margin 化にもつながります。

^sec05-subsection-1-06

#### 第7-10文
sentence_id: sec05-subsection-1-07
> **“Proof.**
sentence_id: sec05-subsection-1-08
> **The proof is simple and follows directly from the Gumbel-max trick (Maddison and Tarlow, 2017).**
sentence_id: sec05-subsection-1-09
> **See App.**
sentence_id: sec05-subsection-1-10
> **A for details. $\blacksquare$ Theorem 2.”**

**和訳**
証明は簡単で、Gumbel-max trick から直接従う。詳細は付録Aを参照せよ。定理2。

**解説**
ここで著者は、本論文の本文では証明を省略し、付録Aに回しています。実際、付録Aでは「Gumbel ノイズを足した2候補のうち、どちらが argmax になるか」の確率計算から Bradley–Terry の式が出ることを示しています。

ただ、理解のためには細かい積分は不要です。
本質はただ 1 つで、

**Bradley–Terry の sigmoid は、Gumbel ノイズ付き比較の勝率として書ける**

という対応関係です。
ODPO はこの対応の「閾値 0」を「閾値 $\Delta r$」にずらすだけです。

^sec05-subsection-1-07
^sec05-subsection-1-08
^sec05-subsection-1-09
^sec05-subsection-1-10

### Theorem 2: 閾値を 0 から $\Delta r$ にずらす

#### 第11-12文
sentence_id: sec05-subsection-1-11
> **“Let $y_w$ and $y_l$ be two responses for a prompt $x$.**

sentence_id: sec05-subsection-1-12
> **Given a desired offset $\Delta_r$ between the responses’ reward values,**
> **$$ P(R_w - R_l > \Delta_r) = \sigma(\Delta \hat r_\theta - \Delta_r). \tag{12} $$**

**和訳**
定理2。$y_w, y_l$ を prompt $x$ に対する2つの応答とする。応答間の reward 値の望ましい offset $\Delta r$ が与えられたとき、$R_w-R_l$ が $\Delta r$ を上回る確率は、$\sigma(\Delta \bar r_\theta-\Delta r)$ になる。

**解説**
ここでようやく ODPO の新要素 $\Delta_r$ が入ってきます。
定理1では閾値が 0 でした。つまり「winner が loser を少しでも上回ればよい」という比較でした。

定理2ではその閾値を $\Delta_r$ に変更します。
つまり問うているのは、

**winner は loser より 0 より大きいだけでなく、$\Delta_r$ だけ大きいか？**

です。
これがそのまま ODPO の「margin」になります。

これが ODPO の理論的なコアです。
定理1の
$$ \sigma(\Delta \bar r_\theta) $$
が、そのまま
$$ \sigma(\Delta \bar r_\theta-\Delta r) $$
に置き換わっています。

直感はとても明快です。

* DPO: 「差が正ならよい」
  $$ \Delta \bar r_\theta > 0 $$
* ODPO: 「差が $\Delta_r$ より大きくなければ足りない」
  $$ \Delta \bar r_\theta > \Delta_r $$

です。
つまり **ODPO は DPO の勝利条件を厳しくしたもの**です。

具体例で見ると、もし
$$ \Delta \bar r_\theta = 2,\quad \Delta_r = 1 $$
なら
$$ \sigma(2-1)=\sigma(1)\approx 0.73 $$
です。
一方 $\Delta r=0$ なら $\sigma(2)\approx 0.88$ でした。
つまり margin を要求するほど、「十分に勝っている」とみなされる確率は下がります。だからモデルはより大きな差を作ろうと学習するわけです。

^sec05-subsection-1-11
^sec05-subsection-1-12

#### 第13文
sentence_id: sec05-subsection-1-13

> **“where $\Delta \hat r_\theta \stackrel{\mathrm{def}}{=} \hat r_\theta(x, y_w) - \hat r_\theta(x, y_l)$.”**

**和訳**
ここで $\Delta \hat r_\theta$ は estimated reward の差である。

**解説**
これは定理1と同じですが、ここでは特に
**“モデルが今どれだけ winner を loser より持ち上げているか”**
という意味になります。

そして ODPO は、その差がただ正であるだけではなく、外部から与えられた $\Delta_r$ を超えろと要求するので、
**推定差分が外部スコア差に追いつくように学習する**
と見なせます。

^sec05-subsection-1-13

### Theorem 2 の証明の意味

#### 第14-15文
sentence_id: sec05-subsection-1-14
> **“Proof.**
sentence_id: sec05-subsection-1-15
> **The difference between two independent Gumbel variables $R_w \sim \mathrm{Gumbel}(\hat r_\theta(x, y_w), 1)$ and $R_l \sim \mathrm{Gumbel}(\hat r_\theta(x, y_l), 1)$ follows the logistic distribution.”**

**和訳**
証明。2つの独立な Gumbel 変数 $R_w, R_l$ の差は logistic 分布に従う。

**解説**
ここが計算の出発点です。
Gumbel 同士の差が logistic になるので、最終的に sigmoid が出てきます。これは Bradley–Terry とぴったりつながる形です。

つまり著者は、「Gumbel ノイズ付き比較」を使うことで、**sigmoid の中に $\Delta_r$ を自然に入れられる**ようにしています。ここが ODPO 導出のきれいな部分です。

^sec05-subsection-1-14
^sec05-subsection-1-15

#### 第16文
sentence_id: sec05-subsection-1-16

> **“Therefore, the probability of the difference between the noisy estimated rewards being greater than $\Delta_r$ is,**
> **$$ P(R_w - R_l > \Delta_r) = 1 - F(\Delta_r), \tag{13} $$**
> **where $F(\cdot)$ is the CDF for logistic distribution.”**

**和訳**
したがって、ノイズ付き estimated reward の差が $\Delta_r$ より大きい確率は、
$$ P(R_w-R_l>\Delta_r)=1-F(\Delta_r) \tag{13} $$
である。ここで $F(\cdot)$ は logistic 分布の CDF である。

**解説**
これは単に CDF の定義です。
ある確率変数 $X$ に対して、
$$ P(X>\Delta_r)=1-F(\Delta_r) $$
です。 ここで $X = R_w-R_l$ です。

つまり、「winner が loser より $\Delta_r$ 以上強いか」という確率を、logistic 分布の右側確率として計算しています。
sigmoid と logistic CDF は密接に結びついています。だから最後にまた sigmoid の形に戻せます。

^sec05-subsection-1-16

#### 第17文
sentence_id: sec05-subsection-1-17

> **“The mean of this distribution is $\Delta \hat r_\theta$, and the variance is 1.”**

**和訳**
この分布の平均は $\Delta \hat r_\theta$ であり、分散は 1 である。

**解説**
この文が言いたい本質は、
**差分分布の中心が $\Delta \bar r_\theta$ にある**
ということです。

つまり、モデルが winner と loser の estimated reward 差を大きくすればするほど、分布全体が右に寄り、
$$ P(R_w-R_l>\Delta_r) $$
も大きくなります。
分散の数値そのものより、**中心が差分 $\Delta \bar r_\theta$ で決まる**ことがここでは大事です。

^sec05-subsection-1-17

#### 第18-19文
sentence_id: sec05-subsection-1-18
> **“Substituting the CDF in Eq. (13) with its definition,”**
> 
> $$ P(R_w - R_l > \Delta_r) = 1-F(\Delta_r) \tag{14a} $$
> $$ = \frac{1}{2} - \frac{1}{2} \tanh\left( \frac{1}{2}(\Delta_r-\Delta \hat r_\theta) \right) \tag{14b} $$
> $$ = \frac{1}{2} - \frac{1}{2} \Big( 2\sigma(\Delta_r-\Delta \hat r_\theta)-1 \Big) \tag{14c} $$
> $$ = 1-\sigma(\Delta_r-\Delta \hat r_\theta) \tag{14d} $$
> $$ = \sigma(\Delta \hat r_\theta-\Delta_r). \tag{14e} $$

sentence_id: sec05-subsection-1-19
> **“$\blacksquare$”**

**和訳**
式(13)に logistic CDF の定義を代入すると、最終的に
$$ P(R_w-R_l>\Delta_r)=\sigma(\Delta \hat r_\theta-\Delta_r) $$
が得られる。

**解説**
この変形の一番大事な点は最後だけです。
途中の $\tanh$ は計算上の中間表現にすぎません。著者が本当に欲しいのは、

$$ P(R_w-R_l>\Delta_r) = \sigma(\Delta \hat r_\theta-\Delta_r) $$

という **きれいな sigmoid 形** です。

つまり、定理2は

* Bradley–Terry 的な winner/loser 比較
* margin $\Delta_r$ を要求する比較

を、同じ sigmoid の中で自然に扱えることを示しています。
これで、そのまま ODPO loss が書けます。

^sec05-subsection-1-18
^sec05-subsection-1-19

### 0.4 Section

#### 第1-6文 (Figure 2 Explaination)
sentence_id: sec05-0-4-01

> “Figure 2: Steering generated movie reviews towards positive sentiment. (a) $|\mathcal{D}_{\mathrm{HF}}| = 5000$, 100% of the points on the Pareto front belong to ODPO.”

**和訳**
（図2の説明） (a) データサイズ $|\mathcal{D}_{\mathrm{HF}}| = 5000$ のとき、パレートフロント上の点の100%がODPOのものとなる。

**解説**
図2全体の見方の解説です。言語モデルに「映画のレビューをよりポジティブに書かせる」実験結果を示しています。
言語モデルのアラインメントにおいて、「ポジティブにする（高い報酬を得る）」ことと「元の流暢な話し方を崩さない（SFTモデルからのKLダイバージェンスを小さく保つ）」ことはトレードオフの関係にあります。この「どちらの指標もこれ以上両立して良くできない限界のライン」を**パレートフロント（Pareto front）**と呼びます。
(a)の学習データが5000件という設定においては、このパレートフロント上の**すべての点（100%）を ODPO が独占**しています。つまり、「同じ自然さなら、ODPOの方がポジティブ」「同じポジティブさなら、ODPOの方が自然」という、**DPOに対する完全勝利**を示しています。データが少ない状況ほど、点差（オフセット）という限られた情報源をフル活用できるODPOの強みが発揮されています。

^sec05-0-4-01

sentence_id: sec05-0-4-02

> “(b) $|\mathcal{D}_{\mathrm{HF}}| = 7500$, 66% of the points on the Pareto front belong to ODPO.”

**和訳**
(b) データサイズ $|\mathcal{D}_{\mathrm{HF}}| = 7500$ のとき、パレートフロント上の点の66%がODPOに属する。

**解説**
学習データが7500件の中規模な設定です。データが増えたことで元のDPOも少し賢くなり、限界ライン（パレートフロント）の34%分にDPOが食い込むようになりました。しかし、依然として過半数（66%）の最もバランスの良いモデルはODPOによって生み出されており、引き続きODPOの優位性が保たれています。

^sec05-0-4-02

sentence_id: sec05-0-4-03

> “(c) $|\mathcal{D}_{\mathrm{HF}}| = 10000$, 100% of the points on the Pareto front belong to ODPO.”

**和訳**
(c) データサイズ $|\mathcal{D}_{\mathrm{HF}}| = 10000$ のとき、パレートフロント上の点の100%がODPOに属する。

**解説**
学習データが10000件（十分多い）設定です。なんとデータが十分にある状態でも、再びパレートフロント上の最も品質の良い点（100%）をODPOが独占する結果となりました。
総じて図2は、**どのようなデータサイズにおいても、ODPOはDPOよりも優れた「タスク達成度」と「自然さ」のトレードオフを実現できる（パレート優位である）**という、強力な実証結果となっています。

^sec05-0-4-03

sentence_id: sec05-0-4-04

> “Figure 2: Steering generated movie reviews towards positive sentiment.”

**和訳**
図2: 生成された映画レビューをポジティブな感情へと誘導する実験。

**解説**
図のメインキャプションです。

^sec05-0-4-04

sentence_id: sec05-0-4-05

> “Points on the Pareto front are highlighted with a black border.”

**和訳**
パレートフロント上にある点は黒い境界線で強調されている。

**解説**
KLペナルティと期待報酬のトレードオフ（パレート曲線上）において、最適な点がODPO側にあることを示しています。

^sec05-0-4-05

sentence_id: sec05-0-4-06

> “We observe that in all 3 settings, most (if not all) points on the Pareto front belong to ODPO.”

**和訳**
我々は、3つの設定すべてにおいて、パレートフロント上のほとんど（あるいはすべて）の点が ODPO に属することを観察した。

**解説**
ODPOが様々なデータサイズで堅牢にDPOを上回るパフォーマンスを発揮しているというグラフからの結論です。

^sec05-0-4-06

### ODPO loss はこう解釈される

#### 第7文
sentence_id: sec05-0-4-07

> **“Similar to DPO, we then maximize the likelihood of the preference data, as shown in Eq. (7c).”**

**和訳**
DPO と同様に、次に式(7c)で示される preference data の likelihood を最大化する。

**解説**
定理2で
$$ P(R_w-R_l>\Delta_r)=\sigma(\Delta \hat r_\theta-\Delta_r) $$
が得られたので、その対数尤度を最大化すればよい、という流れです。

つまり ODPO loss は、定理2の確率式の **negative log-likelihood** になっています。

論文の式(7c)は

$$ \mathcal{L}_{\mathrm{ODPO}}(\theta) = - \mathbb{E}_{(x,y_w,y_l)\sim \mathcal{D}_{\mathrm{HF}}} \Big[ \log \sigma\big( \hat r_\theta(x,y_w)-\hat r_\theta(x,y_l)-\Delta_r \big) \Big]. \tag{7c} $$

です。

^sec05-0-4-07

#### 第8文
sentence_id: sec05-0-4-08

> **“Intuitively, minimizing the above loss function enforces the estimated reward for the preferred response $y_w$ to be higher than $y_l$ by the offset $\Delta_r$.”**

**和訳**
直感的には、この loss を最小化することは、好まれた応答 $y_w$ の estimated reward が $y_l$ より $\Delta_r$ だけ高くなるように強制する。

**解説**
これが ODPO の最も分かりやすい言い換えです。
DPO は
$$ \hat r_w - \hat r_l > 0 $$
を目指していましたが、ODPO は
$$ \hat r_w - \hat r_l > \Delta_r $$
を目指します。

具体例で言うと、あるペアで外部スコア差から $\Delta_r=1.5$ が決まったなら、モデルは単に winner を少し上に置くだけでは不十分で、**1.5 以上の差** をつける方向に更新されます。
これが「すべての preference pair を同じように扱わない」という ODPO の意味です。

^sec05-0-4-08

#### 第9文
sentence_id: sec05-0-4-09

> **“Comparing Eq. (7b) and Eq. (7c), when $\Delta_r = 0$, ODPO will be equivalent to DPO.”**

**和訳**
式(7b)と式(7c)を比べると、$\Delta_r = 0$ のとき ODPO は DPO と等価になる。

**解説**
これはとても重要です。
ODPO は DPO を壊して置き換える別物ではなく、**DPO を特殊ケースとして含む一般化**です。

$$ \mathcal{L}_{\mathrm{ODPO}} = - \log \sigma(\Delta \hat r_\theta - \Delta_r) $$

で $\Delta_r=0$ にすると

$$ \mathcal{L}_{\mathrm{ODPO}} = - \log \sigma(\Delta \hat r_\theta) = \mathcal{L}_{\mathrm{DPO}} $$

になります。
この性質があるので、「margin を入れるか入れないか」の連続的な拡張として理解できます。

^sec05-0-4-09

### $\Delta_r$ をどう設計するか

#### 第10-11文
sentence_id: sec05-0-4-10
> **“Designing $\Delta_r$.”**

sentence_id: sec05-0-4-11
> **“We choose to model the offset as a monotonically increasing function $f(\cdot)$ of the difference between the scores associated with the responses:**
> **$$ \Delta_r = \alpha f\big(\mathrm{score}(x,y_w)-\mathrm{score}(x,y_l)\big). \tag{15} $$**

**和訳**
$\Delta_r$ の設計。著者らは offset を、応答に付随するスコア差の単調増加関数 $f(\cdot)$ としてモデル化する。

**解説**
ここで $\Delta_r$ の具体的な作り方が示されます。
ポイントは **単調増加関数** であることです。つまり、

* スコア差が小さい → 小さい offset
* スコア差が大きい → 大きい offset

という関係を保つようにします。

この設計は自然です。
強い preference pair には大きい margin、弱い preference pair には小さい margin を与えたいからです。

この式(15)の意味はとても明快です。

* $\mathrm{score}(x,y_w)-\mathrm{score}(x,y_l)$: 外部スコア差
* $f(\cdot)$: その差をどう変換するか
* $\alpha$: 全体の強さを調整する係数

です。

たとえば、

* score差 = 0.1
* $f$ = 恒等写像
* $\alpha=1$

なら $\Delta_r=0.1$ です。
score差 = 5 なら $\Delta_r=5$ です。
もし $f=\log$ なら、大きすぎる差を圧縮できます。
この「差の圧縮」は後の ablation でも重要になります。

^sec05-0-4-10
^sec05-0-4-11

#### 第12文
sentence_id: sec05-0-4-12

> **“where $\alpha$ is a hyperparameter that controls the extent to which an offset should be enforced.”**

**和訳**
ここで $\alpha$ は、offset をどの程度強く課すかを制御するハイパーパラメータである。

**解説**
$\alpha$ は margin の強さを決めるノブです。
大きくすると、ODPO はより厳しく「勝者は十分差をつけて勝て」と要求します。小さくすると、その要求は弱くなります。

直感的には、

* $\alpha$ 大 → reward は伸びやすいが、SFT から離れやすい
* $\alpha$ 小 → より保守的

という傾向が期待され、実際に後の ablation でもそういう傾向が報告されています。

^sec05-0-4-12

#### 第13文
sentence_id: sec05-0-4-13

> **“When $\alpha = 0$, ODPO becomes equivalent to DPO.”**

**和訳**
$\alpha=0$ のとき、ODPO は DPO と等価になる。

**解説**
式(15)で $\alpha=0$ なら $\Delta_r=0$ です。
したがって前の文と同様に、ODPO はそのまま DPO に戻ります。

これは理論的にも実験的にも便利で、$\alpha$ を連続的に変えれば
**DPO から margin 強化版 ODPO へのスムーズな遷移**
として比較できます。

^sec05-0-4-13

#### 第14文
sentence_id: sec05-0-4-14

> **“In tasks where a ground-truth reward model $r(\cdot)$ is given we set $\mathrm{score}(\cdot)=r(\cdot)$.”**

**和訳**
ground-truth reward model $r(\cdot)$ が与えられているタスクでは、$\mathrm{score}(\cdot)=r(\cdot)$ とする。

**解説**
これは sentiment control や toxicity control のようなケースです。
そのようなタスクでは classifier などから各応答のスコア $r(x,y)$ を直接得られるので、それをそのまま $\Delta_r$ 設計に使います。

つまり ODPO は、「外部 reward があるタスク」ではその情報を素直に利用します。
DPO はこの情報の大きさを捨てて順序しか使わないのに対し、ODPO は差の大きさまで使う、ということです。

^sec05-0-4-14

#### 第15文
sentence_id: sec05-0-4-15

> **“In other tasks, one can use the quality scores given by humans to responses as score (see §6.3), or ask humans directly for the difference between the quality of the responses (Touvron et al., 2023).”**

**和訳**
他のタスクでは、人間が応答に付けた quality score を score として使うこともできるし、あるいは応答間の品質差を直接人間に尋ねてもよい。

**解説**
これは要約タスクのようなケースです。
たとえば人間が各応答に 1〜7 の Likert スコアを付けているなら、その差を使って $\Delta_r$ を作れます。

さらに一歩進めると、人間に「A は B よりどれくらい良いか」を直接聞くこともできます。
つまり ODPO は、**pairwise preference に加えて preference strength を持つデータがあれば、それをそのまま loss に反映できる**設計です。

^sec05-0-4-15

#### 第16文
sentence_id: sec05-0-4-16

> **“We ablate $f$ in §7.1 and $\alpha$ in §7.2.”**

**和訳**
$f$ については §7.1 で、$\alpha$ については §7.2 で ablation を行う。

**解説**
つまり著者は、「ODPO が効いた」と言うだけでなく、

* $f$ をどう選ぶとよいか
* $\alpha$ をどう選ぶとよいか

も後で検証しています。実際、7節では log スケーリングや $\alpha$ の大小が reward–KL trade-off に与える影響が報告されています。

^sec05-0-4-16

### Softmax margin との関係

#### 第17-18文
sentence_id: sec05-0-4-17
> **“Connection to Softmax Margin.**

sentence_id: sec05-0-4-18
> **We now show how ODPO is connected to softmax margin (Gimpel and Smith, 2010).”**

**和訳**
Softmax Margin との関係。次に著者らは、ODPO が softmax margin とどう関係しているかを示す。

**解説**
ここは理論的位置づけです。
著者は「ODPO は全く新しい孤立した loss ではなく、**margin を入れる古典的な考え方** ともつながっている」と言いたいのです。

^sec05-0-4-17
^sec05-0-4-18

#### 第19文
sentence_id: sec05-0-4-19

> **“The idea behind the softmax margin is to augment the softmax with a cost function, such that high-cost responses get penalized more heavily.”**

**和訳**
softmax margin のアイデアは、softmax に cost function を組み込み、高コストな応答ほどより強く罰することである。

**解説**
これは分類や structured prediction でよくある発想です。
ただ正解が他より少し上ならよい、ではなく、**高コストな誤りには余分な margin を課す**という考え方です。

この意味で ODPO もとても似ています。
$\Delta_r$ はまさに「このペアではこれくらい差をつけて勝つべき」という cost/margin に相当します。

^sec05-0-4-19

#### 第20文
sentence_id: sec05-0-4-20

> **“For two responses per prompt, we maximize”**
> **$$ \mathbb{E}_{(x,y_w,y_l)} \Big[ \log \sigma\big( \Delta \hat r_\theta - \mathrm{cost}(y_w,y_l) \big) \Big]. \tag{16} $$**

**和訳**
1 prompt あたり 2 応答の場合には、上の期待対数尤度を最大化する。

**解説**
この式は ODPO の式とほぼ同じ形です。
比較すると、

* softmax margin: $\Delta \hat r_\theta - \mathrm{cost}(y_w,y_l)$
* ODPO: $\Delta \hat r_\theta - \Delta_r$

です。

つまり $\Delta_r$ を cost と見なせば、ODPO は **margin を持つ比較学習** と理解できます。
ただし、完全に同じになるには次の条件が必要です。

^sec05-0-4-20

#### 第21文
sentence_id: sec05-0-4-21

> **“Importantly, the cost function is by definition a nonnegative function.”**

**和訳**
重要なのは、cost function は定義上非負関数であるということだ。

**解説**
cost は「誤りにどれだけ罰を与えるか」なので、普通は負になりません。
つまり margin も通常は 0 以上です。

^sec05-0-4-21

#### 第22文
sentence_id: sec05-0-4-22

> **“Therefore, ODPO loss Eq. (7c) is only equivalent to softmax-margin loss if we restrict $\Delta_r \ge 0$.”**

**和訳**
したがって、ODPO の loss 式(7c)が softmax-margin loss と等価になるのは、$\Delta_r \ge 0$ に制限した場合だけである。

**解説**
これは理論上の注意です。
もし $\Delta_r$ を負にもできるなら、それは「margin を縮める」あるいは「DPO より緩い条件」を意味し、通常の softmax margin の cost 解釈とは一致しません。

ただ、実際の ODPO では winner の方が higher score であるはずなので、score差は普通は非負ですし、$\alpha \ge 0$、$f$ が単調増加なら $\Delta_r$ も普通は非負になります。
その意味で、実務的には softmax-margin 的に理解して大きく外れません。これは論文の設計意図とも整合的です。

^sec05-0-4-22

## この節全体のまとめ

この 5 節がやっていることは、かなりきれいです。
まず定理1で Bradley–Terry の勝率を「Gumbel ノイズ付き utility 比較」として見直し、定理2でその比較閾値を 0 から $\Delta_r$ にずらします。これにより
$$ P(R_w-R_l>\Delta_r)=\sigma(\Delta \hat r_\theta-\Delta_r) $$
が得られ、その negative log-likelihood が ODPO loss になります。さらに $\Delta_r$ を外部スコア差から
$$ \Delta_r=\alpha f(\mathrm{score}(x,y_w)-\mathrm{score}(x,y_l)) $$
で設計し、DPO を「強さ付き選好」に一般化しています。最後に、この loss が $\Delta_r\ge 0$ のもとで softmax-margin の考え方ともつながることを示しています。

## ここで絶対に押さえるべき3点

1. **DPO は「winner が loser より上」だけを見る**
   ODPO は **「winner が loser より $\Delta_r$ だけ上」** を要求する。

2. **$\Delta_r$ はモデル内部ではなく外部情報から来る**
   ground-truth reward、classifier score、人間の Likert スコア差などから作る。

3. **Theorem 2 が ODPO loss の理論的根拠**
   $$ P(R_w-R_l>\Delta_r)=\sigma(\Delta \hat r_\theta-\Delta_r) $$
   だから、$-\log$ を取れば式(7c)になる。

次は **6 Experiments** に進むと、著者が実際に $\Delta_r$ をどう置いたか、DPO と比べてどんな場面で ODPO が強かったかがかなり具体的に見えてきます。
