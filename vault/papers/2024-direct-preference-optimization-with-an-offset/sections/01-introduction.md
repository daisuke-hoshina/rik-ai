---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: introduction
section_order: 1
title: Introduction
status: complete
coverage_status: complete
source_sentence_count: 28
created: 2026-04-19
updated: 2026-04-19
---

# Introduction

## 精読

### 第1文
sentence_id: sec01-01

> Reinforcement learning from human feedback (RLHF) is a key building block in training the most modern large language models.

**和訳**
人間からのフィードバックによる強化学習（RLHF）は、最新の大規模言語モデルを訓練するうえで重要な中核技術である。

**解説**
まず著者は、RLHF が現在の LLM 開発でとても重要な役割を持っている、と位置づけています。

ここでいう `key building block` は、「全体を支える重要部品」という感じです。つまり、「RLHF は補助的な小技ではなく、現代の対話型 LLM を成立させる主要技術の一つだ」と言っています。

事前学習だけでも言語モデルは文章を生成できますが、それだけでは

- 役に立たない
- 失礼
- 危険
- 指示に従わない

ということが起こりえます。そこで、人間の好みに合わせて出力傾向を調整するのが RLHF です。


RLHF は、現代の対話型 LLM を支える主要技術の一つだと位置づけられている。
 問題設定の入り口として、まず RLHF の重要性を確認している。
 事前学習だけでは「話せる」だけで、「望ましい応答を返す」までは保証されない。

^sec01-01

### 第2文
sentence_id: sec01-02

> The algorithm aligns the language model’s responses to human preferences (Ouyang et al., 2022; Touvron et al., 2023; Anil et al., 2023; OpenAI et al., 2023).

**和訳**
このアルゴリズムは、言語モデルの応答を人間の好みに合うように調整する。

**解説**
ここでいう `align` は、「人間の価値観や期待に合わせる」という意味です。

たとえば人間は普通、

- より役に立つ回答
- より安全な回答
- より正確な回答
- より丁寧で自然な回答

を好みます。RLHF は、そのような好みを反映して、モデルがそういう出力をしやすくする方法です。

この論文では後で DPO や ODPO が出てきますが、これらも結局やりたいことは同じで、**「人間が好む応答をモデルに出させたい」** という alignment の問題を扱っています。


RLHF の本質は、人間の好みを反映してモデル出力を調整することにある。
 DPO/ODPO も最終的には同じ alignment の目的を共有していることを明示する。
 `align` は単に正解率を上げることではなく、「人間にとって望ましい出力」を増やすこと。

^sec01-02

### 第3文
sentence_id: sec01-03

> A typical implementation of RLHF is as follows.

**和訳**
RLHF の典型的な実装は次のようなものである。

**解説**
ここから著者は、まず「普通の RLHF はどうやるのか」を簡潔に説明し始めます。このあと 3 ステップが並びます。

論文を読むときは、ここを **比較対象としての従来法の説明** と捉えると分かりやすいです。あとで「DPO は何を省略したのか」「ODPO はその DPO のどこを拡張したのか」を理解する土台になります。


ここからは従来 RLHF の標準的な処理フローの説明に入る。
 後続の DPO と ODPO の差分を理解するための比較基準を置いている。
 新手法の説明の前に、まず「何を簡略化し、何を拡張するのか」を揃えている段階。

^sec01-03

### 第4文
sentence_id: sec01-04

> First, humans compare paired responses from a language model, i.e., they determine which of the responses is better, e.g., more helpful or less toxic.

**和訳**
まず、人間が言語モデルの 2 つの応答を比較し、どちらがより良いかを判断する。たとえば、より役に立つか、あるいは毒性が低いか、などである。

**解説**
これが **選好データ収集** の段階です。

たとえば同じ prompt に対してモデルが 2 つの答えを出したとします。

- 応答 A
- 応答 B

それを人間が見て、「B の方がよい」と選びます。この情報が **pairwise preference** です。

ここで大事なのは、人間はしばしば「絶対点数を付ける」よりも、**2 つを比べてどちらが良いか選ぶ方がやりやすい** ということです。だから RLHF や DPO 系では、この形のデータがよく使われます。


RLHF の最初の材料は、2 応答の比較から得られる pairwise preference である。
 DPO/ODPO が依拠する選好データの源泉を説明している。
 「どちらが良いか」は、人間が比較的安定して答えやすい評価形式である。

^sec01-04

