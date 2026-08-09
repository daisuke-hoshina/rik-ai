---
paper_id: paper-2021-theme-transformer
section_id: finding-thematic-conditioning-materials
section_order: 4
title: Finding Thematic Conditioning Materials
status: complete
coverage_status: complete
source_sentence_count: 75
created: 2026-04-18
updated: 2026-04-18
---

# Finding Thematic Conditioning Materials

## 精読

### 第1文
sentence_id: sec04-01

> Creating theme-composition pairs that are musically mean- ingful is challenging, because manual labeling the themes of music is a tedious task and requires significant musical exper- tise.

日本語訳:
音楽的に意味のあるテーマと作品の組み合わせを作るのは難しい。というのも、音楽のテーマを手作業でラベル付けするのは手間がかかり、かなりの音楽的知識を要するからである。

解説:
要点:
人手でテーマ付きの学習データを作ること自体が難しい。

論文全体での役割:
この節の冒頭で、テーマ条件付け材料を集める際の根本的な難しさを提示する。

具体例・直感:
例えば、どの旋律が「テーマ」かを一つずつ人が判断して付ける必要があり、専門家でも時間がかかる。

^sec04-01

### 第2文
sentence_id: sec04-02

> Automatic detection of motifs or themes also remains challenging, despite years of research [46]–[49].

日本語訳:
モチーフやテーマを自動検出することも、長年研究されてきたにもかかわらず、なお難しい。

解説:
要点:
テーマ抽出を自動化する方法も十分には解決していない。

論文全体での役割:
前文の手作業の難しさに続けて、自動手法でも同じ問題が残ることを補強する。

具体例・直感:
似た旋律を見つけるだけなら簡単に見えても、変形や装飾を含むテーマを安定して拾うのは難しい。

^sec04-02

### 第3文
sentence_id: sec04-03

> The only public theme-related dataset, the Musical Theme Dataset [3], is only for Western classical music and does not specify all positions where the themes occur in compositions.

日本語訳:
公開されているテーマ関連データセットは Musical Theme Dataset [3] だけだが、これは西洋クラシック音楽に限られており、各作品の中でテーマが現れるすべての位置を指定していない。

解説:
要点:
既存の公開データは対象範囲も注釈の粒度も不十分である。

論文全体での役割:
利用可能なデータセットの制約を示し、既存資源だけでは足りないことを説明する。

具体例・直感:
使えるデータがクラシック偏重で、しかもテーマの出現箇所が完全には書かれていないため、学習や評価にそのまま使いにくい。

^sec04-03

### 第4文
sentence_id: sec04-04

> Instead, we treat repeated music fragments [50]–[52] as a plausible alternative thematic material.

日本語訳:
そこで私たちは、その代わりとして、繰り返し現れる音楽フラグメント [50]–[52] を、テーマ素材の有力な代替とみなす。

解説:
要点:
テーマの代わりに、繰り返しフレーズを条件付け材料として使う方針を採る。

論文全体での役割:
この節の核心となる代替案を提示し、以降の手法の出発点を与える。

具体例・直感:
テーマそのものを厳密に集める代わりに、何度も出てくる短い旋律断片を「テーマらしい素材」として利用するイメージである。

^sec04-04

### 第5文
sentence_id: sec04-05

> Research has been done to automatically mine such patterns from a music corpus based on some mathematical assumptions [53].

日本語訳:
いくつかの数学的仮定に基づいて、音楽コーパスからこのようなパターンを自動的に抽出する研究が行われてきた[53]。

解説:
要点:
先行研究では、数理的な前提を置いたうえで音楽コーパスからパターンを自動抽出している。

論文全体での役割:
この節の背景として、既存研究の流れを示す導入文。

具体例・直感:
楽曲群の中から、繰り返し現れるモチーフや伴奏型を数式的なルールで掘り出すイメージです。

^sec04-05

### 第6文
sentence_id: sec04-06

> Most existing methods rely on hand-crafted rules and involve a large set of parameters that have to be manually tuned to achieve good performance.

日本語訳:
既存手法の多くは手作りのルールに依存しており、良い性能を得るためには手動で調整しなければならない大量のパラメータを含んでいる。

解説:
要点:
既存手法はルール依存が強く、パラメータ調整の負担が大きい。

論文全体での役割:
前文の先行研究に対する具体的な問題点を述べる文。

具体例・直感:
探したいパターンごとに閾値や条件を人手で詰める必要があり、データが変わるたびに再調整が要る状況です。

^sec04-06

### 第7文
sentence_id: sec04-07

> After testing some of these methods in our pilot study, we found that they do not always lead to meaningful patterns.

日本語訳:
予備研究でこれらの手法のいくつかを試した結果、それらは必ずしも意味のあるパターンにつながるわけではないことが分かった。

解説:
要点:
実際に試してみると、有用なパターンが安定して得られるとは限らなかった。

論文全体での役割:
著者自身の試行結果を示して、既存法の不十分さを裏づける文。

具体例・直感:
条件を満たす並びは見つかっても、人間が『テーマらしい』と感じるまとまりにならないことがあります。

^sec04-07

### 第8文
sentence_id: sec04-08

> Hence, we decided to develop a new approach that fulfils our own need.

日本語訳:
そこで私たちは、自分たちの必要を満たす新しいアプローチを開発することにした。

解説:
要点:
既存法では目的に合わないため、新しい方法を提案する必要がある。

論文全体での役割:
この節と論文全体の提案動機を明示し、次の方法説明につなぐ締めの文。

具体例・直感:
既製品の道具では欲しい素材がうまく取れないので、目的に合わせて取り方そのものを設計し直す、という流れです。

^sec04-08

### 第9文
sentence_id: sec04-09

> A.

日本語訳:
A.

解説:
要点:
この小節のラベルです。

論文全体での役割:
節の見出しとして、以降の説明が属する範囲を示します。

具体例・直感:
本文の内容そのものではなく、ここから先が小節 A の説明だと示しています。

^sec04-09

### 第10文
sentence_id: sec04-10

> Sketch of our approach Given a music piece X, our approach is to firstly partition the piece into several fragments, and then cluster the fragments in a learned embedding space.

日本語訳:
アプローチの概略として、ある楽曲 $X$ が与えられたとき、まずその曲をいくつかの断片に分割し、次に学習された埋め込み空間でそれらの断片をクラスタリングする。

解説:
要点:
楽曲を局所的な断片に分け、その類似性を埋め込み空間上のクラスタとして捉えるのが基本方針だと述べています。

論文全体での役割:
この節で提案するテーマ条件の抽出方法の全体像を最初に示します。

