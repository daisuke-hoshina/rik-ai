---
paper_id: paper-2022-museformer
section_id: museformer
section_order: 3
title: Museformer
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 53
created: 2026-04-18
updated: 2026-04-18
---

# Museformer

## 精読

### 3 Museformer

#### 第1文
sentence_id: sec03-museformer-01

> In order to well model long music sequences as well as their music structures, we propose Museformer.

日本語訳:
長い音楽系列とその音楽構造をうまくモデリングするために、我々は Museformer を提案する。

解説:
要点:
この1文で、この章の目的がはっきり示されている。Museformer は単に「長い系列を回せる Transformer」ではなく、長さと構造の両方に答えるためのモデルとして提案されている。

論文全体での役割:
この章の導入として、Museformer が解こうとしている二つの課題をまとめて提示している。

具体例・直感:
長い曲を扱えることと、曲らしい構造を出せることを同時に狙うモデルである。

^sec03-museformer-01

#### 第2文
sentence_id: sec03-museformer-02

> The general idea is that we do not need to focus on the whole sequence with the same importance level given that the complexity of pair-wise full attention is unacceptably high, but instead we combine two different attention schemes – fine-grained attention for the structure-related bars, and coarse-grained attention for the other bars.

日本語訳:
基本的な考え方は、トークン対ごとの full attention の計算量が大きすぎる以上、系列全体を同じ重要度で扱う必要はなく、その代わりに、structure-related bars には fine-grained attention を、その他の小節には coarse-grained attention を適用する、というものである。

解説:
要点:
これが Museformer の本質である。普通の full attention は、原理上すべてのトークン対をほぼ同じ解像度で扱うが、著者は、音楽ではそれは無駄が多いと考える。今の小節にとって本当に重要なのは、構造的に結びついている過去小節であって、その他の過去はもっと粗く扱ってもよい。

論文全体での役割:
Museformer の設計原理を最初に一文で要約している。

具体例・直感:
全部を平等に見るのではなく、重要な過去だけ細かく見るモデルである。

^sec03-museformer-02

#### 第3文
sentence_id: sec03-museformer-03

> Museformer basically follows the original Transformer architecture [39], and a novel fine- and coarse-grained attention (FC-Attention) is designed to replace the original self-attention module to tackle the challenges in long music sequence modeling.

日本語訳:
Museformer は基本的には元の Transformer アーキテクチャに従っており、長い音楽系列モデリングの課題に対処するために、元の self-attention モジュールを置き換える新しい fine- and coarse-grained attention（FC-Attention）が設計されている。

解説:
要点:
ここで重要なのは、「Transformer を全部作り直した」のではないという点である。骨格は Transformer のままで、self-attention の部分だけを音楽向けに作り替えている。

論文全体での役割:
Museformer の新規性が、モデル全体ではなく attention 設計に集中していることを明示している。

具体例・直感:
本体は Transformer のままで、見る仕組みだけを音楽向けに入れ替えた設計だと理解できる。

^sec03-museformer-03

#### 第4文
sentence_id: sec03-museformer-04

> Museformer takes a music token sequence X = X1, . . . , Xb as input, where b denotes the number of music bars, and the i-th bar Xi = xi,1, . . . , xi,|Xi| contains |Xi| tokens.

日本語訳:
Museformer は、音楽トークン列 X = X1, ..., Xb を入力として受け取る。ここで b は小節数を表し、i 番目の小節 Xi = xi,1, ..., xi,|Xi| は |Xi| 個のトークンを含む。

解説:
要点:
この論文では、系列全体をまず小節単位に分けて考えている。つまり最上位の単位は token ではなく bar であり、各小節 Xi の中に複数トークンが入っている。

論文全体での役割:
Museformer が bar-aware な設計であることを、記法レベルから示している。

具体例・直感:
曲全体を、まず小節の列として捉え、その各小節の中に音楽トークンが並んでいるイメージである。

^sec03-museformer-04

#### 第5文
sentence_id: sec03-museformer-05

> For the i-th bar where i = 1, . . . , b, we insert a summary token si after it to facilitate local information aggregation in FC-Attention.

日本語訳:
i = 1, ..., b の各小節について、FC-Attention における局所情報集約を容易にするため、その後ろに summary token si を挿入する。

解説:
要点:
ここで summary token が登場する。各小節のあとに、その小節全体を要約するための特別なトークンを1個置く設計である。

論文全体での役割:
coarse-grained attention を成立させるための基本部品を導入している。

具体例・直感:
各小節の中身を1個の要約ベクトルにまとめるための窓口のような役割である。

^sec03-museformer-05

#### 第6文
sentence_id: sec03-museformer-06

> The summary token sequence is denoted by S = s1, . . . , sb.

日本語訳:
summary token の列は S = s1, ..., sb と表す。

解説:
要点:
これは記号の定義である。後の式で summary token 全体をまとめて扱うために、S という記号を導入している。

論文全体での役割:
後続の定式化を読みやすくするための準備になっている。

具体例・直感:
各小節の summary token をまとめた列に名前を付けた形である。

^sec03-museformer-06

#### 第7文
sentence_id: sec03-museformer-07

> After the insertion, the overall token sequence becomes X1, s1 · · · , Xb, sb.

日本語訳:
この挿入の後、全体のトークン列は X1, s1, ..., Xb, sb となる。

解説:
要点:
つまり小節ごとのトークン列の後ろに要約トークンが1個ずつ付く並びである。これで「小節の中身」と「小節の要約」が同じ系列内に共存する。

論文全体での役割:
Museformer が実際に処理する入力系列の形を明示している。

具体例・直感:
小節本体のあとに、その小節のメモのような要約トークンが付く構造である。

^sec03-museformer-07

#### 第8文
sentence_id: sec03-museformer-08

> The embedding layer embeds the overall token sequence into a vector space, and concatenates bar embeddings and beat embeddings as the positional information [10], followed by a linear projection.

