---
paper_id: paper-2024-musebarcontrol
section_id: experiments
section_order: 5
title: Experiments
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 86
created: 2026-04-18
updated: 2026-04-18
---

# Experiments

## 精読

### Overview

#### 第1文
sentence_id: sec05-subsection-1-01

> In this section, we assess our method through a case study focused on bar-level chord control.

日本語訳:
この節では、bar-level chord control に焦点を当てたケーススタディを通じて、私たちの手法を評価する。

解説:
要点:
この論文は `bar-level control` 一般を掲げているが、実験ではその代表例として各小節の chord を制御する課題を使っている。

論文全体での役割:
実験が何を対象にしているのかを最初に明確にしている。

具体例・直感:
各小節に chord prompt を与え、その chord に従う音楽を生成できるかを見る設定である。

^sec05-subsection-1-01

#### 第2文
sentence_id: sec05-subsection-1-02

> In other words, the bar-level attribute corresponds to the chord for each bar.

日本語訳:
言い換えると、この実験における bar-level attribute は、各小節の chord に対応する。

解説:
要点:
bar-level attribute といってもいろいろありうるが、この論文では chord を採用している。そのため、以降の controllability 評価は基本的に chord accuracy が中心になる。

論文全体での役割:
bar-level control の具体的な評価対象を限定している。

具体例・直感:
「この小節の属性は何か」という問いに対する答えが、この実験では chord である。

^sec05-subsection-1-02

#### 第3文
sentence_id: sec05-subsection-1-03

> This is useful as in music composition, particularly in pop music, it is customary to first establish a chord progression pattern before composing the music.

日本語訳:
これは有用である。というのも、音楽作曲、とくにポップ音楽では、通常まずコード進行のパターンを定めてから音楽を作っていくからである。

解説:
要点:
chord control を選んだ理由は、ポップスではコード進行が作曲の骨格になりやすいからである。

論文全体での役割:
実験対象として chord control を選ぶ妥当性を示している。

具体例・直感:
`C -> G -> A:m -> F` のような進行を先に決め、その上にメロディや伴奏を載せるのは自然な作曲手順である。

^sec05-subsection-1-03

#### 第4文
sentence_id: sec05-subsection-1-04

> It’s important to note that the objective of our experiment is to evaluate the effectiveness of the proposed methods in enhancing control based on a pre-trained music model.

日本語訳:
重要なのは、この実験の目的が、事前学習済み音楽モデルに基づいて、提案手法が control をどれだけ強化できるかを評価することにある、という点である。

解説:
要点:
著者たちは、最強の chord-conditioned generator を作ることよりも、既存の pre-trained model に新しい bar-level control を後付けしたとき提案法がどれだけ効くかを見ている。

論文全体での役割:
この研究が `pretrained foundation model への後付け制御` の研究であることを再確認している。

具体例・直感:
評価したいのは chord task そのものの極限性能ではなく、PA と CF の原理的有効性である。

^sec05-subsection-1-04

#### 第5文
sentence_id: sec05-subsection-1-05

> We are not aiming to optimize performance specifically for chord-controlled music generation.

日本語訳:
私たちは、chord-controlled music generation 専用に性能を最適化すること自体を目指しているわけではない。

解説:
要点:
この実験の目的は、chord task の最高性能ではなく、提案法が細粒度制御に効くかを検証することにある。

論文全体での役割:
実験の位置づけを限定し、過大な主張を避けている。

具体例・直感:
chord はあくまでケーススタディであり、原理検証のための代表例である。

^sec05-subsection-1-05

### Datasets

#### 第1文
sentence_id: sec05-datasets-01

> In our study, we use the POP909 dataset [22] to train and evaluate the proposed method.

日本語訳:
本研究では、提案手法の学習と評価のために POP909 データセット [22] を用いる。

解説:
要点:
POP909 は symbolic music 研究でよく使われる代表的なデータセットであり、この論文では学習にも評価にも使われている。

論文全体での役割:
実験のデータ基盤を定めている。

具体例・直感:
pop piano の symbolic generation を調べるには自然な選択である。

^sec05-datasets-01

#### 第2文
sentence_id: sec05-datasets-02

> This dataset comprises multiple renditions of the piano arrangements for 909 popular songs, totalling approximately 60 hours of music.

日本語訳:
このデータセットは、909 曲のポピュラー音楽に対する複数のピアノアレンジを含み、合計でおよそ 60 時間の音楽から構成される。

解説:
要点:
規模感としては 909 曲、約 60 時間であり、コード進行やポップス構造を学ぶには十分な大きさと考えられる。

論文全体での役割:
データ量の妥当性を示している。

具体例・直感:
小規模 proof-of-concept ではなく、ある程度本格的な symbolic corpus である。

^sec05-datasets-02

#### 第3文
sentence_id: sec05-datasets-03

> These arrangements are meticulously crafted by professional musicians and are provided in MIDI format.

日本語訳:
これらのアレンジはプロの音楽家によって丁寧に作成されており、MIDI 形式で提供されている。

解説:
要点:
データ品質が高く、しかも MIDI なので token 化しやすい。

論文全体での役割:
学習対象が高品質な symbolic music であることを保証している。

具体例・直感:
人手で整えられたピアノアレンジであるため、ノイズの多い自動抽出データより信頼しやすい。

^sec05-datasets-03

#### 第4文
sentence_id: sec05-datasets-04

> On average, each song consists of 270 bars.

日本語訳:
平均すると、各曲は 270 小節から構成される。

解説:
要点:
元データはかなり長い曲を含むが、後で述べられるように実際の学習単位は 16-bar clip である。

論文全体での役割:
元データの曲長のスケールを示している。

具体例・直感:
full song は長いが、実験はその局所クリップを使って行われている。

^sec05-datasets-04

#### 第5文
sentence_id: sec05-datasets-05

> We chose this dataset for two reasons: (1) Pop music typically features distinct chord progression patterns, making it ideal for this study.

日本語訳:
このデータセットを選んだ理由は二つある。(1) ポップ音楽は通常、はっきりしたコード進行パターンを持っており、この研究に適していること。

解説:
要点:
一つ目の理由は課題適合性である。chord control を見るなら、コード進行が重要なポップスは自然な対象である。

論文全体での役割:
POP909 選定の第一の根拠を説明している。

具体例・直感:
和声進行が明確なポップスは、bar-level chord control の評価に向いている。

^sec05-datasets-05

#### 第6文
sentence_id: sec05-datasets-06

