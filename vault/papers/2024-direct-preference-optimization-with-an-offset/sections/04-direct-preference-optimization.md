---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: direct-preference-optimization
section_order: 4
title: Direct Preference Optimization
status: complete
coverage_status: complete
source_sentence_count: 12
created: 2026-04-19
updated: 2026-04-19
---

# Direct Preference Optimization

この **4 Direct Preference Optimization** は、この論文の心臓部です。

ここで著者がやっていることを一言で言うと、

**「RLHF の目的関数の最適解の形を使って、reward model を明示的に学習せずに、preference data を直接使って言語モデルを学習する」**

です。
なお、この節は紙面上で **式(7)** が次ページ上部、**式(8)(9)(10)** が前後して出てくるので、見た目の順番が少し分かりにくいです。以下では、**意味がつながる順** に説明します。

## 精読

#### 第1文
sentence_id: sec04-01

> **“Rafailov et al. (2023) introduce a method to avoid reward model training and, thus, to directly optimize the language model.”**

**和訳**
Rafailov ら (2023) は、reward model の学習を避け、その結果として言語モデルを直接最適化する方法を提案した。

**解説**
ここが DPO の出発点です。

従来の RLHF は、

1. human preference から reward model を学習する
2. その reward model を使って PPO などで policy を最適化する

という 2 段構えでした。
DPO はこのうち **1 の reward model 学習を明示的にはやらない** で、**直接言語モデルの方を更新する**方法です。

つまり DPO の狙いは、

* RLHF の目的は保ちたい
* でも reward model 学習 + RL の重いパイプラインは避けたい

ということです。

^sec04-01

#### 第2文
sentence_id: sec04-02

> **“Their method, termed direct preference optimization (DPO) works as follows.”**

**和訳**
その方法は direct preference optimization（DPO）と呼ばれ、次のように機能する。

**解説**
ここから「DPO は何を根拠に成立しているのか」が説明されます。
ポイントは、著者たちがいきなり loss を思いついたのではなく、**RLHF の正則化付き目的関数の最適解の形** から出発している、ということです。

^sec04-02

#### 第3文
sentence_id: sec04-03

> **“The critical observation is that the optimal solution that maximizes the Eq. (4) is,”**

**和訳**
重要な観察は、式(4)を最大化する最適解が次の形になる、ということである。

**解説**
ここでいう式(4)は、前節で出てきた RLHF の正則化付き目的です。

$$ J_{\mathrm{RL}}(\theta) = \mathbb{E}_{x\sim D,\, y\sim \pi_\theta(\cdot\mid x)} [r(x,y)] - \beta D_{\mathrm{KL}} \big[ \pi_\theta(y\mid x)\|\pi_{\mathrm{SFT}}(y\mid x) \big] $$

でした。
つまり、

* reward は上げたい
* でも $\pi_{\mathrm{SFT}}$ から離れすぎたくない

という目的です。
DPO は、この最適解 $\pi^\star$ の形をまず使います。

### 式 (8)

$$ \pi_\theta^\star(y \mid x) = \frac{1}{Z(x)} \pi_{\mathrm{SFT}}(y \mid x) \exp\left(\frac{1}{\beta}r(x,y)\right) \tag{8} $$

### 式 (9)

$$ Z(x) = \sum_{y\in\Sigma^*} \pi_{\mathrm{SFT}}(y \mid x) \exp\left(\frac{1}{\beta}r(x,y)\right) \tag{9} $$

**解説**
この 2 式は非常に重要です。

まず式(8)は、最適な policy $\pi^\star(y\mid x)$ が

* **SFT モデル $\pi_{\mathrm{SFT}}(y\mid x)$** を土台にして
* **reward が高い応答ほど $\exp(r/\beta)$ で増幅し**
* 最後に $Z(x)$ で正規化したもの

になっている、と言っています。

ものすごく直感的に言うと、

**「SFT がもともと出しやすい応答をベースにしつつ、高 reward な応答に追加の重みを掛ける」**

という形です。

### 具体例

たとえばある prompt $x$ に対して、SFT モデルが

* 応答A: $\pi_{\mathrm{SFT}}(A\mid x)=0.4$
* 応答B: $\pi_{\mathrm{SFT}}(B\mid x)=0.1$

だったとします。
でも reward は

* $r(x,A)=0$
* $r(x,B)=2$

で、B の方がかなり良いとします。
$\beta=1$ なら、式(8)の重みは

* A: $0.4 \cdot e^0 = 0.4$
* B: $0.1 \cdot e^2 \approx 0.739$

なので、**SFT では A の方が出やすかったのに、reward を考慮した最適 policy では B の方が優勢**になります。