日本語訳:
埋め込み層は、この全体トークン列をベクトル空間に埋め込み、位置情報として bar embedding と beat embedding を連結し、その後に線形射影を行う。

解説:
要点:
ここは音楽らしい工夫である。Museformer では単純な absolute position だけでなく、「どの小節か」「小節内のどの拍か」という情報を位置情報として使っている。音楽ではトークン番号そのものより、bar と beat の方が自然な座標系だからである。

論文全体での役割:
Museformer が NLP 的な位置符号化をそのまま使わず、音楽の時間構造を反映していることを示している。

具体例・直感:
何番目のトークンかより、何小節目の何拍目かの方が音楽では重要だ、という発想である。

^sec03-museformer-08

#### 第9文
sentence_id: sec03-museformer-09

> The Museformer layers then model the contextual representation, and the hidden state output by the last layer is fed into a softmax classifier to predict the next token.

日本語訳:
その後、Museformer の各層が文脈表現をモデリングし、最終層の隠れ状態が softmax 分類器に入力されて次トークンを予測する。

解説:
要点:
全体の流れとしては通常の自己回帰 Transformer と同じである。埋め込み、複数層の Transformer 処理、次トークン予測という構成になっている。

論文全体での役割:
Museformer が通常の autoregressive generation フレームワークの上に乗っていることを確認している。

具体例・直感:
変わっているのは出力方式ではなく、文脈をどう集めるかの部分である。

^sec03-museformer-09

#### 第10文
sentence_id: sec03-museformer-10

> In the following part, we first give a brief formulation of the attention mechanism (§3.1). Then, we introduce the details of FC-Attention (§3.2), followed by the selection of the structure-related bars (§3.3). Finally, we discuss the merits of Museformer (§3.4).

日本語訳:
以下では、まず attention 機構の簡単な定式化を与え（§3.1）、次に FC-Attention の詳細を説明し（§3.2）、続いて structure-related bars の選択法を述べ（§3.3）、最後に Museformer の利点を議論する（§3.4）。

解説:
要点:
これは章構成の案内だが、そのままこの章の論理順でもある。Museformer は、標準 attention の上に立ち、そこに FC-Attention を被せ、さらに「どの bar を精密に見るか」を統計から決め、その設計の意義を説明する、という順で組み立てられている。

論文全体での役割:
3章全体の設計図を明示している。

具体例・直感:
まず普通の attention を確認し、その上で Museformer 独自の工夫を積み重ねていく構成である。

^sec03-museformer-10

### 3.1 Preliminary: Attention

#### 第1文
sentence_id: sec03-preliminary-attention-01

> The attention mechanism [39] is the basis of FC-Attention.

日本語訳:
attention 機構 [39] は FC-Attention の基礎である。

解説:
要点:
FC-Attention は完全に新しい数式体系ではなく、標準 attention を土台にしている。Museformer は attention を捨てるのではなく、どこを source にするかを工夫した派生形だと理解すると分かりやすい。

論文全体での役割:
FC-Attention が標準 attention の延長線上にあることを示している。

具体例・直感:
新しいのは attention の骨格ではなく、参照先の設計である。

^sec03-preliminary-attention-01

#### 第2文
sentence_id: sec03-preliminary-attention-02

> It receives two sequential inputs, namely source X ∈ R^{nsrc×d} and target X′ ∈ R^{ntgt×d}, where nsrc and ntgt are the sequence lengths of source and target respectively, d is the embedding dimension.

日本語訳:
それは二つの系列入力、すなわち source X ∈ R^{nsrc×d} と target X' ∈ R^{ntgt×d} を受け取る。ここで nsrc と ntgt はそれぞれ source と target の系列長、d は埋め込み次元である。

解説:
要点:
ここでは attention を、問い合わせ側である target と参照される側である source の関係として書いている。self-attention だと source と target は同じ列だが、FC-Attention ではこの見方が重要になる。なぜなら後で、summary token が bar 内を見るときと、music token が structure-related bar や summary token を見るときで、source が変わるからである。

論文全体での役割:
後の FC-Attention の式を理解するための抽象的な枠組みを与えている。

具体例・直感:
「誰が見る側か」と「何を見る側か」を分けて考えると、後の式が読みやすい。

^sec03-preliminary-attention-02

#### 第3文
sentence_id: sec03-preliminary-attention-03

> It computes contextual representation for each x′i ∈ R^{1×d} in target X′ as
> Attn(x′i, X) = softmax(x′iWQ(XWK)^T / √d) XWV , (1)

日本語訳:
それは、target X' 中の各 x'_i ∈ R^{1×d} に対して、`Attn(x'_i, X) = softmax(x'_i W_Q (X W_K)^T / sqrt(d)) X W_V` として文脈表現を計算する。

解説:
要点:
これは標準的な scaled dot-product attention である。直感的には、x'_i W_Q が「何を知りたいか」という query、X W_K が source 側の key、X W_V が source 側の value になっている。まず query と各 key の相性を計算し、softmax で重みを作り、その重みに従って value を混ぜ合わせる。

論文全体での役割:
FC-Attention の内部計算が、式そのものとしては通常の attention と同じだと示している。

具体例・直感:
attention とは、target の各位置が source のどこをどれだけ参照するかを決める仕組みである。

^sec03-preliminary-attention-03

#### 第4文
sentence_id: sec03-preliminary-attention-04

> where WQ, WK, WV ∈ R^{d×d} are the trainable parameters.

日本語訳:
ここで WQ, WK, WV ∈ R^{d×d} は学習可能なパラメータである。

解説:
要点:
これは通常の attention と同じである。学習によって、どの特徴を query / key / value として見るべきかが決まる。

論文全体での役割:
標準 attention の構成要素を補足している。

具体例・直感:
モデルは訓練を通じて、「何に注目すべきか」を自動で学んでいく。

^sec03-preliminary-attention-04

#### 第5文
sentence_id: sec03-preliminary-attention-05

> In practice, we employ the multi-head version of attention, but omit it from the equation for simplicity.

