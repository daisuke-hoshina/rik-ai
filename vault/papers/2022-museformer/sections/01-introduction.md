---
paper_id: paper-2022-museformer
section_id: introduction
section_order: 1
title: Introduction
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 33
created: 2026-04-18
updated: 2026-04-18
---

# Introduction

## 精読

### 第1文
sentence_id: sec01-01

> Symbolic music generation aims at generating music scores automatically and has drawn more and more attention in recent years [1–3].

日本語訳:
記号的音楽生成は、楽譜を自動的に生成することを目的としており、近年ますます注目を集めている。

解説:
要点:
ここでいう symbolic music generation は、音声波形そのものを作るのではなく、MIDI や楽譜のような記号表現の音楽を生成する研究を指す。

論文全体での役割:
この論文が扱う対象と、その研究分野が近年盛り上がっているという背景を最初に示している。

具体例・直感:
オーディオそのものではなく、MIDI や譜面を自動で作る研究だと考えると分かりやすい。

^sec01-01

### 第2文
sentence_id: sec01-02

> Since music can be represented in organized sequences of discrete tokens just like text, Transformer-based models, which have been demonstrated to work well on text generation [4, 5], are increasingly applied in music generation [3, 6–11] and have made great success.

日本語訳:
音楽は、テキストと同様に、離散的なトークンの整った系列として表現できるため、テキスト生成で有効性が示されてきた Transformer 系モデルが、音楽生成にもますます適用され、大きな成功を収めている。

解説:
要点:
この文のポイントは、音楽をトークン列として見なせるということにある。symbolic music では、音高、長さ、拍位置、小節区切り、楽器などをトークンとして並べられるため、言語モデルのように「次のトークンを予測する」枠組みがそのまま使える。

論文全体での役割:
Transformer を音楽に使うのは自然な流れだった、と位置づけている。

具体例・直感:
音符列を単語列のように扱えるので、言語モデルの発想をそのまま応用しやすい。

^sec01-02

### 第3文
sentence_id: sec01-03

> While the self-attention mechanism empowers Transformer to capture the complex correlations in music, there are two ubiquitous challenges to solve for this task:

日本語訳:
self-attention 機構によって Transformer は音楽中の複雑な相関関係を捉えられる一方で、この課題には解決すべき二つの普遍的な課題がある。

解説:
要点:
ubiquitous challenges は、この分野で広く見られる本質的な難しさ、という意味である。著者は Transformer が強力であることは認めつつも、音楽生成にはまだ二つの根本問題が残っていると述べている。

論文全体での役割:
ここから先の問題設定へ入るための導入になっている。

具体例・直感:
Transformer は有力だが、そのままで全部解決したわけではない、という整理である。

^sec01-03

### 第4文
sentence_id: sec01-04

> 1) Long sequence modeling.

日本語訳:
1）長い系列のモデリング。

解説:
要点:
まず一つ目の課題は、音楽が長いことにある。テキストよりもずっと長いトークン列になることがあり、特にフルソングや多楽器曲では深刻になる。

論文全体での役割:
二つある課題のうち、一つ目を短く提示している。

具体例・直感:
短いメロディ生成ではなく、長い曲全体を扱う難しさの話である。

^sec01-04

### 第5文
sentence_id: sec01-05

> Music sequences are typically very long, especially for multi-instrument polyphonic music where the lengths can usually exceed 10,000.

日本語訳:
音楽系列は通常非常に長く、特に複数楽器による多声音楽では、その長さがしばしば 10,000 を超える。

解説:
要点:
ここで著者は、長さの問題を具体的な数値で示している。multi-instrument polyphonic music は、複数の楽器が同時に鳴る豊かな編成の音楽であり、一つの時点に複数のノートやイベントが存在するため、トークン数がすぐに膨らむ。

論文全体での役割:
長系列問題の深刻さを定量的に説明している。

具体例・直感:
単旋律の短い生成とは違い、多楽器曲では系列長の難しさが一気に増す。

^sec01-05

### 第6文
sentence_id: sec01-06

> The quadratic complexity of full attention limits its scalability to that length.