つまり式(8)は、
**「SFT の prior を保ちつつ、高 reward の応答へ分布を傾ける」**
という式です。

> **“where”**

**和訳**
ここで、

**解説**
この “where” は式(9)の $Z(x)$ を定義する導入です。
$Z(x)$ は normalization factor、つまり確率の総和が 1 になるように調整する定数です。

> **“Note that $Z(x)$ is, in general, difficult to compute as it involves a sum over a countably infinite set.”**

**和訳**
$Z(x)$ は一般には計算が難しいことに注意せよ。なぜなら、可算無限集合上の総和を含むからである。

**解説**
ここはとても大事です。

式(9)では、$y\in\Sigma^*$ の**すべての可能な応答列**について和を取っています。
でも応答列は無数にあります。長さ 1 の文も、長さ 2 の文も、長い文も全部含まれるので、実際には

**「ありうる全応答にわたる総和」**

です。
これは現実的には計算できません。

つまり式(8)は理論的にはきれいですが、
**そのまま最適 policy を明示的に計算して使うのは難しい**わけです。

^sec04-03

#### 第4文
sentence_id: sec04-04

> **“Nevertheless, we can write the reward as a function of $\pi^\star_\theta$ by rearranging the terms,”**

**和訳**
それでも、式を並べ替えることで、reward を $\pi^\star_\theta$ の関数として書くことができる。

**解説**
ここが DPO のカギです。

$Z(x)$ は計算しにくいのですが、著者は「最適 policy の形」から逆に **reward を書き直す** ことを考えます。
つまり、

* reward があれば $\pi^\star$ が決まる
  ではなく、
* $\pi^\star$ と $\pi_{\mathrm{SFT}}$ の関係から reward を表せる

という向きに式変形するのです。

### 式 (10)

$$ r(x,y) = \beta \log \frac{\pi_\theta^\star(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)} + \beta \log Z(x) \tag{10} $$

**解説**
この式は、reward が

* $\pi^\star$ がその応答をどれだけ重視しているか
* それを $\pi_{\mathrm{SFT}}$ と比べた relative change

で表せる、と言っています。

とくに重要なのは、この部分です：

$$ \beta \log \frac{\pi_\theta^\star(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)} $$

これは
**「最適 policy が、その応答 $y$ を SFT よりどれだけ持ち上げているか」**
を表しています。

* $\pi^\star(y\mid x) > \pi_{\mathrm{SFT}}(y\mid x)$ なら正
  → reward が高そう
* $\pi^\star(y\mid x) < \pi_{\mathrm{SFT}}(y\mid x)$ なら負
  → reward が低そう

です。

つまり式(10)は、
**reward =「SFT からの持ち上げ度合い」+ 定数**
という見方を与えています。

^sec04-04

#### 第5文
sentence_id: sec04-05

> **“Under the assumption that the preference data is well-modeled by the Bradley–Terry model (Eq. (5a)), we substitute the reward in Eq. (6) with Eq. (10), and formulate the loss function in terms of the language model parameters.”**

**和訳**
選好データが Bradley–Terry model（式(5a)）でよく表されると仮定すると、式(6)の reward を式(10)で置き換えることで、loss function を言語モデルのパラメータで表現できる。

**解説**
ここが DPO 導出の本体です。

前節では、Bradley–Terry 仮定の下で、reward model の学習目的は

$$ \mathbb{E}_{(x,y_w,y_l)\sim \mathcal{D}_{\mathrm{HF}}} \Big[ \log \sigma(r(x,y_w)-r(x,y_l)) \Big] $$

でした。
ここで $r(x,y)$ を、式(10)の $\pi^\star$ と $\pi_{\mathrm{SFT}}$ を使った表現で置き換えます。

すると、もう明示的な reward model $r_\phi$ を別に持たなくても、
**言語モデル自身の確率だけで preference likelihood を書ける**
ようになります。

これが DPO の一番美しい部分です。

^sec04-05

#### 第6文
sentence_id: sec04-06

> **“Therefore, we directly optimize the language model by maximizing the likelihood of the preference data in Eq. (7b).”**

**和訳**
したがって、式(7b)における preference data の尤度を最大化することで、言語モデルを直接最適化する。

**解説**
つまり DPO は、

* まず reward model を別に学習して
* 次に RL で policy を動かす

のではなく、

**preference data の likelihood を、言語モデルのパラメータに対して直接最大化する**

わけです。

ここで紙面上では loss が先に出ています。DPO の loss は次です。

### 式 (7a)

