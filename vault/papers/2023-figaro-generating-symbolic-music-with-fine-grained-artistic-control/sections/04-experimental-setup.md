---
paper_id: paper-2023-figaro-generating-symbolic-music-with-fine-grained-artistic-control
section_id: experimental-setup
section_order: 4
title: Experimental Setup
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 28
created: 2026-04-18
updated: 2026-04-18
---

# Experimental Setup

## 精読

### 第1文
sentence_id: sec04-01

> REMI+ Input Representation.

日本語訳:
REMI+ 入力表現。

解説:
要点:
この節で扱う入力表現の名称を示している。

論文全体での役割:
実験設定で、モデルに与える音楽データの記法（REMI+）を導入するための見出し。

具体例・直感:
実験の前提として、料理する前に材料の単位を決めるのと同じく、ここでは"どんな形式で音を表すか"を先に固定する。

^sec04-01

### 第2文
sentence_id: sec04-02

> The Revamped MIDI (REMI) representation (Huang & Yang, 2020) is a beat-based input representation, which has recently been shown to give better sample quality than traditional time-based representation.

日本語訳:
リビルド MIDI（REMI）表現（Huang と Yang, 2020）は拍ベースの入力表現であり、これは最近、従来の時間ベース表現よりも高いサンプル品質を与えることが示されている。

解説:
要点:
従来の時間刻み表現より、拍単位で扱うREMIの方が生成音楽の質が良い。

論文全体での役割:
実験でREMIを採用する根拠を示し、入力設計の選択理由を正当化している。

具体例・直感:
秒単位では「0.5秒後」のような絶対時間より、音楽では「小節内の何拍目か」を基準にした方がリズムのまとまりが捉えやすく、より自然な生成につながる。

^sec04-02

### 第3文
sentence_id: sec04-03

> REMI represents notes with four consecutive tokens encoding note position, pitch, velocity and duration and also includes chord and tempo events.

日本語訳:
REMIは、音符を4つの連続トークン（音符位置、音高、ベロシティ、長さ）で表し、加えてコードとテンポのイベントも含める。

解説:
要点:
音楽情報を離散トークン列として統一し、音高・強さ・長さといった局所情報に加え和声や速度情報も同時に符号化する。

論文全体での役割:
REMIの具体的な符号化仕様を定義し、後続の生成モデル入力（シーケンス）を決める核心部分。

具体例・直感:
例えば「3拍目・ド（C4）・ベロシティ80・4分音符長・和音イベントCmaj7・テンポ120」というように、複数の要素を順番に並べて言語の文のように読めるようにする。

^sec04-03

### 第4文
sentence_id: sec04-04

> In order to make it applicable to any general MIDI piece, we extend REMI by adding instrument and time-signature information, yielding REMI+.

日本語訳:
一般的などのMIDI作品にも適用できるようにするため、我々はREMIを拡張して楽器情報と拍子情報を追加し、REMI+を作った。

解説:
要点:
楽器や拍子の情報を追加し、対象音楽の種類を広げる改良版入力表現を導入した。

論文全体での役割:
REMIを実験対象コーパス全体に適合させるための拡張として、再現性と汎化可能性を高める設計を明示する。

具体例・直感:
例えばピアノ曲だけでなくドラムや管楽器を含む編成でも、楽器トークンがあればどの音がどの楽器かを区別でき、拍子トークンがあれば3/4拍子や4/4拍子の違いを正しく扱える。

^sec04-04

### 第5文
sentence_id: sec04-05

> We add tokens encoding the time signature of a given bar at the beginning of each bar and instrument tokens at the beginning of each note, thus making it suitable for multi-time-signature, multi-track modelling tasks.

日本語訳:
各小節の先頭にその小節の拍子を表すトークンを追加し、各音符の先頭に楽器トークンを追加することで、拍子が複数ある場合や複数トラックを扱うタスクにも適した形式とした。

解説:
要点:
モデル入力列に拍子情報と楽器情報を明示的に埋め込み、構造的に異なる楽曲条件（多拍子・多トラック）を一つのトークン列として扱えるようにした。

論文全体での役割:
実験設定で、楽譜をトークン列に変換する際の表現設計を定義し、多様なリズム構造と編成を再現できるベースを作る部分。