> (2) Pop piano music is more accessible for general audiences to evaluate its quality.

日本語訳:
(2) ポップ・ピアノ音楽は一般の聴き手にとっても品質評価がしやすいこと。

解説:
要点:
二つ目の理由は主観評価のしやすさである。複雑な編成より、ピアノ曲の方が比較的聴きやすく、人間評価に向いている。

論文全体での役割:
後の subjective evaluation とデータ選択を結びつけている。

具体例・直感:
ピアノアレンジなら、音楽教師や一般聴衆も比較しやすい。

^sec05-datasets-06

#### 第7文
sentence_id: sec05-datasets-07

> Following [17], we randomly selected three 16-bar clips from each MIDI file.

日本語訳:
[17] に従い、各 MIDI ファイルからランダムに 3 つの 16 小節クリップを選んだ。

解説:
要点:
この論文は full song generation ではなく、16-bar clip 単位の実験である。

論文全体での役割:
実験単位を明確にし、問題設定のスコープを限定している。

具体例・直感:
bar-level control ではあるが、長大なフル曲ではなく短い固定長クリップを対象にしている。

^sec05-datasets-07

#### 第8文
sentence_id: sec05-datasets-08

> From these clips, global attributes are extracted from the entire clip, while bar-level attributes—chords, are extracted from each individual bar within the 16-bar length clip.

日本語訳:
これらのクリップから、global attribute はクリップ全体から抽出し、bar-level attribute である chord は 16 小節クリップ内の各小節それぞれから抽出した。

解説:
要点:
一つの 16-bar clip について、クリップ全体から global attribute を、各小節から chord attribute を作る。したがって `global + local` の両方を条件として持つ。

論文全体での役割:
実際の入力条件がどう構成されるかを具体化している。

具体例・直感:
クリップ全体の性質と、各 bar の chord を同時に model に与える設計である。

^sec05-datasets-08

#### 第9文
sentence_id: sec05-datasets-09

> The specific predefined musical attribute values, including global attributes sourced from the MuseCoco project [17] and chord attributes derived from MIDI files, are displayed in Appendix A.1.

日本語訳:
MuseCoco プロジェクト [17] 由来の global attribute と、MIDI ファイルから得られた chord attribute を含む、具体的な事前定義済み音楽属性値は Appendix A.1 に示されている。

解説:
要点:
属性空間そのものはかなり明示的に設計されており、chord も離散カテゴリとして扱われている。

論文全体での役割:
control prompt の定義が ad hoc ではなく、付録で具体化されていることを示している。

具体例・直感:
`C`, `C:m`, `D`, `A:m7` のようなコードカテゴリが一覧化されていると考えるとよい。

^sec05-datasets-09

#### 第10文
sentence_id: sec05-datasets-10

> Details regarding the distribution of chords within this dataset are provided in Appendix A.3.

日本語訳:
このデータセット内における chord 分布の詳細は Appendix A.3 に示されている。

解説:
要点:
後ろの表では、一部のコードが多く、ほとんど出ないコードもあることが示される。したがって chord control は一様に簡単な課題ではない。

論文全体での役割:
データ分布の偏りを明示し、評価解釈に注意を促している。

具体例・直感:
頻出コードと稀少コードでは controllability の難しさも違う。

^sec05-datasets-10

#### 第11文
sentence_id: sec05-datasets-11

> To convert the MIDI files into token sequences, we employ a REMI-like representation method [11].

日本語訳:
MIDI ファイルをトークン列へ変換するために、REMI に類似した表現法 [11] を用いる。

解説:
要点:
この論文は完全に symbolic LM の枠組みで動いており、拍位置や音高や長さなどをイベント列として並べる REMI-like 表現を採用している。

論文全体での役割:
score から model input への変換法を示している。

具体例・直感:
音符や拍位置をイベント列として処理する、よくある symbolic music tokenization である。

^sec05-datasets-11

#### 第12文
sentence_id: sec05-datasets-12

> For training, validation, and testing purposes, we partition the songs into three sets, with a split ratio of 8:1:1 for training, validation, and testing, respectively.

日本語訳:
学習・検証・テストのために、曲を 8:1:1 の比率で train / validation / test に分割した。

解説:
要点:
かなり標準的な分割である。重要なのは clip 単位ではなく song 単位の分割であれば leakage を避けやすい点である。

論文全体での役割:
評価プロトコルの基本を定めている。

具体例・直感:
同じ曲の断片が train と test にまたがらないようにすることが望ましい。

^sec05-datasets-12

### Implementation details

#### 第1文
sentence_id: sec05-implementation-details-01

> We employ the Linear Transformer architecture as our backbone model [12], configured with a causal attention mechanism spanning 24 layers and utilizing 24 attention heads.

日本語訳:
バックボーンモデルとして Linear Transformer アーキテクチャ [12] を用い、因果的 attention 機構を備えた 24 層・24 ヘッド構成とする。

解説:
要点:
比較的大きめの causal autoregressive model を使っている。Linear Transformer を使うのは、系列を効率的に扱いたいからだと考えられる。

論文全体での役割:
基盤モデルの規模と性質を明示している。

具体例・直感:
小さな toy model ではなく、本格的な symbolic generator の上で制御実験をしている。

^sec05-implementation-details-01

#### 第2文
sentence_id: sec05-implementation-details-02

> The hidden size is set to 2048, while the feedforward network (FFN) hidden size is 8192.

日本語訳:
hidden size は 2048、feedforward network (FFN) の hidden size は 8192 に設定する。

解説:
要点:
数値からも、かなり大きいモデルであることが分かる。

論文全体での役割:
実験が単なる小規模 proof-of-concept ではないことを補強している。

具体例・直感:
制御だけでなく、生成性能もある程度保てるだけの capacity を持つ設定である。

^sec05-implementation-details-02

#### 第3文
sentence_id: sec05-implementation-details-03

> During the training phase, we began by initializing the MuseCoco-base weights [17] with fp16 precision and subsequently applied a fine-tuning approach.

日本語訳:
学習段階では、まず MuseCoco-base の重み [17] を fp16 精度で初期化し、その後 fine-tuning を行った。

解説:
要点:
ここでも、ゼロから学習するのではなく、既存の MuseCoco-base を初期値にして fine-tune するという立場が再確認される。

論文全体での役割:
この研究が pretrained foundation model への後付け制御であることを、実装面からも示している。