### 第5文
sentence_id: sec01-05

> Second, a reward model is trained to give higher rewards to the responses preferred by humans.

**和訳**
次に、人間が好んだ応答に対してより高い報酬を与えるような reward model を学習する。

**解説**
ここが従来 RLHF の重要な中間段階です。

人間はすべての候補を毎回評価できないので、まず人間の好みをまねするモデルを作ります。それが **reward model** です。

直感的には、reward model は **「この応答は人間にどれくらい好まれそうか」** を点数化する採点器です。

つまり RLHF は、

1. 人間の比較データを集める
2. その比較から採点器を学ぶ
3. その採点器を使って言語モデルをさらに訓練する

という 2 段階構造になっています。DPO はこの真ん中の reward model 学習を省略する点が重要です。


従来 RLHF では、人間の好みを模倣する reward model が中間的に必要になる。
 後で DPO が省く要素として、reward model の位置づけを明確にしている。
 reward model は、人間の代わりに採点するスコアラーのようなもの。

^sec01-05

### 第6文
sentence_id: sec01-06

> Lastly, a reinforcement learning algorithm is used to update the model’s parameters to maximize the expected reward, while not diverging too much from the model’s initial parameters.

**和訳**
最後に、強化学習アルゴリズムを用いて、期待報酬が最大になるようにモデルのパラメータを更新する。ただし、元のモデルのパラメータからあまり離れすぎないようにする。

**解説**
ここが従来 RLHF の最後の段階です。

reward model が「この応答は高得点」と言うような応答をモデルが出しやすくなるように、RL で調整します。ただし、reward だけを追いかけるとモデルが極端な出力に走る危険があります。そこで

- もともとの自然さ
- 流暢さ
- 既存の能力

を壊しすぎないように、**元のモデルからあまり離れない制約** を入れます。

この「離れすぎない」を測る代表的な量が、後で出てくる **KL divergence** です。ざっくり言えば、**KL が小さい = 元のモデルに近い** です。


従来 RLHF は、期待報酬を上げつつ元モデルから離れすぎないよう RL で最適化する。
 後半で出てくる reward-KL trade-off の背景を先に作っている。
 reward を追いすぎると不自然な出力に偏るため、「元モデルからのズレ」を同時に見る必要がある。

^sec01-06

### 第7文
sentence_id: sec01-07

> The aforementioned implementation of RLHF, however, is tedious for two reasons.

**和訳**
しかし、上述の RLHF の実装は、2 つの理由から手間がかかる。

**解説**
ここで論文の論点が切り替わります。前の段落では RLHF を標準法として説明しましたが、この段落では **「その標準法は実際にはかなり大変だ」** と言い始めます。

`tedious` はここでは「理論的に間違っている」ではなく、**実装・運用・計算コストの面で面倒** という意味です。つまり問題は「うまくいかない」ではなく「重い・大変・扱いづらい」です。


著者は RLHF の有効性を否定せず、その実務上の重さを問題にしている。
 DPO の必要性を導くための転換点になっている。
 問題は「効かない」ことではなく「回すのが重い」ことにある。

^sec01-07

### 第8文
sentence_id: sec01-08

> First, the reward model is usually a model as large as the language model itself, which is expensive to train and store.

**和訳**
第一に、reward model は通常、言語モデル本体と同程度の大きさのモデルであり、学習にも保存にもコストがかかる。

**解説**
これはかなり現実的な問題です。

もし元の LLM が巨大なら、それに匹敵する reward model もまた巨大になります。すると

- 学習コストが高い
- GPU メモリを食う
- 保存コストが高い
- 管理すべきモデルが 1 個ではなく 2 個になる

という負担が発生します。

つまり従来 RLHF では、**本命の言語モデルに加えて、もう 1 つ大きな採点器まで維持しなければならない** わけです。DPO が魅力的なのは、この reward model を明示的には学習しなくてよい点です。


reward model の追加学習と保持自体が、従来 RLHF の大きな負担になっている。
 DPO が省略するコスト要因の 1 つを具体化している。
 LLM 本体とは別に、同規模の採点器まで抱えるのはかなり重い。

^sec01-08

### 第9文
sentence_id: sec01-09

> Second, reinforcement learning algorithms are known to be very sensitive to the choice of hyperparameters (Zheng et al., 2023), and, thus, hard to tune.

**和訳**
第二に、強化学習アルゴリズムはハイパーパラメータの選び方に非常に敏感であることが知られており、そのため調整が難しい。

