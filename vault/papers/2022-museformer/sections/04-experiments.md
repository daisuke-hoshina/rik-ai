---
paper_id: paper-2022-museformer
section_id: experiments
section_order: 4
title: Experiments
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 82
created: 2026-04-18
updated: 2026-04-18
---

# Experiments

## 精読

### 4.1 Experiment Settings

#### 第1文
sentence_id: sec04-experiment-settings-01

> We give a brief introduction to the experiment settings.

日本語訳:
実験設定を簡潔に紹介する。

解説:
要点:
この1文は、この節が「実験の前提条件の整理」であることを示している。ここではモデルの中身ではなく、どんなデータ、実装、比較対象、評価法で試したのかを説明する。

論文全体での役割:
Section 4 の入口として、以後の結果解釈に必要な土台を置いている。

具体例・直感:
実験結果を見る前に、「どんな条件で比べたのか」をそろえる段階である。

^sec04-experiment-settings-01

#### 第2文
sentence_id: sec04-experiment-settings-02

> Please refer to Appendix B for more details.

日本語訳:
より詳細については Appendix B を参照されたい。

解説:
要点:
本文では実験設定の骨格だけを述べ、前処理や実装詳細は付録に回している。

論文全体での役割:
本文を簡潔に保ちつつ、再現に必要な細部への導線を示している。

具体例・直感:
NeurIPS 論文でよくある「本文は要点、実装細部は付録」という書き方である。

^sec04-experiment-settings-02

#### Dataset and Music Representation

#### 第3文
sentence_id: sec04-experiment-settings-03

> We conduct our experiments on the widely used Lakh MIDI (LMD) dataset [40], which contains multi-instrument music in the format of MIDI.

日本語訳:
我々は、MIDI 形式の多楽器音楽を含む、広く使われている Lakh MIDI（LMD）データセット [40] 上で実験を行う。

解説:
要点:
LMD は symbolic music generation で非常によく使われるデータセットである。ここで大事なのは、対象が multi-instrument、つまり単旋律ではなく複数楽器のフルソング級音楽だという点である。

論文全体での役割:
Museformer の「長い系列」と「構造」の主張に合った評価データを使っていることを示している。

具体例・直感:
短いメロディ断片ではなく、多楽器の曲全体を扱う前提である。

^sec04-experiment-settings-03

#### 第4文
sentence_id: sec04-experiment-settings-04

> After preprocessing, the final dataset contains 29,940 songs (1,727 hours), each song contains 95 bars on average.

日本語訳:
前処理後の最終データセットは 29,940 曲（1,727 時間）から成り、各曲は平均 95 小節を含む。

解説:
要点:
かなり大きなデータセットであり、平均 95 bars という数字からも、短いフレーズ生成ではなく曲全体を扱う前提だと分かる。

論文全体での役割:
実験規模の大きさと、長系列問題が実際に重要な設定であることを定量的に示している。

具体例・直感:
Museformer が想定しているのは、数小節の continuation ではなくフルソング長の生成である。

^sec04-experiment-settings-04

#### 第5文
sentence_id: sec04-experiment-settings-05

> Following [10], various instruments are merged into the 6 basic ones namely square synthesizer, piano, guitar, string, bass, and drum, with the square synthesizer playing the melody.

日本語訳:
[10] に従い、さまざまな楽器は、square synthesizer、piano、guitar、string、bass、drum の6つの基本楽器に統合され、square synthesizer がメロディを担当する。

解説:
要点:
これはトラック圧縮である。実世界の MIDI の多様な楽器をそのまま扱うのではなく、6種類の基本トラックにまとめて学習しやすい表現にしている。

論文全体での役割:
多楽器らしさを残しながら、モデル化可能な表現へ整理していることを示す。

具体例・直感:
少し人工的ではあるが、「多楽器曲の骨格」は保ったまま複雑さを下げている。

^sec04-experiment-settings-05

#### 第6文
sentence_id: sec04-experiment-settings-06

> We use a REMI-like representation method [21] to transfer MIDIs into token sequences, where the musical information (instrument, bar line, note position, pitch, duration, etc.) is represented in separate tokens (see Figure 1 for an example).

日本語訳:
我々は REMI に似た表現法 [21] を用いて MIDI をトークン列へ変換する。そこでは、音楽情報（楽器、小節線、音符位置、音高、長さなど）が別々のトークンとして表現される（例は Figure 1 を参照）。

解説:
要点:
Museformer の入力は、音高だけの列ではなく、bar、beat、pitch、duration、instrument を含むイベント列である。

論文全体での役割:
音楽構造や多楽器情報を扱える tokenization を採用していることを明示している。

具体例・直感:
文章を単語列にするように、音楽も「位置」「音高」「長さ」「楽器」を別の記号にして並べる。

^sec04-experiment-settings-06

#### 第7文
sentence_id: sec04-experiment-settings-07

> Each song is represented by 15,042 tokens on average, and each bar is represented by 158 tokens on average.

日本語訳:
各曲は平均 15,042 トークンで表され、各小節は平均 158 トークンで表される。

解説:
要点:
平均 15k tokens というのは、通常の full attention Transformer にはかなり重い長さである。また 1 bar あたり平均 158 tokens なので、Museformer の複雑度議論で出てくる平均 bar length m が十分大きいことも分かる。

論文全体での役割:
長系列問題が本当に厳しい設定であることを、入力長の観点から裏づけている。

具体例・直感:
この数字だけでも、full attention をそのまま回すのが大変だと分かる。

^sec04-experiment-settings-07

#### 第8文
sentence_id: sec04-experiment-settings-08

> We randomly split all the songs by 8/1/1 for training/validation/test, respectively.

日本語訳:
全曲を training / validation / test に 8:1:1 でランダム分割する。

解説:
要点:
これは標準的なデータ分割であり、特別な時系列分割や作曲家分割ではない。

論文全体での役割:
学習・検証・評価の分け方を明示し、比較条件の妥当性を支えている。

具体例・直感:
普通の機械学習実験でよく使う分割設定である。

^sec04-experiment-settings-08

#### Implementation

#### 第9文
sentence_id: sec04-experiment-settings-09

> Museformer is implemented with PyTorch and fairseq.

日本語訳:
Museformer は PyTorch と fairseq により実装されている。

解説:
要点:
fairseq を使っているので、著者たちは既存の sequence modeling 基盤の上に Museformer を載せたと分かる。

論文全体での役割:
実装基盤を示し、提案法が既存の Transformer 系実装と接続可能であることを示している。

具体例・直感:
一から全部を作ったというより、既存ライブラリの上に新しい attention を入れている。

^sec04-experiment-settings-09

#### 第10文
sentence_id: sec04-experiment-settings-10

> For the efficient computation of FC-Attention, we write CUDA kernels to construct the attention layouts for each sample, and then transfer the layouts into a blocksparse form and compute with SparTA [41].

日本語訳:
FC-Attention を効率的に計算するために、我々は各サンプルごとの attention layout を構築する CUDA kernel を実装し、その layout を block-sparse 形式へ変換して SparTA [41] で計算する。

解説:
要点:
ここはかなり重要である。Museformer の attention は sample ごとに bar 分割が違うので、普通の固定窓 sparse attention より実装が難しい。著者はそのために専用 CUDA と blocksparse 実装まで作っている。

論文全体での役割:
Museformer の貢献がアイデアだけでなく、実際に動く高速実装も含むことを示している。