具体例・直感:
事前学習済み symbolic model に、新しい制御能力を追加している。

^sec05-implementation-details-03

#### 第4文
sentence_id: sec05-implementation-details-04

> Within the attention layers, LoRA Adapters [9] was incorporated, with a rank size of r = 8.

日本語訳:
attention 層の内部には LoRA Adapter [9] を導入し、その rank は `r = 8` とした。

解説:
要点:
この論文は PEFT を使っており、全モデルを大きく更新するのではなく、低ランク適応で効率的に fine-tune している。

論文全体での役割:
後付け制御の実装が、計算効率のよい形で行われていることを示している。

具体例・直感:
既存モデルを大きく壊さずに、新しい control を受け入れられるようにする設計である。

^sec05-implementation-details-04

#### 第5文
sentence_id: sec05-implementation-details-05

> The maximum sequence length was set to 5120.

日本語訳:
最大系列長は 5120 に設定した。

解説:
要点:
16-bar clip に対して十分な長さを持たせており、prefix やトークン化の細かさを考えると妥当である。

論文全体での役割:
context 制約が極端に厳しい設定ではないことを示している。

具体例・直感:
短すぎる context のせいで chord control が失敗しているわけではない。

^sec05-implementation-details-05

#### 第6文
sentence_id: sec05-implementation-details-06

> We use validation performance to set the margin η to 0.05.

日本語訳:
margin `\eta` は validation performance に基づいて 0.05 に設定した。

解説:
要点:
これは CF loss の margin である。大きすぎても達成が難しく、小さすぎても効かないため、validation で決めている。

論文全体での役割:
CF の主要ハイパーパラメータの設定方法を示している。

具体例・直感:
「どのくらい尤度差が開いてほしいか」の閾値を、検証性能で調整している。

^sec05-implementation-details-06

#### 第7文
sentence_id: sec05-implementation-details-07

> To execute the fine-tuning process, we utilized 4 40GB-A100 GPUs, conducting 50 epochs for the first strategy (PA), and 40 epochs for the second strategy (BFT and CF).

日本語訳:
fine-tuning を実行するために、40GB A100 GPU を 4 台用い、第 1 戦略（PA）には 50 epoch、第 2 戦略（BFT と CF）には 40 epoch を実施した。

解説:
要点:
ここでも training pipeline の順序が計算資源レベルで確認できる。まず PA を別段階で回し、その後 BFT + CF を学習している。

論文全体での役割:
PA が独立した pre-adaptation 段階であることを、実験設定からも裏づけている。

具体例・直感:
一段階で全部を同時最適化しているのではない。

^sec05-implementation-details-07

#### 第8文
sentence_id: sec05-implementation-details-08

> We utilize a batch size of 4 and employ the Adam optimizer [13] with a learning rate of 2 × 10−4, incorporating a warm-up step of 16,000 and an invert-square-root decay schedule.

日本語訳:
batch size は 4 とし、Adam optimizer [13] を learning rate `2 × 10^-4` で用い、16,000 step の warm-up と inverse-square-root decay schedule を組み込んだ。

解説:
要点:
ここは標準的な training details であり、著者は optimizer ではなく prompt alignment と counterfactual loss に新規性を置いている。

論文全体での役割:
再現可能性のための詳細を与えている。

具体例・直感:
学習法の新規性ではなく、制御のための objective 設計がこの論文の本体である。

^sec05-implementation-details-08

#### 第9文
sentence_id: sec05-implementation-details-09

> For inference, we consider the top 15 highest probabilities as potential prediction hypotheses and perform sampling K = 15 times.

日本語訳:
推論では、上位 15 個の高確率候補を予測仮説として考慮し、`K = 15` 回のサンプリングを行う。

解説:
要点:
推論はかなり controllability 重視の設定であり、単純な one-shot generation より有利な decoding である点に注意が必要である。

論文全体での役割:
最終性能が学習法だけでなく、推論戦略にも支えられていることを示している。

具体例・直感:
良い候補を bar ごとに拾い直す設計なので、学習 objective の効果だけではない。

^sec05-implementation-details-09

### Compared models

#### 第1文
sentence_id: sec05-compared-models-01

> In this investigation, we conduct a comparative analysis between our proposed method and MuseCoco [17] for symbolic music generation.

日本語訳:
本研究では、シンボリック音楽生成における私たちの提案手法と MuseCoco [17] を比較分析する。

解説:
要点:
基本比較は MuseCoco、BFT、MuseBarControl の三者である。

論文全体での役割:
評価の比較軸を明示している。

具体例・直感:
土台モデルと、その素朴拡張と、完全提案法の比較になっている。

^sec05-compared-models-01

#### 第2文
sentence_id: sec05-compared-models-02

> Since MuseCoco is only fed with global musical attributes, we examine MuseCoco with Bar-level Fine-Tuning, represented as BFT which builds upon the MuseCoco model by incorporating bar-level training techniques.

日本語訳:
MuseCoco は global musical attributes しか入力されないため、私たちは MuseCoco に bar-level training を加えた Bar-level Fine-Tuning（BFT）も検討する。

解説:
要点:
MuseCoco そのものは bar-level prompt を持たないので、そのままでは公平比較になりにくい。そこで著者は、bar-level prompt を足して普通に fine-tune しただけの方法 `BFT` を baseline として用意している。

論文全体での役割:
本当に比較したいのが、「bar-level prompt を足しただけ」対「PA + CF まで入れた提案法」だと明確にしている。

具体例・直感:
直接の競争相手は MuseCoco よりも BFT である。

^sec05-compared-models-02

#### 第3文
sentence_id: sec05-compared-models-03

> This approach involves aligning the music attributes with each bar chord in the input.

日本語訳:
このアプローチでは、入力において音楽属性を各小節の chord と対応づける。

解説:
要点:
BFT は、bar-level chord 属性を持つ入力で普通に teacher-forcing fine-tune する方法であり、PA も CF も入っていない。

論文全体での役割:
baseline の中身を簡潔に定義している。

具体例・直感:
bar-level prompt を付けただけの conditional LM が BFT である。

^sec05-compared-models-03

### Objective evaluation

#### 第1文
sentence_id: sec05-objective-evaluation-01

> Chord Accuracy: We use chord accuracy to evaluate the alignment between the prompted chords and the chords generated during the symbolic music generation process.

日本語訳:
Chord Accuracy：私たちは chord accuracy を用いて、プロンプトで与えたコードと、シンボリック音楽生成の過程で生成されたコードとの整合性を評価する。