**解説**
これも実務では大きな問題です。

強化学習では、たとえば

- 学習率
- KL penalty の強さ
- バッチサイズ
- rollout の設定
- クリップ幅
- reward scaling

など、多くの設定が効いてきます。しかも少し設定を変えるだけで、学習が不安定になったり、性能が大きく変わったりします。

この文のポイントは、**RLHF の難しさは「理論の複雑さ」だけでなく、「チューニングの難しさ」にもある** ということです。だから「もっと簡単な alignment 法を作りたい」という流れが自然に出てきます。


RLHF の重さには、RL 特有のハイパーパラメータ調整の難しさも含まれる。
 DPO の「RL を使わない」という利点を準備している。
 RL 系の最適化は、少し設定を変えるだけでも壊れやすい。

^sec01-09

### 第10文
sentence_id: sec01-10

> Therefore, a fruitful line of work attempts to design alternative simpler implementations of RLHF (Welleck et al., 2020; Lu et al., 2022; Zhao et al., 2023).

**和訳**
そのため、RLHF のより単純な代替実装を設計しようとする有望な研究の流れが生まれている。

**解説**
ここは研究分野全体の位置づけです。

つまり著者は、自分たちの仕事を **「RLHF をもっと簡単に、扱いやすくする流れの中にある研究」** として置いています。

この段階ではまだ DPO も ODPO も出てきませんが、「従来 RLHF は重い -> だから簡略化した手法が求められる」という問題設定が明確になりました。このあと DPO がその代表例として紹介されます。


本研究は、RLHF を簡略化する広い研究潮流の一部として位置づけられている。
 DPO と ODPO を単発の工夫ではなく、既存潮流の延長に置いている。
 「もっと軽い alignment を作りたい」という需要が分野全体で共有されている。

^sec01-10

### 第11文
sentence_id: sec01-11

> A highly successful and straightforward alternative to RLHF is direct preference optimization (DPO; Rafailov et al., 2023).

**和訳**
RLHF の非常に成功していて分かりやすい代替手法として、Direct Preference Optimization（DPO）がある。

**解説**
ここでようやく DPO が主役として登場します。

著者は DPO を、

- `highly successful`（かなり成功している）
- `straightforward`（分かりやすい、素直）

と評価しています。

つまり DPO は単なる理論提案ではなく、**実際に有力な alignment 手法として認識されている** という前提でこの論文は書かれています。

この論文の立場は「DPO を否定する」ではありません。むしろ **DPO は良い。でも、まだ改善できるところがある** という姿勢です。


DPO は、既に有力で実用的な alignment 手法として認識されている。
 提案法 ODPO が DPO の否定ではなく拡張であることを示す出発点。
 ここでは DPO は「倒すべきベースライン」ではなく、「良い土台」として扱われている。

^sec01-11

### 第12文
sentence_id: sec01-12

> Unlike the conventional implementation of RLHF, DPO does not train a reward model and sidesteps the use of any reinforcement learning algorithm.

**和訳**
従来の RLHF 実装と異なり、DPO は reward model を学習せず、また強化学習アルゴリズムも使わない。

**解説**
これが DPO の一番大きな売りです。

従来 RLHF の重さの原因だった 2 つ、

- reward model 学習
- RL チューニング

を、DPO はどちらも避けます。

つまり DPO は、**pairwise preference data から、もっと直接的に言語モデルを更新する** 方法です。

この文を読むときは、DPO は「RLHF と同じ目的を、より軽い実装で目指す方法」と理解するとよいです。


DPO は、従来 RLHF の主要な重さの原因を 2 つとも省いている。
 DPO が有望視される理由を、従来 RLHF との対比で明確にする。
 reward model も RL も使わない、というのが DPO の分かりやすい魅力。

^sec01-12

### 第13文
sentence_id: sec01-13

> Instead, it fine-tunes the language model’s weights to maximize the likelihood of the preference data directly using the Bradley-Terry model (Bradley and Terry, 1952).

**和訳**
その代わりに、DPO は Bradley-Terry モデルを用いて、選好データの尤度を直接最大化するように言語モデルの重みを fine-tune する。

**解説**
ここは少し抽象的なので、丁寧にほどきます。

まず `Bradley-Terry model` は、2 つの候補 A, B があるときに **A が B より選ばれる確率は、それぞれの「強さ」の差で決まる** と考える pairwise choice の古典モデルです。

