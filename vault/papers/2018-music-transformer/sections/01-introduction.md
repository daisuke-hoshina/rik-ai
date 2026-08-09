---
paper_id: paper-2018-music-transformer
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

### subsection 1

#### 第1文
sentence_id: sec01-subsection-1-01

> A musical piece often consists of recurring elements at various levels, from motifs to phrases to sections such as verse-chorus.

日本語訳:
音楽作品はしばしば、モチーフからフレーズ、さらにはヴァース・コーラスのようなセクションに至るまで、さまざまな階層で繰り返し現れる要素から成る。

解説:
要点:
音楽には多層的な反復構造がある。

論文全体での役割:
導入として、音楽生成で扱うべき構造的特徴を示す文。

具体例・直感:
短い旋律の断片が何度も出てきて、さらにサビ全体も繰り返されるようなイメージ。

^sec01-subsection-1-01

#### 第2文
sentence_id: sec01-subsection-1-02

> To generate a coherent piece, a model needs to reference elements that came before, sometimes in the distant past, repeating, varying, and further developing them to create contrast and surprise.

日本語訳:
一貫性のある楽曲を生成するには、モデルは以前に現れた要素、ときには遠い過去の要素まで参照し、それらを反復し、変形し、さらに発展させて、対比や驚きを生み出す必要がある。

解説:
要点:
良い音楽生成には長期的な参照と反復・変奏・発展の能力が必要である。

論文全体での役割:
問題設定として、モデルに求められる能力を具体化している。

具体例・直感:
冒頭のメロディを終盤で少し変えて再登場させると、まとまりと意外性が両立する。

^sec01-subsection-1-02

#### 第3文
sentence_id: sec01-subsection-1-03

> Intuitively, self-attention (Parikh et al., 2016) appears to be a good match for this task.

日本語訳:
直感的には、self-attention（Parikh et al., 2016）はこの課題に適した仕組みに見える。

解説:
要点:
著者は自己注意が音楽生成に向いていると考えている。

論文全体での役割:
以後の提案手法の方向性を導入する文。

具体例・直感:
必要な過去の部分を、その都度直接見に行ける仕組みだから。

^sec01-subsection-1-03

#### 第4文
sentence_id: sec01-subsection-1-04

> Self-attention over its own previous outputs allows an autoregressive model to access any part of the previously generated output at every step of generation.

日本語訳:
自身の過去の出力に対する self-attention により、自己回帰モデルは生成の各ステップで、すでに生成した出力の任意の部分にアクセスできる。

解説:
要点:
self-attention なら過去のどの位置にも直接アクセスできる。

論文全体での役割:
前文の直感を技術的に説明している。

具体例・直感:
次の音を決めるたびに、直前だけでなく冒頭の音型もすぐ参照できる。

^sec01-subsection-1-04

#### 第5文
sentence_id: sec01-subsection-1-05

> By contrast, recurrent neural networks have to learn to proactively store elements to be referenced in a fixed size state or memory, potentially making training much more difficult.

日本語訳:
これに対して再帰型ニューラルネットワークは、後で参照される要素を固定サイズの状態やメモリに前もって保存することを学ばなければならず、そのぶん学習ははるかに難しくなりうる。

解説:
要点:
RNN は固定容量の状態に情報を詰め込む必要があり、学習が難しくなりやすい。

論文全体での役割:
self-attention の利点を、既存手法との対比で強調している。

具体例・直感:
必要な情報を小さなメモ帳に先回りして書いておく必要がある感じ。

^sec01-subsection-1-05

#### 第6文
sentence_id: sec01-subsection-1-06

> We believe that repeating self-attention in multiple, successive layers of a Transformer decoder (Vaswani et al., 2017) helps capture the multiple levels at which self-referential phenomena exist in music.

日本語訳:
私たちは、Transformer デコーダ（Vaswani et al., 2017）で self-attention を複数の連続する層にわたって繰り返すことが、音楽における自己参照的な現象が存在する複数の階層を捉える助けになると考える。

解説:
要点:
多層 Transformer は音楽の多階層な自己参照を捉えやすい。