具体例・直感:
曲全体を一気に見るのではなく、短いフレーズごとに分けて似たもの同士をまとめると、繰り返し現れるモチーフを見つけやすくなります。

^sec04-10

### 第11文
sentence_id: sec04-11

> Each cluster contains similar, but not exactly the same, fragments of the same piece.

日本語訳:
各クラスタには、同じ楽曲の断片のうち、互いに似ているが完全には同一ではないものが含まれる。

解説:
要点:
クラスタは厳密一致ではなく、少しずつ違うが同種の断片を集める単位だと言っています。

論文全体での役割:
クラスタリングが何を意味するかを補足し、後で「テーマ候補」を選ぶ根拠を与えます。

具体例・直感:
同じメロディの繰り返しでも、装飾やリズムが少し変わることがありますが、そうした“ほぼ同じ”断片を一つの समूहとしてまとめるイメージです。

^sec04-11

### 第12文
sentence_id: sec04-12

> Then, we regard the largest cluster as the “theme cluster,” and pick the fragment that appears the earliest in the piece as the representative fragment of the whole piece, treating it as the thematic condition c1:τ.

日本語訳:
そして、最も大きいクラスタを「テーマクラスタ」とみなし、曲の中で最も早く現れる断片をそのクラスタ全体の代表断片として選び、それを主題条件 $c_{1:\tau}$ として扱う。

解説:
要点:
最頻出の断片群をテーマとみなし、その中で最初に現れたものを代表として条件入力に使う方針です。

論文全体での役割:
抽出したクラスタから、実際にモデルへ与えるテーマ条件を決定する段階を説明します。

具体例・直感:
同じようなフレーズが何度も出るなら、それが曲の核です。その中で一番早く出てくるフレーズを代表にすれば、以後の生成の“元ネタ”として使いやすい、という考え方です。

^sec04-12

### 第13文
sentence_id: sec04-13

> (The size of the theme cluster determines how many times the theme appears in the piece.) Subsequently, we can take any subsequence x1:T of X and train a model that generates x1:T given the condition c1:τ.

日本語訳:
（テーマクラスターの大きさは、そのテーマが曲中で何回現れるかを決める。）そのうえで、X の任意の部分列 x_{1:T} を取り出し、条件 c_{1:au} を与えたときに x_{1:T} を生成するモデルを学習できる。

解説:
要点:
テーマクラスターのサイズがテーマの反復回数を決め、その上で条件付き生成学習に使える。

論文全体での役割:
この節で、テーマ素材をどう条件として与え、生成モデルの学習データに落とし込むかを示す導入。

具体例・直感:
大きいテーマクラスターほど同じ主題が曲の中で何度も出てくる、という見方。そこから切り出した断片を条件付きで生成させるイメージ。

^sec04-13

### 第14文
sentence_id: sec04-14

> We resort to contrastive learning [28], [54] to build a retrieval model of the thematic material.

日本語訳:
私たちは、主題素材の検索モデルを構築するために、コントラスト学習 [28], [54] を用いる。

解説:
要点:
主題素材を取り出すためのモデルは、コントラスト学習で学習する。

論文全体での役割:
この節の中心手法として、検索モデルの学習法を提示する。

具体例・直感:
似ている断片を近く、似ていない断片を遠くに置くように学習して、探したい主題を見つけやすくする。

^sec04-14

### 第15文
sentence_id: sec04-15

> As detailed below, the contrastive learning approach allows us to specify which kinds of music fragments are supposed to be similar to the retrieval model, by using synthetic pairs created with data augmenta- tion.

日本語訳:
以下で詳しく述べるように、コントラスト学習を使えば、データ拡張で作成した合成ペアを用いて、どの種類の音楽フラグメント同士を検索モデル上で似ているとみなすべきかを指定できる。

解説:
要点:
データ拡張で作った合成ペアにより、どの断片を類似と教えるかを明示できる。

論文全体での役割:
コントラスト学習の利点、つまり類似性の定義を設計できる点を説明する。

具体例・直感:
同じ素材を少し変形したペアを正例にして学習すれば、モデルに『このくらいの違いは同じ主題』と教えられる。

^sec04-15

### 第16文
sentence_id: sec04-16

> Furthermore, the retrieval model learns a representation z = Emb(S) for each fragment S, and accordingly a distance metric for evaluating the similarity of two fragments through a neural network, instead of using hand-crafted features.

日本語訳:
さらに、この検索モデルは各フラグメント S に対して z = Emb(S) という表現を学習し、手作りの特徴量を使う代わりに、ニューラルネットワークを通じて 2 つのフラグメントの類似度を評価する距離尺度を学習する。

解説:
要点:
フラグメントを埋め込みベクトルに変換し、その距離で類似度を学ぶ。

論文全体での役割:
モデルが何を内部表現として持ち、どう類似度を計算するかを具体化する。

具体例・直感:
各断片をベクトルに写して、ベクトル同士の近さで似ているかを判断する。評価基準自体もネットワークが学ぶので、手作業の特徴設計に頼らない。

^sec04-16

### 第17文
sentence_id: sec04-17

> B.

日本語訳:
B.

解説:
要点:
この小見出しの開始を示している。

論文全体での役割:
節内の構成を区切り、この後の説明対象を導入する見出し。

具体例・直感:
論文の本文というより、以降の説明が「B.」という小区分に入ったことを示すラベル。

^sec04-17

### 第18文
sentence_id: sec04-18

> Segmentation Partitioning a piece into fragments can be done by an automatic music segmentation algorithm [55]–[57].

日本語訳:
セグメンテーション ある楽曲を断片に分割する作業は、自動音楽セグメンテーションアルゴリズムによって行うことができる [55]–[57]。

解説:
要点:
楽曲の分割自体は既存の自動セグメンテーション手法で可能だと述べている。

論文全体での役割:
この小節で扱う素材抽出の前提として、候補となる分割方法を提示する。

具体例・直感:
曲を小節やフレーズの境目で切り出す処理を、既存ツールで自動化できるという話。

^sec04-18

### 第19文
sentence_id: sec04-19

> However, we found in our pilot study that the algorithms perform not well enough, causing noises and over-segmentations.

日本語訳:
しかし、予備調査ではそれらのアルゴリズムの性能は十分ではなく、ノイズや過剰な分割を引き起こすことが分かった。

解説:
要点:
既存の自動分割法はこの用途には品質が足りない。

論文全体での役割:
先の方法を採用しない理由を述べ、代替案へつなぐ。

具体例・直感:
自動で切ると、変な場所で切れたり、細かく切りすぎたりして、後で使いにくい断片になる。

