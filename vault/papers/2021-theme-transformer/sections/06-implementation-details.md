---
paper_id: paper-2021-theme-transformer
section_id: implementation-details
section_order: 6
title: Implementation Details
status: complete
coverage_status: complete
source_sentence_count: 52
created: 2026-04-18
updated: 2026-04-18
---

# Implementation Details

## 精読

### 第1文
sentence_id: sec06-01

> A.

日本語訳:
A.

解説:
要点:
実装詳細の小見出しで、ここから具体設定の説明に入る。

論文全体での役割:
Implementation Details 章の区切りを示すラベル。

具体例・直感:
章内の話題をデータや表現の設定へ切り替える合図。

^sec06-01

### 第2文
sentence_id: sec06-02

> Dataset We train our models using the piano covers of Mandarin pop music from the POP909 dataset [25], which is composed of the piano covers of 909 Mandarin pop songs originally composed by 462 artists, released from the earliest in 1950s to the latest around 2010 [25] and the piano arrangements in these covers were created by professional musicians.

日本語訳:
我々は、POP909 データセット [25] に含まれる中国語ポップスのピアノカバーでモデルを学習する。このデータセットは、462人のアーティストが作曲した909曲の中国語ポップソングのピアノカバーからなり、最古のものは1950年代、最新のものはおよそ2010年ごろまでにリリースされた [25]。これらのカバーのピアノ編曲は、専門の音楽家によって作成されている。

解説:
要点:
学習データとして POP909 のプロ編曲ピアノカバーを使う。

論文全体での役割:
実験設定の中で、データの出所と質を説明する。

具体例・直感:
長い年代幅を持つ多様な中国語ポップスを、専門家の編曲付きで学べるので、自然な伴奏パターンを覚えやすい。

^sec06-02

### 第3文
sentence_id: sec06-03

> Each arrangement is stored in three separate MIDI tracks: MELODY (transcription of the lead melody, which corresponds to the vocal), BRIDGE (the secondary melodies or lead instruments), and PIANO (the main body of the accompaniment), making 8At inference time, this implies that there is already a T HEME-START token but not yet a T HEME-E ND token in the recent past.

日本語訳:
各アレンジメントは、MELODY（歌声に対応する主旋律の書き起こし）、BRIDGE（副旋律やリード楽器）、PIANO（伴奏の主要部分）の3つの別々の MIDI トラックに保存される。脚注では、推論時には直近の履歴にすでに THEME-START トークンがある一方、まだ THEME-END トークンは出ていないことが示される。

解説:
要点:
アレンジを3トラックに分けて格納し、脚注で推論時の THEME トークン状態を補足している。

論文全体での役割:
入力表現の構造と、テーマ区間の扱いを定義する。

具体例・直感:
歌メロ、間奏・リード、伴奏を別管理すると、各役割の情報を分けて扱える。THEME は開始と終了で区間を切るイメージ。

^sec06-03

### 第4文
sentence_id: sec06-04

> Token type Piano Representation Melody Representation NOTE-P ITCH 127×2 127 NOTE-D URATION 64×2 64 NOTE-V ELOCITY 126×2 — TEMPO 76 — BAR 1 — SUBBEAT 16 — THEME 2 — PADDING 1 1 Total 730 192 TABLE I: V ocabulary of our token representation, which is used for music generation and contrastive clustering.

日本語訳:
トークン種別と語彙数を示す。ピアノ表現 / メロディ表現では、NOTE-PITCH は 127×2 / 127、NOTE-DURATION は 64×2 / 64、NOTE-VELOCITY は 126×2 / なし、TEMPO は 76 / なし、BAR は 1 / なし、SUBBEAT は 16 / なし、THEME は 2 / なし、PADDING は 1 / 1 で、合計は 730 / 192。表 I: 音楽生成と対比クラスタリングに用いる、我々のトークン表現の語彙。

解説:
要点:
ピアノ表現は 730 語彙、メロディ表現は 192 語彙で、使うトークン体系が異なる。

論文全体での役割:
表現設計の具体仕様を定義し、生成とクラスタリングの土台を与える。

具体例・直感:
音高・長さ・強さに加えて、拍や小節、テーマ境界のような構造トークンを入れることで、音楽を離散列として扱いやすくする。

^sec06-04

### 第5文
sentence_id: sec06-05

> Note that, for the prompt-based baseline, we do not use the theme tokens. it trivial to identify the melody.