日本語訳:
実際には multi-head 版の attention を用いるが、式を簡単にするためここでは省略している。

解説:
要点:
つまり実装上は普通の Transformer と同じく multi-head attention である。論文では本質だけ見せるため、1ヘッド版の式で書いている。

論文全体での役割:
定式化の簡略化についての注意書きになっている。

具体例・直感:
実装は通常の Transformer に近いが、論文では説明を簡潔にしている。

^sec03-preliminary-attention-05

### 3.2 Fine- and Coarse-Grained Attention

#### 第1文
sentence_id: sec03-fc-attention-01

> The basic idea of FC-Attention is that, instead of directly attending to all the tokens which causes the quadratic complexity, a token of a specific bar only directly attends to the structure-related bars that are essential for generating structured music (fine-grained attention), and for the other bars, the token only attends to their summary tokens to obtain concentrated information (coarse-grained attention).

日本語訳:
FC-Attention の基本的な考え方は、二次計算量を生むように全トークンへ直接 attention するのではなく、ある小節のトークンは、構造ある音楽を生成するのに本質的な structure-related bars に対してだけ直接 attention し（fine-grained attention）、それ以外の小節については、その summary token にだけ attention して凝縮情報を得る（coarse-grained attention）、というものである。

解説:
要点:
この文が FC-Attention の一行要約である。ただし、論文が名前を付けている attention scheme は fine-grained attention と coarse-grained attention の二つだけである。前に「三種類」と言ってしまったのは、式 (3) に現れる source の三つのまとまり `X_{R(i)}`、`X_{i,k<=j}`、`S~_{R¯(i)}` を説明したかったためで、attention の種類が三つあるという意味ではない。論文の整理では、token-level で直接見る側と、summary 経由で見る側の二系統である。

論文全体での役割:
3章で最も重要な設計思想を、数式前に自然言語で示している。

具体例・直感:
重要な対応関係は失わず、全体文脈も完全には捨てず、しかも軽い、という設計である。

^sec03-fc-attention-01

#### 第2文
sentence_id: sec03-fc-attention-02

> To achieve this, we first summarize the local information of each bar through the summarization step, and then aggregate the fine-grained and coarse-grained information through the aggregation step.

日本語訳:
これを実現するために、まず summarization step によって各小節の局所情報を要約し、その後 aggregation step によって fine-grained 情報と coarse-grained 情報を統合する。

解説:
要点:
FC-Attention は二段階でできている。Summarization は各小節を summary token に要約する段階であり、Aggregation は各 music token が必要な source から情報を集める段階である。

論文全体での役割:
FC-Attention の全体手順を二段階に分解して提示している。

具体例・直感:
まず各小節の要約を作り、そのあとで「詳細参照」と「要約参照」をまとめて使う流れである。

^sec03-fc-attention-02

#### 第3文
sentence_id: sec03-fc-attention-03

> Figure 2 visualizes the process.

日本語訳:
Figure 2 がこの過程を可視化している。

解説:
要点:
4ページの Figure 2 はとても重要である。左図は情報の流れ、右図は attention layout を示している。著者は 3 小節の玩具例で、各小節が「直前1小節だけ」を structure-related bar とした場合を描いている。

論文全体での役割:
抽象的な attention 設計を視覚的に理解させる補助になっている。

具体例・直感:
どこを細かく見て、どこを要約だけ見るかが図で直感的に分かる。

^sec03-fc-attention-03

#### 第4文
sentence_id: sec03-fc-attention-04

> Summarization In the summarization step, we aggregate the information of each bar into the corresponding summary token.

日本語訳:
Summarization：この段階では、各小節の情報を対応する summary token に集約する。

解説:
要点:
つまり各 summary token は、自分の小節の「代表ベクトル」になる。ここで作られた要約表現が、後の coarse-grained attention の参照先になる。

論文全体での役割:
FC-Attention の前半である summarization step を定義している。

具体例・直感:
各小節に1個ずつ、その小節全体を代表するベクトルを作るイメージである。

^sec03-fc-attention-04

#### 第5文
sentence_id: sec03-fc-attention-05

> For the i-th bar, given the representation of summary token si ∈ R^{1×d}, and that of the music tokens Xi = [xi,1, . . . , xi,|Xi|] ∈ R^{|Xi|×d}, the summarization of this bar is
> s˜i = Attn(si, [Xi, si]), (2)

日本語訳:
i 番目の小節について、summary token si ∈ R^{1×d} の表現と、その小節の music token 列 Xi = [xi,1, ..., xi,|Xi|] ∈ R^{|Xi|×d} が与えられたとき、この小節の要約は `s~i = Attn(si, [Xi, si])` で表される。

解説:
要点:
この式の意味は単純である。summary token si が query になって、自分の小節内の全トークン Xi と自分自身 si を見て、その小節全体の要約表現 s~i を作る。

論文全体での役割:
summary token がどうやって bar の代表表現になるかを数式で示している。

具体例・直感:
BERT の [CLS] に少し似ているが、こちらは bar ごとに1個ある要約トークンである。

^sec03-fc-attention-05

#### 第6文
sentence_id: sec03-fc-attention-06

> where Attn(·) is defined in Equation 1, [·] is the concatenation operation.

日本語訳:
ここで Attn(·) は式 (1) で定義された attention であり、[·] は連結を表す。

解説:
要点:
つまり新しい数式を作っているわけではなく、式 (1) の attention をそのまま使っている。違うのは source が [Xi, si] になっていることだけである。

論文全体での役割:
FC-Attention が標準 attention の組み合わせで実装されていることを再確認している。

具体例・直感:
基本の attention を、参照先を変えて使い分けているだけだと考えると分かりやすい。

^sec03-fc-attention-06

#### 第7文
sentence_id: sec03-fc-attention-07

> In this step, each summary token attends to music tokens of its corresponding bar as well as the summary token itself.

日本語訳:
この段階では、各 summary token は対応する小節の music token と、自分自身の summary token の両方に attention する。