論文全体での役割:
提案モデルの基本的な設計思想を述べている。

具体例・直感:
下位層が局所パターン、上位層がフレーズやセクションを捉えるイメージ。

^sec01-subsection-1-06

#### 第7文
sentence_id: sec01-subsection-1-07

> In its original formulation, the Transformer relies on absolute position representations, using either positional sinusoids or learned position embeddings that are added to the per-position input repre- sentations.

日本語訳:
元の Transformer では、位置ごとの入力表現に加算される位置サイン波、あるいは学習された位置埋め込みを用いることで、絶対位置表現に依存している。

解説:
要点:
標準 Transformer は絶対位置で順序情報を表す。

論文全体での役割:
相対位置表現との対比に入るための前提説明。

具体例・直感:
「3番目の音」「10番目の音」といった絶対的な場所を埋め込みで教える方式。

^sec01-subsection-1-07

#### 第8文
sentence_id: sec01-subsection-1-08

> Recurrent and convolutional neural networks instead model position in relative terms: RNNs through their recurrence over the positions in their input, and CNNs by applying kernels that effectively choose which parameters to apply based on the relative position of the covered input representations. ∗Google AI Resident.

日本語訳:
これに対して、再帰型および畳み込みニューラルネットワークは位置を相対的に扱う。RNN は入力位置に沿った再帰によって、CNN は覆っている入力表現の相対位置に応じて実質的に適用するパラメータが決まるカーネルを適用することによって、それを実現している。なお、末尾の「∗Google AI Resident.」は著者所属の脚注である。

解説:
要点:
RNN/CNN は Transformer と違って、もともと相対的位置関係を扱いやすい。

論文全体での役割:
絶対位置ベースの Transformer の弱点を浮かび上がらせる比較。

具体例・直感:
RNN は前から順にたどることで順序を持ち、CNN は近く・遠くといった相対配置で処理する。

^sec01-subsection-1-08

#### 第9文
sentence_id: sec01-subsection-1-09

> Correspondence to: Cheng-Zhi Anna Huang <annahuang@google.com> 1Samples are available for listening at Music has multiple dimensions along which relative differences arguably matter more than their absolute values; the two most prominent are timing and pitch.

日本語訳:
連絡先: Cheng-Zhi Anna Huang <annahuang@google.com>。また、サンプルは本文中のリンク先で試聴可能である。音楽には、絶対値よりも相対的な差異のほうが重要だと考えられる複数の次元があり、その中でも特に顕著なのがタイミングと音高である。

解説:
要点:
本文の実質的主張は、音楽では絶対値より相対差、特にタイミングと音高の相対差が重要だということ。

論文全体での役割:
相対表現が音楽に適している理由を、音楽固有の性質から動機づけている。

具体例・直感:
同じメロディを全体に2音上げても、音程関係が保たれれば似たものとして聴こえる。

^sec01-subsection-1-09

#### 第10文
sentence_id: sec01-subsection-1-10

> To capture such pairwise relations between representations, Shaw et al. (2018) introduce a relation-aware version of self-attention which they use successfully to modulate self-attention by the distance between two positions.

日本語訳:
表現間のそのようなペアごとの関係を捉えるために、Shaw ら（2018）は関係を考慮した self-attention を導入し、2つの位置の距離によって self-attention をうまく調整している。

解説:
要点:
先行研究は位置間距離を self-attention に組み込んだ。

論文全体での役割:
提案法の土台となる関連研究を紹介している。

具体例・直感:
どの要素を見るかだけでなく、どれだけ離れているかも重みに使う。

^sec01-subsection-1-10

#### 第11文
sentence_id: sec01-subsection-1-11

> We extend this approach to capture relative timing and optionally also pitch, which yields improvement in both sample quality and perplexity for JSB Chorales.

日本語訳:
私たちはこのアプローチを拡張して相対的なタイミングを、必要に応じて音高も捉えられるようにし、その結果、JSB Chorales においてサンプル品質とパープレキシティの両方が改善された。