日本語訳:
full attention の二次計算量が、その長さへのスケーラビリティを制限してしまう。

解説:
要点:
通常の full attention は、系列長を n とすると、おおむね O(n^2) で計算コストが増える。そのため 10,000 トークン級になると、メモリも時間も非常に重くなる。

論文全体での役割:
なぜ効率化が必要なのかという技術的理由を与えている。

具体例・直感:
トークン数が増えるほど、全部同士を見比べる計算が急激に重くなる。

^sec01-06

### 第7文
sentence_id: sec01-07

> 2) Music structure modeling.

日本語訳:
2）音楽構造のモデリング。

解説:
要点:
二つ目の課題は、単に長さだけではなく、音楽らしい構造をどう扱うかにある。ここがこの論文の本命である。

論文全体での役割:
第二の課題を短く提示している。

具体例・直感:
長く扱えるだけでは十分でなく、「曲らしさ」を支える構造を捉える必要がある。

^sec01-07

### 第8文
sentence_id: sec01-08

> Music has its unique structures, where a piece can usually repeat some patterns of a previous piece, occasionally with some variations, after either a short or a long distance (see Figure 1 for an example).

日本語訳:
音楽には固有の構造があり、ある部分が、以前の部分のパターンを、短い距離あるいは長い距離を隔てて、ときには変形を伴いながら繰り返すことがよくある（例は Figure 1 を参照）。

解説:
要点:
この文は重要である。音楽では、前に出たフレーズやリズムや伴奏パターンが、あとで再登場することがよくあり、しかも完全コピーではなく、少し変形されて戻ってくることも多い。ここでの a previous piece は文脈上、「以前の曲」よりも「同じ曲の中の以前の部分・区間」と読んだ方が自然である。実際 Figure 1 では Twinkle, Twinkle, Little Star を例に、2 小節ごとのリズム反復や、9〜12 小節が 1〜4 小節を 8 小節隔てて繰り返す様子が示されている。

論文全体での役割:
音楽構造とは何かを、反復と変形という具体像で説明している。

具体例・直感:
前に出たフレーズが少し形を変えて戻ってくる、というのが音楽らしさの典型例である。

^sec01-08

### 第9文
sentence_id: sec01-09

> Successfully generating reasonable structures would make the music more realistic just like human-made music.

日本語訳:
妥当な構造をうまく生成できれば、その音楽は人間が作った音楽のように、より現実的なものになる。

解説:
要点:
著者はここで、なぜ構造が大事なのかを述べている。音楽生成では、局所的に音が自然でも、それだけでは人間らしい曲にはならず、離れた場所どうしの関係、反復、展開、再帰があることで、曲全体として「作曲された感じ」が出る。

論文全体での役割:
構造モデリングが重要である理由を強調している。

具体例・直感:
次の音が自然に続くだけでなく、曲全体にまとまりや再現があることで、人が作ったように感じられる。

^sec01-09

### 第10文
sentence_id: sec01-10

> Although many Transformer variants in natural language processing (NLP) [12] have been proposed to handle long sequences (the first challenge), they cannot well model the music structures (the second challenge).

日本語訳:
自然言語処理において、長い系列に対処するための Transformer の派生モデルは数多く提案されてきたが、それらは音楽構造をうまくモデリングできない。

解説:
要点:
著者は、長系列対応 Transformer がすでに多くあることは認めている。ただし、それらは主に NLP の都合に合わせて作られており、音楽特有の構造、特に小節単位の遠距離反復をうまく扱うようには設計されていない。

論文全体での役割:
長さへの対応と構造への対応は別問題だ、という論点を提示している。

具体例・直感:
長い文章を読めるモデルが、そのまま音楽の反復構造まで理解できるとは限らない。

^sec01-10

### 第11文
sentence_id: sec01-11

> According to the basic principles of these models, we can classify them into two types.

日本語訳:
これらのモデルの基本原理に基づくと、それらは二つのタイプに分類できる。

解説:
要点:
ここから著者は、既存の長系列 Transformer を自分たちなりに整理する。この二分類は教科書的な公式分類というより、この論文の議論のための整理法である。