具体例・直感:
「理屈はよいが遅くて使えない」ではなく、実運用まで持っていくための工夫である。

^sec04-experiment-settings-10

#### Model and Training Configurations

#### 第11文
sentence_id: sec04-experiment-settings-11

> The core parameters of Museformer include layer number = 4, hidden size = 512, number of attention heads = 8, and FFN hidden size = 2,048.

日本語訳:
Museformer の主要パラメータは、層数 4、隠れ次元 512、attention head 数 8、FFN 隠れ次元 2,048 である。

解説:
要点:
モデルは巨大ではなく、むしろ比較的コンパクトである。attention 設計の改善だけでどこまでいけるかを見ているとも言える。

論文全体での役割:
モデルサイズの公平性を保ちながら、アーキテクチャの差を比較したい意図を支えている。

具体例・直感:
「大きいから勝った」のではなく、「設計が効いた」と言いやすい構成である。

^sec04-experiment-settings-11

#### 第12文
sentence_id: sec04-experiment-settings-12

> During training, the batch size is set to 4 songs.

日本語訳:
学習時の batch size は 4 曲に設定される。

解説:
要点:
曲単位で batch を組み、しかもかなり小さい batch で学習している点からも、系列長が長くて重いことが分かる。

論文全体での役割:
長系列生成の計算負荷の大きさを、実際の訓練設定からも示している。

具体例・直感:
通常の短い系列タスクより、かなりメモリに厳しい設定である。

^sec04-experiment-settings-12

#### 第13文
sentence_id: sec04-experiment-settings-13

> Following [39], we use the Adam optimizer with β1 = 0.9, β2 = 0.98 and ε = 10^-9, and the learning rate is warmed up over the first 16,000 steps linearly to a peak value of 5 × 10^-4, and then decreases based on the inverse square root of the steps.

日本語訳:
[39] に従い、Adam optimizer を β1 = 0.9, β2 = 0.98, ε = 10^-9 で用い、学習率は最初の 16,000 step で線形に 5 × 10^-4 まで warm-up し、その後 inverse square root に基づいて減衰させる。

解説:
要点:
かなり Transformer 標準に近い最適化設定であり、optimizer tricks で勝っているのではなく、アーキテクチャ差を見せたいという姿勢が分かる。

論文全体での役割:
比較の公平性を補強し、性能差の主因がモデル設計にあると読みやすくしている。

具体例・直感:
元祖 Transformer に近い定番設定をそのまま使っている。

^sec04-experiment-settings-13

#### 第14文
sentence_id: sec04-experiment-settings-14

> The L2 weight decay is set to 0.01.

日本語訳:
L2 weight decay は 0.01 に設定される。

解説:
要点:
これもごく標準的な正則化設定である。

論文全体での役割:
特別な学習技巧ではなく、標準的条件で勝っていることを補う。

具体例・直感:
過学習を防ぐための普通の設定である。

^sec04-experiment-settings-14

#### 第15文
sentence_id: sec04-experiment-settings-15

> During inference, we use top-k sampling with k = 8.

日本語訳:
推論時には top-k sampling with k = 8 を用いる。

解説:
要点:
greedy decoding ではなく sampling にすることで生成多様性を多少残している。一方で k = 8 は極端に大きくないので、出力が暴れすぎない設定でもある。

論文全体での役割:
生成品質評価のときに、現実的な decoding 条件を示している。

具体例・直感:
少しランダムさを残しつつ、候補を絞って無茶な音列を出しにくくしている。

^sec04-experiment-settings-15

#### 第16文
sentence_id: sec04-experiment-settings-16

> Generation continues until the end-of-sentence token is generated or it reaches the maximum length of 20,480.

日本語訳:
生成は end-of-sentence token が出るか、最大長 20,480 に達するまで続ける。

解説:
要点:
最大長 20k 超まで生成させているので、著者は本当にフルソング長を狙っている。

論文全体での役割:
この論文が短い continuation ではなく、長い曲全体の生成を対象にしていることを明確にしている。

具体例・直感:
途中で早めに切る実験ではなく、曲として完結するところまで伸ばそうとしている。

^sec04-experiment-settings-16

#### Compared Models

#### 第17文
sentence_id: sec04-experiment-settings-17

> We compare Museformer with 4 representative Transformer-based models, most of which have been adopted in music generation:

日本語訳:
我々は Museformer を、音楽生成でも採用されてきた4つの代表的な Transformer 系モデルと比較する。

解説:
要点:
比較対象の選び方はかなり妥当である。full attention、recurrent、sparse window、linear attention と、長系列 Transformer の代表的方向を一通り押さえている。

論文全体での役割:
Museformer の位置づけを、既存 long-sequence Transformer の主要系譜に対して示している。

具体例・直感:
一種類のベースラインだけでなく、主要な流儀全部と比べている。

^sec04-experiment-settings-17

#### 第18文
sentence_id: sec04-experiment-settings-18

> Music Transformer [3]: a vanilla Transformer with a memory-efficient ‘skewing’ relative position embedding implementation.

日本語訳:
Music Transformer [3]：メモリ効率のよい “skewing” 型 relative position embedding を備えた vanilla Transformer。

解説:
要点:
これは音楽生成の古典的強ベースラインである。ただし full attention 系なので、長系列そのものには弱い。

論文全体での役割:
音楽生成で実績のある Transformer ベースラインを入れることで、比較の説得力を高めている。

具体例・直感:
「音楽 Transformer の王道」との比較である。

^sec04-experiment-settings-18

#### 第19文
sentence_id: sec04-experiment-settings-19

> Transformer-XL [13]: a recurrent Transformer that encodes the sequence chunk by chunk and uses the gradient-stopped representations of previous chunks as the memory.

日本語訳:
Transformer-XL [13]：系列を chunk ごとに符号化し、過去 chunk の gradient-stopped な表現を memory として使う recurrent Transformer。

解説:
要点:
これは「過去をメモリとして引き継ぐ」型の代表例である。長さ対応には強いが、Museformer の立場では近傍・直近中心で、音楽の遠距離構造には十分でないと見なされる。

論文全体での役割:
recurrent 系 long-sequence Transformer との比較軸を提供している。

具体例・直感:
全部を一度に見る代わりに、過去チャンクの要約を持ち回る方式である。

^sec04-experiment-settings-19

#### 第20文
sentence_id: sec04-experiment-settings-20

> Longformer [14]: a model with a sliding window sparse attention.

日本語訳:
Longformer [14]：sliding window の sparse attention をもつモデル。

解説:
要点:
固定局所窓を見るタイプであり、長系列には強いが、遠距離の structure-related bar を明示的には拾いにくい。

論文全体での役割:
sparse window 系 long-sequence Transformer との比較対象になっている。

具体例・直感:
近くは細かく見えるが、遠い bar を狙って見に行く設計ではない。

^sec04-experiment-settings-20

#### 第21文
sentence_id: sec04-experiment-settings-21

> Linear Transformer [15]: a model that uses a kernel-based attention of linear complexity.

日本語訳:
Linear Transformer [15]：線形計算量の kernel-based attention を用いるモデル。

解説:
要点:
全体を見られるが attention を近似するタイプであり、「全体を見られるだけでは構造をうまく捉えられない」という主張の重要な比較相手である。