解説:
要点:
相対タイミングと音高を取り入れることで、生成品質と評価指標の両方が向上した。

論文全体での役割:
論文の主要貢献と実験成果を要約している。

具体例・直感:
音の間隔や拍のずれ方を直接扱えるので、より自然なコラールになる。

^sec01-subsection-1-11

#### 第12文
sentence_id: sec01-subsection-1-12

> As opposed to the original Transformer, samples from a Transformer with our relative attention mechanism maintain the regular timing grid present in this dataset.

日本語訳:
元の Transformer とは対照的に、私たちの相対 attention 機構を備えた Transformer のサンプルは、このデータセットに存在する規則的なタイミング格子を保っている。

解説:
要点:
提案法は拍の規則性を維持できる。

論文全体での役割:
提案法の定性的な改善点を具体的に示している。

具体例・直感:
音符が拍の目にきちんと乗りやすくなる。

^sec01-subsection-1-12

#### 第13文
sentence_id: sec01-subsection-1-13

> The model furthermore captures global timing, giving rise to regular phrases.

日本語訳:
さらにこのモデルは大域的なタイミングも捉え、その結果として規則的なフレーズが生じる。

解説:
要点:
局所的な拍感だけでなく、フレーズ単位の時間構造も捉えている。

論文全体での役割:
提案法の効果がより大きな時間スケールにも及ぶことを示す。

具体例・直感:
小節のまとまりや言い回しの区切れ目が自然に整う。

^sec01-subsection-1-13

#### 第14文
sentence_id: sec01-subsection-1-14

> The original formulation of relative attention (Shaw et al., 2018) requiresO(L2D) memory whereL is the sequence length andD is the dimension of the model’s hidden state.

日本語訳:
相対 attention の元の定式化（Shaw et al., 2018）は O(L^2D) のメモリを必要とする。ここで L は系列長、D はモデルの隠れ状態の次元である。

解説:
要点:
既存の相対 attention は系列長に二次で増える重いメモリコストを持つ。

論文全体での役割:
提案法が解決すべき計算上の課題を提示している。

具体例・直感:
曲が長くなると必要メモリが急増してしまう。

^sec01-subsection-1-14

#### 第15文
sentence_id: sec01-subsection-1-15

> This is prohibitive for long sequences such as those found in the Piano-e-Competition dataset of human-performed virtuosic, classical piano music.

日本語訳:
これは、人間が演奏した高度技巧的なクラシックピアノ音楽から成る Piano-e-Competition データセットのような長い系列に対しては、実用にならないほど大きい。

解説:
要点:
既存手法のメモリ量では長い演奏データを扱えない。

論文全体での役割:
効率化の必要性を、対象データセットを挙げて説明している。

具体例・直感:
実演ピアノは長くて細かいので、そのままでは GPU メモリが足りなくなる。

^sec01-subsection-1-15

#### 第16文
sentence_id: sec01-subsection-1-16

> In Section 3.4, we show how to reduce the memory requirements toO(LD), making it practical to apply relative attention to long sequences.

日本語訳:
3.4 節では、メモリ要求を O(LD) に削減する方法を示し、長い系列にも相対 attention を実用的に適用できるようにする。

解説:
要点:
著者らは相対 attention を線形メモリで実装する方法を与える。

論文全体での役割:
論文のもう一つの主要技術貢献を予告している。

具体例・直感:
系列が2倍に伸びても、必要メモリもほぼ2倍で済む。

^sec01-subsection-1-16

#### 第17文
sentence_id: sec01-subsection-1-17

> The Piano-e-Competition dataset consists of MIDI recorded from performances of competition partic- ipants, bearing expressive dynamics and timing on the granularity of < 10 miliseconds.

日本語訳:
Piano-e-Competition データセットは、コンペ参加者の演奏から記録された MIDI で構成されており、10 ミリ秒未満の粒度で表情豊かな強弱やタイミングを含んでいる。

解説:
要点:
このデータセットは非常に細かな表情情報を持つ演奏 MIDI である。

論文全体での役割:
データの難しさと表現設計の必要性を説明している。