DPO はこの考えを使って、

- chosen response
- rejected response

の比較データを、モデルの確率から直接説明しようとします。

ここで大事なのは、DPO が最大化するのは **「良い応答そのものの尤度」** ではなく、より正確には **「人間の選好データが観測される尤度」** だということです。

つまり DPO は、「人間が B を A より選んだのなら、その選択が起こりやすいようにモデルを調整する」という学習をしています。


DPO は Bradley-Terry 型の pairwise choice モデルを通じて、選好データの尤度を直接最適化する。
 DPO の学習対象が何かを、誤解しやすい「良い応答の尤度最大化」と切り分けている。
 人間の「B を選んだ」という観測が起きやすいように、モデルの確率を動かすイメージ。

^sec01-13

### 第14文
sentence_id: sec01-14

> Intuitively, each DPO gradient update to the model’s parameters increases the likelihood of the preferred response and decreases the likelihood of the dispreferred response.

**和訳**
直感的に言えば、DPO の各勾配更新は、好まれた応答の尤度を上げ、好まれなかった応答の尤度を下げるようにモデルのパラメータを動かす。

**解説**
これは DPO の挙動をかなり分かりやすく言い換えた一文です。

ある prompt に対して

- `y_w`: chosen
- `y_l`: rejected

があるとき、DPO はざっくり

- `y_w` を出しやすくする
- `y_l` を出しにくくする

方向に学習します。

つまり DPO は、**「良い方を押し上げ、悪い方を押し下げる」** という、とても自然な pairwise 学習です。

ここまでで、DPO がなぜシンプルで魅力的なのかが見えます。ただし、次の段落で「その自然さゆえの限界」が指摘されます。


DPO の更新は、chosen を押し上げ rejected を押し下げる pairwise 学習として理解できる。
 後で ODPO が何を追加するのかを直感的に比較しやすくしている。
 「良い方を押し上げ、悪い方を押し下げる」という説明が、DPO の最小直感である。

^sec01-14

### 第15文
sentence_id: sec01-15

> However, DPO only takes the ordering between the model’s responses into account and not the extent to which one response is preferred over another.

**和訳**
しかし、DPO が考慮しているのはモデル応答間の順序だけであり、ある応答が別の応答よりどの程度強く好まれているかまでは考慮していない。

**解説**
ここがこの論文の核心です。

DPO が使う情報は基本的に **A より B が上** という順序だけです。

でも現実には、

- A と B はほぼ同じで、B がほんの少し上
- A は明らかに危険で、B は非常に良い

というように、**勝ち方の大きさ** に差があります。

DPO はこの 2 つを、どちらも単なる **「B が chosen, A が rejected」** という 1 件の pair として扱ってしまいます。

つまりこの論文の問題意識は、**DPO は選好の「符号」は使うが、「大きさ」は捨てている** という点にあります。


DPO の限界は、選好の順序しか使わず、強さの情報を捨てていることにある。
 ODPO を導く核心的な問題提起。
 僅差の勝ちと圧勝を同じ 1 ペアとして扱うのが DPO の弱点。

^sec01-15

### 第16文
sentence_id: sec01-16

> In many settings, the difference in quality between the two responses is known-either by asking humans (Stiennon et al., 2020; Touvron et al., 2023) or through point-wise scores, e.g., toxicity scores, sentiment scores, code-based execution scores, etc.

**和訳**
多くの状況では、2 つの応答の品質差は分かっている。これは、人間に直接尋ねることによって得られる場合もあれば、毒性スコア、感情スコア、コード実行スコアなどの point-wise score によって得られる場合もある。

**解説**
ここで著者は、「強さの情報は実は手に入ることが多い」と言っています。

たとえば、

- 人間が「少し良い」「かなり良い」「圧倒的に良い」と段階評価する
- toxicity classifier が `0.95 vs 0.10` のようなスコアを出す
- sentiment classifier がポジティブ度を出す
- コードならテスト通過数で品質差を測る

といった形です。

つまり **DPO が使っていない情報は、存在しないのではなく、すでにあることが多い** のです。

なお、脚注では具体例として、人間が `significantly better / better / slightly better / negligibly better / unsure` のように選好の強さを回答する例が挙げられています。つまり「どれくらい好むか」を人間に聞く設計自体は、十分自然だと著者は考えています。