論文全体での役割:
既存手法レビューの枠組みを導入している。

具体例・直感:
議論しやすくするために、長系列モデルを二つの考え方にまとめ直している。

^sec01-11

### 第12文
sentence_id: sec01-12

> The first type is called local focusing.

日本語訳:
第一のタイプは local focusing と呼ばれる。

解説:
要点:
local focusing とは、簡単に言うと「全部は見ずに、近くや一部だけを重点的に見る」タイプであり、計算コスト削減のために参照範囲を限定する考え方である。

論文全体での役割:
一つ目の既存手法カテゴリを定義している。

具体例・直感:
重要そうな近傍だけを丁寧に見て、残りは見ない発想である。

^sec01-12

### 第13文
sentence_id: sec01-13

> Models of this type, e.g., Transformer-XL [13] and Longformer [14], mainly focus on part of the input sequence, and drop the rest tokens to reduce the cost.

日本語訳:
このタイプのモデル、たとえば Transformer-XL や Longformer は、主に入力系列の一部分に焦点を当て、残りのトークンを捨てることで計算コストを削減する。

解説:
要点:
Transformer-XL は過去のチャンクをメモリ的に持ち回る方式、Longformer はスライディングウィンドウ的な局所注意を使う方式である。細部は違うが、著者の見方ではどちらも「見る範囲を絞る」仲間に入る。

論文全体での役割:
local focusing の代表例と、その基本的な動作を説明している。

具体例・直感:
長い文章を一部だけ精読して、残りは省略するようなイメージである。

^sec01-13

### 第14文
sentence_id: sec01-14

> However, the parts that they focus on cannot contain many of the essential ranges important to music structures, and directly dropping the rest tokens may lead to losing some important information.

日本語訳:
しかし、それらが注目する部分には、音楽構造にとって重要な本質的範囲が多く含まれない可能性があり、残りのトークンを直接捨ててしまうと重要情報を失うおそれがある。

解説:
要点:
ここが著者の批判である。音楽では、重要な対応関係が必ずしも直近にはなく、今の小節が 8 小節前、16 小節前、32 小節前と関係していることがある。局所窓しか見ないと、そうした遠距離構造が視野に入らない。

論文全体での役割:
local focusing 系手法の限界を示している。

具体例・直感:
近くだけ見ればいいとは限らないのが音楽であり、遠くの再現や戻りを見逃しやすい。

^sec01-14

### 第15文
sentence_id: sec01-15

> The second type is called global approximation.

日本語訳:
第二のタイプは global approximation と呼ばれる。

解説:
要点:
こちらは逆に、「系列全体を見ようとはするが、全部を厳密には計算しない」タイプであり、広く見る代わりに粗く近似する方式である。

論文全体での役割:
二つ目の既存手法カテゴリを定義している。

具体例・直感:
全部をざっくり見るが、細部の精度は落とす設計だと考えるとよい。

^sec01-15

### 第16文
sentence_id: sec01-16

> Models of this type such as Linear Transformer [15] utilize linearized attention or sequence compression over the whole input sequence to approximate the token pair-wise attention.

日本語訳:
このタイプのモデル、たとえば Linear Transformer などは、系列全体に対して線形化された attention や系列圧縮を用い、トークン間のペアごとの attention を近似する。

解説:
要点:
普通の self-attention は、各トークン対の関係をかなり丁寧に計算するが、このタイプでは、それをそのまま計算すると重すぎるため、attention を線形化したり系列を圧縮したりして、全体は見るが精度を落として近似する。

論文全体での役割:
global approximation の代表例と考え方を説明している。

具体例・直感:
全体の雰囲気は把握するが、個々の対応関係は粗くしか追わない方式である。

^sec01-16

### 第17文
sentence_id: sec01-17

> While the approximation effectively reduces the complexity, they cannot accurately capture the correlations between related parts and accordingly are inadequate in generating repetition structures.

日本語訳:
この近似は計算量削減には有効である一方、関連する部分どうしの相関を正確に捉えられず、その結果として反復構造の生成には不十分である。