具体例・直感:
機械的な等間隔演奏ではなく、微妙な「ため」や強弱まで入っている。

^sec01-subsection-1-17

#### 第18文
sentence_id: sec01-subsection-1-18

> Discretizing time on a fixed grid that would yield unnecessarily long sequences as not all events change on the same timescale.

日本語訳:
時間を固定グリッド上で離散化すると、すべてのイベントが同じ時間スケールで変化するわけではないため、不必要に長い系列になってしまう。

解説:
要点:
固定グリッド表現は非効率で、系列を無駄に長くする。

論文全体での役割:
固定時間刻み表現を採らない理由を述べている。

具体例・直感:
何も変化していない細かい刻みまで、毎回トークンを置くのは無駄が多い。

^sec01-subsection-1-18

#### 第19文
sentence_id: sec01-subsection-1-19

> We hence adopt a sparse, MIDI-like, event-based representation from (Oore et al., 2018), allowing a minute of music with 10 milisecond resolution to be represented at lengths around 2K, as opposed to 6K to 18K on a fixed-grid representation with multiple performance attributes.

日本語訳:
そこで私たちは、Oore ら（2018）による疎な MIDI 風のイベントベース表現を採用する。これにより、10 ミリ秒解像度の 1 分間の音楽を、複数の演奏属性を持つ固定グリッド表現での 6K〜18K ではなく、およそ 2K の長さで表現できる。

解説:
要点:
イベントベース表現により、長い演奏をかなり短い系列で表せる。

論文全体での役割:
長系列音楽を扱うための実装上の工夫を説明している。

具体例・直感:
音が鳴った瞬間や変化点だけ記録するので、無音区間を細かく並べなくてよい。

^sec01-subsection-1-19

#### 第20文
sentence_id: sec01-subsection-1-20

> As position in sequence no longer corresponds to time, a priori it is not obvious that relative attention should work as well with such a representation.

日本語訳:
ただし、この表現では系列中の位置がもはや時間に対応しないため、相対 attention が同じようにうまく機能するかどうかは、先験的には自明ではない。

解説:
要点:
イベントベース表現では、相対 attention の有効性がそのまま保証されない。

論文全体での役割:
次に解くべき技術的な疑問を提示している。

具体例・直感:
トークン間の距離が、そのまま実時間の差を意味しないので、単純な相対位置だけでは不十分かもしれない。

^sec01-subsection-1-20

#### 第21文
sentence_id: sec01-subsection-1-21

> However, we will show in Section 4.2 that it does improve perplexity and sample quality over strong baselines.

日本語訳:
しかし，4.2節で示すように，この手法は強力なベースラインよりもパープレキシティとサンプル品質を改善する。

解説:
要点:
提案手法は有力な比較手法よりも定量・定性の両面で優れる。

論文全体での役割:
導入部で，後の実験結果を先取りして有効性を予告する文。

具体例・直感:
次音予測のしやすさを表す指標も，実際に聴いた生成結果も良くなるということ。

^sec01-subsection-1-21

#### 第22文
sentence_id: sec01-subsection-1-22

> We speculate that idiomatic piano gestures such as scales, arpeggios and other motifs all exhibit a certain grammar and recur periodically, hence knowing their relative positional distances makes it easier to model this regularity.

日本語訳:
私たちは，スケールやアルペジオ，その他のモチーフのようなピアノらしい定型表現は，いずれもある種の文法を示し，周期的に繰り返し現れるのだと推測する。したがって，それらの相対的位置距離が分かると，この規則性をより容易にモデル化できる。

解説:
要点:
音楽の反復パターンは，絶対位置より相対距離で捉える方が自然だという仮説。

論文全体での役割:
相対位置情報が効く理由を，音楽自体の性質から説明する文。

具体例・直感:
同じフレーズは曲中の別の場所でも現れるので，何拍離れているかが分かる方が似た形を見つけやすい。

^sec01-subsection-1-22

#### 第23文
sentence_id: sec01-subsection-1-23