日本語訳:
なお、プロンプトベースのベースラインではテーマトークンを使わない。そのため、メロディを特定するのは自明である。

解説:
要点:
プロンプトベースの比較対象ではテーマトークンを使わない。

論文全体での役割:
ベースラインの条件を説明し、比較の前提を補足する一文。

具体例・直感:
メロディを見分ける手がかりが十分あるなら、追加のテーマ情報は不要だということ。

^sec06-05

### 第6文
sentence_id: sec06-06

> In our work, we omit the BRIDGE track, since its functionality is in between melody and accompaniment.

日本語訳:
本研究では、BRIDGEトラックは省略する。というのも、その機能はメロディと伴奏の中間にあるからである。

解説:
要点:
BRIDGEトラックは役割が中間的なので除外する。

論文全体での役割:
入力トラックの取捨選択を説明する実装上の前提。

具体例・直感:
メロディでも伴奏でもない曖昧な中間層は、モデル化を簡単にするために外すという考え方。

^sec06-06

### 第7文
sentence_id: sec06-07

> Besides, perceptually the quality of the original tracks does not degrade much without the BRIDGE track.

日本語訳:
さらに、知覚的には、BRIDGEトラックをなくしても元のトラックの品質はそれほど低下しない。

解説:
要点:
BRIDGEトラックを省いても、音としての質は大きくは落ちない。

論文全体での役割:
BRIDGEトラックを省略してよい根拠を補強する文。

具体例・直感:
聞いたときにほとんど違いが分からないなら、処理を簡単にするために削ってよいということ。

^sec06-07

### 第8文
sentence_id: sec06-08

> Following [22], we pick only the songs with a 4/4 time signature and quantize the note onset times and duration to be multiples of 1/4 beat (ignoring triplets) for simplicity, using the beat annotations provided by POP909.

日本語訳:
[22] に従い、4/4拍子の曲だけを選び、簡単化のために、POP909 が提供するビート注釈を用いて、音符の開始時刻と長さを 1/4 拍の倍数に量子化し、三連符は無視する。

解説:
要点:
4/4拍子の曲に限定し、開始時刻と音長を 1/4 拍刻みに離散化している。

論文全体での役割:
データ前処理と表現の離散化ルールを定める方法説明。

具体例・直感:
自由なリズムを細かい格子にそろえて扱うことで、モデルに学習させやすくするイメージ。

^sec06-08

### 第9文
sentence_id: sec06-09

> In addition, we filter out songs that change their key within the songs to avoid dealing with such cases when applying data augmentation in melody contrastive learning.

日本語訳:
さらに、メロディの対照学習でデータ拡張を適用する際にこの種のケースを扱わなくて済むよう、曲の途中で調が変わる楽曲は除外する。

解説:
要点:
曲内で転調する楽曲を除外し、前処理と拡張処理を単純化している。

論文全体での役割:
実装上のデータ選別条件を述べる文で、学習データの前提を定めている。

具体例・直感:
曲の途中で調が変わると、単純な移調拡張をかけたときに扱いがややこしくなるため、最初から外している。

^sec06-09

### 第10文
sentence_id: sec06-10

> This leads to a final collection of 713 songs.

日本語訳:
その結果、最終的な対象曲数は713曲となる。

解説:
要点:
フィルタ後のデータセット規模が713曲であることを示している。

論文全体での役割:
実験に使うデータ量を確定する、前処理結果の報告。

具体例・直感:
前段の除外条件を通したあとに、実際に残ったデータ数を読者に知らせている。

^sec06-10

### 第11文
sentence_id: sec06-11

> We reserve 4% of them (i.e., 29 songs) for testing and the others for model training.

日本語訳:
そのうち4%（つまり29曲）をテスト用に取り置き、残りをモデルの学習に用いる。

解説:
要点:
データをテスト用と学習用に分割している。

論文全体での役割:
実験設定として、評価方法と学習条件を明示している。

具体例・直感:
29曲を見えない評価用に残し、それ以外でモデルを学習させることで、未知データへの性能を確認する。

^sec06-11

### 第12文
sentence_id: sec06-12

> B.

日本語訳:
B.

解説:
要点:
小見出しの開始を示す記号であり、本文そのものではない。

論文全体での役割:
Implementation Details 内の次の小節への区切り。

具体例・直感:
章の中で話題が切り替わる場所を示すラベルとして機能している。

^sec06-12

### 第13文
sentence_id: sec06-13

> Token representation We consider three types of tokens to represent each song from POP909 by a token sequence.