選好の強さの情報は、多くの設定で既に観測可能である。
 ODPO が使う追加情報が、非現実的な仮定ではないことを示している。
 「少し良い」と「かなり良い」を区別する情報は、人手でも classifier でも得られることが多い。

^sec01-16

### 第17文
sentence_id: sec01-17

> In that context, a natural question is the following: how can we make use of this information to better align language models with human preferences?

**和訳**
そのような状況において自然に生じる問いは、こうした情報をどのように使えば、言語モデルをよりよく人間の好みに合わせられるのか、ということである。

**解説**
ここで Introduction の問題提起が明確になります。

ここまでをまとめると、

- 従来 RLHF は重い
- DPO は軽い
- でも DPO は選好の強さを使っていない
- その強さの情報は、多くの場合すでにある

だから自然に **「その追加情報を DPO に入れたら、もっと良くなるのでは？」** という問いが出てきます。

この一文は、まさに ODPO 提案への橋渡しです。


ODPO の提案は、既に存在する強さ情報をどう活用するかという自然な問いから出てくる。
 問題設定から提案法への橋渡し。
 DPO が捨てている情報があるなら、それを使いたくなるのは自然な流れ。

^sec01-17

### 第18文
sentence_id: sec01-18

> To answer this question, we propose a new method, which we term DPO with an offset (ODPO).

**和訳**
この問いに答えるために、著者らは DPO with an offset（ODPO）と呼ぶ新しい手法を提案する。

**解説**
ここで提案手法が正式に登場します。

名前の通り、ODPO は **DPO に offset を入れたもの** です。

この段階ではまだ数式は出ていませんが、少なくとも直感としては **chosen と rejected の間に必要な差分を設ける** 手法だと予告されています。


ODPO は、選好の強さを取り込むための新しい DPO 拡張として導入される。
 問題提起に対する著者の回答を明示する。
 名前の時点で「DPO + offset」という設計思想がかなりそのまま現れている。

^sec01-18

### 第19文
sentence_id: sec01-19

> ODPO is a generalization of DPO that incorporates the difference between responses when modeling preference data.

**和訳**
ODPO は、選好データをモデル化するときに応答間の差を取り込む、DPO の一般化である。

**解説**
`generalization` という言葉が重要です。

これは「DPO と全く別の思想」ではなく、**DPO を含む、より広い枠組み** だという意味です。

つまり ODPO は DPO を壊して置き換えるのではなく、**DPO では無視されていた「差の大きさ」を追加した拡張版** という位置づけです。


ODPO は DPO を特殊ケースとして含む、自然な拡張として定義されている。
 提案法が DPO と連続的につながっていることを示す。
 新しい別物ではなく、「DPO に足りなかった情報を足した版」と見ると分かりやすい。

^sec01-19

### 第20文
sentence_id: sec01-20

> The intuition behind ODPO is simple; it requires the language model to increase the likelihood of the preferred responses compared to the dispreferred responses by an offset that is determined based on the difference between their associated reward values.

**和訳**
ODPO の直感は単純である。すなわち、好まれた応答の尤度が好まれなかった応答の尤度より高くなるようにするが、その差は、両者に対応する reward 値の差に基づいて決まる offset だけ大きくなければならない。

**解説**
ここが最重要文です。

DPO では、ざっくり言えば **chosen が rejected を上回ればよい** という感じでした。

ODPO ではそれを少し厳しくして、**chosen は rejected を、少なくとも `Δr` だけ上回ってほしい** とします。この `Δr` が **offset** です。

そしてその offset は固定値ではなく、**その 2 応答の quality difference に応じて変わる** のがポイントです。

イメージとしては

- わずかな差のペア -> 小さな margin で十分
- 大きな差のペア -> 大きな margin を要求

です。

つまり ODPO は、**「勝てばいい」ではなく「どれだけ差をつけて勝つべきか」を学習に入れる** 方法です。


ODPO は、chosen と rejected の間に、強さに応じた可変 margin を要求する。
 提案法の核心アイデアを直感レベルで要約している。
 `小差のペアには小 margin、大差のペアには大 margin` という理解が一番重要。

^sec01-20

### 第21文
sentence_id: sec01-21

> Therefore, the larger the reward of the preferred response in comparison to the dispreferred response, the higher the likelihood needs to be over the likelihood of the dispreferred response.

**和訳**
したがって、好まれた応答の reward が好まれなかった応答に比べて大きいほど、その応答の尤度は、好まれなかった応答の尤度よりもさらに大きくなっていなければならない。