> This inductive bias towards learning relational information, as opposed to patterns based on absolute position, suggests that the Transformers with relative attention could generalize beyond the lengths it was trained on, which our experiments in Section 4.2.1 confirm.

日本語訳:
絶対位置に基づくパターンではなく，関係情報を学習する方向へのこの帰納バイアスは，相対注意を備えたTransformerが学習に用いた長さを超えて一般化できることを示唆しており，これは4.2.1節の実験で確認される。

解説:
要点:
相対注意は，訓練時より長い系列にも一貫して対応しやすい。

論文全体での役割:
手法の一般化能力についての理論的期待を述べ，実験節へつなぐ文。

具体例・直感:
128番目の音を見るのではなく，4拍後に似た型が来ると学ぶので，曲が長くなっても使いやすい。

^sec01-subsection-1-23

### Contributions

#### 第1文
sentence_id: sec01-contributions-01

> Domain contributions We show the first successful use of Transformers in generating music that exhibits long-term structure.

日本語訳:
長期的な構造を備えた音楽を生成するうえで，Transformerを初めて成功裏に用いたことを示す。

解説:
要点:
Transformerで長期構造のある音楽生成が可能だと初めて示した。

論文全体での役割:
ドメイン面の主要貢献を端的に宣言する文。

具体例・直感:
数小節先だけでなく，曲全体のまとまりも保てる生成を目指している。

^sec01-contributions-01

#### 第2文
sentence_id: sec01-contributions-02

> Before our work, LSTMs were used at timescales of 15s (~500 tokens) on the Piano-e-Competition dataset (Oore et al., 2018).

日本語訳:
本研究以前には，Piano-e-Competitionデータセット上で，LSTMは15秒程度（約500トークン）の時間スケールで用いられていた（Oore et al., 2018）。

解説:
要点:
従来法の実用範囲は約15秒と比較的短かった。

論文全体での役割:
先行研究の限界を示し，本研究の改善幅を際立たせる文。

具体例・直感:
短いフレーズ生成はできても，1分級の長い展開はまだ難しかった。

^sec01-contributions-02

#### 第3文
sentence_id: sec01-contributions-03

> Our work show that Transformers not only achieve state-of-the-art perplexity on modeling these complex expressive piano performances, but can also generate them at the scale of 60s (~2000 tokens) with remarkable internal consistency.

日本語訳:
本研究は，Transformerがこれらの複雑で表情豊かなピアノ演奏のモデリングにおいて最先端のパープレキシティを達成するだけでなく，顕著な内部一貫性を保ったまま60秒規模（約2000トークン）でそれらを生成できることを示す。

解説:
要点:
予測性能でも長尺生成でも優れている。

論文全体での役割:
性能面の中心的な実証結果を述べる文。

具体例・直感:
1分ほど弾き続けても，途中で文脈が崩れにくい生成ができるということ。

^sec01-contributions-03

#### 第4文
sentence_id: sec01-contributions-04

> Our relative attention mechanism is essential to the model’s quality.

日本語訳:
私たちの相対注意機構は，モデルの品質にとって不可欠である。

解説:
要点:
高品質化の核心は相対注意にある。

論文全体での役割:
提案機構の重要性を強く打ち出す要約文。

具体例・直感:
Transformerを使うだけでは足りず，相対位置の扱いが効いている。

^sec01-contributions-04

#### 第5文
sentence_id: sec01-contributions-05

> In listening tests (see Section 4.2.3), samples from models with relative self-attention were perceived as more coherent than the baseline Transformer model from Vaswani et al. (2017).

日本語訳:
聴取実験（4.2.3節参照）では，相対自己注意を備えたモデルのサンプルは，Vaswani et al. (2017) のベースラインTransformerモデルよりも一貫性が高いと知覚された。

解説:
要点:
人間評価でも，相対自己注意の方がまとまりのある音楽に聞こえた。

論文全体での役割:
定量指標だけでなく，知覚的品質でも優位性を補強する文。

具体例・直感:
聴いたときに，話が飛ばず自然につながって聞こえる方が高評価だった。

^sec01-contributions-05

#### 第6文
sentence_id: sec01-contributions-06