^sec04-19

### 第20文
sentence_id: sec04-20

> We instead use a simple method to slice each piece into two-bar fragments without overlaps at the bar lines, while disregarding bars that do not contain melody.

日本語訳:
その代わりに、メロディを含まない小節は無視しつつ、各楽曲を小節線で重なりなしに2小節ごとの断片へ単純に切り分ける方法を用いる。

解説:
要点:
著者らは複雑な自動セグメンテーションの代わりに、単純で安定した2小節分割を採用している。

論文全体での役割:
この節の実際の前処理手法を確定し、素材作成の方針を明示する。

具体例・直感:
曲を小節線で2小節ずつ区切れば、切れ目が揃って扱いやすく、メロディのない部分は最初から除外できる。

^sec04-20

### 第21文
sentence_id: sec04-21

> 4 Empirically we found such 4Specifically, we first check the onset time of the first melody note in a piece.

日本語訳:
経験的に、私たちはこの方法がよいと分かった。具体的には、まず楽曲中の最初のメロディ音の発音開始時刻を確認する。

解説:
要点:
2小節ごとの切り出し開始位置を、最初のメロディ音の位置に基づいて決める。

論文全体での役割:
2小節スライスの開始位置を決める経験的ヒューリスティックの導入。

具体例・直感:
メロディの出だしが早いならその小節を起点にし、遅いならずらすための判定基準。

^sec04-21

### 第22文
sentence_id: sec04-22

> If it falls within the first-half of the corresponding bar, we start our two-bar slicing from that bar.

日本語訳:
それが対応する小節の前半に入っていれば、その小節から2小節の切り出しを始める。

解説:
要点:
最初の音が小節の前半にあるなら、現在の小節を開始点にする。

論文全体での役割:
開始点を選ぶ条件分岐の前半。

具体例・直感:
小節の前半にメロディが来るなら、その小節を含めたほうが自然なまとまりになる。

^sec04-22

### 第23文
sentence_id: sec04-23

> Otherwise, we start the two-bar slicing from the next bar.

日本語訳:
そうでなければ、次の小節から2小節の切り出しを始める。

解説:
要点:
最初の音が小節の後半にあるなら、開始点を1小節後ろへずらす。

論文全体での役割:
開始点を選ぶ条件分岐の後半。

具体例・直感:
最初の小節に少ししか内容がない断片を避け、切り出しの頭を揃えやすくする。

^sec04-23

### 第24文
sentence_id: sec04-24

> Once the starting point is set, we continuously cut the melody into successive two-bar fragments until we reach a empty fragment.

日本語訳:
開始点を決めたら、空の断片に達するまで、メロディを連続する2小節単位の断片に切り分けていく。

解説:
要点:
開始点以降を2小節ずつ順に分割し、終端まで処理する。

論文全体での役割:
メロディ全体を2小節単位の素材に分割する手順の締めくくり。

具体例・直感:
窓を2小節ずつずらしながら曲の最後まで取り出し、音がなくなったら止める。

^sec04-24

### 第25文
sentence_id: sec04-25

> We then view the remaining sequence as a new piece and restart the procedure again till the end of the piece. a two-bar fragment carries sufficient information that allows the generation process of our Transformer to be influenced by the representative fragment.

日本語訳:
その後、残りのシーケンスを新しい楽曲として見なし、曲の終わりまで再び同じ手順を繰り返す。2小節のフラグメントには、代表フラグメントの影響で Transformer の生成過程を誘導できるだけの十分な情報がある。

解説:
要点:
断片を一度切り出したあとも、残りを新しい対象として再帰的に処理できる。しかも2小節あれば、生成を条件づけるのに十分だと主張している。

論文全体での役割:
テーマ性を持つ条件付け素材を、曲全体から再帰的に抽出する手順と、その短さの妥当性を説明する。

具体例・直感:
モチーフを一つ抜き出しても、残りの部分からさらに候補を拾えるので、曲全体から代表的な短い断片を集められる。2小節でも曲らしさを伝える種として機能する、という感覚。

^sec04-25

### 第26文
sentence_id: sec04-26

> 5 C.

日本語訳:
5 C.

解説:
要点:
節番号だけが残った断片で、本文としての主張はない。

論文全体での役割:
小節見出しや区切りのラベルとして機能する。

具体例・直感:
PDFの抽出時に、見出しの一部だけが単独で切り出されたようなもの。

^sec04-26

### 第27文
sentence_id: sec04-27

> Melody embedding learning by contrastive learning The next step is to learn a representation of each fragment.

日本語訳:
メロディ埋め込み学習を対照学習で行う。次の段階では、各フラグメントの表現を学習する。

解説:
要点:
フラグメントごとの表現ベクトルを、対照学習で獲得する段階に進む。

論文全体での役割:
方法説明の次段階への導入として、表現学習の目的を提示する。

具体例・直感:
似ているメロディ断片は近く、異なる断片は遠くなるように学習して、テーマ材料を数値表現に落とし込む。

^sec04-27

### 第28文
sentence_id: sec04-28

> We propose to consider only the melody notes in a fragment for learning this representation, because themes and motifs are usually associated with the melody [58].

日本語訳:
この表現を学習する際には、フラグメント中のメロディ音だけを考慮することを提案する。というのも、主題やモチーフは通常メロディに結びついているからである [58]。

解説:
要点:
表現学習の入力をメロディに限定するのは、テーマ性の中心がメロディにあるからだ、という設計理由を述べている。

論文全体での役割:
どの情報を使ってフラグメント表現を学習するかを決める、入力設計の根拠になる。

具体例・直感:
伴奏よりも旋律のほうが曲の印象やモチーフを強く運ぶので、旋律だけ見ればテーマの手がかりを十分拾える、という発想。

^sec04-28

### 第29文
sentence_id: sec04-29

> In addition, focusing on the melody makes it easier to inform the retrieval model the variations of theme we expect to have by data augmentation, as explained below.

日本語訳:
さらに、メロディに着目すると、後述するデータ拡張で想定されるテーマのバリエーションを、検索モデルに伝えやすくなる。

解説:
要点:
メロディに注目することで、データ拡張が許すテーマの変化を学習しやすくなる。

論文全体での役割:
メロディ埋め込みを導入する動機づけを与え、後続の検索・学習処理へつなぐ。

具体例・直感:
同じテーマでも細部は少し変わりうるので、旋律を手がかりにしたほうが、どこまで同じ系統として扱うかを学びやすい。

^sec04-29

### 第30文
sentence_id: sec04-30