$$ \mathcal{L}_{\mathrm{DPO}}(\theta) = - \mathbb{E}_{(x,y_w,y_l)\sim \mathcal{D}_{\mathrm{HF}}} \Bigg[ \log \sigma\Bigg( \beta \log \frac{\pi_\theta(y_w\mid x)}{\pi_{\mathrm{SFT}}(y_w\mid x)} - \beta \log \frac{\pi_\theta(y_l\mid x)}{\pi_{\mathrm{SFT}}(y_l\mid x)} \Bigg) \Bigg] \tag{7a} $$

### 式 (7b)

$$ = - \mathbb{E}_{(x,y_w,y_l)\sim \mathcal{D}_{\mathrm{HF}}} \Big[ \log \sigma\big( \hat r_\theta(x,y_w)-\hat r_\theta(x,y_l) \big) \Big] \tag{7b} $$

**解説**
(7a) は少し長く見えますが、本質は単純です。

* $y_w$ に対する score
* $y_l$ に対する score

の差を sigmoid に通して、「勝者が本当に勝っている確率」を高くしようとしているだけです。

(7b) はその score を $\hat r_\theta$ と書き直した省略形です。
つまり DPO は本質的に、

**「winner の estimated reward が loser より大きくなるように学習する」**

loss です。

^sec04-06

#### 第7文
sentence_id: sec04-07

> **“In this equation, $\hat r_\theta(x, y) = \beta \log \frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)}$ is called the estimated reward.”**

**和訳**
この式において、$\hat r_\theta(x,y)=\beta \log \frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)}$ は estimated reward と呼ばれる。

**解説**
これが DPO の超重要概念です。

$$ \hat r_\theta(x,y) = \beta \log \frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)} $$

は、外部の reward model が出す reward ではなく、

**今のモデル $\pi_\theta$ が、その応答 $y$ を SFT よりどれだけ持ち上げているか**

を表す score です。

### 具体的にどう読むか

* $\pi_\theta(y\mid x)=\pi_{\mathrm{SFT}}(y\mid x)$ なら $\hat r_\theta=0$
* $\pi_\theta(y\mid x)$ が SFT の 2 倍なら $\hat r_\theta=\beta\log 2$
* $\pi_\theta(y\mid x)$ が SFT の半分なら $\hat r_\theta=\beta\log 0.5$ で負

です。

つまり estimated reward は
**「この応答を、現在のモデルが基準の SFT に比べてどれだけ優遇しているか」**
を数値化したものです。

^sec04-07

#### 第8文
sentence_id: sec04-08

> **“Note that the intractable normalization factor $Z(x)$ cancels out.”**

**和訳**
扱いにくい正規化因子 $Z(x)$ は打ち消し合うことに注意せよ。

**解説**
ここが DPO の魔法のように見える点です。

式(10)では各応答に

$$ r(x,y) = \beta \log \frac{\pi^\star(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)} + \beta \log Z(x) $$

という形で $+\beta \log Z(x)$ が付いていました。
でも Bradley–Terry では必要なのは **reward の差** です。

つまり winner と loser の差を取ると、

$$ r(x,y_w)-r(x,y_l) $$

の中で、同じ prompt $x$ に対する $\beta\log Z(x)$ は**両方に共通**なので消えます。

具体的には

$$ r(x,y_w)-r(x,y_l) = \beta \log \frac{\pi^\star(y_w\mid x)}{\pi_{\mathrm{SFT}}(y_w\mid x)} - \beta \log \frac{\pi^\star(y_l\mid x)}{\pi_{\mathrm{SFT}}(y_l\mid x)} $$

となって、もう $Z(x)$ は不要です。
これで、最初は計算不能に見えた正規化定数を気にせずに済みます。

^sec04-08

#### 第9文
sentence_id: sec04-09

> **“Simply put, Eq. (7b) requires the estimated reward for the preferred response to be larger than the estimated reward for the dispreferred response.”**

**和訳**
簡単に言えば、式(7b)は、好まれた応答の estimated reward が、好まれなかった応答の estimated reward より大きいことを要求する。

**解説**
これは DPO の意味を最も簡潔に言い直した文です。

つまり DPO は、

$$ \hat r_\theta(x,y_w) > \hat r_\theta(x,y_l) $$

になるように学習します。

そして $\hat r_\theta$ は「SFT からの持ち上げ度」だったので、さらに言い換えると DPO は

**「winner を SFT より相対的に持ち上げ、loser を相対的に持ち下げる」**

学習です。

### すごく具体的な見方

もし最初に $\pi_\theta=\pi_{\mathrm{SFT}}$ なら、すべての応答で

$$ \hat r_\theta(x,y)=0 $$

です。
すると 1 ペアあたりの DPO loss は

$$ -\log \sigma(0)= -\log 0.5 \approx 0.693 $$

で、「winner と loser を区別できていない」状態です。
学習が進むと $\hat r_w-\hat r_l$ が正に大きくなり、loss が小さくなります。
この見方をすると、DPO の挙動がかなり直感的になります。