解説:
要点:
著者が言いたいのは、音楽の反復構造では「どの部分がどの部分に対応しているか」をかなり正確に捉える必要がある、ということだ。粗い近似だと、全体の雰囲気は見えても、細い対応関係が鈍ってしまう。

論文全体での役割:
global approximation 系手法の限界を示している。

具体例・直感:
全体は見えても、「11 小節目が 27 小節目と関係している」といった細かい対応を正確に取りづらい。

^sec01-17

### 第18文
sentence_id: sec01-18

> We will review more existing long-sequence Transformers in §2.

日本語訳:
既存の長系列 Transformer については、§2 でさらにレビューする。

解説:
要点:
これは論文の道案内であり、Introduction では大枠だけ説明し、詳しい関連研究整理は Section 2 に回すとしている。

論文全体での役割:
後続の Related Work 節への導線を置いている。

具体例・直感:
ここでは問題意識だけ示し、細かな比較は次節に回す構成である。

^sec01-18

### 第19文
sentence_id: sec01-19

> Directly applying these models to music generation is suboptimal, and it is desirable to design an efficient model that can well model long music sequences as well as their structures.

日本語訳:
これらのモデルをそのまま音楽生成に適用するのは最適とは言えず、長い音楽系列とその構造の両方をうまく扱える効率的なモデルを設計することが望ましい。

解説:
要点:
この文は第2段落の結論である。著者は、既存法を local focusing と global approximation に分けたうえで、どちらも片手落ちだと見ており、必要なのは長さにも構造にも同時に効く設計だと主張している。

論文全体での役割:
既存法の整理を踏まえて、本論文の設計課題を明確にしている。

具体例・直感:
長いだけでなく構造も大事な音楽には、両方を同時に扱えるモデルが必要である。

^sec01-19

### 第20文
sentence_id: sec01-20

> In this paper, we propose to unify the above two types of models, which can well fit the characteristics of music.

日本語訳:
本論文では、上の二つのタイプのモデルを統合することを提案し、それが音楽の特性によく適合すると考える。

解説:
要点:
ここで Museformer の発想が出る。著者は、local focusing と global approximation のどちらか片方ではなく、両方の長所を組み合わせる方向に進む。

論文全体での役割:
論文の中心アイデアを初めて明示している。

具体例・直感:
近くを見る強みと、全体を見る強みを一つの設計にまとめようとしている。

^sec01-20

### 第21文
sentence_id: sec01-21

> Our motivation is based on the observation that the importance is not uniformly distributed over the music sequence, and thus we do not need to treat all the tokens equally.

日本語訳:
我々の動機は、音楽系列全体において重要性が一様に分布しているわけではない、という観察に基づいており、したがってすべてのトークンを同等に扱う必要はない。

解説:
要点:
これはこの論文の核心的な考え方である。普通の full attention は、原理的にはどのトークン対も同等に扱う方向だが、著者は音楽ではそうではなく、特に重要な過去の小節と、そこまで重要ではない背景的な部分があると言っている。

論文全体での役割:
なぜ fine/coarse の二段構えが必要かという直観を与えている。

具体例・直感:
重要度に応じて attention の解像度を変えるべきだ、という主張である。

^sec01-21

### 第22文
sentence_id: sec01-22

> Intuitively, to generate music with repetition structures, the most important information the model should directly refer to when generating a music bar, lies in those bars that tend to be repeated in the current bar.

日本語訳:
直感的に言えば、反復構造をもつ音楽を生成するために、ある小節を生成するときモデルが直接参照すべき最も重要な情報は、その現在の小節で繰り返されやすい小節の中にある。

解説:
要点:
これは非常に大事である。今の小節を作るとき、本当に精密に見たいのは、今の小節と構造的に結びついている過去小節だということを述べている。

論文全体での役割:
何を「重要な参照先」と考えるかを、音楽構造の観点から説明している。

具体例・直感:
今の小節が A メロ再現なら、A メロの元になった小節群を直接見たい、という発想である。

^sec01-22

### 第23文
sentence_id: sec01-23

> We call these bars structure-related bars.

日本語訳:
我々はこのような小節を structure-related bars と呼ぶ。