解説:
要点:
つまり summary token は、自分の小節の中だけを見る局所要約器である。まだ他小節は見ず、ここで bar 内情報が要約される。

論文全体での役割:
summarization step の参照範囲が bar 内に限定されることを説明している。

具体例・直感:
他の小節はまだ見ず、自分の小節だけを読んで要約を書く段階である。

^sec03-fc-attention-07

#### 第8文
sentence_id: sec03-fc-attention-08

> Aggregation In the aggregation step, we aggregate the information of the tokens belonging to the structure-related bars or within the current bar, as well as the summarization of the other bars, so as to update the contextual representations of music tokens.

日本語訳:
Aggregation：この段階では、structure-related bars に属するトークン、現在の小節内のトークン、そして他の小節の要約表現を集約して、music token の文脈表現を更新する。

解説:
要点:
ここで初めて、各 music token が「何をどこまで見るか」が決まる。Museformer の狙いは、構造に重要な過去は詳細に、それ以外の過去は要約だけを同時に使うことだったが、この aggregation step がまさにその実装である。

論文全体での役割:
FC-Attention の後半である aggregation step の役割を定義している。

具体例・直感:
summary token で作った要約と、重要 bar の生トークンを合わせて読み込む段階である。

^sec03-fc-attention-08

#### 第9文
sentence_id: sec03-fc-attention-09

> The updated representation for xi,j is
> x˜i,j = Attn(xi,j, [XR(i), Xi,k≤j, S˜R¯(i)]), (3)

日本語訳:
x_{i,j} の更新表現は `x~_{i,j} = Attn(x_{i,j}, [X_{R(i)}, X_{i,k<=j}, S~_{R¯(i)}])` で与えられる。

解説:
要点:
この式は Museformer の核である。現在のトークン `x_{i,j}` は、source として三つのブロック `X_{R(i)}`、`X_{i,k<=j}`、`S~_{R¯(i)}` を見るように書かれている。ここで三つに見えるのは source のまとまりが三ブロックあるからであって、attention scheme が三種類あるという意味ではない。論文の見方では、`X_{R(i)}` と `X_{i,k<=j}` は token-level で直接見る側、`S~_{R¯(i)}` は summary 経由で見る側である。

論文全体での役割:
Museformer がどの情報源をどう使い分けるかを一つの式に集約して示している。

具体例・直感:
重要小節は全文参照、その他は要約参照、現在小節は自己回帰的に過去だけ参照、という設計である。

^sec03-fc-attention-09

#### 第10文
sentence_id: sec03-fc-attention-10

> where R(i) is the set of the indices of the structure-related bars with respect to the i-th bar, and R¯(i) is the set of the indices of other previous bars.

日本語訳:
ここで R(i) は i 番目の小節に対する structure-related bars の添字集合であり、R¯(i) はその他の過去小節の添字集合である。

解説:
要点:
要するに過去小節は二分されている。R(i) は今の小節にとって重要な過去、R¯(i) は重要ではないその他の過去である。Museformer の本文でのデフォルト設定では、R(i) は各曲ごとに内容を見て動的に推定するのではなく、訓練データ全体の bar 類似度統計から決めた固定の相対オフセット集合を使って作る。したがって実際には `R(i) = {i-1, i-2, i-4, i-8, i-12, i-16, i-24, i-32} ∩ {1, ..., i-1}` と理解してよい。たとえば i=10 なら R(10) は {9, 8, 6, 2} になり、0 以下になるものは入らない。

論文全体での役割:
fine / coarse の境目になる集合の定義を与えている。

具体例・直感:
「詳しく見る過去」と「要約だけ見る過去」を集合として切り分けている。

^sec03-fc-attention-10

#### 第11文
sentence_id: sec03-fc-attention-11

> XR(i) is the matrix formed by stacking {Xi | i ∈ R(i)}.

日本語訳:
X_{R(i)} は、{Xi | i ∈ R(i)} を積み重ねて作った行列である。

解説:
要点:
つまり structure-related bars に入っている小節群の全トークン列である。ここは要約ではなく、生のトークンをそのまま見る。したがって R(20) = {19, 18, 16, 12, 8, 4} なら、`X_{R(20)}` は `[X_19, X_18, X_16, X_12, X_8, X_4]` を並べたものとして理解できる。

論文全体での役割:
fine-grained 側で参照する source の具体的中身を定義している。

具体例・直感:
重要な過去小節については、要約ではなく本文そのものを読む設計である。

^sec03-fc-attention-11

#### 第12文
sentence_id: sec03-fc-attention-12

> Similarly, S˜R¯(i) is the matrix formed by stacking {s˜i | i ∈ R¯(i)}.

日本語訳:
同様に、S~_{R¯(i)} は {s~i | i ∈ R¯(i)} を積み重ねて作った行列である。

解説:
要点:
こちらはその他の過去小節の要約ベクトル集である。つまり「重要でない過去」は1小節1ベクトルで代表させている。

論文全体での役割:
coarse-grained 側で参照する source の具体的中身を定義している。

具体例・直感:
重要でない過去小節は、本文ではなく要約メモだけを見る形である。

^sec03-fc-attention-12

#### 第13文
sentence_id: sec03-fc-attention-13

> Xi,k≤j is the matrix formed by stacking {xi,k | xi,k ∈ Xi, k ≤ j}.

日本語訳:
X_{i,k<=j} は、{x_{i,k} | x_{i,k} ∈ Xi, k <= j} を積み重ねて作った行列である。

解説:
要点:
これは current bar の中で、今の位置 `j` までのトークン列である。文章では "previous tokens within the current bar" と言っているが、式に忠実に言うと `k<=j` なので `x_{i,j}` 自身も含む形になっている。したがって、最も正確には「その位置までの current bar の token 列」と読むのがよい。自己回帰生成なので、未来トークンは見られない。

論文全体での役割:
Museformer でも因果性そのものは普通の autoregressive model と同じだと示している。

具体例・直感:
現在小節については、普通の言語モデルと同じく「これまでに出た分」だけを見る。