**解説**
これは前文の言い換えですが、実務感覚に近い重要な文です。

たとえば

- pair A: chosen が rejected より「少しだけ」良い
- pair B: chosen が rejected より「圧倒的に」良い

なら、ODPO は pair B に対してより強い学習圧をかけます。

これはとても自然です。なぜなら、有害応答や明白な誤答を含むペアでは、モデルにはよりはっきりと「そちらを避けてほしい」からです。


quality gap が大きいペアほど、ODPO はより大きな尤度差を要求する。
 offset が具体的にどのような学習圧の差として現れるかを説明する。
 危険な応答を含むペアには、単なる僅差の修正より強い押し戻しが必要になる。

^sec01-21

### 第22文
sentence_id: sec01-22

> We further show that when the offset is set to zero, ODPO is equivalent to DPO.

**和訳**
さらに、offset を 0 に設定すると、ODPO は DPO と等価になることを示す。

**解説**
これは理論的にとても大事です。

もし `offset = 0` なら、`chosen は rejected を上回れ` というだけになるので、元の DPO に戻ります。

つまり ODPO は、

- 新しい奇妙な別物

ではなく、

- **DPO を特殊ケースとして含む拡張**

です。

この性質があると、提案法としてかなり自然です。「余計な自由度を足しただけ」ではなく、**従来法を内包した拡張** として理解できます。


`offset = 0` のとき DPO に戻ることが、ODPO の自然さを支えている。
 ODPO が DPO と連続的につながる理論的性質を押さえている。
 DPO は ODPO の一番単純な特例だと見ればよい。

^sec01-22

### 第23文
sentence_id: sec01-23

> This process is illustrated in Fig. 1.

**和訳**
この仕組みは図 1 に示されている。

**解説**
2 ページの図 1 は、DPO と ODPO の違いを直感的に表した図です。図では、ODPO が **preferred output に、dispreferred output よりさらに多くの確率質量を与えるよう要求する** こと、しかもその差が「どれだけ好まれるか」に応じて変わることが示されています。

図の見方としては、

- **DPO**: preferred が dispreferred より上ならよい
- **ODPO**: preferred が dispreferred より、さらに指定された margin 分だけ上であることを求める

と理解すれば十分です。数式を読む前の直感として、とても大事な図です。


図 1 は、DPO と ODPO の差を「margin の有無」で直感的に見せている。
 数式に入る前の視覚的理解を補助する。
 図の理解は「ODPO は勝つだけでなく、差を要求する」で十分。

^sec01-23

### 第24文
sentence_id: sec01-24

> In our experiments, we fine-tune language models of various sizes with DPO and ODPO and compare the two methods.

**和訳**
実験では、さまざまなサイズの言語モデルを DPO と ODPO で fine-tune し、両者を比較する。

**解説**
ここからは Introduction の中の「結果の要約」です。

著者は、ODPO が理論的に面白いだけでなく、**実際に DPO より良いのか** を検証しています。しかも 1 つの小さな設定だけではなく、複数のモデルサイズ・複数タスクで比較している点を強調しています。


実験は、ODPO の有効性を DPO と直接比較する形で設計されている。
 提案法の実証パートに入ることを告げる。
 「理論だけでなく、複数設定で実際に比べた」というのがここでのメッセージ。

^sec01-24

### 第25文
sentence_id: sec01-25

> In cases where a ground-truth reward function is given, we measure two competing metrics: (i) the average reward associated with the generations from the fine-tuned model, and (ii) the KL divergence between the language model before and after the fine-tuning.

**和訳**
ground-truth の reward function が与えられている場合には、2 つの競合する指標を測定する。(i) fine-tune 後のモデルが生成した応答の平均 reward、(ii) fine-tuning 前後の言語モデル間の KL divergence である。

**解説**
ここはとても重要です。

著者は、性能を 1 個の数字だけで評価していません。見ているのは 2 つです。

1. **平均 reward**
   -> どれだけ望ましい出力をするようになったか
2. **KL divergence**
   -> 元のモデルからどれだけ離れたか

この 2 つはしばしばトレードオフです。reward を上げようとしすぎると、元モデルから大きく離れてしまうことがあります。

だから著者は単に「reward が高い方が勝ち」とは言わず、**reward と KL のバランスの良さ** を見るわけです。