具体例・直感:
小説で言えば章の見出しと登場人物名を先に書くように、各小節の文脈（拍子）と各音符の主語（楽器）を先に示しておくと、後続の記述を誤読しにくくなる。

^sec04-05

### 第6文
sentence_id: sec04-06

> We also increase the temporal resolution of note positions from 4 to 12 sub-beats per quarter note.

日本語訳:
また、音符位置の時間分解能を、4分音符を4分割するから12分割する（4→12サブビート／4分音符）に拡張した。

解説:
要点:
リズム位置の離散表現を細かくして、より短い時間差や中間的な位相を表現できるようにした。

論文全体での役割:
時間量子化の仕様を明確化し、後続で議論される音符タイミング表現の精度向上を支える実験設定の変更点。

具体例・直感:
1小節を粗い目盛りだけで書くと、きれいに割り切れない位置が消えてしまうが、目盛りを3倍に細かくすると、以前は書けなかったタイミングを整数目盛りで表せるようになる。

^sec04-06

### 第7文
sentence_id: sec04-07

> This allows for precise quantization of triplets in addition to sixteenths, which was previously not possible.

日本語訳:
これにより、これまで不可能だった16分音符に加えて三連符も正確に量子化できるようになった。

解説:
要点:
高い時間解像度により、16分音符だけでなく三連符のような3分割リズムをも誤差なくトークン化可能となる。

論文全体での役割:
先の分解能拡張の効果を示し、なぜこの変更が重要かを実験手法として正当化する記述。

具体例・直感:
たとえば4分音符を12等分すれば、16分音符は3ステップ、三連符は4ステップで扱えるので、どちらも"正確な整数位置"で表現できる。

^sec04-07

### 第8文
sentence_id: sec04-08

> For exact details on quantization and tokenization, we refer to Appendix B.

日本語訳:
量子化とトークン化の正確な手順については、付録Bを参照してほしい。

解説:
要点:
量子化・トークン化の詳細実装は本文の流れを遮らないよう付録に委譲している。

論文全体での役割:
本文は高レベル方針だけ示し、再現性に必要な細部は補遺にまとめるための参照案内として機能する。

具体例・直感:
料理レシピ本文で「詳しい分量は別ページ」とするように、ここは主要な考え方だけ提示して、具体的な手順は付録で確認する形になっている。

^sec04-08

### 第9文
sentence_id: sec04-09

> A limitation left unaddressed by REMI+ is the inability to encode expressive performances, which requires frequent shifts in tempo or small time offsets.

日本語訳:
REMI+では未解決の制約として、頻繁なテンポ変化やわずかな時間ずれを伴う表現的な演奏を符号化できないことが挙げられる。

解説:
要点:
REMI+表現では、演奏の細かなタイミング変化を十分に表せないという限界を明示している。

論文全体での役割:
実験設定の前提条件を示し、この研究が扱う対象（表現性能を持つ音楽生成）に対し、既存表現がなぜ不足かを示している。

具体例・直感:
例えば、演奏者が「少し遅らせて」「少しずつ加速する」といった揺らぎを付けるとき、REMI+の離散トークンだけではこの微妙な差を保持しにくい。

^sec04-09

### 第10文
sentence_id: sec04-10

> Time-based representations are still preferred for that setting.

日本語訳:
そのような設定では、時間ベースの表現が依然として好まれる。

解説:
要点:
表現的演奏を扱うには、時間分解能の高い表現（time-based representation）が依然として有効であると述べている。

論文全体での役割:
上の限界に対する代替方針を示し、実験で採用する表現形式を選ぶ根拠を与えている。

具体例・直感:
テンポ変化や微小ずれを扱うなら、音符イベントだけでなく『いつ』起きたかを細かく持つ形式が必要になる。

^sec04-10

### 第11文
sentence_id: sec04-11

> In our experiments, we tokenize MIDI files using the REMI+ input representation and train FIGARO on the proposed objective using the combination of the proposed expert and latent description functions.

日本語訳:
本実験では、MIDIファイルをREMI+入力表現でトークン化し、提案する評価関数のもとで、提案するエキスパート関数と潜在記述関数の組み合わせを用いてFIGAROを学習した。