日本語訳:
トークン表現 POP909 の各楽曲をトークン列で表現するために、3種類のトークンを用いる。

解説:
要点:
各楽曲は3種類のトークンで表現するという方針を示している。

論文全体での役割:
この節の導入として、以降のトークン設計の前提を与える。

具体例・直感:
曲全体を1つの長い記号列に直す前に、何を1単位の記号として扱うかを先に決めている、ということ。

^sec06-13

### 第14文
sentence_id: sec06-14

> First, each note in a song is described by three note-related tokens: N OTE-PITCH (from D0 to G9), N OTE-D URATION (ranges from 1/4 beat to 16 beats, in multiples of 1/4 beat), and N OTE-VELOCITY (how hard the note is played; from 1 to 126).

日本語訳:
まず、曲中の各ノートは、ノートに関する3つのトークン、つまり NOTE-PITCH（D0 から G9）、NOTE-DURATION（1/4拍から16拍までを 1/4拍刻みで表す）、NOTE-VELOCITY（どれくらい強く弾かれたかを表し、1 から126まで）で記述する。

解説:
要点:
各ノートを高さ・長さ・強さの3要素に分解してトークン化する。

論文全体での役割:
ノート単位の表現仕様を具体化し、モデルが扱う基本属性を定義する。

具体例・直感:
音符を「何の音か」「どれだけ伸びるか」「どれくらい強く鳴るか」の3つに分けて文字列化するイメージ。

^sec06-14

### 第15文
sentence_id: sec06-15

> Moreover, we adopt a multi-track representation [14], [15] and use separate note- related tokens for melody and accompaniment.

日本語訳:
さらに、私たちはマルチトラック表現 [14], [15] を採用し、メロディと伴奏に対して別々のノート関連トークンを用いる。

解説:
要点:
メロディと伴奏を同じ表現に混ぜず、別トラックとして扱う。

論文全体での役割:
表現設計の重要な拡張として、役割の異なる音源を区別することを説明する。

具体例・直感:
同じピアノ曲でも、主旋律と伴奏は意味が違うので、同じラベルでまとめず別の棚に分けるようなもの。

^sec06-15

### 第16文
sentence_id: sec06-16

> For example, to describe the pitch of a melody note in C5, we use the token NOTE-PITCH :MELODY:C5.

日本語訳:
例えば、C5 のメロディノートの高さを記述するには、トークン NOTE-PITCH :MELODY:C5 を用いる。

解説:
要点:
トークンにはトラック種別を含めた具体的な書式がある。

論文全体での役割:
直前で述べたマルチトラック表現を、実際のトークン表記例で示している。

具体例・直感:
「C5」という音高だけでなく、「メロディ側のC5」という情報まで含めて区別する。

^sec06-16

### 第17文
sentence_id: sec06-17

> Second, following [17], we use the following metric-related tokens to represent the advance in time.

日本語訳:
次に、[17]に従って、時間の進行を表すために以下の拍子関連トークンを用いる。

解説:
要点:
時間の進み方を表現するために、拍子に関する専用トークンを導入する。

論文全体での役割:
Implementation Details で、時間表現のトークン設計を導入する文。

具体例・直感:
連続的な時計をそのまま使うのではなく、音楽の拍や小節に対応する記号で時間を進める発想だと考えると分かりやすい。

^sec06-17

### 第18文
sentence_id: sec06-18

> B AR marks the beginning of a new bar, which is uniformly divided into 16 subbeats.

日本語訳:
BAR は新しい小節の始まりを示し、その小節は一様に 16 個のサブビートに分割される。

解説:
要点:
BAR トークンは小節の開始を表し、1 小節を 16 等分した単位で扱う。

論文全体での役割:
時間構造を小節単位で区切る方法を定義する文。

具体例・直感:
たとえば 4/4 拍子の1小節を、さらに細かい16分割の位置で追えるようにして、後続のイベントを置く基準点にしている。

^sec06-18

### 第19文
sentence_id: sec06-19

> S UBBEAT indicates the onset time of a note among these 16 possible positions within a bar.

日本語訳:
SUBBEAT は、1 小節内の 16 個の候補位置のうち、ある音符の開始時刻を示す。

解説:
要点:
SUBBEAT トークンは、小節内の細かな開始位置を表す。

論文全体での役割:
小節内で音符をどの位置に置くかを表現する規則を定義する文。

具体例・直感:
小節の中で「何分の何の位置で鳴るか」を番号で指定するイメージで、音符のタイミングを格子状に表している。