> Relative attention not only enables Transformers to generate continuations that elaborate on a given motif, but also to generalize and generate in consistent fashion beyond the length it was trained on (see Section 4.2.1).

日本語訳:
相対注意は，Transformerが与えられたモチーフを発展させる続きを生成できるようにするだけでなく，学習した長さを超えても一貫した形で一般化し生成できるようにする（4.2.1節参照）。

解説:
要点:
相対注意は，モチーフ展開と長さ超え一般化の両方を支える。

論文全体での役割:
相対注意の具体的な利点を二点に分けて整理する文。

具体例・直感:
短い旋律の種から，その発想を保ったまま長く展開できる。

^sec01-contributions-06

#### 第7文
sentence_id: sec01-contributions-07

> In a seq2seq setup, Transformers can generate accompaniments conditioned on melodies, enabling users to interact with the model.

日本語訳:
seq2seqの設定では，Transformerはメロディに条件づけられた伴奏を生成でき，これによりユーザはモデルと相互作用できる。

解説:
要点:
この手法は，自動生成だけでなく条件付き伴奏生成にも使える。

論文全体での役割:
応用可能性とインタラクティブ性を示す貢献。

具体例・直感:
鼻歌のような旋律を入れると，それに合う伴奏を返すイメージ。

^sec01-contributions-07

#### 第8文
sentence_id: sec01-contributions-08

> Algorithmic contributions The space complexity of the relative self attention mechanism in its original formulation (Shaw et al., 2018) made it infeasible to train on sequences of sufficient length to capture long-range structure in longer musical compositions.

日本語訳:
アルゴリズム面の貢献として，相対自己注意機構の元の定式化（Shaw et al., 2018）は空間計算量が大きく，より長い楽曲の長距離構造を捉えるのに十分な長さの系列で学習することを不可能にしていた。

解説:
要点:
既存の相対自己注意は，メモリ負荷が高すぎて長系列学習に使えなかった。

論文全体での役割:
新しいアルゴリズム改善が必要な理由を示す問題提起。

具体例・直感:
曲を長くすると，位置関係を全部持つためメモリがすぐ埋まる。

^sec01-contributions-08

#### 第9文
sentence_id: sec01-contributions-09

> Addressing this we present a crucial algorithmic improvement to the relative self attention mechanism, dramatically reducing its memory requirements fromO(L2D) toO(LD).

日本語訳:
これに対処するために，私たちは相対自己注意機構に対する重要なアルゴリズム改善を提示し，そのメモリ要求を O(L^2D) から O(LD) へと大幅に削減する。

解説:
要点:
二次オーダーのメモリ使用を線形オーダーまで落とした。

論文全体での役割:
アルゴリズム上の主要技術貢献を述べる文。

具体例・直感:
全ての位置ペアを丸ごと保持するのでなく，必要な形に整理して持つ量を減らした。

^sec01-contributions-09

#### 第10文
sentence_id: sec01-contributions-10

> For example, we reduce the memory consumption per layer from 8.5 GB to 4.2 MB (per head from 1.1 GB to 0.52 MB) for a sequence of lengthL = 2048 and hidden-state sizeD = 512 (per headDh = D H = 64, where number of heads isH = 8) (see Table 1), allowing us to use GPUs to train the relative self-attention Transformer on long sequences.

日本語訳:
例えば，系列長 L = 2048，隠れ状態サイズ D = 512（ヘッド数 H = 8 なので，各ヘッドの次元は Dh = D/H = 64）のとき，層ごとのメモリ消費を 8.5 GB から 4.2 MB へ（ヘッドごとでは 1.1 GB から 0.52 MB へ）削減できる（表1参照）。これにより，長い系列に対する相対自己注意TransformerをGPUで学習できるようになる。

解説:
要点:
改善幅は桁違いで，実際にGPU学習が可能になる。

論文全体での役割:
理論改善が実用上も決定的であることを具体例で示す文。

具体例・直感:
巨大すぎて載らなかった計算が，普通のGPUメモリに収まるサイズになった。

^sec01-contributions-10

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