解説:
要点:
structure-related bars とは、今生成中の小節にとって、構造上とくに重要な参照先の小節である。後で具体的に何小節前を選ぶかが説明される。

論文全体での役割:
Museformer のキーワードとなる用語を定義している。

具体例・直感:
曲の骨格や再現に効いている「見るべき過去小節」に名前を付けたものだと理解すればよい。

^sec01-23

### 第24文
sentence_id: sec01-24

> For the other bars that are less important, approximation should do the trick.

日本語訳:
それほど重要でない他の小節については、近似で十分だろう。

解説:
要点:
ここで著者はかなり割り切っており、全部を精密に扱うのではなく、重要な小節は精密に、それ以外は要約・近似で、という設計にする。

論文全体での役割:
fine-grained と coarse-grained の役割分担を正当化している。

具体例・直感:
全部を精読するのではなく、重要でない部分は要約だけ読めばよい、という考え方である。

^sec01-24

### 第25文
sentence_id: sec01-25

> To this end, the proposed fine- and coarse-grained attention takes two different schemes towards different bars: with the fine-grained attention, tokens of the structure-related bars are directly attended to, to well learn the structure-related correlations; with the coarse-grained attention, information of the other bars are captured via summarization [16], rather than attending to each token of them, to decrease the computation and space complexity, and meanwhile retain the necessary information of these bars.

日本語訳:
この目的のために、提案する fine-grained attention と coarse-grained attention は、小節の種類に応じて二つの異なる方式をとる。fine-grained attention では、structure-related bars のトークンを直接参照して構造に関する相関をよく学習する。一方 coarse-grained attention では、他の小節については各トークンを個別に参照する代わりに要約によって情報を取得し、計算量とメモリ量を下げつつ、それらの小節に関する必要な情報を保持する。

解説:
要点:
これが手法の一文要約である。重要な小節はトークン単位で直接見て、その他の小節は要約だけを見ることで、構造に必要な正確な参照を残しつつ、全体文脈も完全には失わず、しかも計算を軽くする。

論文全体での役割:
Museformer の中心メカニズムを最も端的に説明している。

具体例・直感:
重要な小節は全文精読し、それ以外は要約メモだけ見る設計である。

^sec01-25

### 第26文
sentence_id: sec01-26

> The structure-related bars are selected according to the statistics on human-made music.

日本語訳:
structure-related bars は、人間が作った音楽に関する統計に基づいて選ばれる。

解説:
要点:
どの小節を重要とみなすかを、著者は適当に決めていない。人間の音楽において、どの小節間隔で類似が起きやすいかを統計的に調べ、その知見をモデル設計に埋め込んでいる。

論文全体での役割:
Museformer が単なる効率化ではなく、音楽的帰納バイアスを持つ設計であることを示している。

具体例・直感:
人の曲で繰り返されやすい距離感を先に調べ、それを attention 設計に反映している。

^sec01-26

### 第27文
sentence_id: sec01-27

> They are not necessarily the most recent and consecutive bars but can include distant ones, to cater to long-term structures in music.

日本語訳:
それらは必ずしも直近で連続した小節とは限らず、遠く離れた小節を含むこともあり、それによって音楽の長期構造に対応する。

解説:
要点:
ここが、普通の局所窓 attention との大きな違いである。近い小節だけを見るのではなく、遠いが構造的に重要な小節も明示的に拾う。

論文全体での役割:
Museformer が長距離反復に向く設計であることを補足している。

具体例・直感:
近い過去だけではなく、曲の前半にある元ネタを後半で参照することもある、という話である。

^sec01-27

### 第28文
sentence_id: sec01-28

> Our main contributions in this paper are summarized as follows:

日本語訳:
本論文の主な貢献は以下の通りである。

解説:
要点:
ここから Introduction の最後として、貢献が箇条書きでまとめられる。

論文全体での役割:
研究の新規性を整理して示す導入である。

具体例・直感:
ここまでの問題設定と提案を、論文の売りとして再整理する節目である。

^sec01-28

### 第29文
sentence_id: sec01-29

> We propose Museformer, a Transformer model with a novel fine- and coarse-grained attention for music generation.