論文全体での役割:
Museformer の「全体カバー」と「精密な相関」の違いを検証する基準になっている。

具体例・直感:
遠くまで届くが、細かな対応関係はぼやけやすい相手である。

^sec04-experiment-settings-21

#### 第22文
sentence_id: sec04-experiment-settings-22

> All the compared models are set with comparable hyper-parameters as Museformer.

日本語訳:
すべての比較モデルは Museformer と比較可能なハイパーパラメータで設定される。

解説:
要点:
単純に model size の差で勝っているわけではない、という公平性の主張である。

論文全体での役割:
比較の妥当性を保証し、性能差の解釈をしやすくしている。

具体例・直感:
大きなモデルと小さなモデルを比べた不公平な実験ではない。

^sec04-experiment-settings-22

#### 第23文
sentence_id: sec04-experiment-settings-23

> For Music Transformer that uses the full attention and thus cannot model long sequences at once due to memory limit, we chunk each song into multiple samples during training, and apply the model to generate long sequences during validation and inference to test its generalization on long music sequences.

日本語訳:
full attention を用いる Music Transformer はメモリ制約のため長系列を一度に扱えないので、学習時には各曲を複数サンプルに分割し、validation と inference では長い系列を生成させて、長系列に対する一般化能力を評価する。

解説:
要点:
著者は、短い断片で学習したモデルが長い曲に一般化できるかを見ている。結果的に後の Table 1 では、この generalization が崩れることを示す。

論文全体での役割:
full attention 系ベースラインを、メモリ制約の中で比較可能な形に調整している。

具体例・直感:
学習時は短く切り、評価時は長く伸ばすことで、「長い曲にどこまで耐えるか」を試している。

^sec04-experiment-settings-23

#### Objective Evaluation

#### 第24文
sentence_id: sec04-experiment-settings-24

> We use the following objective metrics to evaluate the models:

日本語訳:
我々はモデル評価のために次の客観指標を用いる。

解説:
要点:
ここから自動評価である。単なる PPL だけではなく、構造らしさを見る SE も入れている点が重要である。

論文全体での役割:
局所予測性能と構造 realism の両面で比較する評価設計を導入している。

具体例・直感:
「次 token を当てる力」と「曲構造らしさ」の二本立てで見る。

^sec04-experiment-settings-24

#### 第25文
sentence_id: sec04-experiment-settings-25

> Perplexity (PPL): a common metric to measure whether a generative model can correctly predict future tokens.

日本語訳:
Perplexity（PPL）：生成モデルが将来トークンを正しく予測できるかを測る一般的な指標。

解説:
要点:
PPL は language modeling の標準指標であり、低いほど次 token 予測がうまいことを意味する。

論文全体での役割:
Museformer の token prediction 能力を、一般的な生成モデル尺度で比較するために使われる。

具体例・直感:
次に来る音楽 token をどれだけ当てやすいかの尺度である。

^sec04-experiment-settings-25

#### 第26文
sentence_id: sec04-experiment-settings-26

> The smaller, the better.

日本語訳:
小さいほど良い。

解説:
要点:
PPL は誤差系の指標なので、小さいほど性能が高い。

論文全体での役割:
以後の表の読み方を明示している。

具体例・直感:
失点が少ないほどよい、という理解でよい。

^sec04-experiment-settings-26

#### 第27文
sentence_id: sec04-experiment-settings-27

> To see the models’ performances on different lengths, it is calculated on the first 1,024, 5,120, or 10,240 tokens of each sample.

日本語訳:
異なる長さでのモデル性能を見るため、各サンプルの先頭 1,024、5,120、10,240 トークンで計算する。

解説:
要点:
単一長さではなく、短・中・長の三点で PPL を測ることで、長くなるほど崩れるモデルを検出できる。

論文全体での役割:
長系列に強いという主張を、長さ別の指標で具体化している。

具体例・直感:
短い曲ではよくても、長くなると急に崩れるモデルを見分けられる。

^sec04-experiment-settings-27

#### 第28文
sentence_id: sec04-experiment-settings-28

> Similarity Error (SE): the error between the similarity distribution of training data and generated music, to evaluate the models’ ability to generate music with realistic structures.

日本語訳:
Similarity Error（SE）：訓練データと生成音楽の similarity distribution の差を測る誤差であり、現実的な構造をもつ音楽を生成できる能力を評価する。

解説:
要点:
SE はこの論文の構造評価の中心である。前章で作った bar-interval similarity distribution を使って、生成曲の構造パターンが人間音楽にどれだけ近いかを測っている。

論文全体での役割:
Museformer の「better structures」という主張を、定量的に支える指標である。

具体例・直感:
PPL が局所予測性能なら、SE は構造 realism を見る指標である。

^sec04-experiment-settings-28

#### 第29文
sentence_id: sec04-experiment-settings-29

> It is defined as (SE=\frac{1}{T}\sum_{t=1}^{T} |\hat L_t-L_t|).

日本語訳:
それは
SE = (1 / T) Σ[t=1..T] |L_hat_t - L_t|
と定義される。

解説:
要点:
L_hat_t は生成曲の similarity、L_t は訓練データの similarity であり、bar 間隔ごとの類似度カーブの差の平均絶対誤差を取っている。

論文全体での役割:
構造評価を intuition ではなく明示的な式で定義している。

具体例・直感:
生成曲の反復周期パターンが人間音楽の平均像にどれだけ近いかを見る指標である。

^sec04-experiment-settings-29

#### 第30文
sentence_id: sec04-experiment-settings-30

> where (\hat L_t) and (L_t) are the average similarities (defined in Equation 5) of the generated music and the training data respectively.

日本語訳:
ここで L_hat_t と L_t は、それぞれ生成音楽と訓練データの平均類似度（式(5)で定義）である。

解説:
要点:
前章の similarity distribution が、そのままここで評価指標に再利用されている。

論文全体での役割:
Museformer の設計原理と評価方法が同じ統計的観点でつながっていることを示している。

具体例・直感:
「何小節前が似やすいか」という統計を、そのまま構造評価に使っている。

^sec04-experiment-settings-30

#### 第31文
sentence_id: sec04-experiment-settings-31

> We set (T = 40) in our experiments, and (\hat L_t) is calculated on 100 generated music pieces for each model.

日本語訳:
実験では T = 40 とし、L_hat_t は各モデルにつき 100 曲の生成音楽から計算する。

解説:
要点:
40 小節間隔までの similarity pattern を見ており、しかも 100 曲単位で平均しているので、たまたま1曲うまくいったという話ではない。

論文全体での役割:
SE の統計的安定性をある程度確保していることを示している。

具体例・直感:
かなり長い範囲の構造と、複数サンプル平均の両方を見ている。

^sec04-experiment-settings-31

#### 第32文
sentence_id: sec04-experiment-settings-32

> The smaller the value is, the more similar the structures of the generated music are to human-made music.

日本語訳:
この値が小さいほど、生成音楽の構造は人間が作った音楽により近い。

解説:
要点:
SE は「人間っぽい構造性」を表す proxy である。完全な指標ではないが、この論文ではかなり重要な役割を持つ。

論文全体での役割:
SE の解釈を明示し、結果節での主張につなげている。

具体例・直感:
生成曲の反復構造が、人間音楽の平均的パターンからどれだけずれていないかを見る。

^sec04-experiment-settings-32

#### Subjective Evaluation