^sec03-fc-attention-13

#### 第14文
sentence_id: sec03-fc-attention-14

> In other words, the music token xi,j only attends to those music tokens that belong to the structure-related bars, and its previous tokens within the current bar. For the other bars, it only attends to their summary tokens.

日本語訳:
言い換えると、music token x_{i,j} は、structure-related bars に属する music token と、現在小節内の自分より前のトークンにだけ直接 attention する。その他の小節については、その summary token にだけ attention する。

解説:
要点:
この言い換えが、式 (3) のいちばん分かりやすい説明である。Museformer の attention layout を日本語で言うなら、「現在 bar は普通に過去を見る」「重要な過去 bar は中身を全部見る」「その他の過去 bar は要約だけ見る」である。

論文全体での役割:
複雑な数式を自然言語でまとめ直し、設計意図を明確にしている。

具体例・直感:
Figure 2 の toy example で、`x_{3,2}` を考えると分かりやすい。このとき `x_{3,2}` は bar 2 のトークンを直接見て、current bar である bar 3 のそれまでのトークン `x_{3,1}` も直接見る。一方、bar 1 については summary token を通してだけ情報を受け取る。Figure 2 右図は、まさにこの sparse だが構造的な attention layout を描いている。

^sec03-fc-attention-14

### 3.3 Structure-Related Bar Selection

#### 第1文
sentence_id: sec03-structure-related-bar-selection-01

> Considering that the structure-related bars are expected to contain those bars that are most likely to be repeated by the current bar to be generated, we propose to pinpoint them by similarity statistics, and the bars with high similarities should be selected.

日本語訳:
structure-related bars には、現在生成しようとしている小節によって繰り返される可能性が最も高い小節が含まれるはずだと考え、我々はそれらを類似度統計によって特定し、類似度の高い小節を選択すべきだと提案する。

解説:
要点:
ここで著者は、「重要な bar は何か」を手で決めるのではなく、データから統計的に決めると言っている。発想は単純で、今の小節に再現されやすいのは、訓練データにおいてその距離でよく似ている小節だろう、ということである。

論文全体での役割:
structure-related bars の選択基準を、経験則ではなく統計に基づいて定義する導入になっている。

具体例・直感:
どの過去小節を重点的に見るかを、人間音楽の反復傾向から決める発想である。

^sec03-structure-related-bar-selection-01

#### 第2文
sentence_id: sec03-structure-related-bar-selection-02

> Specifically, for each song in the training set, we calculate the similarity between each pair of the bars, which is defined as
> li,j = |N(i) ∩ N(j)| / |N(i) ∪ N(j)|, (4)

日本語訳:
具体的には、訓練集合中の各曲について、各小節対の類似度を計算する。それは `l_{i,j} = |N(i) ∩ N(j)| / |N(i) ∪ N(j)|` で定義される。

解説:
要点:
これは Jaccard 類似度である。N(i) は小節 i の音符集合、N(j) は小節 j の音符集合で、共通部分を和集合で割ることで似ている度合いを測っている。

論文全体での役割:
bar-to-bar の反復構造を、音符集合の重なりとして定量化する式を導入している。

具体例・直感:
二つの小節がどれだけ同じ音符パターンを共有しているかを見る尺度である。

^sec03-structure-related-bar-selection-02

#### 第3文
sentence_id: sec03-structure-related-bar-selection-03

> where N(i) is the set of music notes within the i-th bar, and two notes are considered equal when their pitches, duration, and onset positions within their bars are all the same.

日本語訳:
ここで N(i) は i 番目の小節内の音符集合であり、二つの音符は、その小節内での音高、長さ、開始位置がすべて同じときに等しいとみなされる。

解説:
要点:
つまり同一音符判定はかなり厳密である。単に pitch が同じだけではなく、duration と onset も一致しなければならない。

論文全体での役割:
類似度が何を基準に計算されているかを明確にしている。

具体例・直感:
和声やメロディの漠然とした近さではなく、小節パターンのかなり具体的な一致を見ている。

^sec03-structure-related-bar-selection-03

#### 第4文
sentence_id: sec03-structure-related-bar-selection-04

> The value of li,j ranges from 0.0 to 1.0.

日本語訳:
l_{i,j} の値域は 0.0 から 1.0 である。

解説:
要点:
Jaccard 類似度なので当然だが、ここで明示している。直感的にも分かりやすい尺度である。

論文全体での役割:
類似度尺度の基本的性質を補足している。

具体例・直感:
0 に近いほど似ておらず、1 に近いほど似ていると理解できる。

^sec03-structure-related-bar-selection-04

#### 第5文
sentence_id: sec03-structure-related-bar-selection-05

> If two bars are exactly the same, this value equals 1.0.

日本語訳:
二つの小節が完全に同一であれば、この値は 1.0 になる。

解説:
要点:
つまり 1.0 は完全一致である。この定義により、どの bar 間隔で完全または高類似の反復が起きやすいかを統計化できる。

論文全体での役割:
類似度尺度の解釈を直観的に明確にしている。

具体例・直感:
まったく同じ小節どうしなら、類似度は最大値になる。

^sec03-structure-related-bar-selection-05

#### 第6文
sentence_id: sec03-structure-related-bar-selection-06

> We then calculate the average similarity of those bar pairs whose intervals are t over the training set D, which is formulated as
> Lt = Mean(ΣD Σj=i+t li,j). (5)

日本語訳:
次に、訓練集合 D 全体にわたって、間隔が t である小節対の平均類似度を計算する。それは `L_t = Mean(Σ_D Σ_{j=i+t} l_{i,j})` で表される。

解説:
要点:
要するに、「何小節離れているペアが、平均するとどれくらい似ているか」を全部の曲で集計している。これにより、1 小節前、2 小節前、4 小節前、8 小節前などのどこに反復の山があるかが見える。

論文全体での役割:
bar 間距離ごとの反復傾向を抽出するための集約統計を導入している。

具体例・直感:
何小節前に似たパターンが出やすいかを、データ全体から数える作業である。