> We identify the melody notes for each fragment using the annotations of POP909 dataset.

日本語訳:
各断片について、POP909 データセットの注釈を用いて主旋律の音符を特定する。

解説:
要点:
POP909 の注釈を使って、各断片の主旋律部分を抽出する。

論文全体での役割:
メロディ埋め込み学習の前処理として、入力から主旋律を定義する。

具体例・直感:
まず主旋律だけを抜き出して、後で断片同士を比較できるようにする。

^sec04-30

### 第31文
sentence_id: sec04-31

> (In cases where such annotations are not available, a melody extraction method such as the “skyline” algorithm [59] may be used.) We then use an embedding network Emb(·) to transform the melody of each fragment S to a fixed-length embedding vector z, called the melody embedding.

日本語訳:
そのような注釈がない場合には、「skyline」アルゴリズム [59] のような主旋律抽出法を用いてもよい。次に、埋め込みネットワーク Emb(·) を使って、各断片 S のメロディを固定長の埋め込みベクトル z に変換し、これをメロディ埋め込みと呼ぶ。

解説:
要点:
注釈がなくても主旋律を推定でき、それを固定長ベクトル z に写像する。

論文全体での役割:
メロディ埋め込み z の定義を与え、以後の対照学習の土台を作る。

具体例・直感:
ラベル付きならそれを使い、なければ skyline で拾って、最終的には同じサイズのベクトルにそろえる。

^sec04-31

### 第32文
sentence_id: sec04-32

> The network uses a BERT-like architecture [60] comprising a number of bidirectional self- attention layers to compute the hidden state h of each note in the melody, and uses the mean of the hidden states from the last self-attention layer as the melody embedding z.

日本語訳:
このネットワークは、複数の双方向 self-attention 層からなる BERT 風のアーキテクチャ [60] を用いて、メロディ中の各音符の隠れ状態 h を計算する。そして、最後の self-attention 層の隠れ状態の平均をメロディ埋め込み z として用いる。

解説:
要点:
各音符を文脈化した表現を作り、最後に平均して 1 つのメロディベクトルにまとめる。

論文全体での役割:
メロディ埋め込みネットワークの具体構造を説明し、z の作り方を明示する。

具体例・直感:
BERT のように前後関係を見ながら各音を表現し、その要約を平均で取り出すイメージ。

^sec04-32

### 第33文
sentence_id: sec04-33

> To train the network, we use a contrastive head that takes the melody embedding of two different fragments and computes their cosine similarity, sim(·,·).

日本語訳:
ネットワークを学習させるために、2つの異なるフラグメントのメロディ埋め込みを受け取り、そのコサイン類似度 sim(·,·) を計算する contrastive head を用いる。

解説:
要点:
2つのフラグメント表現の類似度を比べる頭部を導入し、学習の基準にする。

論文全体での役割:
この節で扱う thematic conditioning materials を学習で見分けるための基本的な比較機構を示す。

具体例・直感:
似ているフラグメントなら埋め込みも近く、違うフラグメントなら遠くなるように学習する仕組みだと考えればよい。

^sec04-33

### 第34文
sentence_id: sec04-34

> Given a batch of pre-defined positive and negative fragment pairs, the network learns by minimizing the following “contrastive loss” [54]: −log exp(sim(zi, zj)/α)∑ k 1[k̸=i]exp(sim(zi, zk)/α), (3) meaning that the model has to draw the embeddings of fragments in a positive pair (i.e., (i,j )) closer than those in a negative pair (i.e., (i,k )), where α denotes temperature.

日本語訳:
あらかじめ定義した正例・負例のフラグメント対が与えられると、ネットワークは次の「contrastive loss」[54] を最小化して学習する: −log exp(sim(z_i, z_j)/α) / ∑_{k, k≠i} exp(sim(z_i, z_k)/α)。つまり、正例対 (i,j) のフラグメント埋め込みを、負例対 (i,k) のものよりも互いに近づけなければならない。ここで α は temperature を表す。

解説:
要点:
正例を近づけ、負例を遠ざけるように埋め込み空間を整形する損失関数を使う。

論文全体での役割:
この節の学習目的を数式で定義し、どのようにペアを区別するかを明確にする。

具体例・直感:
正しい組み合わせは引き寄せ、違う組み合わせは押し離す。α はその押し引きの鋭さを調整するつまみのようなもの。

^sec04-34

### 第35文
sentence_id: sec04-35

> A core idea of contrastive learning is to establish the positive and negative data pairs in an unsupervised way via “data augmentation” [54].

日本語訳:
contrastive learning の中核的な考え方は、データ拡張[54] を通じて、正例と負例のデータ対を教師なしで構成することにある。

解説:
要点:
ラベルに頼らず、拡張によって学習用の正例・負例ペアを作るのが contrastive learning の要点である。

論文全体での役割:
この節で使う学習手法の一般原理を説明し、次の具体例につなぐ。

具体例・直感:
同じデータから少し違う見え方を複数作れば、それらを正例として学習できる。

^sec04-35

### 第36文
sentence_id: sec04-36

> In our case, this implies that we use rules to modify an input original fragment to create synthesized variations, and regard the pair of the fragment and each of its variations as a positive data pair.

日本語訳:
この場合、入力となる元のフラグメントをルールに従って変更し、合成的な変種を作る。そして、元のフラグメントと各変種の組を正例データ対として扱うことを意味する。

解説:
要点:
元フラグメントから規則的に派生させた変種を正例ペアとして使う。

論文全体での役割:
この論文でのデータ拡張の具体的な作り方を与え、学習ペアの定義を実装可能な形に落とす。

具体例・直感:
同じ素材を少し加工した版は「同じ仲間」と見なして学習し、特徴を安定して捉えさせる。

^sec04-36

### 第37文
sentence_id: sec04-37

> Fragments from different pieces constitute the negative pairs.

日本語訳:
異なる楽曲の断片を負例ペアとする。

解説:
要点:
異なる曲から取った断片同士を、負例として扱う。

論文全体での役割:
対照学習のための負例の作り方を定義する文。

具体例・直感:
別の曲の断片は普通、同じテーマや旋律の続きではないので、モデルには「似ていない例」として学習させる。

^sec04-37

### 第38文
sentence_id: sec04-38

> This way, the embedding model Emb(·) learns to be invariant to those variations employed in data augmentation.

日本語訳:
こうして、埋め込みモデル Emb(·) は、データ拡張で用いたそれらの変化に対して不変になるよう学習する。

解説:
要点:
データ拡張で加えた変化を、埋め込みが無視できるようにするのが目的である。