解説:
要点:
bar-level attribute が chord なので、最も直接的な controllability 指標は prompt chord にどれだけ従えたかである。

論文全体での役割:
主指標を定義している。

具体例・直感:
各小節の desired chord と generated chord の一致率を見る。

^sec05-objective-evaluation-01

#### 第2文
sentence_id: sec05-objective-evaluation-02

> This measure provides insight into the bar-level controllability afforded by our proposed method.

日本語訳:
この指標は、提案手法が実現する bar-level controllability を知る手がかりを与える。

解説:
要点:
Chord accuracy は単なる分類精度ではなく、小節単位制御がどれだけ効いたかの代理指標である。

論文全体での役割:
主評価軸の意味づけを与えている。

具体例・直感:
高い chord accuracy は、prompt chord への追従が良いことを意味する。

^sec05-objective-evaluation-02

#### 第3文
sentence_id: sec05-objective-evaluation-03

> Global Attribute Accuracy: We use global attribute accuracy to evaluate the alignment between prompted global musical attributes and those generated during the inference process.

日本語訳:
Global Attribute Accuracy：私たちは global attribute accuracy を用いて、プロンプトで与えた global な音楽属性と、推論時に生成された属性との整合性を評価する。

解説:
要点:
この指標は、bar-level control を入れたことで global control が壊れていないかを見る役割も持つ。

論文全体での役割:
局所制御と全体制御の両方を評価する構成を作っている。

具体例・直感:
局所的な chord を守れても、全体のテンポやキーが壊れていないかを確認する。

^sec05-objective-evaluation-03

#### 第4文
sentence_id: sec05-objective-evaluation-04

> This metric offers insight into the sample-level controllability of our method.

日本語訳:
この指標は、本手法の sample-level controllability を知る手がかりを与える。

解説:
要点:
ここでいう `sample-level` は、bar 単位ではなく、生成サンプル全体として global attribute を守れているかという意味である。

論文全体での役割:
global attribute accuracy の解釈を補っている。

具体例・直感:
一曲全体として intended style や tempo に合っているかを見る指標である。

^sec05-objective-evaluation-04

### Subjective evaluation

#### 第1文
sentence_id: sec05-subjective-evaluation-01

> Musicality: measures the extent to which generated music resembles music created by humans.

日本語訳:
Musicality：生成音楽が人間の作った音楽にどれだけ似ているかを測る指標である。

解説:
要点:
著者は、制御できても音楽性が崩れたら意味がないという観点を主観評価に入れている。

論文全体での役割:
controllability だけでなく human-likeness も確認する評価軸を導入している。

具体例・直感:
「条件に従うか」と「音楽として自然か」は別問題である。

^sec05-subjective-evaluation-01

#### 第2文
sentence_id: sec05-subjective-evaluation-02

> We randomly selected 20 pieces of music generated by MuseCoco performed with piano and our model and created a survey.

日本語訳:
私たちは、MuseCoco と私たちのモデルが生成したピアノ演奏による 20 個の音楽作品をランダムに選び、アンケートを作成した。

解説:
要点:
主観評価のサンプル数は 20 曲であり、大規模ではないが、最低限の人間評価を入れている。

論文全体での役割:
musicality 評価の実験規模を明示している。

具体例・直感:
これは補助的な主観比較であり、統計的に非常に強い実験とは言いにくい。

^sec05-subjective-evaluation-02

#### 第3文
sentence_id: sec05-subjective-evaluation-03

> We then enlisted 16 piano teachers to evaluate which pieces resembled human-created music more closely.

日本語訳:
その後、16 名のピアノ教師に、どちらの作品がより人間の作った音楽に近いかを評価してもらった。

解説:
要点:
評価者がピアノ教師である点は、データセットがピアノアレンジ中心であることと整合している。

論文全体での役割:
主観評価の信頼性をある程度補強している。

具体例・直感:
完全な一般聴衆ではなく、ある程度音楽的素養のある評価者を用いている。

^sec05-subjective-evaluation-03

#### 第4文
sentence_id: sec05-subjective-evaluation-04

> The survey options were "Music 1", "Music 2", or "Similar", where Music 1 and Music 2 were randomly assigned to either the MuseCoco generation or ours.

日本語訳:
アンケートの選択肢は `Music 1`、`Music 2`、`Similar` であり、`Music 1` と `Music 2` には MuseCoco 生成か私たちの生成かがランダムに割り当てられた。

解説:
要点:
これはブラインド比較になっており、評価者がどちらが提案法かを知ったまま選ぶ設計ではない。

論文全体での役割:
主観評価のバイアスを少し抑える工夫を示している。

具体例・直感:
少なくとも label leakage のない二択 + 引き分け評価である。

^sec05-subjective-evaluation-04

#### 第5文
sentence_id: sec05-subjective-evaluation-05

> The degree of musicality was gauged based on the percentage of votes received for each option.

日本語訳:
musicality の程度は、各選択肢が受け取った投票割合に基づいて測定した。

解説:
要点:
これは厳密な評点尺度ではなく、どちらが人間らしいかという比較投票型の主観評価である。

論文全体での役割:
Musicality 指標の集計方法を明示している。

具体例・直感:
勝率や支持率に近い主観評価と考えるとよい。

^sec05-subjective-evaluation-05

### Compared with MuseCoco

#### 第1文
sentence_id: sec05-compared-with-musecoco-01

> Table 1 presents the results of both objective and subjective evaluations.

日本語訳:
Table 1 には、客観評価と主観評価の両方の結果が示されている。

解説:
要点:
Table 1 がこの論文の主要結果表である。

論文全体での役割:
main result の入り口を作っている。

具体例・直感:
ここでは主に `Musicality`, `Chord Acc.`, `Average Global Attribute Acc.` を見る。

^sec05-compared-with-musecoco-01

#### 第2文
sentence_id: sec05-compared-with-musecoco-02

> The findings are as follows:

日本語訳:
結果は以下の通りである。

解説:
要点:
ここから著者自身の三点要約に入る。

論文全体での役割:
Table 1 の解釈を整理する前置きである。

具体例・直感:
musicality、chord accuracy、global attribute accuracy の順に解釈していく。

^sec05-compared-with-musecoco-02

#### 第3文
sentence_id: sec05-compared-with-musecoco-03

> In terms of musicality, MuseBarControl achieves performance comparable to MuseCoco, with scores of 43.75% versus 40.63% respectively.