#### 第33文
sentence_id: sec04-experiment-settings-33

> The most canonical way to evaluate a music generation model is the human listening test.

日本語訳:
音楽生成モデルを評価する最も典型的な方法は、人間による試聴評価である。

解説:
要点:
音楽は最終的には人が聴くものなので、主観評価が欠かせない。

論文全体での役割:
自動評価だけで終わらず、人間評価を入れる必然性を述べている。

具体例・直感:
数値がよくても、聴いて不自然なら意味がない。

^sec04-experiment-settings-33

#### 第34文
sentence_id: sec04-experiment-settings-34

> We apply each model to randomly generate 100 music pieces, and invite 10 people, where 7 of them have music-related learning experiences, to score these music pieces.

日本語訳:
各モデルにランダムに 100 曲を生成させ、それらを評価するために 10 人を招き、そのうち 7 人は音楽関連の学習経験を持っている。

解説:
要点:
人数は大規模ではないが、音楽経験者が7人含まれている点はよい。完全な素人だけではなく、ある程度構造や音楽性を判断できる人が主観評価に入っている。

論文全体での役割:
主観評価の信頼性をある程度支える条件を示している。

具体例・直感:
「聞けば分かる」で済ませず、少なくとも音楽経験のある評価者を含めている。

^sec04-experiment-settings-34

#### 第35文
sentence_id: sec04-experiment-settings-35

> Specifically, for each participant, we randomly construct 5 groups, where each group contains 5 music pieces that are generated by Museformer and the 4 compared models, respectively.

日本語訳:
具体的には、各参加者についてランダムに 5 グループを構成し、各グループには Museformer と 4 つの比較モデルがそれぞれ生成した 5 曲が含まれる。

解説:
要点:
これは model-to-model の比較をしやすくする設計であり、各グループ内で 5 モデルの出力を並べて相対比較できる。

論文全体での役割:
主観評価を単なる単独採点ではなく、比較可能な形で実施していることを示す。

具体例・直感:
同じグループの中で「どれが一番よいか」を感じ取りやすい設計である。

^sec04-experiment-settings-35

#### 第36文
sentence_id: sec04-experiment-settings-36

> Participants are asked to score these music pieces from 1 (lowest) to 10 (highest) over the following subjective metrics:

日本語訳:
参加者は、以下の主観指標について、これらの音楽に 1 点（最低）から 10 点（最高）で採点するよう求められる。

解説:
要点:
ここから評価軸の定義に入る。音楽性だけでなく、短期構造と長期構造を分けて聞いている点がこの論文らしい。

論文全体での役割:
Museformer の強みを、構造関連の評価軸で直接確かめる枠組みを提示している。

具体例・直感:
「なんとなく良いか」だけでなく、「局所構造」と「長期構造」を分けて聴かせている。

^sec04-experiment-settings-36

#### 第37文
sentence_id: sec04-experiment-settings-37

> Musicality: whether it is pleasant and interesting, and real enough just like human-made music.

日本語訳:
Musicality：心地よく興味深いか、そして人間が作った音楽のように十分自然か。

解説:
要点:
これは総合的な音楽らしさを見る軸である。

論文全体での役割:
構造以外も含めた全体的な品質を測る主観指標になっている。

具体例・直感:
単に構造があるだけでなく、聴いて楽しめるかを見る。

^sec04-experiment-settings-37

#### 第38文
sentence_id: sec04-experiment-settings-38

> Short-term structure: whether it shows good structures in neighboring content, such as good repetitions and reasonable development.

日本語訳:
Short-term structure：近接した内容の中で、よい反復や妥当な展開など、よい構造を示しているか。

解説:
要点:
局所的なまとまりやフレーズレベルの反復を見る軸である。

論文全体での役割:
Museformer が長期だけでなく短期構造も保てているかを評価する。

具体例・直感:
隣り合う数小節のつながりや反復の自然さを見る。

^sec04-experiment-settings-38

#### 第39文
sentence_id: sec04-experiment-settings-39

> Long-term structure: whether it shows good structures in long distances, such as song-level repetitions and long-distance connections.

日本語訳:
Long-term structure：曲レベルの反復や長距離のつながりなど、遠い範囲にわたるよい構造を示しているか。

解説:
要点:
ここが Museformer の本命である。長距離反復や再現構造が人間に聞いても感じられるかを問うている。

論文全体での役割:
Museformer の中心仮説を、人間評価で直接検証する軸である。

具体例・直感:
8 小節先や 16 小節先とのつながりが、聴いて分かるかを見る。

^sec04-experiment-settings-39

#### 第40文
sentence_id: sec04-experiment-settings-40

> Overall: an overall score.

日本語訳:
Overall：総合点。

解説:
要点:
最終印象の評価である。

論文全体での役割:
個別軸をまたいだ全体評価として使われる。

具体例・直感:
聴き終わったあとに「結局これが一番よい」と思えるかを見る。

^sec04-experiment-settings-40

#### 第41文
sentence_id: sec04-experiment-settings-41

> We also calculate preference score based on this overall score, which is defined as the ratio of winning times (obtaining the highest overall score within a group).

日本語訳:
さらに、この overall score に基づく preference score も計算する。これは各グループ内で最高の overall score を取った回数の比率として定義される。

解説:
要点:
平均点だけでなく、「グループ比較で何回勝ったか」も見ている。これは単純平均とは少し違う、相対的な強さを測る指標である。

論文全体での役割:
主観評価を、点数平均と勝率の両面から見られるようにしている。

具体例・直感:
「平均点は高いが一位にならない」モデルと、「よく勝つ」モデルを区別できる。

^sec04-experiment-settings-41

### 4.2 Comparison with Previous Models

#### 第1文
sentence_id: sec04-comparison-with-previous-models-01

> Table 1 shows the results of the objective evaluation.

日本語訳:
Table 1 は客観評価の結果を示している。

解説:
要点:
Table 1 は p.8 にあり、PPL と SE が載っている。数字を見ると、Museformer は PPL(10240) = 1.35、SE = 0.95 で最良である。

論文全体での役割:
Museformer の定量的優位を示す中心表への導入になっている。

具体例・直感:
まず自動評価で、Museformer が一番よいことを見せる段階である。

^sec04-comparison-with-previous-models-01

#### 第2文
sentence_id: sec04-comparison-with-previous-models-02

> As we can see: 1) Music Transformer achieves a comparable PPL as other models on short music sequences (1,024 tokens) but undergoes a severe deterioration on longer sequences, which implies that a model trained on short music sequences cannot well generalize to long music sequences.

日本語訳:
見てわかるように、1）Music Transformer は短い音楽系列（1,024 トークン）では他モデルと同程度の PPL を達成するが、より長い系列では大きく悪化しており、これは短い音楽系列で学習されたモデルが長い音楽系列へはうまく一般化できないことを示唆する。

解説:
要点:
実際、Music Transformer は 1,024 では 1.66 だが、10,240 では 2.55 まで悪化している。著者はこれを short training から long generation への一般化失敗と解釈している。

論文全体での役割:
full attention 系をそのまま音楽長系列へ使うことの限界を、実験的に示している。

具体例・直感:
短い文章で練習した人が、急に長編小説を書くと破綻するのに近い。

^sec04-comparison-with-previous-models-02

#### 第3文
sentence_id: sec04-comparison-with-previous-models-03