論文全体での役割:
データ拡張を導入する目的を述べ、この節の学習方針をまとめる文。

具体例・直感:
同じメロディでも少し変形した版を見せ続けると、モデルは本質的な特徴だけを拾い、表面的な違いに引きずられにくくなる。

^sec04-38

### 第39文
sentence_id: sec04-39

> Specifically, we adopt the following three rules, motivated by common techniques in pop song writing: • Pitch shift on scale : Keep the same contour of a melody but shift them according to their positions in the musical scale.

日本語訳:
具体的には、ポップソングの作曲でよく使われる手法に動機づけられた次の3つのルールを採用する。・音階上でのピッチシフト: メロディの輪郭はそのままに、音楽の音階における位置に応じて音をずらす。

解説:
要点:
ポップスの作曲技法を参考にした3つのデータ拡張ルールを定め、その1つとして音階に沿ったピッチシフトを使う。

論文全体での役割:
データ拡張の具体的なルールを列挙し始める導入文。

具体例・直感:
メロディの上下の形は保ったまま、キーに合わせて全体を移調するイメージだが、単純な半音移動ではない。

^sec04-39

### 第40文
sentence_id: sec04-40

> Note that it is different from uniformly shifting the pitches, because the distances between two adjacent notes are not equal in a Western heptatonic scale (i.e., there are whole steps and half steps).

日本語訳:
ただし、これはピッチを一様にずらすのとは異なる。というのも、西洋の七音音階では隣り合う音どうしの間隔が等しくないからである（つまり、全音と半音がある）。

解説:
要点:
音階上の移動は、すべての音を同じ幅でずらす処理とは一致しない。

論文全体での役割:
前文のルールを誤解しないよう補足し、音楽理論上の理由を説明する文。

具体例・直感:
たとえば、ある場所では1段上がるのが半音、別の場所では全音になるので、音階に沿った移動は一定の半音シフトにはならない。

^sec04-40

### 第41文
sentence_id: sec04-41

> 5According to our own listening of the original pieces in POP909, a music phrase in POP909 usually lasts for two bars, possibly due to the comfortable breath length for human singing.

日本語訳:
POP909の元曲を実際に聴いてみると、そこでの音楽フレーズは通常2小節続く。これは、人間が歌うときに無理なく息継ぎできる長さだからかもしれない。

解説:
要点:
POP909のフレーズ長はおおむね2小節であり、その理由は歌唱時の自然な息継ぎ長と考えられる。

論文全体での役割:
2小節単位でフレーズを扱う後続の分割方針を支える観察結果。

具体例・直感:
歌いやすい長さにフレーズが揃うので、2小節ごとのまとまりとして捉えると自然だという感覚。

^sec04-41

### 第42文
sentence_id: sec04-42

> In addition, most of the phrases tend to start at the downbeat (i.e., the first beat) of a bar; none of them starts in the middle of a bar.

日本語訳:
さらに、ほとんどのフレーズは小節のダウンビート、つまりその小節の1拍目から始まる。小節の途中から始まるものはない。

解説:
要点:
フレーズの開始位置は小節頭に揃うことが多く、小節途中始まりは見られない。

論文全体での役割:
フレーズ境界が小節境界に一致しやすいことを示す補足的な観察。

具体例・直感:
フレーズの切れ目が小節の頭に来る曲が多いので、拍子構造に沿って区切りやすい。

^sec04-42

### 第43文
sentence_id: sec04-43

> Indeed, few of them start with an anacrusis (starting at the “upbeat,” the last beat in the previous bar).

日本語訳:
実際、アナクルーシス、つまり前の小節の最後の拍である「アップビート」から始まるものはほとんどない。

解説:
要点:
弱起から始まるフレーズは少数派である。

論文全体での役割:
小節頭開始が一般的であることに対する例外を示す注意書き。

具体例・直感:
ほとんどのフレーズは拍の頭から始まるが、一部は前の小節に少しはみ出す導入を持つ。

^sec04-43

### 第44文
sentence_id: sec04-44

> For those phrases, our segmentation method will not include the beginning notes.

日本語訳:
そうしたフレーズについては、我々の分割方法では冒頭の音符を含めない。

解説:
要点:
弱起を含むフレーズでは、先頭の音符を分割対象に含めない。

論文全体での役割:
例外ケースに対するセグメンテーション処理の方針を述べる文。

具体例・直感:
フレーズの本体を小節頭からそろえて切り出すため、前振りの音は省くイメージ。

^sec04-44

### 第45文
sentence_id: sec04-45

> 5 10 15 number of cluster 80count 5 10 15 20 max cluster size 175count Fig. 3: The histograms of (left) the number of clusters per song, and (right) the number of fragments in the largest cluster (i.e., the size of the theme cluster) per song. • Last note duration variation: Randomly vary the duration of the last note in the melody. • Note splitting and combination : Randomly pick a note in the melody and split it into two notes with the same pitch but half of the original duration each; or randomly combining two neighboring notes with the same pitch.

日本語訳:
図3: （左）各曲あたりのクラスタ数、（右）各曲の最大クラスタ（すなわちテーマクラスタ）のフラグメント数のヒストグラム。・最後の音の長さの変化: メロディーの最後の音の長さをランダムに変える。・音の分割と結合: メロディー中のある音をランダムに1つ選び、同じピッチで元の長さの半分ずつを持つ2つの音に分割する。あるいは、同じピッチの隣り合う2音をランダムに結合する。

解説:
要点:
各曲のクラスタ分布を可視化し、テーマ候補を作るためのデータ拡張方法を定義している。

論文全体での役割:
テーマ性のある素材をどう見つけ、どう増やすかを説明する導入部分。

具体例・直感:
最後の音を少し変えたり、1音を2音に割ったり隣同士をまとめたりして、元の旋律に近い別バージョンを作り、学習用の比較材料を増やす。

^sec04-45

### 第46文
sentence_id: sec04-46

> Because the embedding model is trained to discriminate similar and dissimilar fragments, we will also use it to set up objective metrics to evaluate the performance of our model: D(Si,Sj) =∥Emb(Si)− Emb(Sj)∥2.

日本語訳:
埋め込みモデルは、似ているフラグメントと似ていないフラグメントを識別するように学習されているので、モデルの性能を評価するための客観的な指標の設定にも利用する。$D(S_i, S_j) = ‖Emb(S_i) - Emb(S_j)‖_2$

解説:
要点:
埋め込み空間での距離を、フラグメント同士の類似度指標として使う。

論文全体での役割:
評価指標を定義する文。