^sec04-09

#### 第10文
sentence_id: sec04-10

> **“A strong assumption behind the DPO’s loss is that the preference data is well-modeled by a Bradley–Terry model.”**

**和訳**
DPO の loss の背後には、選好データが Bradley–Terry model でうまく表されるという強い仮定がある。

**解説**
ここはとても重要な注意点です。

DPO はきれいな理論を持っていますが、その出発点には
**「人間の preference は Bradley–Terry で説明できる」**
という仮定があります。

つまり、

* 各応答には潜在的なスカラー reward がある
* 人間はその差に応じて winner/loser を選ぶ

というかなり単純なモデルを採用しています。

現実の人間判断はもっと複雑かもしれません。
たとえば、

* 文体の好み
* 多目的な評価
* ラベルノイズ
* 人によるばらつき

などがあるので、Bradley–Terry が完全ではない可能性があります。
著者はここで、その限界を認めています。

^sec04-10

#### 第11文
sentence_id: sec04-11

> **“However, the Bradley–Terry model only tells us the probability that one response is preferred over another, and not the extent to which this preference will hold.”**

**和訳**
しかし Bradley–Terry model が教えてくれるのは、ある応答が別の応答より好まれる確率だけであり、その好みがどの程度強いかまでは教えてくれない。

**解説**
これが、この論文で DPO から ODPO へ進む理由です。

Bradley–Terry + DPO は、基本的に

* $y_w$ が $y_l$ に勝つかどうか

を扱っています。
でもそれだけでは、

* 僅差の勝ち
* 圧勝
* 有害応答を含むので絶対に避けたい差

を区別しません。

つまり DPO は **順序** は使うけれど、
**「どれくらい強く好まれるか」** は使っていないのです。
ここが著者の主張する DPO の限界です。

^sec04-11

#### 第12文
sentence_id: sec04-12

> **“To enhance DPO, we will introduce our modification to DPO, which generalizes DPO and introduces an offset between the responses in its loss function.”**

**和訳**
DPO を拡張するために、著者らは DPO を一般化した修正版を導入する。それは loss function の中で応答間に offset を導入するものである。

**解説**
これが次節 ODPO の予告です。

DPO は winner と loser の差が **正** ならよい、という感じでした。
ODPO はそれをさらに一歩進めて、

**winner は loser より、少なくとも $\Delta r$ だけ上であってほしい**

という形にします。

紙面上ではその式もすでに並んでいて、

### 式 (7c)

$$ \mathcal{L}_{\mathrm{ODPO}}(\theta) = - \mathbb{E}_{(x,y_w,y_l)\sim \mathcal{D}_{\mathrm{HF}}} \Big[ \log \sigma\big( \hat r_\theta(x,y_w)-\hat r_\theta(x,y_l)-\Delta r \big) \Big] \tag{7c} $$

です。
DPO の (7b) と比べると、差分から $\Delta r$ を引いています。
つまり **「ただ勝つだけでは足りず、margin を持って勝て」** に変わるわけです。

^sec04-12

## この節のまとめ

この 4 節の核心は、前節の RLHF 目的の最適解が

$$ \pi^\star(y\mid x)\propto \pi_{\mathrm{SFT}}(y\mid x)\exp(r(x,y)/\beta) $$

という形を持つことを利用し、そこから reward を
**SFT に対する相対尤度の対数比** として書き直すことです。
その結果、Bradley–Terry の preference likelihood を、別個の reward model なしで直接 $\pi_\theta$ の関数として表せます。これが DPO loss であり、実質的には **winner の estimated reward を loser より大きくする** 学習です。さらに著者は、その DPO が選好の強さを扱っていないことを指摘し、次節で ODPO に進みます。

## ここで特に押さえるべき4点

**1. 式(8)は「最適 policy の形」**
SFT を土台にしつつ、高 reward 応答を $\exp(r/\beta)$ で持ち上げる。

**2. estimated reward は外部 reward model ではない**
$$ \hat r_\theta(x,y)=\beta\log\frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{SFT}}(y\mid x)} $$
であり、「SFT からの相対的な持ち上げ度」を表す。

**3. $Z(x)$ は差分で消える**
だから全応答についての総和を実際に計算しなくてよい。これが DPO の実用性の大きな理由。

**4. DPO の限界は“強さ”を使わないこと**
winner と loser の順序は使うが、「どれくらい強く勝つべきか」は扱わない。そこで ODPO が出てくる。

次は **5 DPO with an Offset** に進むと、ここで見た DPO の差分項に、どうやって $\Delta r$ を入れていくのかがはっきり見えてきます。