解説:
要点:
実験のデータ前処理と学習設定を定義しており、REMI+トークン化＋2種類の関数の結合を目的関数として採用したことを示している。

論文全体での役割:
この節の実験プロトコルを具体化し、再現性のある学習条件を示す中心文。

具体例・直感:
入力はまずMIDIをREMI+トークン列に変換し、モデルは『どのように生成するか（エキスパート）』と『潜在記述をどう利用するか』の両方を考慮して最適化される。

^sec04-11

### 第12文
sentence_id: sec04-12

> Description-to-Sequence Model.

日本語訳:
記述からシーケンスへの変換モデル。

解説:
要点:
この項目は「Description-to-Sequence Model（記述→列変換モデル）」というモデルクラス／設定を示す見出し文である。

論文全体での役割:
実験の対象モデルを明示し、その後の設計説明へ接続する橋渡し役。

具体例・直感:
テキストの説明文を受け取り、音楽のトークン列を生成するモデルという、言語翻訳のような変換タスクとして扱う考え方。

^sec04-12

### 第13文
sentence_id: sec04-13

> We use the original Transformer auto-encoder (Vaswani et al., 2017) architecture with 4 encoder and 6 decoder layers as the sequence-to-sequence backbone.

日本語訳:
我々は、シーケンス間変換のバックボーンとして、エンコーダ4層・デコーダ6層の元のTransformerオートエンコーダ（Vaswaniら, 2017）を用いる。

解説:
要点:
実験の基盤モデルをVaswaniらの標準的なTransformer構成（4層エンコーダ、6層デコーダ）に固定している。

論文全体での役割:
この節の実験条件を定める前提モデルの説明。比較対象の公平性を担保するための土台を明示している。

具体例・直感:
新しい工夫（説明表現）だけの効果を見るため、よく使われる既定の設計を使う。要するに、料理で味付けだけ変えて違いを見ようとして、鍋そのものは同じにしている状態。

^sec04-13

### 第14文
sentence_id: sec04-14

> Three separate models are trained using the proposed description-to-sequence objective (Equation 2) using either Fexpert(x), Flearned(x) or a combination of both descriptions.

日本語訳:
提案するdescription-to-sequence目的関数（式2）を用いて、$F_{expert}(x)$、$F_{learned}(x)$、あるいは両方を用いた3種類のモデルを訓練する。

解説:
要点:
説明情報の種類を3条件に分けて、同じ学習目標のもとで別々に評価できるようにしている。

論文全体での役割:
説明関数の寄与を切り分けるための主要な実験設定。モデル間比較の枠組みを提示する。

具体例・直感:
「専門家定義の説明だけ」「学習済み説明だけ」「両方同時」の3つを独立に走らせると、どれが性能向上に効くかを直接比較できる。

^sec04-14

### 第15文
sentence_id: sec04-15

> Combining descriptions is done by simply summing their respective learned token embeddings.

日本語訳:
説明を組み合わせる際には、それぞれの学習済みトークン埋め込みを単純に加算して統合する。

解説:
要点:
複数説明の統合方法は、複雑な融合ではなく単純な和による結合である。

論文全体での役割:
モデル入力の具体的な実装手法を明らかにし、結果解釈の再現性を高める。

具体例・直感:
各説明からの表現ベクトルが同じ空間にあると見なして足し合わせるので、特徴の足し算で“合成した注釈”を作るイメージ。

^sec04-15

### 第16文
sentence_id: sec04-16

> The model architecture is kept deliberately simple, so as to be able to accurately assess the effectiveness of the various description functions.

日本語訳:
各種説明関数の有効性を正確に評価できるようにするため、モデルアーキテクチャは意図的にシンプルに保っている。

解説:
要点:
効果検証を説明関数の差に限定するため、モデル構造の複雑化を避けている。

論文全体での役割:
実験設計上の意図を示し、後続の結果の因果解釈（説明関数起因であること）を強くする。

具体例・直感:
余計な工夫を入れると「どこが良くなったのか」が分かりづらくなるため、構成を素朴にして比較をクリーンにしている。

^sec04-16

### 第17文
sentence_id: sec04-17