> Accordingly, an appropriate long-sequence Transformer model is needed for modeling the long music sequences.

日本語訳:
したがって、長い音楽系列をモデリングするには、適切な長系列 Transformer が必要である。

解説:
要点:
これは上の結果からの自然な結論である。

論文全体での役割:
Museformer のような long-sequence 専用設計が必要だという主張を補強している。

具体例・直感:
短距離用の設計をそのまま長距離へ流用しても足りない。

^sec04-comparison-with-previous-models-03

#### 第4文
sentence_id: sec04-comparison-with-previous-models-04

> 2) Although the receptive field of Linear Transformer can cover the whole sequence, its PPLs show no superiority compared to other models, which may be because the kernel-based attention cannot accurately capture the complex correlations of music.

日本語訳:
2）Linear Transformer は受容野が系列全体をカバーできるにもかかわらず、PPL は他モデルより優れておらず、これは kernel-based attention が音楽の複雑な相関を正確に捉えられないためかもしれない。

解説:
要点:
ここが重要である。全体を見られることと、構造をうまく捉えられることは別だという著者の主張が、実験でも支持されている。

論文全体での役割:
Museformer の「広く見るだけでは足りず、重要な部分を精密に見る必要がある」という立場を裏づける。

具体例・直感:
遠くまで見渡せても、対応する相手を粗くしか見られないと反復構造は作りにくい。

^sec04-comparison-with-previous-models-04

#### 第5文
sentence_id: sec04-comparison-with-previous-models-05

> 3) The proposed Museformer can consistently achieve the best PPLs on various sequence lengths, especially on a larger length, which demonstrates the effectiveness of Museformer on the music generation task.

日本語訳:
3）提案する Museformer は、さまざまな系列長で一貫して最良の PPL を達成し、とくに長い系列で顕著であり、これは音楽生成タスクにおける Museformer の有効性を示している。

解説:
要点:
長いほど Museformer の優位が見えやすいので、提案法がまさに長系列問題に効いていると著者は読んでいる。

論文全体での役割:
Museformer の基本性能を、長さ別 PPL の観点から示している。

具体例・直感:
曲が長くなるほど、Museformer の設計の差が表に出る。

^sec04-comparison-with-previous-models-05

#### 第6文
sentence_id: sec04-comparison-with-previous-models-06

> 4) The results on SE demonstrate that the music generated by Museformer has structures that are most similar to the human-made music.

日本語訳:
4）SE の結果は、Museformer が生成する音楽の構造が人間の作った音楽に最も近いことを示している。

解説:
要点:
SE の最小値 0.95 が、この論文の構造面での主張を支えている。Museformer は単に token prediction がうまいだけでなく、bar similarity pattern も人間音楽に近いとされる。

論文全体での役割:
Museformer の「better structures」という主張の定量的根拠になっている。

具体例・直感:
構造の周期パターンが、人間曲の平均像に一番近いモデルである。

^sec04-comparison-with-previous-models-06

#### 第7文
sentence_id: sec04-comparison-with-previous-models-07

> We provide the similarity distribution for each model and more discussion in Appendix C.

日本語訳:
各モデルの similarity distribution と、より詳しい議論は Appendix C に示す。

解説:
要点:
SE の一数値だけでなく、後でカーブ形状そのものも確認できる。

論文全体での役割:
構造評価の解釈を、付録でさらに補強している。

具体例・直感:
誤差の総量だけでなく、どの間隔で似方がずれているかも見られる。

^sec04-comparison-with-previous-models-07

#### 第8文
sentence_id: sec04-comparison-with-previous-models-08

> Furthermore, we present the results of the subjective evaluation in Table 2, which show that Museformer achieves the best performance.

日本語訳:
さらに、Table 2 に主観評価結果を示しており、それは Museformer が最良の性能を達成したことを示している。

解説:
要点:
Table 2 でも Museformer が最上位であり、Musicality 6.88、Short-term structure 7.86、Long-term structure 6.72、Overall 7.12、Preference 0.46 と、すべて最高である。

論文全体での役割:
自動評価だけでなく、人間が聴いても Museformer がよいと感じられることを示している。

具体例・直感:
数字だけでなく、耳で聴いた印象でも勝っている。

^sec04-comparison-with-previous-models-08

#### 第9文
sentence_id: sec04-comparison-with-previous-models-09

> Specifically, 1) Museformer gets the highest scores on all the metrics.

日本語訳:
具体的には、1）Museformer はすべての指標で最高得点を得ている。

解説:
要点:
単に long-term structure だけでなく、musicality や overall でも勝っている点が重要である。

論文全体での役割:
Museformer の利点が、構造だけに偏らない総合的なものだと示している。

具体例・直感:
「構造はよいが音楽的ではない」というタイプではない。

^sec04-comparison-with-previous-models-09

#### 第10文
sentence_id: sec04-comparison-with-previous-models-10

> 2) On the structure-related metrics, especially the long-term structure, Museformer exceeds other models by a large gap, indicating that the proposed FC-Attention can empower the model to capture the correlations in distant bars.

日本語訳:
2）構造関連指標、とくに long-term structure において、Museformer は他モデルを大きく上回っており、これは提案する FC-Attention が遠く離れた小節間の相関を捉える力をモデルに与えていることを示している。

解説:
要点:
これが論文のいちばん大事な主張である。LT structure は Museformer 6.72 に対し、Transformer-XL 6.26、Longformer 6.18、Linear Transformer 5.78、Music Transformer 5.30 なので、差がかなりある。

論文全体での役割:
Museformer のコア設計である FC-Attention が、人間知覚される長距離構造改善につながったと主張する根拠になっている。

具体例・直感:
人間が聴いても、「この曲は前半と後半がちゃんとつながっている」と感じやすい。

^sec04-comparison-with-previous-models-10

#### 第11文
sentence_id: sec04-comparison-with-previous-models-11

> We further do pairwise comparisons over the subjective evaluation results.

日本語訳:
さらに我々は、主観評価結果について pairwise comparison も行う。

解説:
要点:
平均点だけでなく、対比較まで行っている。

論文全体での役割:
主観評価の結論を、より強い比較形式で補強している。

具体例・直感:
「平均すると高い」だけでなく、「直接比べても勝つ」を見ている。

^sec04-comparison-with-previous-models-11

#### 第12文
sentence_id: sec04-comparison-with-previous-models-12

> Table 3 shows the number of wins/ties/losses based on the overall scores, as well as the p-values of the Wilcoxon signed rank test.

日本語訳:
Table 3 は、overall score に基づく勝ち・引き分け・負けの数と、Wilcoxon signed rank test の p 値を示している。

解説:
要点:
Table 3 は統計的有意性の確認である。単なる印象差ではなく、nonparametric test で差を検定している。

論文全体での役割:
主観評価の差が偶然でないことを示すための統計的裏づけになっている。

具体例・直感:
「なんとなく良かった」ではなく、「有意に良かった」と言うための表である。

^sec04-comparison-with-previous-models-12

#### 第13文
sentence_id: sec04-comparison-with-previous-models-13

> Museformer obtains more wins than the compared models, and the p-values indicate that Museformer achieves statistically significant improvements (p < 0.05).

日本語訳:
Museformer は比較モデルより多くの勝ちを獲得しており、p 値は Museformer の改善が統計的に有意であることを示している（p < 0.05）。