^sec06-19

### 第20文
sentence_id: sec06-20

> TEMPO describes the speed of a song at the beat-level, and takes values from 17 to 194 BPM, with an interval of 3.

日本語訳:
TEMPO は拍レベルで曲の速さを表し、17 から 194 BPM までを 3 BPM 刻みで取る。

解説:
要点:
TEMPO トークンはテンポを離散化して表し、扱う範囲と刻み幅が決まっている。

論文全体での役割:
実装上、テンポをどの粒度で符号化するかを定義する文。

具体例・直感:
たとえば 120 BPM や 123 BPM のように、細かすぎない一定間隔の候補からテンポを選ばせることで、モデルが曲の速さを扱いやすくしている。

^sec06-20

### 第21文
sentence_id: sec06-21

> Lastly, we have theme-related tokens: T HEME-START and T HEME - END.

日本語訳:
最後に、テーマ関連のトークンとして `THEME-START` と `THEME-END` があります。

解説:
要点:
テーマの開始と終了を示す特殊トークンを導入している。

論文全体での役割:
ピアノ表現の語彙に追加される特殊トークンの説明を締めくくる。

具体例・直感:
文章でいう開始タグ・終了タグのように、どこからどこまでがテーマかをモデルに知らせる。

^sec06-21

### 第22文
sentence_id: sec06-22

> (Following the convention in prompt-based models, we do not use the two theme tokens in the prompt-based baseline.) In total, our vocabulary for the piano contains 730 unique tokens.9 The songs in our dataset have ∼95 bars on average, which translate to 5,249 tokens per song on average using the piano representation.

日本語訳:
（プロンプトベースのモデルの慣例に従い、プロンプトベースのベースラインではこの 2 つのテーマトークンは使わない。）合計すると、ピアノ用の語彙は 730 種類のユニークトークンからなる。データセット中の楽曲は平均で約 95 小節あり、ピアノ表現では 1 曲あたり平均 5,249 トークンに相当する。

解説:
要点:
ベースラインではテーマトークンを省き、ピアノ表現の語彙数と平均系列長の大きさを示している。

論文全体での役割:
実装上の前提とデータ規模を数値で示し、後の訓練設定の理解を支える。

具体例・直感:
楽曲は小節数で見るとそれほど長くなくても、トークン化すると何千個にも膨らむので、モデルが扱う系列はかなり長い。

^sec06-22

### 第23文
sentence_id: sec06-23

> Accordingly, a 512-token sequence employed in model training (i.e., x1:T ) contains about nine bars on average.

日本語訳:
したがって、モデル訓練で用いる 512 トークンの系列（すなわち $x_{1:T}$）には、平均で約 9 小節が含まれます。

解説:
要点:
512 トークンの学習用コンテキストは、平均すると約 9 小節分に対応する。

論文全体での役割:
訓練時にモデルが一度に見る音楽的文脈の長さを具体化する。

具体例・直感:
512 トークンは曲全体ではなく、楽曲の一部だけを切り出した短い窓だと分かる。

^sec06-23

### 第24文
sentence_id: sec06-24

> A two-bar conditioning fragments (i.e., c1:τ ) contains 121.9 tokens on average.

日本語訳:
2 小節の条件付けフラグメント（すなわち $c_{1:\tau}$）には、平均で 121.9 トークンが含まれます。

解説:
要点:
2 小節の条件入力は、約 122 トークン規模である。

論文全体での役割:
条件付けに使う入力断片の大きさを定量化する。

具体例・直感:
最初の 2 小節を与えるだけでも、トークン化すると 100 個超の情報量になる。

^sec06-24

### 第25文
sentence_id: sec06-25

> 9Because we use 512-token sequences as input, rather than the whole pieces, We do not have EOS (i.e., end-of-song) tokens [22].

日本語訳:
512トークン列を入力として用いており、楽曲全体をそのまま入力するわけではないため、EOS（end-of-song）トークンは持たない[22]。

解説:
要点:
512トークン単位で処理する設計なので、終了を表すトークンを使っていない。

論文全体での役割:
入力表現と生成方式の制約を説明し、この節の実装上の前提を示す。

具体例・直感:
曲全体ではなく固定長の断片を見て学習するので、モデル側に「ここで終わり」という印を入れる必要がない、ということ。

^sec06-25

### 第26文
sentence_id: sec06-26

> Hence, our models generate endless pieces following a given condition at inference time.