> Further details and hyperparameters are given in Appendix A.

日本語訳:
追加の詳細およびハイパーパラメータは付録Aに示されている。

解説:
要点:
実験の詳しい設定値は本文ではなく付録Aにまとめられていることを示している。

論文全体での役割:
実験設定全体の再現性を確保するため、補助情報の保管場所を示す。

具体例・直感:
本編は主要設定だけを簡潔に述べ、数値の詰めなどは付録を見れば検証可能になる。

^sec04-17

### 第18文
sentence_id: sec04-18

> VQ-V AE Model.

日本語訳:
VQ-VAEモデル。

解説:
要点:
この節でバー単位のVQ-VAEモデルに関する実験設定を紹介する。

論文全体での役割:
Experimental Setup内で次のサブセクションを立て、対象モデルを明示する。

具体例・直感:
「ここから先は通常のVQ-VAE構成をどう変えて使うか」を説明する見出しと考える。

^sec04-18

### 第19文
sentence_id: sec04-19

> For our bar-level VQ-V AE model, we use the same Transformer auto-encoder backbone but with an additional quantization bottleneck consisting of 16 latent codes with a shared codebook of size 2048 between the encoder and decoder.

日本語訳:
我々のバー単位VQ-VAEモデルでは、同じTransformerオートエンコーダのバックボーンを用いるが、16個の潜在コードからなる追加の量子化ボトルネックを設け、エンコーダとデコーダでサイズ2048の共有コードブックを用いる。

解説:
要点:
バーごとの表現に対して、連続表現の代わりに固定サイズの共有離散辞書（2048語）と16個の潜在コードを通じた量子化を追加する。

論文全体での役割:
モデル構造の核心的な違いを示し、比較実験で「なぜこのモデルが他と異なるか」を定義する。

具体例・直感:
音楽の小節を連続ベクトルとして圧縮する代わりに、16個のトークンIDの形に圧縮し、そのIDを辞書(2048語)で共通管理することで、符号化と復元を整合させる。

^sec04-19

### 第20文
sentence_id: sec04-20

> The model is trained on reconstruction for individual bars.

日本語訳:
このモデルは、各小節単位での再構成を目的として学習される。

解説:
要点:
学習目標は小節ごとの再構成性能であり、楽曲全体生成や予測ではなく再構成タスクに特化している。

論文全体での役割:
訓練目的を明示し、バー単位モデルの実験設計を閉じる。

具体例・直感:
楽曲を小節に分け、各小節を入力から復元できるかを繰り返し練習するタスクとして理解すると、局所的な音楽構造の再現性を重視した学習になる。

^sec04-20

### 第21文
sentence_id: sec04-21

> Note that training FIGARO is a two-stage process: In the first step, we train the VQ-V AE for feature extraction, which is later used to computeFlearned(x).

日本語訳:
FIGARO の訓練は2段階で行われる。まず第1段階として、後で $F_{learned}(x)$ を計算する際に用いる特徴抽出のために VQ-VAE を学習する。

解説:
要点:
FIGARO は、まず特徴抽出器（VQ-VAE）を先に学習し、その出力を用いて後続のモデル学習を行う2段階構成である。

論文全体での役割:
この節の実験設定の冒頭として、提案手法の学習全体の流れを定義し、後続の訓練手順の前提を示している。

具体例・直感:
生成モデルを訓練する前に、音楽を離散表現へ写す「圧縮器」を先に作っておき、次にその固定表現を使って生成器を学習する、と考えると理解しやすい。

^sec04-21

### 第22文
sentence_id: sec04-22

> The VQ-V AE model is frozen during training of the description-to-sequence model.

日本語訳:
記述子から系列への生成モデルの訓練中は、VQ-VAE モデルを固定（フリーズ）する。

解説:
要点:
VQ-VAE は description-to-sequence モデルの訓練時には更新せず、学習されるのは説明文から系列を生成する側だけである。

論文全体での役割:
訓練手順の重要な設計決定を明記し、学習の安定性と再現性に関わる実験条件を示している。

具体例・直感:
先に作った辞書（離散表現空間）をロックしておくことで、翻訳側モデルが「表現のルール」を学ぶだけに集中し、ルール自体が同時に変化して困難になることを防ぐ。