解説:
要点:
実際、Music Transformer に対して 33 wins / 10 losses、Transformer-XL に対して 25 / 11、Longformer に対して 28 / 14、Linear Transformer に対して 29 / 14 で、p 値も全部 0.05 未満である。

論文全体での役割:
Museformer が人間評価でも有意に勝つという結論を確定させている。

具体例・直感:
聴き比べでも統計的に「Museformer のほうがよい」と言える。

^sec04-comparison-with-previous-models-13

### 4.3 Ablation Study

#### 第1文
sentence_id: sec04-ablation-study-01

> We verify the effectiveness of the Museformer components as follows:

日本語訳:
我々は Museformer の各構成要素の有効性を次のように検証する。

解説:
要点:
ここは重要である。単に最終モデルが勝っただけでなく、「何が効いているのか」を分解して見る。

論文全体での役割:
Museformer の成功要因を、構成要素単位で切り分ける節の導入である。

具体例・直感:
完成品がよいだけでなく、部品ごとの寄与を確かめる段階である。

^sec04-ablation-study-01

#### 第2文
sentence_id: sec04-ablation-study-02

> 1) To see the effectiveness of the coarse-grained attention, we compare Museformer with the setting w/o coarse-grained, where each music token attends to the music tokens in the structure-related bars and its previous ones in the current bars, and no summary token of any bar.

日本語訳:
1）coarse-grained attention の有効性を見るため、Museformer を w/o coarse-grained 設定と比較する。そこでは各 music token は structure-related bars のトークンと current bar 内の過去トークンには attention するが、どの小節の summary token も使わない。

解説:
要点:
つまり「重要 bar は生で見るが、その他 bar の要約情報は消す」設定である。これで coarse-grained 側の寄与を見ている。

論文全体での役割:
summary token を通じた coarse-grained 情報保持が本当に必要かを検証している。

具体例・直感:
重要な bar 以外は、完全に無視してよいのかを試している。

^sec04-ablation-study-02

#### 第3文
sentence_id: sec04-ablation-study-03

> 2) To see the effectiveness of the structure-related bar selection for the fine-grained attention, we compare Museformer with the setting w/o bar selection, where we use the most recent 8 bars for the fine-grained attention instead of the structure-related bars selected via the similarity statistics.

日本語訳:
2）fine-grained attention における structure-related bar selection の有効性を見るため、Museformer を w/o bar selection 設定と比較する。そこでは similarity statistics で選んだ bar の代わりに、直近 8 bars を fine-grained attention に用いる。

解説:
要点:
これは非常に大事な ablation である。「音楽統計に基づく bar selection」が本当に効いているのか、それとも単に直近 8 小節を見れば十分なのかを比べている。

論文全体での役割:
Museformer の音楽特化 inductive bias が、実際に効いているかを直接検証している。

具体例・直感:
「近い bar を見るだけ」でよいのか、「統計で選んだ bar を見る」ことに意味があるのかを見ている。

^sec04-ablation-study-03

#### 第4文
sentence_id: sec04-ablation-study-04

> From the results presented in the bottom block of Table 1, we can observe that:

日本語訳:
Table 1 の下段の結果から、次のことが観察できる。

解説:
要点:
Table 1 の下段に ablation の数値があり、w/o coarse-grained は PPL(10240) = 1.38, SE = 1.08、w/o bar selection は 1.39, SE = 6.39 である。Museformer 本体は 1.35, 0.95 なので、両方とも悪化する。

論文全体での役割:
後続の解釈の基礎となる ablation 結果をまとめて示している。

具体例・直感:
部品を一つ外すたびに、性能が落ちている。

^sec04-ablation-study-04

#### 第5文
sentence_id: sec04-ablation-study-05

> 1) Museformer consistently achieves better performances on both PPLs and SE compared to the two ablation settings, which demonstrates the effectiveness of the coarse-grained attention and the structure-related bar selection.

日本語訳:
1）Museformer は 2 つの ablation 設定に比べて、PPL と SE の両方で一貫して良い性能を達成しており、これは coarse-grained attention と structure-related bar selection の有効性を示している。

解説:
要点:
つまり両方とも必要であり、どちらか片方だけでは最良にならない。

論文全体での役割:
Museformer の二本柱が、両方とも寄与していることを確認している。

具体例・直感:
細かく見る仕組みと、粗く残す仕組みの両方が必要である。

^sec04-ablation-study-05

#### 第6文
sentence_id: sec04-ablation-study-06

> 2) The coarse-grained attention preserves the necessary information of the bars other than the structured-related bars and can consistently help decrease the PPLs.

日本語訳:
2）coarse-grained attention は structure-related bars 以外の小節の必要情報を保持しており、PPL を一貫して下げるのに役立つ。

解説:
要点:
著者は「other bars を summary で残す」ことが予測性能に効くと解釈している。つまり other bars は完全に捨ててよいわけではない。

論文全体での役割:
Museformer が単なる hard pruning ではないことを、ablation の側から支持している。

具体例・直感:
重要ではない bar も、背景情報としては残しておいたほうがよい。

^sec04-ablation-study-06

#### 第7文
sentence_id: sec04-ablation-study-07

> 3) The contribution of the structure-related bar selection increases as the sequences get longer.

日本語訳:
3）structure-related bar selection の寄与は、系列が長くなるほど大きくなる。

解説:
要点:
これは Museformer の思想に合っている。曲が長くなるほど、遠距離構造を拾う設計の価値が上がる。

論文全体での役割:
Museformer の強みが、まさに長系列で顕在化することを示している。

具体例・直感:
曲が短いと差は小さいが、長くなると bar selection の意味が大きくなる。

^sec04-ablation-study-07

#### 第8文
sentence_id: sec04-ablation-study-08

> This is reasonable because that in a longer music sequence, there tends to be more bars and more long-term structures, and the fine-grained attention can directly capture the correlations in the distant structure-related bars, which helps make more accurate predictions.

日本語訳:
これはもっともである。なぜなら、より長い音楽系列では小節数も長期構造も増える傾向があり、fine-grained attention が遠くの structure-related bars の相関を直接捉えられることで、より正確な予測に役立つからである。

解説:
要点:
「長い曲ほど Museformer らしさが効く」という説明である。

論文全体での役割:
長系列での優位性を、設計原理と結びつけて解釈している。

具体例・直感:
長い曲ほど、4 小節前や 16 小節前を見る価値が増える。

^sec04-ablation-study-08

#### 第9文
sentence_id: sec04-ablation-study-09

> 4) Embodied on SE, the bar selection is contributory to the structures of generated music.

日本語訳:
4）SE に現れているように、bar selection は生成音楽の構造に寄与している。

解説:
要点:
特に w/o bar selection の SE が 6.39 と大きく悪化しているので、統計に基づく bar selection は構造再現にかなり重要だと分かる。

論文全体での役割:
Museformer の音楽的帰納バイアスが、構造生成に効いていると示している。

具体例・直感:
「直近 8 bar で代用」では、人間音楽らしい反復周期を保ちにくい。

^sec04-ablation-study-09

#### 第10文
sentence_id: sec04-ablation-study-10

> Please refer to Appendix C for more details.

日本語訳:
詳細は Appendix C を参照されたい。

解説:
要点:
SE のカーブ形状まで見ると、さらに理解が深まるという案内である。

論文全体での役割:
ablation の定性的解釈を、付録資料に接続している。