日本語訳:
そのため、推論時には、与えられた条件に従って、モデルは終わりのない楽曲を生成する。

解説:
要点:
EOSがないので、条件を与えると生成は自然に続き、明示的な終了はしない。

論文全体での役割:
前文の設計が推論時のふるまいにどうつながるかを述べる。

具体例・直感:
止める合図がない自動生成のイメージで、こちらが切るまで音楽が出続ける。

^sec06-26

### 第27文
sentence_id: sec06-27

> In our evaluation, we truncate them at the 64-th bar.

日本語訳:
評価では、それらを64小節目で打ち切る。

解説:
要点:
無限に続く生成を評価可能にするため、出力長を64小節で制限している。

論文全体での役割:
実験評価のための具体的な打ち切り規則を与える。

具体例・直感:
実際には終わりがないので、比較のために「ここまで」を機械的に決めて測る。

^sec06-27

### 第28文
sentence_id: sec06-28

> While the piano representation is used in the Transformer models for generation, we need a separate melody representa- tion to be used in the contrastive-learning based retrieval model for finding thematic conditioning material.

日本語訳:
生成にはTransformerモデルでピアノ表現を使う一方で、対照学習に基づく検索モデルでは、主題に沿った条件付け素材を見つけるために、別のメロディ表現が必要になる。

解説:
要点:
生成モデルと検索モデルでは目的が違うため、同じ表現ではなく用途に応じた別表現を使う。

論文全体での役割:
生成用表現と検索用表現を分ける理由を説明し、モデル設計の切り分けを示す。

具体例・直感:
曲を生成するときは和音や伴奏も含めたピアノ表現が便利だが、似たテーマを探す検索ではメロディだけのほうが対応づけしやすい。

^sec06-28

### 第29文
sentence_id: sec06-29

> For the melody representation, we add a REST token as another instance of NOTE-PITCH.

日本語訳:
メロディ表現では、RESTトークンを NOTE-PITCH の別のインスタンスとして追加する。

解説:
要点:
REST を音高トークンと同じ枠組みで扱い、メロディの語彙を拡張している。

論文全体での役割:
メロディ表現の具体的なトークン設計を説明する実装上の詳細。

具体例・直感:
休符も「ひとつの音符の種類」として数えると、表現形式をそろえやすい。

^sec06-29

### 第30文
sentence_id: sec06-30

> In this way, the ending a note would be exactly the beginning of a new note (including REST), as the melody is monophonic.

日本語訳:
このようにすると、メロディは単旋律なので、ある音符の終わりは次の新しい音符（REST を含む）の始まりとちょうど一致する。

解説:
要点:
単旋律では音符同士が重ならないため、終端と次の開始を一続きに扱える。

論文全体での役割:
前のトークン設計が妥当である理由を補足している。

具体例・直感:
1本のメロディでは、今の音が終わった瞬間に次の音か休符が始まる、という感覚に近い。

^sec06-30

### 第31文
sentence_id: sec06-31

> Accordingly, we can faithfully represent a melody without metric-related tokens.

日本語訳:
したがって、拍に関するトークンを使わなくても、メロディを忠実に表現できる。

解説:
要点:
メトリック情報を明示しなくても、メロディの表現は十分に保てる。

論文全体での役割:
表現簡略化の結論を述べている。

具体例・直感:
休符と音符の並びだけで進行を表せるなら、拍の印を別に入れなくても意味が通る。

^sec06-31

### 第32文
sentence_id: sec06-32

> In our dataset, the average length of such a melody sequence, which is fed to the embedding model, is 24.3 tokens.

日本語訳:
私たちのデータセットでは、このようなメロディ系列を埋め込みモデルに入力したときの平均長は 24.3 トークンである。

解説:
要点:
対象のメロディ系列は平均すると比較的短く、約24トークン程度である。

論文全体での役割:
データセットの統計を示して、入力規模の感覚を与えている。

具体例・直感:
1つのメロディが平均24トークンなら、モデルが扱う列はそれほど長くないと分かる。

^sec06-32

### 第33文
sentence_id: sec06-33

> 10 Table I lists the token types and the number of unique tokens for each type in our token representation of the piano and the melody, respectively.

日本語訳:
表 I には、ピアノとメロディのトークン表現について、それぞれのトークンの種類と各種類ごとの異なりトークン数が示されている。

解説:
要点:
ピアノとメロディの離散表現が、どの種類のトークンを何個持つかを一覧で整理している。

論文全体での役割:
実装詳細として、入力表現の設計を具体的に示す。