日本語訳:
我々は、音楽生成のための新しい fine- and coarse-grained attention を備えた Transformer モデル、Museformer を提案する。

解説:
要点:
第一の貢献は、新モデルの提案である。ただし本質は「Transformer を少し変えた」ことではなく、音楽構造に合わせた attention 設計を入れたことにある。

論文全体での役割:
貢献の一つ目として、手法そのものの新規性を明示している。

具体例・直感:
音楽向けに「細かく見る注意」と「粗く見る注意」を組み合わせたモデルである。

^sec01-29

### 第30文
sentence_id: sec01-30

> It captures the correlations of structure-related bars via fine-grained attention for learning the music structures, as well as the necessary and concentrated information of the other bars through their summarization via coarse-grained attention.

日本語訳:
それは、fine-grained attention により structure-related bars の相関を捉えて音楽構造を学習し、さらに coarse-grained attention により、他の小節については要約を通して必要で凝縮された情報を取り込む。

解説:
要点:
ここでは Museformer の役割分担がもう一度整理されている。重要なのは、coarse-grained 側も単なる削除ではなく、condensed information を渡す点であり、他の小節を完全に捨てるわけではない。

論文全体での役割:
提案手法が構造学習と文脈保持を両立することを説明している。

具体例・直感:
重要な過去小節は細かく見て、その他は圧縮した形で背景情報として持つ設計である。

^sec01-30

### 第31文
sentence_id: sec01-31

> We propose to select the structure-related bars based on similarity statistics on human-made music, which can help decrease the perplexity and generate music that exhibits better structures.

日本語訳:
我々は、structure-related bars を人間が作った音楽の類似度統計に基づいて選択することを提案し、これによって perplexity を下げ、より良い構造を示す音楽を生成できるようにする。

解説:
要点:
第二の貢献は、attention 機構だけでなく、どの過去小節を見るかの選び方まで提案したことにある。そして著者は、それが PPL 改善と構造改善につながると述べている。

論文全体での役割:
Museformer の設計が選択規則まで含むことを示している。

具体例・直感:
「どの過去を細かく見るか」を統計的に決めること自体が提案の一部である。

^sec01-31

### 第32文
sentence_id: sec01-32

> The computation complexity and space complexity are reduced greatly to nearly linear in practice, which enables Museformer to scale up to long music sequences.

日本語訳:
計算量とメモリ量は実際上ほぼ線形に近いところまで大きく削減され、その結果 Museformer は長い音楽系列へとスケールできる。

解説:
要点:
第三の貢献は効率性である。理論的には完全な線形ではないにせよ、実運用ではかなり軽くなり、長い曲を扱えるようになると主張している。

論文全体での役割:
Museformer が単なる音楽的アイデアではなく、実際に長系列を回せる計算設計でもあることを示している。

具体例・直感:
長い曲を扱えるのは、構造理解だけでなく計算コストを抑えたからでもある。

^sec01-32

### 第33文
sentence_id: sec01-33

> Experimental results show that Museformer can generate music of full-song length with high quality and better structures.

日本語訳:
実験結果は、Museformer がフルソング長の音楽を、高品質かつより良い構造をもって生成できることを示している。

解説:
要点:
最後は実証面の主張である。著者は Museformer を、単に長く生成できるだけでなく、品質が高く、構造が良いという両面で優れているモデルとして位置づけている。

論文全体での役割:
貢献の締めとして、提案法の有効性を結果面から要約している。

具体例・直感:
この論文の価値は、効率化だけでも構造性だけでもなく、その両立にある。

^sec01-33

## 全体の流れ

- 問題設定: 音楽生成には、長系列と構造生成という二つの難しさがある。
- 既存法の限界: 既存の長系列 Transformer は、近くしか見ないか、全体を見るが粗く近似するかのどちらかに偏り、音楽の反復構造には十分でない。
- Museformer の発想: 重要な小節は細かく見て、その他は粗く見る。
- この論文の本質: 長い系列を扱う工夫と、音楽構造を意識した参照設計を、一つの attention 設計で結びつけている点にある。