日本語訳:
musicality に関しては、MuseBarControl は MuseCoco と同程度の性能を達成しており、スコアはそれぞれ 43.75% と 40.63% である。

解説:
要点:
著者は、「制御性を上げても音楽性は落ちていない」と主張している。

論文全体での役割:
control 強化と musicality 維持の両立を支える結果になっている。

具体例・直感:
ただし差は大きくなく、サンプル数も 20 曲・16 評価者なので、慎重には「同等以上らしい」と読むのが妥当である。

^sec05-compared-with-musecoco-03

#### 第4文
sentence_id: sec05-compared-with-musecoco-04

> This equivalence in scores demonstrates that MuseBarControl preserves the musicality inherent in MuseCoco.

日本語訳:
この同程度のスコアは、MuseBarControl が MuseCoco にもともと備わっていた musicality を維持していることを示している。

解説:
要点:
著者はかなり前向きに解釈しているが、厳密には「大幅に悪化していない」と読む方が慎重である。

論文全体での役割:
提案法の安全性、つまり quality drop がないことを主張している。

具体例・直感:
少なくとも control を強めたせいで明確に不自然になったわけではなさそうだ、という結果である。

^sec05-compared-with-musecoco-04

#### 第5文
sentence_id: sec05-compared-with-musecoco-05

> Regarding chord accuracy, MuseCoco lacks the capability to generate specific chords aligned with each bar.

日本語訳:
chord accuracy に関しては、MuseCoco は各小節に対応した特定コードを生成する能力を持たない。

解説:
要点:
MuseCoco 自体は global attribute model なので、bar-level chord prompt を前提としていない。

論文全体での役割:
chord accuracy の直接比較対象としては MuseCoco より BFT が重要だと示唆している。

具体例・直感:
MuseCoco にはそもそも bar-level chord control のタスク設定がない。

^sec05-compared-with-musecoco-05

#### 第6文
sentence_id: sec05-compared-with-musecoco-06

> Compared to BFT, MuseBarControl exhibits a significant improvement in chord accuracy by 13.06%, underscoring its enhanced controllability at the bar level.

日本語訳:
BFT と比べると、MuseBarControl は chord accuracy を 13.06 ポイント改善しており、これは bar-level controllability の向上を強く示している。

解説:
要点:
ここが論文の main result である。数値で言えば、`BFT: 65.27`, `MuseBarControl: 78.33` であり、その差が 13.06 である。

論文全体での役割:
bar-level prompt を追加して普通に fine-tune するだけでは不十分で、PA + CF が効いていることを示す核心結果である。

具体例・直感:
この差分が、提案法の価値を最も直接的に表している。

^sec05-compared-with-musecoco-06

#### 第7文
sentence_id: sec05-compared-with-musecoco-07

> Concerning average global attribute accuracy, MuseBarControl outperforms BFT by a slight margin of 1.01%, and both show a substantial improvement over MuseCoco.

日本語訳:
平均 global attribute accuracy に関しては、MuseBarControl は BFT を 1.01 ポイントわずかに上回り、また両者とも MuseCoco を大きく上回っている。

解説:
要点:
bar-level control を強めても、global attribute も少し改善している、という結果である。

論文全体での役割:
局所制御を導入しても全体制御を損なっていないことを示している。

具体例・直感:
局所属性をしっかり扱えるようになることが、全体属性の整合性にも悪影響を与えない可能性がある。

^sec05-compared-with-musecoco-07

#### 第8文
sentence_id: sec05-compared-with-musecoco-08

> The data indicates that aligning music attributes with each bar chord in the input significantly enhances global attribute accuracy.

日本語訳:
このデータは、入力において音楽属性を各小節の chord と整合させることが、global attribute accuracy も有意に高めることを示している。

解説:
要点:
著者は、bar-level 属性を明示的に入れることで曲全体の整合性も良くなったと解釈している。

論文全体での役割:
bar-level control が局所的利得だけでなく全体属性にも好影響を与える可能性を示唆している。

具体例・直感:
ただし、この因果解釈は少し慎重に読むべきで、「少なくとも悪化していないし、数値上は良い方向」と理解するのがよい。

^sec05-compared-with-musecoco-08

#### 第9文
sentence_id: sec05-compared-with-musecoco-09

> This improvement suggests that the effective generation of bar-level attributes can positively influence global attribute generation.

日本語訳:
この改善は、bar-level attribute を効果的に生成できることが、global attribute の生成にも良い影響を与えうることを示唆している。

解説:
要点:
局所制御と全体制御は対立するだけではなく、局所が整えば全体も整う可能性がある、という主張である。

論文全体での役割:
結果の高次の解釈を与えている。

具体例・直感:
ここは `suggests` とある通り、あくまで示唆にとどまる。

^sec05-compared-with-musecoco-09

### Component-wise analysis

#### 第1文
sentence_id: sec05-component-wise-analysis-01

> In this section, we conduct ablation studies to evaluate the impact of each component within our method.

日本語訳:
この節では、提案手法の各構成要素の影響を評価するためにアブレーション実験を行う。

解説:
要点:
ここから PA と CF がそれぞれどれだけ効くかを切り分ける。

論文全体での役割:
Method の妥当性を示すための重要な検証節である。

具体例・直感:
「どの部品が効いているのか」を分解する場である。

^sec05-component-wise-analysis-01

#### 第2文
sentence_id: sec05-component-wise-analysis-02

> The findings are detailed in Table 2.

日本語訳:
結果の詳細は Table 2 に示されている。

解説:
要点:
Table 2 の主要数値は、`BFT: 65.27`, `BFT + PA: 72.22`, `BFT + CF: 71.15`, `BFT + PA + CF: 78.33` である。

論文全体での役割:
ablation の定量結果への入口になっている。

具体例・直感:
この表を見ると、各部品の個別寄与と相乗効果が分かる。

^sec05-component-wise-analysis-02

#### 第3文
sentence_id: sec05-component-wise-analysis-03

> From the table, it can be seen that employing BFT alone only yields a chord accuracy of 65.27% during the inference stage.

日本語訳:
この表から分かるように、BFT 単独では推論時の chord accuracy は 65.27% にとどまる。

解説:
要点:
「prompt を足して普通に fine-tune しただけ」では、思ったほど bar-level controllability は上がっていない。

論文全体での役割:
baseline の弱さを再確認している。

具体例・直感:
ここが 13.06 ポイント改善の出発点である。

^sec05-component-wise-analysis-03