具体例・直感:
たとえば音高や長さなどのカテゴリごとに、どれだけの離散値を使うかを見せている。

^sec06-33

### 第34文
sentence_id: sec06-34

> C.

日本語訳:
C.

解説:
要点:
Implementation Details 内の小節見出しで、以降の設定説明を導入する。

論文全体での役割:
節の区切りを示す見出し。

具体例・直感:
ここからモデル設定や学習条件の話に切り替わる。

^sec06-34

### 第35文
sentence_id: sec06-35

> Model settings We use a 6-layer encoder and a 6-layer decoder (i.e., L = 6 ) for both the basic seq2seq Transformer and the proposed Theme Transformer.

日本語訳:
モデル設定: 基本的な seq2seq Transformer と提案する Theme Transformer の両方に対して、6層のエンコーダと6層のデコーダ（すなわち $L=6$）を用いる。

解説:
要点:
比較する両モデルの深さをそろえ、同条件で評価している。

論文全体での役割:
実験設定の主要ハイパーパラメータを明示する。

具体例・直感:
モデルの違いだけを見たいので、層数は同じにして公平に比べている。

^sec06-35

### 第36文
sentence_id: sec06-36

> Both are theme-conditioned.

日本語訳:
どちらもテーマ条件付きである。

解説:
要点:
両モデルに共通してテーマ情報を与えている。

論文全体での役割:
比較実験で共通条件を明確にし、差分の解釈をしやすくする。

具体例・直感:
入力に同じテーマを与えることで、性能差が『テーマを使ったかどうか』ではなく構造の違いから来ると分かる。

^sec06-36

### 第37文
sentence_id: sec06-37

> In addition, we implement a baseline prompt-conditioned Transformer decoder [13], [17] that also has 6 layers.

日本語訳:
さらに、6層を持つベースラインのプロンプト条件付き Transformer デコーダ [13], [17] も実装する。

解説:
要点:
提案法と比較するために、同じく6層のプロンプト条件付き Transformer デコーダをベースラインとして用意する。

論文全体での役割:
比較対象となる基準モデルを定義する。

具体例・直感:
プロンプトを入力に受けて生成する既存型のデコーダを置き、提案手法が本当に効いているかを比べるための土台にしている。

^sec06-37

### 第38文
sentence_id: sec06-38

> All the models are trained with the Adam optimizer ( β1 =.9,β 2 =.99) [66] and teacher forcing to minimize the training negative log-likelihood,− ∑T t=1 logp(xt|x<t), where T = 512, using 2× 10−4 learning rate and a batch size of 8.

日本語訳:
すべてのモデルは、Adam オプティマイザ（β1=.9, β2=.99）[66] と teacher forcing を用いて、学習損失の負の対数尤度 −∑_{t=1}^{T} log p(x_t|x_{<t}) を最小化するように学習した。ここで T=512 であり、学習率は 2×10^{-4}、バッチサイズは 8 である。

解説:
要点:
学習は Adam と teacher forcing で行い、系列長512、学習率2×10^{-4}、バッチサイズ8で負の対数尤度を最小化した。

論文全体での役割:
学習手順と最適化条件を明示して再現性を確保する。

具体例・直感:
正解系列を前に与えながら次のトークンを当てさせる標準的な学習で、モデルには512長の文脈を使わせている。

^sec06-38

### 第39文
sentence_id: sec06-39

> All our models have 8 heads for multi-head attention, 256 hidden dimensions, 1,024-dim feed-forward layers, and GeLU as the activation function.

日本語訳:
すべてのモデルは、多頭注意のヘッド数を8、隠れ次元を256、フィードフォワード層を1,024次元、活性化関数を GeLU とした。

解説:
要点:
モデルの共通アーキテクチャ設定は、8ヘッド・256次元・1,024次元のFFN・GeLUである。

論文全体での役割:
モデル容量と構成を定める実装条件を示す。

具体例・直感:
Transformer の幅や注意ヘッド数をそろえることで、性能差を設計の違いとして比較しやすくしている。

^sec06-39

### 第40文
sentence_id: sec06-40

> The total number of trainable parameters is 11M for the basic seq2seq model and the proposed Theme Transformer, and is 5M for the prompt-based decoder-only baseline.

日本語訳:
学習可能パラメータ数は、基本の seq2seq モデルと提案する Theme Transformer が 1,100 万個で、プロンプトベースの decoder-only ベースラインは 500 万個である。