具体例・直感:
似た断片なら埋め込みベクトルは近く、違う断片なら遠いはずなので、その距離をそのままスコアにして比較する。

^sec04-46

### 第47文
sentence_id: sec04-47

> (4) In our implementation, the embedding model has a stack of 6 bidirectional self-attention layers, followed by a contrastive head with an output dimension of 128.

日本語訳:
(4) 実装では、埋め込みモデルは双方向自己注意層を6層積み重ね、その後に出力次元128の対照学習ヘッドを接続している。

解説:
要点:
埋め込みモデルの具体的なアーキテクチャを示している。

論文全体での役割:
再現性のための実装詳細。

具体例・直感:
6層の双方向自己注意で前後の文脈を取り込み、最後に128次元へ圧縮して、比較しやすい埋め込みを作る。

^sec04-47

### 第48文
sentence_id: sec04-48

> The hidden dimension of the self-attention layers is set to 256.

日本語訳:
自己注意層の隠れ次元は256に設定している。

解説:
要点:
自己注意層の内部表現の幅を256にしたというハイパーパラメータ設定。

論文全体での役割:
モデル設定の補足。

具体例・直感:
各層で保持する特徴量の大きさを256に決めて、モデルの表現力と計算量のバランスを取っている。

^sec04-48

### 第49文
sentence_id: sec04-49

> This model has in total 3M trainable parameters.

日本語訳:
このモデルの学習可能パラメータは合計300万個である。

解説:
要点:
モデル規模は300万パラメータである。

論文全体での役割:
この節で使う埋め込みモデルの容量を明示し、以降の学習設定の前提を与える。

具体例・直感:
比較的小さめのモデルで、フラグメントの類似性を学習するための軽量な埋め込み器だと分かる。

^sec04-49

### 第50文
sentence_id: sec04-50

> We train the embedding model using the contrastive loss described in Eq. (3) with the temperature hyperparameter α set to 0.5, using Adam as the optimizer and a batch size of 128 fragments, all of which are picked randomly from a different piece each time.

日本語訳:
Eq. (3) で述べた対照損失を用いて埋め込みモデルを学習し、温度ハイパーパラメータ α は 0.5、最適化手法は Adam、バッチサイズは 128 フラグメントとした。これらのフラグメントは毎回、別の楽曲からランダムに選んだ。

解説:
要点:
対照損失・温度・最適化器・バッチサイズの学習設定を具体的に示している。

論文全体での役割:
埋め込みモデルの訓練条件を定義し、再現可能な実装設定を与える。

具体例・直感:
温度 α は類似度の効き方を調整し、異なる楽曲から集めたフラグメントで学習することで、単一曲に偏らない表現を学ばせる。

^sec04-50

### 第51文
sentence_id: sec04-51

> In each batch, we create two augmented versions for each fragment.

日本語訳:
各バッチで、各フラグメントに対して2つの拡張版を作成する。

解説:
要点:
対照学習に使うため、各フラグメントから2つの拡張サンプルを生成する。

論文全体での役割:
バッチ内でどのように学習用の視点を増やすかを説明する。

具体例・直感:
同じフラグメントでも少し違う見え方を2つ用意することで、内容が同じなら表現も近くなるように学習できる。

^sec04-51

### 第52文
sentence_id: sec04-52

> The pair that consists of a fragment and one of its augmented version is treated as a positive pair.

日本語訳:
フラグメントとその拡張版の一方からなる組を正例ペアとして扱う。

解説:
要点:
元フラグメントと拡張フラグメントを正例として定義している。

論文全体での役割:
対照損失で何を『近づけるべき組』とみなすかを明確にする。

具体例・直感:
同じ素材の別バージョン同士は似ているはずなので、埋め込み空間でも近く配置させる。

^sec04-52

### 第53文
sentence_id: sec04-53

> The other pairs are treated as negative pairs.

日本語訳:
他のペアは負例ペアとして扱われる。

解説:
要点:
正例ではないペアを、学習上の負例として定義している。

論文全体での役割:
対照学習におけるラベル付けの規則を説明する文。

具体例・直感:
似ていない組を負例として学習させることで、モデルに違いを区別させる。

^sec04-53

### 第54文
sentence_id: sec04-54

> The training process converges after 2,760 training steps, landing on a final contrastive loss of 1.82.

日本語訳:
学習は2,760ステップ後に収束し、最終的な対比損失は1.82になった。

解説:
要点:
この設定では、学習が比較的少ないステップ数で安定し、損失が1.82まで下がった。

論文全体での役割:
実験の学習結果を報告する文。

具体例・直感:
数千ステップ回すと損失が落ち着き、特徴表現が十分整ったことを示している。

^sec04-54

### 第55文
sentence_id: sec04-55

> D.

日本語訳:
D.

解説:
要点:
小節 D の見出しを示している。

論文全体での役割:
本文ではなく、節の区切りを示すラベル。

具体例・直感:
ここから話題やサブセクションが切り替わる。

^sec04-55

### 第56文
sentence_id: sec04-56

> Clustering We use a density-based algorithm called DBSCAN [29] to cluster the fragments of a piece.

日本語訳:
クラスタリング　私たちは、作品の断片をまとめるために、DBSCAN [29] と呼ばれる密度ベースのアルゴリズムを用いる。

解説:
要点:
断片を密度に基づく手法でクラスタに分ける方法として DBSCAN を採用している。

論文全体での役割:
この節で、断片をどうグループ化するかという具体的手法を導入する。

具体例・直感:
近くに密集している断片同士を同じグループにまとめ、ばらけたものは別扱いにする発想。

^sec04-56

### 第57文
sentence_id: sec04-57

> For each piece, DBSCAN forms a variable number of clusters by requiring the distance between the cluster centroid and every fragment included by the cluster to be smaller than a pre-defined threshold ϵ, in the learned melody embedding space.

日本語訳:
各楽曲について、DBSCAN は学習されたメロディ埋め込み空間において、クラスタの重心とそのクラスタに含まれる各フラグメントとの距離が、あらかじめ定めた閾値 ϵ より小さくなることを条件に、可変数のクラスタを形成する。

解説:
要点:
クラスタ内のフラグメントは、重心から十分近いものだけをまとめる。

論文全体での役割:
テーマ性のある材料を拾うために、フラグメントをどうクラスタ化するかという方法を説明している。

具体例・直感:
埋め込み空間上で近くに集まった断片をひとまとまりにする、という発想。円の半径を ϵ にして、その中に入る点だけを同じ समूहにするイメージ。

^sec04-57

### 第58文
sentence_id: sec04-58