具体例・直感:
要約値だけでは見えない差を、付録で確認できる。

^sec04-ablation-study-10

#### 第11文
sentence_id: sec04-ablation-study-11

> In addition to the above two settings, we have also tried disabling the fine-grained attention for previous bars, where a music token only directly attends to its previous tokens within its bar and attends to all the previous bars via the summary tokens.

日本語訳:
上の二つの設定に加えて、我々は previous bars に対する fine-grained attention を無効にする設定も試している。そこでは music token は自分の bar 内の過去トークンにだけ直接 attention し、過去 bars 全体へは summary token 経由でのみ attention する。

解説:
要点:
つまり「全部 summary だけで見ればいいのでは」という極端な variant も試している。これは Museformer の設計の本質を確かめるよい追加実験である。

論文全体での役割:
fine-grained access 自体の必要性を、補助的に検証している。

具体例・直感:
過去 bar を全部要約だけで済ませたらどうなるかを見ている。

^sec04-ablation-study-11

#### 第12文
sentence_id: sec04-ablation-study-12

> The result indicates that only summarized information and no precise token-level information for the previous bars is insufficient for the model to generate coherent music.

日本語訳:
その結果は、過去 bars に対して要約情報だけで、精密な token-level 情報がないのでは、モデルが一貫した音楽を生成するには不十分であることを示している。

解説:
要点:
これは非常に重要な結論である。Museformer は「全部要約でいい」とは言っておらず、important bars には token-level direct access が必要だということをこの実験が支えている。

論文全体での役割:
Museformer の fine-grained / coarse-grained 併用設計の必要性を、はっきり補強している。

具体例・直感:
あらすじだけ読んで曲を続けるのでは足りず、重要場面は本文を読む必要がある。

^sec04-ablation-study-12

### 4.4 Complexity Analysis

#### 第1文
sentence_id: sec04-complexity-analysis-01

> Suppose the sequence length is n, the average bar number is b, the average bar length is m, and the number of selected structure-related bars is k.

日本語訳:
系列長を n、平均小節数を b、平均小節長を m、選択された structure-related bars の数を k とする。

解説:
要点:
ここから理論計算量の議論に入るための記号定義である。

論文全体での役割:
Museformer の効率性主張を数式で整理する準備になっている。

具体例・直感:
曲全体の長さ、小節数、小節の太さ、重要 bar の本数を変数として置いている。

^sec04-complexity-analysis-01

#### 第2文
sentence_id: sec04-complexity-analysis-02

> For FC-Attention, the time complexity of the summarization step is O(n), and that of the aggregation step is O((km + b)n), so the overall complexity is O((km + b)n) = O((km + n/m)n).

日本語訳:
FC-Attention では、summarization step の時間計算量は O(n)、aggregation step の計算量は O((km + b)n) であり、したがって全体の計算量は O((km + b)n) = O((km + n/m)n) となる。

解説:
要点:
full attention の O(n^2) と比べると、かなり軽い。重要なのは、全トークンを全トークンに当てるのではなく、k 本の structure-related bars に含まれるトークン数 km と、各小節 summary の数 b だけを主に見るので、実効コストが大幅に下がることである。

論文全体での役割:
Museformer の効率性を理論式の形で示している。

具体例・直感:
全文同士を照合する代わりに、「重要な本文」と「各章の要約」だけを見るので軽い。

^sec04-complexity-analysis-02

#### 第3文
sentence_id: sec04-complexity-analysis-03

> Although the complexity is still proportional to the square of n, the typically large divider m (mostly exceeds 100) greatly reduces the complexity.

日本語訳:
計算量はなお n^2 に比例する成分を持つが、通常かなり大きい割り算項 m（多くの場合 100 超）が複雑さを大きく下げる。

解説:
要点:
理論上は完全線形ではないが、bar length m が大きいため、full attention よりずっと軽いという説明である。

論文全体での役割:
Museformer の複雑度を、過大にも過小にも言わず、現実的に位置づけている。

具体例・直感:
完全線形ではないが、かなり大きな定数で割られた二次計算のようなイメージである。

^sec04-complexity-analysis-03

#### 第4文
sentence_id: sec04-complexity-analysis-04

> Thus, the specific complexity is between linear and quadratic.

日本語訳:
したがって、具体的な複雑さは線形と二次の中間にある。

解説:
要点:
著者はここで、過度に「完全線形だ」とは言っていない。かなり誠実な書き方である。

論文全体での役割:
Museformer の理論的位置づけを、簡潔にまとめている。

具体例・直感:
普通の Transformer ほど重くはないが、完全に線形というわけでもない。

^sec04-complexity-analysis-04

#### 第5文
sentence_id: sec04-complexity-analysis-05

> Note that the computation of FC-Attention depends on the input content, i.e., the number of bars and the number of tokens in each individual bar, the complexity cannot be precisely formulated, and the efficiency in real applications is more noteworthy.

日本語訳:
FC-Attention の計算は入力内容、すなわち小節数や各小節のトークン数に依存するので、複雑度は厳密には定式化しにくく、実際の応用での効率の方がより重要である。

解説:
要点:
そのため著者は、理論式だけでなく実測も示す。

論文全体での役割:
理論解析だけでは不十分で、実アプリケーションでの効率評価が必要だと位置づけている。

具体例・直感:
曲ごとに bar 数も bar 内 token 数も違うので、実測のほうが本質的である。

^sec04-complexity-analysis-05

#### 第6文
sentence_id: sec04-complexity-analysis-06

> To see the efficiency of FC-Attention in real applications, we train Museformer and its full attention counterpart on the validation set, and record their memory consumption and running time.

日本語訳:
FC-Attention の実応用上の効率を見るために、Museformer とその full attention 対応版を validation set 上で学習し、メモリ消費量と実行時間を記録する。

解説:
要点:
つまり同じモデル骨格で、attention だけ変えた比較に近い。

論文全体での役割:
Museformer の効率性を、できるだけ純粋に attention 設計差へ帰せる形で測っている。

具体例・直感:
同じ車体でエンジンだけ替えて燃費を比べるような実験である。

^sec04-complexity-analysis-06

#### 第7文
sentence_id: sec04-complexity-analysis-07

> With batch size = 1, we increase the maximum sequence length until we use up the 32GB memory of an Nvidia V100 GPU, and record the peak memory consumption and the running time for one-epoch training.

日本語訳:
batch size = 1 のもとで、Nvidia V100 GPU の 32GB メモリを使い切るまで最大系列長を増やし、peak memory consumption と 1 epoch 学習あたりの実行時間を記録する。

解説:
要点:
かなり分かりやすいベンチマークであり、「どこまで伸ばせるか」と「そのときどれだけ遅いか」を見ている。

論文全体での役割:
Museformer の実用上のスケーラビリティを、具体的な資源制約のもとで示している。

具体例・直感:
GPU メモリが尽きるまで引き伸ばして、限界性能を測っている。

^sec04-complexity-analysis-07

#### 第8文
sentence_id: sec04-complexity-analysis-08

> Figure 4 shows the results.

日本語訳:
Figure 4 がその結果を示す。

解説:
要点:
Figure 4 は p.10 にあり、左が GPU memory、右が time per iteration である。

論文全体での役割:
理論式のあとに、実測図を参照させる橋渡しになっている。

具体例・直感:
グラフで見ると、Museformer の伸び方の穏やかさが分かる。