解説:
要点:
提案法と基本 seq2seq は同規模の11Mパラメータで、decoder-only ベースラインはより小さい5Mパラメータである。

論文全体での役割:
モデル規模の比較を示し、実験結果の解釈を補助する。

具体例・直感:
提案法の方が単に大きいから強いわけではないことを示し、ベースラインとの公平な比較の前提を与えている。

^sec06-40

### 第41文
sentence_id: sec06-41

> The training NLL of all these three models drops below 0.55 in roughly two days when being trained separately on an NVIDIA V100 GPU.

日本語訳:
これら3つのモデルの訓練NLLは、NVIDIA V100 GPU上でそれぞれ別々に学習すると、約2日で0.55未満まで下がる。

解説:
要点:
3つのモデルはいずれも、個別学習で約2日あれば訓練損失が0.55未満まで低下する。

論文全体での役割:
この節で、提案モデル群の学習時間と収束の速さを示し、実験設定の現実性を補足する。

具体例・直感:
個別に学習しても、だいたい2日で十分小さい損失に到達するという目安を与えている。

^sec06-41

### 第42文
sentence_id: sec06-42

> While the theme regions in the training data are all two-bar long, it turns out that the theme-based models also learn to have each generated theme region to be in two bars.

日本語訳:
訓練データ中のテーマ区間はすべて2小節の長さだが、実際にはテーマベースのモデルも、生成する各テーマ区間を2小節にすることを学習する。

解説:
要点:
モデルは、訓練データにある2小節という構造を自力で学び、生成時にも同じ長さを保つ。

論文全体での役割:
データ中の構造がモデルにどのように学習されるかを示し、テーマベース設計の有効性を裏づける。

具体例・直感:
お手本がいつも2小節なら、モデルも自然に「テーマは2小節で切るもの」と覚える、ということ。

^sec06-42

### 第43文
sentence_id: sec06-43

> For the training data, to ensure that the parameters associ- ated with cross-attention can be updated every training step, we select the 512-token sequences including either a T HEME - START or T HEME-END for the two theme-based models, ending up having 2,529 sequences for training.

日本語訳:
訓練データでは、cross-attentionに関係するパラメータが各学習ステップで更新されるように、2つのテーマベースモデルについてはTHEME-STARTまたはTHEME-ENDを含む512トークンの系列を選び、最終的に学習用シーケンスは2,529本となった。

解説:
要点:
cross-attentionの学習信号が毎ステップ入るよう、テーマ境界トークンを含む512トークン系列だけを選んで学習データを作っている。

論文全体での役割:
テーマベースモデルの学習データをどう抽出したかを説明する実装詳細である。

具体例・直感:
テーマの始まりや終わりが入っていないと学べないので、そうした区間を意図的に集めている。

^sec06-43

### 第44文
sentence_id: sec06-44

> However, for the prompt-based model, theme-related tokens are not used at all, so we follow the convention in the literature and pick 2,529 random subsequences of the training pieces for training the prompt-based model.

日本語訳:
しかし、prompt-based modelではテーマ関連のトークンはまったく使わないため、文献の慣例に従って、学習用の曲からランダムに2,529個の部分系列を選んでこのモデルを学習する。

解説:
要点:
prompt-based modelはテーマ記号を使わないので、テーマ条件付きではなくランダムな部分系列で学習する。

論文全体での役割:
テーマベースモデルとの対比として、prompt-based modelの学習方法を定義している。

具体例・直感:
テーマの区切りを手がかりにできないため、普通のランダム切り出しで学習するのが自然だということ。

^sec06-44

### 第45文
sentence_id: sec06-45

> In the inference phase, the prompt-based model uses the theme condition as the prefix of the sequence to be generated.

日本語訳:
推論段階では、プロンプトベースのモデルは、生成する系列の接頭辞としてテーマ条件を用いる。

解説:
要点:
テーマ条件を入力の先頭に置いて、その続きとして生成を始める。

論文全体での役割:
プロンプトベースモデルの推論時の条件付け方法を説明する。

具体例・直感:
テーマを最初の種として与え、その後ろをモデルに自然につなげさせるイメージ。

^sec06-45

### 第46文
sentence_id: sec06-46

> Therefore, the generated piece of the prompt-based model always start from a theme region.

日本語訳:
したがって、プロンプトベースのモデルが生成する楽曲断片は、必ずテーマ領域から始まる。

解説:
要点:
プロンプトとしてテーマを前置するため、出力の冒頭はテーマ部分に固定される。