> In this way, we can control the closeness of fragments in a cluster, and at the same time adaptively decide the number of clusters of a piece according to the repetitive nature of the piece.

日本語訳:
このようにして、クラスタ内のフラグメントの近さを制御できると同時に、楽曲の反復性に応じて、その楽曲のクラスタ数を適応的に決められる。

解説:
要点:
ϵ によってまとまりの強さを調整でき、さらに曲ごとに適切なクラスタ数も自動的に決まる。

論文全体での役割:
DBSCAN を採用する利点を述べ、この節の主張を補強している。

具体例・直感:
よく似た断片が多い曲なら細かく複数 समूहに分かれ、そうでない曲なら少ない समूहになる。反復が多いほど、自然に群れが増える感じ。

^sec04-58

### 第59文
sentence_id: sec04-59

> In practice, the DBSCAN algorithm has two user-defined hyperparameters: the minimal number of components (i.e., fragments in our case) that constitute a cluster, and the maximal distance ϵ between components in a cluster to the cluster centroid [29].

日本語訳:
実際には、DBSCAN には 2 つのユーザ定義ハイパーパラメータがある。すなわち、クラスタを構成するために必要な最小コンポーネント数（ここではフラグメント数）と、クラスタ内の各コンポーネントとクラスタ重心との最大距離 ϵ である [29]。

解説:
要点:
DBSCAN の設定は、最小クラスタサイズと距離閾値 ϵ の 2 つで決まる。

論文全体での役割:
後続の実験設定に入る前に、アルゴリズムの制御変数を明示している。

具体例・直感:
クラスタと認めるには最低何個の断片が必要か、そして中心からどこまでを同じ群れに入れるか、という 2 点を決める。

^sec04-59

### 第60文
sentence_id: sec04-60

> We set the former to 2.

日本語訳:
前者は 2 に設定した。

解説:
要点:
クラスタを構成する最小コンポーネント数を 2 にした。

論文全体での役割:
著者が実際に使った具体的なハイパーパラメータ値を示している。

具体例・直感:
1 個だけの断片はクラスタとはみなさず、少なくとも 2 個そろって初めて群れとして扱う。

^sec04-60

### 第61文
sentence_id: sec04-61

> We set the latter according to our empirical observation of the distance between the embeddings Output (shifted left) Segment Embedding Positional Encoding Theme TokensTheme Region Mask 1 1 1...

日本語訳:
後者は、埋め込み間の距離についての経験的観察に基づいて設定した。出力（左にシフト）、セグメント埋め込み、位置エンコーディング、テーマトークン、テーマ領域マスク...

解説:
要点:
埋め込みの距離感を手がかりに、後者の設定を経験的に決めたということです。

論文全体での役割:
テーマ領域マスクや入力表現の設計方針を説明する箇所です。

具体例・直感:
図では、出力を左にずらした系列に各種埋め込みやマスクを重ね、どこをテーマ領域として扱うかを示しています。

^sec04-61

### 第62文
sentence_id: sec04-62

> Token Embedding Only for Seq2seq Cross Attention 1 01 1 0 0...

日本語訳:
Seq2seq のクロスアテンションには、トークン埋め込みのみを使う。1 0 1 1 0 0...

解説:
要点:
クロスアテンションに入れる情報をトークン埋め込みだけに絞っています。

論文全体での役割:
条件付けに使う入力表現をどう制限するかを示す箇所です。

具体例・直感:
意味情報だけを渡し、位置情報や他の付加情報は別経路で扱うイメージです。

^sec04-62

### 第63文
sentence_id: sec04-63

> Theme Region Mask Full Composition Tokens Encoder Blocks Decoder Blocks.........

日本語訳:
Theme Region Mask、Full Composition Tokens、Encoder Blocks、Decoder Blocks ...

解説:
要点:
テーマ領域マスクとフルコンポジション・トークンが、エンコーダとデコーダのどこに関わるかを示しています。

論文全体での役割:
モデル全体の構成要素を並べた図のラベルです。

具体例・直感:
入力側のトークンとマスクが、エンコーダからデコーダへどう流れるかを見せています。

^sec04-63

### 第64文
sentence_id: sec04-64

> 1 01 1 0 0...

日本語訳:
1 0 1 1 0 0...

解説:
要点:
マスク値の具体的な並びを示しています。

論文全体での役割:
テーマ領域マスクのビット列例を補足する部分です。

具体例・直感:
1 は有効、0 は無効というように、どの位置を通すかを表しています。

^sec04-64

### 第65文
sentence_id: sec04-65

> Theme Region Mask Cross Attention Self Attention Token Embedding Add & Norm Feed Forward & Layer Norm Decoder Block Theme-aligned Positional Encoding Vanilla Positional Encoding 0 10 0 1 1......

日本語訳:
テーマ領域マスク / クロスアテンション / 自己アテンション / トークン埋め込み / 残差加算と正規化 / フィードフォワードと層正規化 / デコーダーブロック / テーマ整列型位置エンコーディング / 通常の位置エンコーディング / 0 1 0 0 1 1……

解説:
要点:
テーマ領域マスクに応じて、自己アテンションとクロスアテンションを並列に持たせ、位置エンコーディングもテーマに合わせて分ける構成を示している。

論文全体での役割:
第4節の図4(c)で、提案デコーダーの構成要素を読者に示すためのラベル。

具体例・直感:
テーマ区間では条件側を参照し、それ以外では通常の自己回帰を続ける、という切り替えを部品名で並べたものだと考えると分かりやすい。

^sec04-65

### 第66文
sentence_id: sec04-66

> Boolean Invert Full Composition TokensTheme Region Mask 1 01 1 0 0...

日本語訳:
論理反転 / 楽曲全体のトークン / テーマ領域マスク / 1 0 1 1 0 0……

解説:
要点:
テーマ領域マスクを反転して、非テーマ側の補集合マスクを作ることを示している。

論文全体での役割:
XOR gating で使う補助マスク処理を図示するためのラベル。

具体例・直感:
0 と 1 を反転すれば、テーマ区間とそれ以外を簡単に切り替えられる。

^sec04-66

### 第67文
sentence_id: sec04-67

> Segment Embedding Full Composition Tokens Vanilla Positional Encoding Feed Forward & Layer Norm From Encoder Cross Attention Self Attention Add & Norm Add & Norm Token Embedding Decoder Block...

日本語訳:
セグメント埋め込み、全体構成トークン、通常の位置エンコーディング、フィードフォワード層と層正規化、エンコーダからの情報、クロスアテンション、自己注意、加算と正規化、加算と正規化、トークン埋め込み、デコーダブロック…