#### 第4文
sentence_id: sec05-component-wise-analysis-04

> Notably, the inclusion of PA or CF significantly enhances performance, with improvements of 6.95% and 5.88%, respectively.

日本語訳:
注目すべきことに、PA または CF を加えるだけでも性能は大きく向上し、それぞれ 6.95 ポイント、5.88 ポイントの改善が得られる。

解説:
要点:
PA だけでも効き、CF だけでも効く。どちらも無意味な補助ではなく、独立に寄与している。

論文全体での役割:
二つの提案部品がそれぞれ有効だと示している。

具体例・直感:
どちらか片方が飾りではなく、どちらも本当に機能している。

^sec05-component-wise-analysis-04

#### 第5文
sentence_id: sec05-component-wise-analysis-05

> This highlights the critical roles that PA and CF play in improving chord recognition and enhancing bar-level control.

日本語訳:
これは、PA と CF が chord 認識の改善と bar-level control の強化において重要な役割を果たしていることを示している。

解説:
要点:
著者は、両方の部品を method の中核と位置づけている。

論文全体での役割:
ablation の要約を一文で与えている。

具体例・直感:
単なる付け足しではなく、method の柱である。

^sec05-component-wise-analysis-05

#### 第6文
sentence_id: sec05-component-wise-analysis-06

> Furthermore, the simultaneous use of PA and CF leads to the best performance, achieving a substantial increase in chord accuracy from 72.22% to 78.33% with PA and from 71.15% to 78.33% with CF.

日本語訳:
さらに、PA と CF を同時に用いると最良の性能に達し、chord accuracy は PA 使用時の 72.22% から 78.33% に、CF 使用時の 71.15% から 78.33% にそれぞれ大きく向上する。

解説:
要点:
PA と CF はかなり補完的であり、どちらか一方だけでも改善するが、両方使うとさらに伸びる。

論文全体での役割:
提案法が二部品の単純な足し算以上の相乗効果を持つことを示している。

具体例・直感:
意味づけと shortcut 防止の両方がそろって初めて最大の controllability が出る。

^sec05-component-wise-analysis-06

#### 第7文
sentence_id: sec05-component-wise-analysis-07

> These components enhance chord accuracy from distinct perspectives: PA aligns bar-level attributes and musical sequences as input, helping the model to effectively capture the relationships between bar-level attributes and corresponding music sequences; CF is designed to ensure the model correctly responds to the prefix bar-level prompts and avoids the trivial solution of generating the next tokens solely based on previous tokens.

日本語訳:
これらの構成要素は異なる観点から chord accuracy を高めている。PA は入力としての bar-level attribute と音楽系列を整合させ、モデルが両者の関係を効果的に捉えるのを助ける。一方 CF は、モデルが prefix の bar-level prompt に正しく反応し、過去トークンだけに基づいて次トークンを生成するという自明な解に陥るのを防ぐよう設計されている。

解説:
要点:
この一文が method の意味を最もよく要約している。`PA = prompt と music の関係を理解させる`, `CF = prompt を見ない shortcut を防ぐ` である。

論文全体での役割:
失敗原因に対応した二つの介入という、Method の設計思想を最終的にまとめている。

具体例・直感:
二つの工夫を足したのではなく、二つの failure mode に対応した二つの対策になっている。

^sec05-component-wise-analysis-07

### Impact of K — the number of sampling in inference

#### 第1文
sentence_id: sec05-impact-of-k-the-number-of-sampling-in-inference-01

> In our method, during the inference phase, we select music sequences bar-by-bar from the K sampling attempts.

日本語訳:
本手法では、推論時に、各小節について `K` 回のサンプリング試行の中から音楽系列を bar ごとに選択する。

解説:
要点:
ここで 4.4 の推論法が再確認されている。bar ごとに複数候補を試すこと自体が controllability に効いている。

論文全体での役割:
学習法だけでなく、推論法も性能に効いていることを示す前置きである。

具体例・直感:
bar 単位の retry decoding をハイパーパラメータ `K` で調整している。

^sec05-impact-of-k-the-number-of-sampling-in-inference-01

#### 第2文
sentence_id: sec05-impact-of-k-the-number-of-sampling-in-inference-02

> This section explores the impact of the value of K.

日本語訳:
この節では、`K` の値の影響を調べる。

解説:
要点:
`K` は decoding hyperparameter であり、controllability と計算量の両方に影響する。

論文全体での役割:
推論ハイパーパラメータの感度分析を導入している。

具体例・直感:
何回まで retry するかで性能がどう変わるかを見る節である。

^sec05-impact-of-k-the-number-of-sampling-in-inference-02

#### 第3文
sentence_id: sec05-impact-of-k-the-number-of-sampling-in-inference-03

> Figure 5 displays the accuracy achieved with different K values.

日本語訳:
Figure 5 は、異なる `K` の値で得られた精度を示している。

解説:
要点:
Figure 5 は、BFT と MuseBarControl の chord accuracy が `K` に応じてどう変わるかを示す line graph である。

論文全体での役割:
定性的な trade-off を可視化している。

具体例・直感:
`K` を増やすと両者がどう伸びるかを比べられる。

^sec05-impact-of-k-the-number-of-sampling-in-inference-03

#### 第4文
sentence_id: sec05-impact-of-k-the-number-of-sampling-in-inference-04

> The results indicate that as K, the number of sampling attempts, increases, chord accuracy rises significantly.

日本語訳:
結果は、サンプリング試行回数である `K` が増えるにつれて、chord accuracy が大きく上昇することを示している。

解説:
要点:
この論文の controllability 改善は、学習法だけでなく decoding strategy にも支えられている。

論文全体での役割:
推論時の retry が性能向上に効くことを確認している。

具体例・直感:
複数回試せば、条件に合う bar を見つけやすくなるのは自然である。

^sec05-impact-of-k-the-number-of-sampling-in-inference-04

#### 第5文
sentence_id: sec05-impact-of-k-the-number-of-sampling-in-inference-05

> Additionally, compared to BFT, MuseBarControl consistently delivers superior performance across various K values, with the performance gap between BFT and MuseBarControl widening as K increases.

日本語訳:
さらに、BFT と比べて MuseBarControl はさまざまな `K` の値で一貫して優れた性能を示し、しかも `K` が大きくなるほど両者の性能差は広がる。

解説:
要点:
retry を増やせば誰でも同じように良くなるのではなく、MuseBarControl の方が retry をうまく活かせることを示している。