^sec03-structure-related-bar-selection-06

#### 第7文
sentence_id: sec03-structure-related-bar-selection-07

> In this paper, we call the distribution of the similarity with respect to the bar intervals the similarity distribution, and show that of the training data in Figure 3.

日本語訳:
本論文では、この小節間隔に対する類似度の分布を similarity distribution と呼び、訓練データのそれを Figure 3 に示す。

解説:
要点:
Figure 3 がその統計である。横軸が小節間隔、縦軸が類似度で、どの距離で反復が起きやすいかを示している。

論文全体での役割:
統計的観察を視覚化し、後の bar 選択規則の根拠を与えている。

具体例・直感:
人間音楽で反復が起きやすい小節距離をグラフ化したものだと理解できる。

^sec03-structure-related-bar-selection-07

#### 第8文
sentence_id: sec03-structure-related-bar-selection-08

> As we can see, it shows an obvious periodical pattern – a music bar tends to be more similar to its previous 2 bars, and also to the previous 4-th bar or its multipliers in most cases.

日本語訳:
見てわかるように、そこには明らかな周期的パターンがあり、音楽のある小節は、多くの場合、直前の2小節や、4小節前、およびその倍数に対してより高い類似度を示す傾向がある。

解説:
要点:
ここが著者の音楽的観察である。音楽では 4 小節、8 小節、16 小節のような単位で構造が作られやすいので、bar similarity に周期性が現れる。

論文全体での役割:
similarity distribution からどんな規則性が見えるかを自然言語で解釈している。

具体例・直感:
人間音楽の反復傾向を、そのまま attention layout 設計に使おうとしている。

^sec03-structure-related-bar-selection-08

#### 第9文
sentence_id: sec03-structure-related-bar-selection-09

> We further conduct the similarity statistics on different datasets involving music of various genres and styles.

日本語訳:
さらに我々は、さまざまなジャンルやスタイルの音楽を含む異なるデータセットに対しても、同じ類似度統計を実施する。

解説:
要点:
著者は、この周期性がたまたま一つのデータセットだけの特徴ではないかを確かめている。

論文全体での役割:
提案の根拠が特定データだけに依存しないかを検証する流れを示している。

具体例・直感:
複数ジャンルでも同じ傾向が出るかを見て、設計の一般性を確認している。

^sec03-structure-related-bar-selection-09

#### 第10文
sentence_id: sec03-structure-related-bar-selection-10

> The results shown in Appendix A interestingly indicate that this pattern is universally applicable to the music of the great diversity.

日本語訳:
Appendix A に示された結果は興味深いことに、このパターンが非常に多様な音楽に対して普遍的に当てはまることを示している。

解説:
要点:
つまり著者は、この bar-interval similarity の周期性をかなり一般的な音楽法則として見ている。もちろん絶対法則ではないが、attention の inductive bias としては有用だという立場である。

論文全体での役割:
bar 選択規則の一般性を主張する証拠として使われている。

具体例・直感:
特定ジャンルだけでなく、多様な音楽で似た周期傾向が見えるという話である。

^sec03-structure-related-bar-selection-10

#### 第11文
sentence_id: sec03-structure-related-bar-selection-11

> We believe that it can be regarded as a general rule applicable to most music in our daily life.

日本語訳:
我々は、これを日常生活で接するほとんどの音楽に適用できる一般則とみなせると考えている。

解説:
要点:
ここは少し強い言い方だが、厳密な理論的保証というより、経験的にかなり広く成り立つ傾向として扱っている。Museformer は、この経験則を設計に組み込んでいる。

論文全体での役割:
similarity distribution を設計指針として使う正当性を補強している。

具体例・直感:
「人間音楽ではこういう距離で反復しやすい」という経験則をモデルの受容野に入れている。

^sec03-structure-related-bar-selection-11

#### 第12文
sentence_id: sec03-structure-related-bar-selection-12

> Based on the statistical results, we carefully select 8 bars – the previous 1st, 2nd, 4th, 8th, 12th, 16th, 24th, and 32nd bars, as the default structured-related bars, since they can cover the most similar bars in most cases.

日本語訳:
統計結果に基づき、我々は 8 個の小節、すなわち 1、2、4、8、12、16、24、32 小節前を、デフォルトの structure-related bars として慎重に選択する。これらは多くの場合、最も類似する小節をカバーできるからである。

解説:
要点:
ここで具体的な設計が決まる。興味深いのは、単に 1, 2, 4, 8, 16, 32 という 2 冪だけでなく、12 と 24 も入っていることだ。著者は周期性を見つつも、実データの山に合わせて実用的に選んでいる。このため R(i) は「今の bar に対して、その都度 nearest neighbor を検索して決める集合」ではなく、「統計から一度決めた相対距離リストを現在 bar に当てはめて作る集合」だと理解するのが正確である。

論文全体での役割:
Museformer の default receptive field を具体的な offset として定義している。

具体例・直感:
人間音楽で似やすい距離の bar だけを、あらかじめ重点参照先として選んでいる。

^sec03-structure-related-bar-selection-12

#### 第13文
sentence_id: sec03-structure-related-bar-selection-13

> The number of selected structure-related bars is a trade-off between efficiency and information richness.

日本語訳:
選択する structure-related bars の数は、効率性と情報量の豊かさとのトレードオフである。

解説:
要点:
ここは重要な設計思想である。たくさん選べば情報は増えるが、計算は重くなる。少なすぎると軽いが、構造情報を取りこぼす。

論文全体での役割:
8 本という選択が、任意ではなくトレードオフ上の判断だと説明している。

具体例・直感:
見る bar を増やすほど賢くなりそうだが、そのぶんコストも増える。

^sec03-structure-related-bar-selection-13

#### 第14文
sentence_id: sec03-structure-related-bar-selection-14

> One can select more or other bars according to the computation resources and the specific similarity distribution of the used dataset.

日本語訳:
計算資源や用いるデータセット固有の類似度分布に応じて、より多くの、あるいは別の小節を選んでもよい。