解説:
要点:
図中のデコーダブロックを構成する要素名を、処理の流れに沿って列挙している。

論文全体での役割:
テーマ条件付き音楽生成に使う Transformer の内部構造を読めるようにするための図ラベル。

具体例・直感:
トークンを埋め込んで位置情報を足し、自己注意とエンコーダ由来の情報を重ねながら次の音を出す流れを示している。

^sec04-67

### 第68文
sentence_id: sec04-68

> From Encoder Only for top half layers (a) (b) (c) Fig. 4: (a) Schematic overview of the proposed Transformer architecture for theme-conditioned music generation.

日本語訳:
エンコーダからの情報は上半分の層にのみ使う。(a)(b)(c) 図4: (a) テーマ条件付き音楽生成のために提案する Transformer アーキテクチャの模式図。

解説:
要点:
エンコーダ出力を全層ではなく上位層だけに入れる設計であることと、その全体図であることを示している。

論文全体での役割:
提案手法の条件付けのしかたを説明し、図4の役割を明示するキャプション。

具体例・直感:
下層では共通の音列パターンを学び、上層でだけテーマ情報を参照することで、生成をテーマに寄せやすくしている。

^sec04-68

### 第69文
sentence_id: sec04-69

> Diagrams of the decoder architecture for (b) the basic seq2seq model that utilizes segment embedding ( SE), and (c) the proposed Theme Transformer that utilizes parallel attention modules with XOR gating (the two “ ⊗”s) and separate positional encodings ( PEs). of some toy sequences with perceptually tolerable alternations we fed to the embedding model (when the model converges).

日本語訳:
（b）はセグメント埋め込み（SE）を用いる基本的な seq2seq モデルのデコーダ構造、（c）は 2 つの「⊗」で表される XOR ゲーティング付きの並列注意モジュールと別々の位置エンコーディング（PEs）を用いる提案 Theme Transformer のデコーダ構造を示す図である。さらに、モデルが収束したときに埋め込みモデルへ入力した、知覚的に許容できる変化を持つ toy sequence の例も示している。

解説:
要点:
基本 seq2seq と提案 Theme Transformer のデコーダ構造を比較し、埋め込みモデルに入れた toy sequence の例も示している。

論文全体での役割:
この節で使う埋め込み表現とデコーダ構造の違いを図で示し、後続のクラスタリングの前提を共有する。

具体例・直感:
SE と XOR ゲーティング、別々の位置エンコーディングで、条件情報をどの経路で扱うかを見せている。

^sec04-69

### 第70文
sentence_id: sec04-70

> We finally set ϵ to 0.13, for it allows DBSCAN to include those similar sequences to the same cluster.

日本語訳:
最終的に ϵ を 0.13 に設定した。これは、DBSCAN がそれらの類似した系列を同じクラスタに含められるようにするためである。

解説:
要点:
ϵ=0.13 にすると、DBSCAN が類似した系列を同じクラスタにまとめられる。

論文全体での役割:
DBSCAN のハイパーパラメータ設定を説明し、クラスタ生成の基準を明示する。

具体例・直感:
ϵ はクラスタをどれだけ広く取るかのしきい値で、0.13 なら似たフラグメントをまとめつつ、離れすぎたものは分けられる。

^sec04-70

### 第71文
sentence_id: sec04-71

> 6 Figure 3 shows the histograms of the number of resulting clusters per song, and the the number of fragments in the theme cluster.

日本語訳:
図 3 は、各曲あたりに得られたクラスタ数のヒストグラムと、テーマクラスタに含まれるフラグメント数のヒストグラムを示している。

解説:
要点:
各曲のクラスタ数と、テーマクラスタのフラグメント数の分布を示している。

論文全体での役割:
クラスタリング結果の統計を可視化し、この手法でどの程度の規模のテーマ群が得られるかを示す。

具体例・直感:
曲ごとにクラスタがいくつできたか、テーマクラスタに何個の断片が集まったかを見ると、この方法がどれくらいまとまったテーマを見つけられているか分かる。

^sec04-71

### 第72文
sentence_id: sec04-72

> Moreover, we provide examples of fragments belonging to the same cluster on our demo website 7 in MIDI format.

日本語訳:
さらに、同じクラスタに属するフラグメントの例を、デモサイト 7 で MIDI 形式で公開している。

解説:
要点:
同一クラスタのフラグメント例を MIDI で公開している。

論文全体での役割:
定性的な裏づけとして、クラスタに入る具体例を提示し、手法の妥当性を補強する。

具体例・直感:
同じクラスタの例を実際に見たり聴いたりできれば、似た断片がまとまっているかを読者が自分で確かめられる。

^sec04-72

### 第73文
sentence_id: sec04-73

> We note that DBSCAN would discard fragments of a piece that do not not belong to any clusters.

日本語訳:
DBSCAN は、どのクラスタにも属さない楽曲断片を捨ててしまうことに注意したい。

解説:
要点:
DBSCAN をそのまま使うと、クラスタ外に落ちた断片が条件素材として失われる。

論文全体での役割:
この節で、条件フラグメントを選ぶ手段として単純なクラスタリングだけでは不十分であることを示す。

具体例・直感:
たとえば伴奏の似た部分を集めても、少し外れた断片は「ノイズ」として除外され、候補から消えてしまう。

^sec04-73

### 第74文
sentence_id: sec04-74

> Note that, the melody of a fragment is only used for clus- tering.

日本語訳:
なお、断片のメロディはクラスタリングにしか使われない。

解説:
要点:
メロディ情報は断片のグループ分けに用いるだけで、後続の生成条件そのものには直接使わない。

論文全体での役割:
条件材料の選定では、メロディを特徴量として使う一方で、最終的な条件付けの中心は別にあることを明確にする。

具体例・直感:
似たメロディ同士をまとめるためのラベルとして使うだけで、生成時にはそのメロディを丸ごと入力するわけではない。

^sec04-74

### 第75文
sentence_id: sec04-75

> As a conditioning fragment is an excerpt of our music pieces, it contains both the melody and its accompaniment.

日本語訳:
条件フラグメントは私たちの楽曲の抜粋なので、メロディとその伴奏の両方を含んでいる。

解説:
要点:
条件として与える断片は、単なる旋律だけでなく伴奏も含む音楽の一部である。

論文全体での役割:
条件素材が何を含むかを定義し、後で生成モデルが参照する入力の性質を説明する。

具体例・直感:
曲の一部分を切り出して渡すイメージで、メロディだけの譜面ではなく、実際の演奏に近い短い区間を条件にする。

^sec04-75

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