論文全体での役割:
PA/CF によって、条件に合う候補が生成される確率自体が上がっていることを示唆している。

具体例・直感:
良い decoding を与えたとき、提案法の方がより大きく伸びる。

^sec05-impact-of-k-the-number-of-sampling-in-inference-05

### Impact of the parameter λ

#### 第1文
sentence_id: sec05-impact-of-the-parameter-01

> To assess the impact of the parameter λ, we conducted experiments using varying values of λ.

日本語訳:
パラメータ `\lambda` の影響を評価するために、異なる `\lambda` の値で実験を行った。

解説:
要点:
`\lambda` は `L = L_BFT + \lambda L_CF` の重みであり、CF loss をどれくらい強く効かせるかを決める。

論文全体での役割:
CF の感度分析を導入している。

具体例・直感:
`prompt adherence` をどれだけ強く要求するかのノブである。

^sec05-impact-of-the-parameter-01

#### 第2文
sentence_id: sec05-impact-of-the-parameter-02

> Table 3 presents the chord accuracy corresponding to five different settings of λ.

日本語訳:
Table 3 には、5 つの異なる `\lambda` 設定に対応する chord accuracy が示されている。

解説:
要点:
主要値は、`0 -> 72.22`, `1e1 -> 73.79`, `1e2 -> 76.42`, `1e3 -> 78.33`, `1e4 -> 76.64` である。

論文全体での役割:
CF の重みがどの程度有効かを定量的に示す表への導入である。

具体例・直感:
小さすぎても弱く、大きすぎても過剰になる様子が見える。

^sec05-impact-of-the-parameter-02

#### 第3文
sentence_id: sec05-impact-of-the-parameter-03

> As observed, when λ is set to 0, the approach defaults to PA+BFT.

日本語訳:
見ての通り、`\lambda = 0` のとき、この手法は `PA + BFT` に一致する。

解説:
要点:
式から当然だが、CF を無効にすると、PA で pre-adapt した後に普通の BFT をしているだけになる。

論文全体での役割:
Table 3 の最初の行の意味を明確にしている。

具体例・直感:
`\lambda = 0` は、CF を切った対照実験である。

^sec05-impact-of-the-parameter-03

#### 第4文
sentence_id: sec05-impact-of-the-parameter-04

> As λ increases from 0 to 1e3, there is a gradual improvement in chord accuracy, reaching a peak of 78.33% when λ is approximately 1e3.

日本語訳:
`\lambda` を 0 から `10^3` へ増やすにつれて、chord accuracy は徐々に改善し、`\lambda ≈ 10^3` で 78.33% のピークに達する。

解説:
要点:
CF を適度に強くすると有効であり、counterfactual 制約が本当に役立っている証拠である。

論文全体での役割:
CF が効くことをハイパーパラメータ感度の面から裏づけている。

具体例・直感:
`prompt を変えたら尤度が落ちるべき` という圧力は、ある程度強く掛けた方がよい。

^sec05-impact-of-the-parameter-04

#### 第5文
sentence_id: sec05-impact-of-the-parameter-05

> Beyond this point, the performance begins to decline slightly.

日本語訳:
この点を超えると、性能はわずかに低下し始める。

解説:
要点:
CF を強くしすぎると逆効果になる。prompt adherence を過度に強制すると、生成自由度や通常の modeling が損なわれる可能性がある。

論文全体での役割:
`\lambda` に最適域があることを示している。

具体例・直感:
制御を強くしすぎると、生成そのものが窮屈になる。

^sec05-impact-of-the-parameter-05

### Complexity Analysis

#### 第1文
sentence_id: sec05-complexity-analysis-01

> Assuming the length of the music sequence is n and the number of sampling attempts per bar is K, the time complexity of the inference step in MuseCoco is O(n), whereas in our method it is O(Kn).

日本語訳:
音楽系列長を `n`、各小節でのサンプリング試行回数を `K` とすると、MuseCoco の推論時間計算量は `O(n)` であるのに対し、本手法では `O(Kn)` である。

解説:
要点:
これは 4.4 の推論戦略を計算量で表現したものであり、retry を最大 `K` 回する以上、理論的には `K` 倍まで増えうる。

論文全体での役割:
controllability 向上の計算コストを明示している。

具体例・直感:
retry decoding を入れる分、最悪計算量は増える。

^sec05-complexity-analysis-01

#### 第2文
sentence_id: sec05-complexity-analysis-02

> Although the time complexity scales with the number of sampling attempts K, the actual sampling often terminates earlier if the model successfully matches the chord early on.

日本語訳:
時間計算量はサンプリング試行回数 `K` に応じて増加するものの、モデルが早い段階で chord をうまく一致させられた場合には、実際のサンプリングはそれより早く終了することが多い。

解説:
要点:
worst-case は `O(Kn)` だが、average-case はもっと軽い、という practical な補足である。

論文全体での役割:
理論計算量と実際の運用コストを区別している。

具体例・直感:
1 回目や 2 回目で条件一致すれば、そこで止まれる。

^sec05-complexity-analysis-02

#### 第3文
sentence_id: sec05-complexity-analysis-03

> Consequently, the average number of samples taken at each bar is typically less than K.

日本語訳:
したがって、各小節で実際に平均して必要となるサンプル数は、通常 `K` より小さい。

解説:
要点:
多くの bar では、最大 `K` 回まで試さなくても済む。

論文全体での役割:
平均挙動を明示して、実用性を補足している。

具体例・直感:
`K = 15` でも毎小節 15 回試すわけではない。

^sec05-complexity-analysis-03

#### 第4文
sentence_id: sec05-complexity-analysis-04

> The average inference time per sample is presented in Table 4.

日本語訳:
サンプルあたりの平均推論時間は Table 4 に示されている。

解説:
要点:
Table 4 では、`MuseCoco: 3分`, `Ours (K=5): 4分`, `Ours (K=15): 6分` となっており、理論上の最悪ケースほど極端には遅くなっていない。

論文全体での役割:
complexity analysis を実測 runtime で裏づけている。

具体例・直感:
制御性向上のための追加コストはあるが、実務的に許容可能な範囲だと示したいのである。

^sec05-complexity-analysis-04

### Comments from Musician and Composer

#### 第1文
sentence_id: sec05-comments-from-musician-and-composer-01

> We invited musicians to provide feedback on the music created by our system and composers to experience how our system aids the creative process.