解説:
要点:
つまりこの設計は完全固定ではない。Museformer の考え方そのものは一般的で、具体的な bar offsets はデータ依存で変えられる。

論文全体での役割:
Museformer の設計が、他データセットにも適応可能な柔軟性を持つことを示している。

具体例・直感:
他ジャンルや他タスクでは、別の間隔集合を選んだ方がよいかもしれない。

^sec03-structure-related-bar-selection-14

#### 第15文
sentence_id: sec03-structure-related-bar-selection-15

> We have to admit that the selected bars cannot always cater to any song, but as long as it covers most cases, it can already enable Museformer to generate music with better structures.

日本語訳:
もちろん、選ばれた小節群があらゆる曲に常に適合するわけではないことは認める。しかし、大多数のケースをカバーできるだけでも、Museformer がより良い構造をもつ音楽を生成することは可能になる。

解説:
要点:
この一文は著者のバランス感覚を示している。彼らは「これで全曲を完全に説明できる」とは言っていない。ただし、attention の inductive bias は、完全でなくても多数派の構造傾向を押さえれば役立つという立場である。

論文全体での役割:
提案する bar 選択規則の限界と、それでも有効である理由を率直に述べている。

具体例・直感:
すべてに完璧に合わなくても、よくある構造傾向を押さえるだけで生成は改善する、という考え方である。

^sec03-structure-related-bar-selection-15

### 3.4 Merits of Museformer

#### 第1文
sentence_id: sec03-merits-of-museformer-01

> We explain why Museformer is suitable for the music generation task.

日本語訳:
ここでは、Museformer が音楽生成タスクに適している理由を説明する。

解説:
要点:
ここからは提案の正当化である。著者は三つの観点から Museformer の利点を整理する。

論文全体での役割:
Museformer の設計意義を、ここまでの数式説明から実践的利点へ接続している。

具体例・直感:
「なぜこの設計が音楽生成に向くのか」を順に説明する節である。

^sec03-merits-of-museformer-01

#### 第2文
sentence_id: sec03-merits-of-museformer-02

> First, the receptive fields of the fine-grained attention comply with the characteristics of music and can cover most of the structure-related information.

日本語訳:
第一に、fine-grained attention の受容野は音楽の特性に適合しており、構造関連情報の大部分をカバーできる。

解説:
要点:
ここでいう受容野は、あるトークンが直接参照できる範囲である。Museformer ではそれが、token 近傍ではなく bar-interval statistics に基づいて決まっている。つまり「音楽で本当に重要な過去」を見に行く受容野になっている。

論文全体での役割:
Museformer の第一の利点として、音楽構造への適合性を述べている。

具体例・直感:
音楽で大事な bar 間隔に沿って過去を見るので、曲の骨格を拾いやすい。

^sec03-merits-of-museformer-02

#### 第3文
sentence_id: sec03-merits-of-museformer-03

> Unlike previous models that adopt fixed token-level patterns [14, 38] or learn content-based patterns [27, 31], which may not cover the most important ranges to be referred to for generating music structures, we directly use the structure-related bars derived from human-made music.

日本語訳:
固定的な token-level パターン [14, 38] を採用したり、内容依存パターン [27, 31] を学習したりする従来モデルとは異なり、それらは音楽構造生成に必要な最重要範囲をカバーできない可能性があるのに対し、我々は人間音楽から導かれた structure-related bars を直接用いる。

解説:
要点:
著者が強調しているのは、Museformer の receptive field が NLP 一般向けの便利なパターンではなく、音楽データから引いたパターンだという点である。この意味で Museformer は、long-sequence Transformer でありながら、かなり強く音楽特化の inductive bias を持っている。

論文全体での役割:
従来の受容野設計との違いを通じて、Museformer の音楽特化性を説明している。

具体例・直感:
一般的な sparse pattern ではなく、人間音楽で本当に反復しやすい距離を直接使っている。

^sec03-merits-of-museformer-03

#### 第4文
sentence_id: sec03-merits-of-museformer-04

> These bars can include both neighboring ones and distant ones, which enables Museformer to generate both short-term and long-term music structures.

日本語訳:
これらの小節は近傍のものも遠方のものも含みうるため、Museformer は短期的構造と長期的構造の両方を生成できる。

解説:
要点:
これは 1、2 小節前のような近距離と、8、16、32 小節前のような遠距離を同時に持つことの意義である。短期のリズム反復も、長期の再現構造も、同じ attention layout の中に含められる。

論文全体での役割:
Museformer が短期構造と長期構造の両方に届く設計であることを述べている。

具体例・直感:
近い繰り返しも遠い再現も、同じモデルの参照経路の中で扱える。

^sec03-merits-of-museformer-04

#### 第5文
sentence_id: sec03-merits-of-museformer-05

> Second, the coarse-grained attention can preserve necessary information for generating better music.

日本語訳:
第二に、coarse-grained attention は、より良い音楽生成に必要な情報を保持できる。

解説:
要点:
ここでのポイントは、「重要でない bar を捨てているのではない」ということである。要約表現を通じて、背景情報や全体の流れはちゃんと残している。

論文全体での役割:
Museformer の第二の利点として、coarse-grained 側が単なる切り捨てではないことを説明している。

具体例・直感:
重要でない過去も完全には消さず、圧縮したヒントとして残している。

^sec03-merits-of-museformer-05

#### 第6文
sentence_id: sec03-merits-of-museformer-06

> In general, FC-Attention can be categorized into sparse attention, but unlike conventional sparse attention that simply drops a large amount of information, which may limit the model’s capability, especially for music where mutual connections abound, the coarse-grained attention preserves the information of the other bars so as to provide rich clues for generation.

日本語訳:
一般に FC-Attention は sparse attention の一種と見なせるが、大量の情報を単純に捨ててしまう従来の sparse attention とは異なり、それはとくに相互関連の多い音楽ではモデル能力を制限しうるのに対し、coarse-grained attention は他の小節の情報を保持し、生成のための豊かな手がかりを与える。