実験評価では、性能向上と元モデルからの乖離を同時に測っている。
 後で出てくる Pareto frontier の意味を先に準備している。
 「強くしたが壊れた」のか「強くしても元の良さを保てた」のかを分けて見ている。

^sec01-25

### 第26文
sentence_id: sec01-26

> Based on the results of sentiment and toxicity control tasks, we observe that ODPO more often appears on the Pareto frontier of reward and KL compared to DPO.

**和訳**
感情制御タスクと毒性制御タスクの結果に基づくと、ODPO は DPO よりも reward と KL の Pareto frontier 上により頻繁に現れることが分かった。

**解説**
`Pareto frontier` は、片方を良くしようとするともう片方が悪くなってしまうときの、**これ以上単純には改善できない「良いバランスの点の集まり」** です。

つまりこの文は、ODPO が

- 同じ KL ならより高 reward
- 同じ reward ならより低 KL

のような、**より効率の良い折衷点** を出しやすかった、と言っています。

ここでの主張は「ODPO が全部の点で絶対勝ち」ではなく、**trade-off 全体で見たときに ODPO の方が有望な点に乗りやすい** というものです。この言い方はかなり慎重で、良い論文らしい書き方です。


ODPO は、reward-KL trade-off 全体で見て、より良い折衷点に乗りやすい。
 提案法の主な実験的利点を、慎重な表現で要約している。
 「全部勝ち」ではなく「良いバランスの点を出しやすい」という主張。

^sec01-26

### 第27文
sentence_id: sec01-27

> We then apply ODPO to a summarization task, where we use the scores given by humans on a Likert scale to define an offset between the two summaries.

**和訳**
続いて ODPO を要約タスクに適用し、そこで人間が Likert scale で与えたスコアを使って、2 つの要約の間の offset を定義する。

**解説**
ここでは、感情や毒性のような自動 reward ではなく、**人間評価を使うケース** が説明されています。

Likert scale は、たとえば 1-7 段階のような主観評価尺度です。要するに、人間が

- この要約はかなり良い
- こちらは少し劣る

のように付けた点数差を、ODPO の offset に使うわけです。

これはこの論文の大事な点で、ODPO は **classifier ベースの automatic score にしか使えない方法ではない** ということを示しています。人間が付けた強さ情報も、そのまま利用できます。


ODPO は、自動スコアだけでなく人手評価由来の強さ情報も利用できる。
 提案法の適用範囲が広いことを示している。
 Likert の点差を、そのまま chosen-rejected 間の margin 設定に使うイメージ。

^sec01-27

### 第28文
sentence_id: sec01-28

> We observe that on average and across different sampling temperatures, ODPO results in a higher win rate over human-written summaries compared to DPO.

**和訳**
平均的に見ても、また異なる sampling temperature 全体にわたって見ても、ODPO は DPO より高い、人手で書かれた要約に対する勝率を示した。

**解説**
ここは少し読み違えやすい文です。

意味は、

- DPO で fine-tune したモデルの要約
- ODPO で fine-tune したモデルの要約

を、それぞれ **human-written summary** と比較したとき、**ODPO の方がより高い win rate を出した** ということです。

つまり

- ODPO が DPO に直接勝った、という意味ではなく
- 両者を別々に人間要約と比べたとき、ODPO の方が良かった

という意味です。

また `sampling temperature` を変えてもこの傾向が平均的に保たれた、というのは、結果が特定の decoding 設定だけに依存していないことを示したいのだと思ってよいです。


要約タスクでも、ODPO は人間要約に対する比較で DPO より強い傾向を示した。
 Introduction の締めとして、提案法の有効性を別タスクでも補強する。
 decoding 温度を変えても傾向が保たれるのは、結果の頑健性を示すサイン。

^sec01-28

## 全体の流れ

この Introduction では以下の点が順を追って明確に整理されています。
- 従来手法の課題：RLHFは有効だが、報酬モデルの学習と強化学習のハイパーパラメータ調整が重い。
- DPOの強み：二値の勝敗データから報酬モデルやRLを経由せず直接言語モデルをファインチューニングできる。
- DPOの限界：「僅差での勝ち」と「圧倒的な勝ち」を区別できず、選好の「強さ」の情報を捨ててしまっている。
- 提案手法（ODPO）：選好の強さをオフセット（マージン）として目的関数に組み込むことで、DPOを一般化し拡張した。
- 実験結果：小規模データセット等において、ODPOはDPOよりも優れた報酬-KLのトレードオフや、人間要約に対する高い勝率を示した。