^sec04-22

### 第23文
sentence_id: sec04-23

> Training Setup.

日本語訳:
学習設定。

解説:
要点:
この見出しはこれから訓練条件を詳述する部分の開始を示している。

論文全体での役割:
実験章の中で、データ設定・最適化条件・ハイパーパラメータに関する記述が始まる節タイトルとしての役割を果たす。

具体例・直感:
論文のストーリー上、「何を、どの条件で、どのように学習したか」を整理するための区切りとしてのラベル。

^sec04-23

### 第24文
sentence_id: sec04-24

> We use the LakhMIDI dataset (Raffel, 2016) as training data in all of our experiments, which to the best of our knowledge is the largest publicly available symbolic music dataset.

日本語訳:
私たちは全実験で学習データとして LakhMIDI データセット（Raffel, 2016）を使用した。これは、私たちの知る限り、公開されているシンボリック音楽データセットの中で最も規模が大きいものである。

解説:
要点:
実験はすべてLakhMIDIのみを共通データとして使用し、公開済みシンボリック音楽データで最大級の規模を採用している。

論文全体での役割:
比較可能性とデータの妥当性を確保するため、使用データセットを明示し、実験全体の土台を規定している。

具体例・直感:
複数の小規模データではなく、大規模で多様な共通データを使うことで、提案手法の性能差が偶然のデータ偏りでないことを減らし、再現性を高める。

^sec04-24

### 第25文
sentence_id: sec04-25

> We use a 80%-10%-10% training-validation-test split.

日本語訳:
我々は、訓練・検証・テストを80%-10%-10%に分割して使用する。

解説:
要点:
モデル学習用、ハイパーパラメータ調整用、最終評価用にデータを固定比率で分割し、過学習と汎化性能を分けて測る前提を置く。

論文全体での役割:
実験設計の最初に、データ分割ルールを明示して評価の妥当性と再現性を担保する記述。

具体例・直感:
たとえば100曲あるとき80曲で学習、10曲で検証、10曲で未知データ評価を行うと、見たことのない曲での性能を公平に比較しやすい。

^sec04-25

### 第26文
sentence_id: sec04-26

> Each model is trained for 24 hours on 4 Nvidia GTX 2080 Ti GPUs.

日本語訳:
各モデルはNvidia GTX 2080 Ti GPUを4枚で24時間学習させる。

解説:
要点:
各実験モデルの学習条件（計算資源と学習時間）を固定し、結果比較を公平にする。

論文全体での役割:
計算条件を統一することで、性能差がハードウェアや予算差ではなくモデル設計由来であることを示すための記述。

具体例・直感:
同じ性能のGPU4枚で同じ時間だけ回しておけば、あるモデルだけ過剰学習や過少学習を与えることが少なくなり、比較がより信頼できる。

^sec04-26

### 第27文
sentence_id: sec04-27

> For evaluation, we generate samples conditioned on descriptions sampled from the test set, generating 32 bars for each sample.

日本語訳:
評価では、テスト集合からサンプリングした説明文を条件としてサンプルを生成し、各サンプルごとに32小節を生成する。

解説:
要点:
評価時の生成設定を、テスト条件と生成長（32小節）で固定し、モデル間の比較可能性を確保する。

論文全体での役割:
この論文実験の評価手順を具体化し、生成結果の長さや入力条件をそろえたベンチマークとして定義する。

具体例・直感:
説明文が同じなら、長さを毎回32小節に揃えることで、短い/長い断片長の差で評価が歪むのを防ぎ、生成の品質比較に集中できる。

^sec04-27

### 第28文
sentence_id: sec04-28

> For training details, we refer to Appendix A.

日本語訳:
学習の詳細については付録Aを参照する。

解説:
要点:
本文を簡潔に保ちつつ、訓練の細かなハイパーパラメータや設定は付録Aに集約している。

論文全体での役割:
本文の流れを止めずに再現に必要な補足情報の参照先を示す、実装・再現性重視の記述。

具体例・直感:
本編では大枠だけ示し、細部は付録を見る形にするため、読み手は必要に応じて設定を追って再現できる。

^sec04-28

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