解説:
要点:
これは Museformer のかなり大事な主張である。普通の sparse attention は「見ない場所」をゼロにしてしまうが、Museformer はそうではなく、見ない場所も summary token という形で縮約して残す。つまり sparse だが information-destructive ではない、というのが FC-Attention の特徴である。

論文全体での役割:
Museformer を従来 sparse attention と区別する中核的な説明になっている。

具体例・直感:
音楽では多くの部分がゆるく結びついているので、「完全には捨てない」設計が重要である。

^sec03-merits-of-museformer-06

#### 第7文
sentence_id: sec03-merits-of-museformer-07

> Third, the combination of the fine- and coarse-grained attention enables Museformer to handle long music sequences efficiently.

日本語訳:
第三に、fine-grained attention と coarse-grained attention の組み合わせによって、Museformer は長い音楽系列を効率的に扱える。

解説:
要点:
ここが効率面の利点である。詳細参照が必要な場所は少数で、残りは要約参照に落としているので、full attention よりはるかに軽くなる。

論文全体での役割:
Museformer が構造性だけでなく、計算量削減の仕組みでもあることを述べている。

具体例・直感:
重要な場所だけ丁寧に見て、その他は要約にすることで、長い曲でも回しやすくなる。

^sec03-merits-of-museformer-07

#### 第8文
sentence_id: sec03-merits-of-museformer-08

> Compared to the number of all the music tokens, the number of tokens in the structure-related bars and the summary tokens is much smaller, so the memory consumption and the running time are greatly reduced.

日本語訳:
全音楽トークン数と比べると、structure-related bars 内のトークン数と summary token 数はずっと少ないため、メモリ消費と実行時間は大幅に削減される。

解説:
要点:
これはかなり直感的である。全部のトークンを全部に見させるのではなく、一部の重要 bar のトークンと、他 bar の要約トークンだけを主に見るので、参照対象数が大きく減る。

論文全体での役割:
Museformer の効率化が、どこから来ているかを定量的な観点で説明している。

具体例・直感:
見る相手の数そのものを減らしているので、時間もメモリも下がる。

^sec03-merits-of-museformer-08

#### 第9文
sentence_id: sec03-merits-of-museformer-09

> It is essential for this task where sequences are quite long.

日本語訳:
これは、系列が非常に長いこのタスクにおいて本質的に重要である。

解説:
要点:
最後に著者は、効率化が単なるおまけではないことを強調している。長い音楽系列では、効率性は nice-to-have ではなく must-have である。

論文全体での役割:
Museformer の効率設計が、フルソング長を扱うための必要条件でもあると締めくくっている。

具体例・直感:
長い曲を本当に生成したいなら、賢さだけでなく軽さも不可欠である。

^sec03-merits-of-museformer-09

## 全体の流れ

- 核心: Museformer は、「音楽で重要な過去だけを高解像度で見て、その他は要約だけを見る」という attention 設計を持つ。
- 仕組み: 各 bar を summary token に要約する summarization step と、各 token が structure-related bars の全トークンと、それ以外の bars の summary token を見る aggregation step の二段階になっている。
- 音楽的ポイント: structure-related bars 自体を、人間音楽における bar 間類似度統計から選んでいる。
- この論文の本質: Museformer は、単なる効率化 Transformer ではなく、音楽の反復周期を受容野設計に焼き込んだ Transformer である。
- 研究との接点: prefix-only の SEC schedule は「今は A/B のどの区間か」という抽象ラベルを先頭から長距離に伝えようとするが、どの過去内容を再利用すべきかの retrieval path までは与えない。Museformer は逆に、外部 plan を明示的に与えない代わりに、「current token から structure-related な past bars へ直接見に行く経路」を architecture 側に埋め込んでいる。
- 研究との違い: prefix-only conditioning が苦しくなりやすいのは、後半 token が遠い prefix を保持しつつ、さらに「どの earlier A material を再利用するか」を generic self-attention に丸投げしているからである。Museformer は `X_{R(i)}` を通じて relevant past content への direct token-level access を毎回与えるので、plan transmission より retrieval を強く助ける設計になっている。
- 研究価値の見方: これは「机上で分かりきっていた失敗を確認しただけ」とは言い切れない。機械学習では、単純な prefix conditioning が意外に効く場合もあるため、prefix-only full-schedule conditioning が本当に弱いのか、どの程度弱いのか、どこにボトルネックがあるのかは、実際のモデル・実験系・評価系で確かめる価値がある。
- もっともらしいベースラインの否定: prefix-only full-schedule conditioning 自体は自然で有力に見える設計であり、それに continued MLE や DPO を重ねても絶対的な controllability が大きく改善しないなら、その否定結果には独立した意味がある。
- 診断としての価値: 単なる negative result より重要なのは、失敗の場所を切り分けられることである。counterfactual likelihood audit、prefix perturbation、bar-by-bar likelihood analysis のような診断を通じて、「どこで信号が弱まるか」を示せれば、主ボトルネックが preference design ではなく conditioning path にあると主張しやすくなる。
- 研究が示せること: もし continued MLE や DPO を加えても note-level の長距離構造制御が十分に改善しないなら、それは「DPO が一般に効かない」という話ではなく、「prefix-only conditioning path が弱いと preference objective だけでは掘れない」という boundary condition の同定になる。
- 次の設計原理: この整理からは、「plan token を先頭に置くだけでは足りず、current token から plan-relevant な past content へ届く経路自体を設計する必要がある」という次の一手が導かれる。Museformer はその好例として、controllability そのものではなく retrieval path の設計を前面に出している。
- 強いフレーミング: 弱い書き方は「prefix-only SEC を試したが効かなかった」である。強い書き方は「decoder-only symbolic music generation において、prefix-only full-schedule conditioning は continued MLE や DPO を加えても note-level の長距離構造制御を十分には生まず、主ボトルネックは preference objective より conditioning path にある」と整理することである。