^sec04-complexity-analysis-08

#### 第9文
sentence_id: sec04-complexity-analysis-09

> We observe that the memory consumption of Museformer increases at a nearly linear rate with respect to the maximum sequence length, and can process over 3× longer music sequences than its full attention counterpart, making it capable of generating full-song music.

日本語訳:
Museformer のメモリ消費は最大系列長に対してほぼ線形に増加し、full attention 対応版より 3 倍以上長い音楽系列を処理でき、それによってフルソング音楽の生成が可能になることが観察される。

解説:
要点:
ここが効率面のメイン結果である。著者は「3× longer」をかなり強く打ち出しており、full-song generation を可能にする実務上の差だと位置づけている。

論文全体での役割:
Museformer が単に理論上軽いだけでなく、実際により長い曲を扱えることを示している。

具体例・直感:
これで初めて、フルソング長 generation が現実的になる。

^sec04-complexity-analysis-09

#### 第10文
sentence_id: sec04-complexity-analysis-10

> Museformer also achieves faster training time when the maximum sequence length is greater than around 5,000, which is common for music sequences.

日本語訳:
さらに Museformer は、最大系列長が 5,000 を超えるあたり、すなわち音楽系列でよくある長さになると、学習時間もより高速になる。

解説:
要点:
Museformer はメモリだけでなく、長い系列では速度面でも有利になる。音楽では 5k 超は珍しくないので、この利点は実用的である。

論文全体での役割:
Museformer の効率性が、実運用条件でも意味を持つことを示している。

具体例・直感:
音楽のような長い系列では、「軽いだけ」でなく「速い」ことも重要である。

^sec04-complexity-analysis-10

### 4.5 Case Study

#### 第1文
sentence_id: sec04-case-study-01

> Figure 5 shows a snippet of a song generated by Museformer.

日本語訳:
Figure 5 は Museformer が生成した曲の一部を示している。

解説:
要点:
ここは qualitative example であり、数値だけでなく、実際にどういう反復が出ているかを見せている。

論文全体での役割:
定量評価を、具体的な生成例で補足する役割を持っている。

具体例・直感:
スコア上の改善が、譜面上ではどう見えるかを示す場面である。

^sec04-case-study-01

#### 第2文
sentence_id: sec04-case-study-02

> As we can see, on the Strings track, the 13th - 16th bars repeat the 9th - 12th bars with an interval of 4 bars, which is a short-term structure.

日本語訳:
見てわかるように、Strings track では 13–16 小節が 9–12 小節を 4 小節間隔で繰り返しており、これは短期構造である。

解説:
要点:
短い距離の反復が実例として現れている。Figure 5 の上段・下段対応を見ると、Strings の和音パターンが繰り返されている。

論文全体での役割:
Museformer が短期構造も作れていることを可視的に示している。

具体例・直感:
近い小節同士で、まとまりのあるリピートが起きている。

^sec04-case-study-02

#### 第3文
sentence_id: sec04-case-study-03

> The 25th - 32nd bars repeat the 9th - 16th bars with an interval of 16 bars, and there are reasonable variations in the 27th bar compared to the 11th bar, which shows a long-term structure.

日本語訳:
25–32 小節は 9–16 小節を 16 小節間隔で繰り返しており、さらに 27 小節には 11 小節と比べて妥当な変奏があり、これは長期構造を示している。

解説:
要点:
ここが Museformer の狙いどころである。完全コピーではなく reasonable variations を伴う再現になっている点を、著者は「より音楽的だ」と見ている。

論文全体での役割:
Museformer が長距離反復と変奏の両立を目指していることを、具体例で支えている。

具体例・直感:
前半をそのまま貼り直すのではなく、少し変えて戻してくる。

^sec04-case-study-03

#### 第4文
sentence_id: sec04-case-study-04

> This case demonstrates that Museformer can generate music with both short-term and long-term structures, and not only exact repetitions but also some variations.

日本語訳:
この事例は、Museformer が短期構造と長期構造の両方をもつ音楽を生成でき、しかも単なる完全反復だけでなく、いくらかの変奏も生成できることを示している。

解説:
要点:
Museformer は「同じものをコピペするだけ」ではなく、反復と変奏の両立を目指していると著者は言っている。

論文全体での役割:
Museformer の構造生成能力を、定性的な譜例で総括している。

具体例・直感:
音楽らしいのは、反復だけでなく少しの変化もあることだ、という見方である。

^sec04-case-study-04

#### 第5文
sentence_id: sec04-case-study-05

> In addition to the two exhibited tracks, other tracks, such as piano and drum, have more variations on the two similar segments, which creates reasonable development of music.

日本語訳:
図に示された2つのトラックに加えて、piano や drum など他のトラックでは、この2つの類似区間により多くの変奏があり、それが音楽の妥当な発展を生み出している。

解説:
要点:
著者は、Strings と Synth 以外のトラックも含めて「単なる反復ではなく発展がある」と主張している。多楽器曲としての展開も見ているわけである。

論文全体での役割:
Museformer の効果が一つのトラックだけではなく、多楽器全体の文脈で現れていると補っている。

具体例・直感:
メインの繰り返しは保ちつつ、伴奏側では少しずつ変化していく。

^sec04-case-study-05

#### 第6文
sentence_id: sec04-case-study-06

> Please refer to our demo page for more information.

日本語訳:
より詳しくはデモページを参照されたい。

解説:
要点:
論文本文だけでは聴けないので、実際の音をデモページで確認してほしい、という案内である。

論文全体での役割:
読者が定性的な印象を追加確認できる外部情報への導線になっている。

具体例・直感:
最終的な説得力は、実際に聴いてみることでさらに増す。

^sec04-case-study-06

## 全体の流れ

- 実験設定: LMD のような長くて多楽器な MIDI データを、REMI-like token 表現で扱い、Museformer と代表的 long-sequence Transformer を比較可能な条件で評価している。平均 15,042 tokens / song、95 bars / song なので、長系列問題は本物である。
- 客観評価: Museformer は PPL で最良、SE でも最良であり、局所予測性能と構造 realism の両方で優れている。特に SE = 0.95 は、人間音楽の similarity distribution に最も近い構造を示す。
- 主観評価: Musicality、Short-term structure、Long-term structure、Overall、Preference のすべてで Museformer が最上位であり、pairwise 比較でも Wilcoxon 検定で有意に勝っている。とくに long-term structure の差が、この論文の一番大きな売りである。
- アブレーション: coarse-grained attention を消すと悪化し、structure-related bar selection を外すとさらに構造が大きく崩れる。重要 bar を summary だけで見るのも不十分であり、「重要な過去には token-level で直接アクセスしつつ、その他は summary で残す」という設計が本質的だと分かる。
- 効率性: 理論的にも実測でも、Museformer は full attention よりかなり効率的で、3 倍以上長い系列を扱える。これにより、フルソング長生成が実際に可能になる。
- 事例分析: case study では、短距離反復、長距離反復、変奏が共存する生成例を示し、Museformer が単なるコピペではなく、反復と発展を組み合わせた構造を出せると著者は解釈している。
- この節の本質: Section 4 が一番強く言いたいのは、Museformer が「長い系列を処理できる」だけでなく、構造指標と人間評価の両方で long-term structure を改善しているという点である。つまりこの論文は、単なる効率化論文ではなく、効率化が構造生成にも結びついたと見せている。