論文全体での役割:
前文の推論方式がもたらす結果を述べている。

具体例・直感:
出力の最初の小節が常にテーマになるので、比較の起点が揃う。

^sec06-46

### 第47文
sentence_id: sec06-47

> However, this is not the case for the theme-based models, because the models may not 10We note that, the pieces generated by our Transformer models are sequences of the piano tokens using the vocabulary on the left hand side of Table I.

日本語訳:
しかし、テーマベースのモデルではそうではない。というのも、生成の冒頭でテーマ条件をそのままコピーするとは限らないからである。

解説:
要点:
テーマベースモデルは、出力の先頭がテーマ条件に固定されるわけではない。

論文全体での役割:
プロンプトベースとの対比を通して、テーマベースの生成挙動の違いを示している。

具体例・直感:
原文は脚注が割り込んで少し崩れているが、主旨は『テーマベースは先頭をテーマ条件で固定しない』という対比。

^sec06-47

### 第48文
sentence_id: sec06-48

> To get the melody embedding of two-bar fragments of the generated pieces for computing the objective metrics theme inconsistency and theme uncontrollability (cf.

日本語訳:
生成された楽曲断片の2小節フラグメントからメロディ埋め込みを得て、客観指標 theme inconsistency と theme uncontrollability を計算するために（第VII-A節参照）

解説:
要点:
評価指標を算出するために、生成物を2小節単位で埋め込み化する前処理を行う。

論文全体での役割:
客観評価指標の計算手順に入る導入文。

具体例・直感:
文は途中で切れているが、2小節ごとに切り出した音楽をベクトル化して、テーマからどれだけ外れたかを測る準備だと読める。

^sec06-48

### 第49文
sentence_id: sec06-49

> Section VII-A), we need to “translate” the tokens to what described on the right hand side of Table I.

日本語訳:
第 VII-A 節では、トークンを Table I の右側に示した表記へ「変換」する必要がある。

解説:
要点:
生成トークンを、表で定義した可読な表現に読み替える必要がある。

論文全体での役割:
この節で、評価や比較のためにトークン列をどう整えるかという前提を置いている。

具体例・直感:
内部のトークン列をそのまま見るのではなく、音高や長さが分かる形に戻して扱うということ。

^sec06-49

### 第50文
sentence_id: sec06-50

> In doing so, we pick the melody notes in the generated pieces, add REST tokens when appropriate, and then discard tokens other than pitch-and duration-related ones. choose to exactly copy the theme condition in the beginning of its generation.

日本語訳:
その際、生成された楽曲からメロディ音を抽出し、必要に応じて `REST` トークンを追加し、ピッチとデュレーションに関係するもの以外のトークンは削除する。さらに、テーマベースのモデルでは、生成の冒頭でテーマ条件をそのままコピーすることにしている。

解説:
要点:
メロディ音と休符だけを残して出力を整形し、テーマ条件の与え方も固定している。

論文全体での役割:
Table I に合わせて、生成結果をどのトークンだけで表すかと、テーマ条件をどう扱うかを説明している。

具体例・直感:
曲全体から旋律だけを抜き出して不要な要素を落とし、出だしの条件は同じ形にそろえるイメージ。

^sec06-50

### 第51文
sentence_id: sec06-51

> Such a difference is fine in practical applica- tions, but it may render the comparison between the generated pieces in the listening test inconvenient or difficult.

日本語訳:
このような違いは実用上は問題ないが、リスニングテストで生成された楽曲同士を比較する際には不便で、比較しにくくなる可能性がある。

解説:
要点:
実装上は許容できても、主観評価では比較性を損なう。

論文全体での役割:
前文の処理方針が、評価実験では不都合になりうることを説明している。

具体例・直感:
現場では困らない微妙な差でも、耳で比べる場面では出だしの違いが邪魔になる。

^sec06-51

### 第52文
sentence_id: sec06-52

> Therefore, in our implementation, we use a T HEME-START token as the prefix of the sequence to be generated for the theme-based models at inference time.

日本語訳:
そのため、実装では推論時にテーマベースのモデルが生成する系列の先頭に `THEME-START` トークンを置く。

解説:
要点:
テーマ条件付き生成の開始位置を示す専用トークンを入れて、入力形式をそろえている。

論文全体での役割:
前文の比較上の問題を避けるための具体的な実装判断を示している。

具体例・直感:
合図のラベルを先頭に付けて、ここからテーマ条件付きの生成だと分かるようにする。

^sec06-52

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