日本語訳:
私たちは、私たちのシステムが作成した音楽に対するフィードバックを音楽家に求め、また作曲家には、このシステムが創作過程をどのように助けるかを体験してもらった。

解説:
要点:
ここでは定量評価ではなく、定性的なユーザコメントを紹介している。

論文全体での役割:
実験結果の補強というより、実際に使うとどう見えるかの補足になっている。

具体例・直感:
研究結果を creative tool の観点から眺める節である。

^sec05-comments-from-musician-and-composer-01

#### 第2文
sentence_id: sec05-comments-from-musician-and-composer-02

> Their guidance and comments are as follows:

日本語訳:
その所感とコメントは以下の通りである。

解説:
要点:
ここから二つの引用コメントに入る。

論文全体での役割:
定性的評価の導入文である。

具体例・直感:
musician と composer の二つの視点が置かれる。

^sec05-comments-from-musician-and-composer-02

#### 第3文
sentence_id: sec05-comments-from-musician-and-composer-03

> From Musician: "I was truly impressed by the music produced by this system; its performance is remarkable. The quality of the music is very similar to that of human compositions, and some of the bar chord arrangements are astonishing".

日本語訳:
音楽家からのコメント：  
「このシステムが生み出した音楽には本当に感銘を受けた。その性能は驚くべきものだ。音楽の品質は人間の作曲に非常によく似ており、いくつかの bar chord arrangement には驚かされた。」

解説:
要点:
かなり肯定的なコメントであり、著者はこれをもって音楽的品質も実用に足ると示したいのだと思われる。

論文全体での役割:
quantitative metric では拾いにくい印象面を補っている。

具体例・直感:
ただし、これはあくまで anecdotal なコメントであり、厳密な評価というより補足的証言である。

^sec05-comments-from-musician-and-composer-03

#### 第4文
sentence_id: sec05-comments-from-musician-and-composer-04

> From Composer: "This system for chord arrangement and music creation significantly reduces my composition time. I found it to be a great source of inspiration. For instance, when I wanted to arrange the next chord as an A:m chord, the system provided many options to choose from. However, it uses a lot of broken chords, which composers typically don't use as frequently in their compositions. It would be beneficial if this aspect could be improved in the future".

日本語訳:
作曲家からのコメント：  
「このコードアレンジと音楽制作のシステムは、私の作曲時間を大幅に短縮してくれる。大きなインスピレーション源だと感じた。たとえば、次のコードを A:m にしたいと思ったとき、このシステムは多くの選択肢を提供してくれた。ただし、broken chord を多用しており、作曲家は普通そこまで頻繁にはそれを使わない。この点は今後改善されるとよいだろう。」

解説:
要点:
良い点としては、作曲時間の短縮、インスピレーション支援、同じ chord 条件の下で複数候補を出してくれる点が挙げられている。一方で改善点として、broken chord が多すぎるという具体的な音楽的フィードバックもある。

論文全体での役割:
制御の有用性と、まだ残る stylistic limitation の両方を示している。

具体例・直感:
制御の観点では有用だが、作曲スタイルの自然さにはまだ癖がある、と読める。

^sec05-comments-from-musician-and-composer-04

## 全体の流れ

まず推論時には、各小節で最大 `K` 回のサンプリングを試し、条件に合うものを採用する `bar-by-bar retry decoding` を使っている。これにより controllability は上がるが、計算コストは増える。ただし実際には 1 回で通る bar も多く、平均コストは最悪ケースほど大きくない。

実験では、bar-level attribute として chord を使い、POP909 の 16-bar clip で評価している。結果として、MuseBarControl は単純な BFT より chord accuracy を 13.06 ポイント改善し、しかも musicality は MuseCoco と同程度に保たれている。さらに ablation では、PA も CF も単独で有効であり、両者を組み合わせると最良性能になることが示されている。加えて、推論時の `K` を大きくすると controllability がさらに改善し、`\lambda` も適切な強さで設定したときに最も効果を発揮する。

## 読みどころ

- この論文の最終性能は、学習法だけでなく推論戦略にも支えられている。PA / CF だけでなく、bar-by-bar の `K`-sampling selection が入っている。
- 実験対象は 16-bar clip の chord control であり、長距離の full-song structural controllability ではない。したがって、SEC schedule のような問題よりかなり局所的で短距離の setting である。
- PA と CF がそれぞれ別の failure mode に効いていることを、著者自身が明示している。PA は prompt-music alignment を学ばせ、CF は prompt 無視の trivial solution を防ぐ。

## 研究メモ

### この論文でいう bar-level controllability の意味

この論文でいう `bar-level controllability` は、プロンプトで与えたコード進行に対して、生成された音楽の各小節の和声が実際に対応していることを意味する。したがって、単に chord token 列そのものを再出力することを指しているわけではない。

より正確には、概念としては「与えたコード進行に沿った曲が生成されること」に近いが、評価の実装としては「生成音楽から各 bar の chord を推定し、その chord 列が prompt の chord 列と一致しているか」を見ている。つまり、概念としては前者、評価操作としては後者に近い。

### なぜそう読めるか

この論文でモデルが実際に生成するのは、prompt の chord token そのものではなく `music tokens (y_1, y_2, ..., y_n)` である。入力は `global attribute tokens + 各 bar の chord attribute tokens + [SEP] + music tokens` という形であり、生成対象はあくまで音楽列である。

また、著者は `Chord Accuracy` を、prompt で与えた chord と、symbolic music generation の過程で生成された chord との alignment を測る指標として定義している。ここで比較されているのは `prompted chords` と `generated music から見た chords` であって、prompt token の再出力可否ではない。

Appendix の good / failure case もこの読み方を補強している。成功例では「generated music の chords が prompts と完全に align した」と説明され、失敗例では prompt 上は `A:m7` や `D:m7` なのに、生成音楽では `A:m` や `F` と判定されたことが述べられている。ここで見られているのは、生成音楽から読み取られる和声である。

さらに脚注では、chord は必ずしも同時打鍵で明示的に現れるとは限らず、`broken chord` のように順次的に現れる場合でも、曲中の音の分析によって特定できると説明されている。したがって、この論文の chord は記号列の再生ではなく、生成音楽から推定される和声ラベルとして扱われている。

### 一言で言うと

MuseBarControl の `bar-level controllability` とは、「与えたコード進行を条件として、そのコード進行に和声的に沿った音楽が各小節で生成されること」を意味する。単に同じ chord 記号列を continuation に再出力することではない。
