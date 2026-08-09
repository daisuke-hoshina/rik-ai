---
paper_id: paper-2024-whole-song-hierarchical-generation
section_id: experiments
section_order: 5
title: Experiments
status: draft
coverage_status: pdf_aligned_manual
source_sentence_count: pending
created: 2026-04-16
updated: 2026-04-17
---

# Experiments

## 精読

### Experiments 節導入
sentence_id: sec05-intro

^sec05-intro

#### 第1文
sentence_id: sec05-01

> We focus our experiments on the generation of Lead Sheet and Accompaniment, the two lower levels of languages.

日本語訳:
著者たちは実験の焦点を、下位 2 層の言語である Lead Sheet と Accompaniment の生成に置く。

解説:
要点:
評価対象は 4 層すべてではなく、最終的な音楽出力に近い下位 2 層である。

論文全体での役割:
提案法の真価は、最終的に人が聴いて判断する melody と accompaniment に表れる。そこで著者は、高位表現そのものを直接採点するのではなく、それが下位出力にどう現れたかで評価する方針を取っている。

具体例・直感:
設計図そのものを採点するより、設計図からできた建物を見たほうが品質を判断しやすいのと同じである。Form や Reduced Lead Sheet の良さは、最終的に lead sheet や伴奏へ落ちたときに初めて聴感上の意味を持つ。

^sec05-01

#### 第2文
sentence_id: sec05-02

> The rationale is that the information of higher-level languages is difficult to evaluate directly, and they are implied at the lower levels.

日本語訳:
その理由は、高位言語の情報は直接評価しにくく、しかもそれらは下位レベルに含意されるからである。

解説:
要点:
高位層は人間には理解しやすいが、数値化して客観比較するのは難しい。一方、その情報は下位層に反映されるので、下位出力を見れば間接的に評価できる。

論文全体での役割:
なぜ Form や Reduced Lead Sheet を直接評価しないのか、という読者の疑問に答える文である。ここで評価戦略の正当化が与えられている。

具体例・直感:
「この曲は verse-chorus 構造です」というラベル自体は正誤をつけやすくても、そのラベルが音楽的にどれだけうまく使われたかは、最終的な melody や伴奏を聴かないとわからない。つまり上位情報の価値は下位出力に埋め込まれている。

^sec05-02

#### 第3文
sentence_id: sec05-03

> In this section, we first evaluate the structure of full pieces based on a proposed objective metric, and then subjectively evaluate both structure and quality on music segments (8-measure) and whole-song samples (32 measures).

日本語訳:
この節ではまず、提案する客観指標に基づいて全曲の構造を評価し、その後に音楽セグメント 8 小節と全曲サンプル 32 小節の両方で、構造と品質を主観評価する。

解説:
要点:
評価は、客観評価と主観評価の 2 本立てで行われ、しかも短期断片と whole-song の両方を対象にする。

論文全体での役割:
この文は Experiments 節の地図になっている。数値で測る構造評価だけに頼らず、人間が聴いた品質や構造感も確認するという、比較的丁寧な評価設計がここで示される。

具体例・直感:
8 小節評価は「局所的に聴いて自然か」を見るテスト、32 小節評価は「曲全体として筋が通っているか」を見るテストだと考えるとわかりやすい。短距離と長距離の両方で勝てるかを確かめている。

^sec05-03

#### 第4文
sentence_id: sec05-04

> For more evaluations, we refer the readers to the appendices.

日本語訳:
さらなる評価については、読者を付録へ案内する。

解説:
要点:
本文には主要結果だけを置き、補足的な評価は appendix に回している。

論文全体での役割:
紙面制約の中で本筋を保つための整理である。同時に、「追加評価も行っているので必要なら追える」という透明性の確保にもなっている。

具体例・直感:
本論では代表的な結果だけを見せ、細かな実験条件や追加比較は巻末資料にまとめる、というよくある論文構成である。気になる読者は appendix で裏づけを確認できる。

^sec05-04

### 5.1 Dataset

#### 第1文
sentence_id: sec05-5-1-01

> We use the POP909 dataset to train our model.

日本語訳:
著者たちは、モデル学習に POP909 データセットを用いる。

解説:
要点:
学習データは POP909 に統一されている。

論文全体での役割:
提案法の性能はデータ表現と密接に結びつくため、どの symbolic music dataset を使うかは重要である。POP909 はポップス中心で、lead melody、chord、伴奏など本研究に必要な要素が揃っている。

具体例・直感:
もしデータに chord annotation や伴奏情報がなければ、この論文の 4 層表現は作りにくい。POP909 は「ポップスの構造付き MIDI 集合」として、今回の設定にかなり相性がよい。

^sec05-5-1-01

#### 第2文
sentence_id: sec05-5-1-02

> POP909 is a pop song dataset of 909 MIDI pieces containing lead melodies, secondary melodies, piano accompaniment tracks, key signatures, and chord annotations.

日本語訳:
POP909 は、lead melody、secondary melody、ピアノ伴奏トラック、調号、コード注釈を含む 909 曲の MIDI から成るポップソングデータセットである。

解説:
要点:
データセットには melody、accompaniment、key、chord など、階層生成に必要な材料が一通り含まれている。

論文全体での役割:
この文は、なぜ POP909 が今回のタスクに向いているかを説明している。特に chord annotation と accompaniment track があることで、Reduced Lead Sheet や Accompaniment の構成に必要な情報を抽出できる。

具体例・直感:
単にピアノロールだけがあるデータより、「主旋律」「伴奏」「コード」が分かれているデータのほうが、どの情報をどの階層に置くかを設計しやすい。POP909 はその点で実験しやすい教材に近い。

^sec05-5-1-02

#### 第3文
sentence_id: sec05-5-1-03

> We pad each song to 256 measures to train Stage 1, and segment each song into corresponding time scopes (128 beats for stage 2 and 128 steps for Stage 3 and 4) with a hop size of one measure.

日本語訳:
Stage 1 の学習のために各曲を 256 小節へパディングし、さらに各曲を対応する時間スコープ、すなわち Stage 2 では 128 拍、Stage 3 と 4 では 128 step へ、1 小節の hop size で分割する。

解説:
要点:
各 stage は扱う時間解像度が異なるため、同じ曲でも学習用の切り出し方が stage ごとに違う。

論文全体での役割:
hierarchical generation は各層の単位が異なるため、データ前処理も層別に設計しないといけない。この文は、その multi-stage training の実務的な準備を説明している。

具体例・直感:
Stage 1 は whole-song の大きな構造を見るので長く取り、Stage 3 や 4 はより細かい時間解像度でノートや伴奏パターンを見るので、step 単位の窓でスライドさせる。つまり、同じ曲を異なるズーム倍率で切り出して学ばせている。

^sec05-5-1-03

#### 第4文
sentence_id: sec05-5-1-04

> 90% of the songs are used for training and the rest 10% are used for testing.

日本語訳:
楽曲の 90% を学習用、残り 10% をテスト用として用いる。

解説:
要点:
データ分割は 9:1 の標準的な train/test split である。

論文全体での役割:
実験結果の再現性と比較可能性を支える基本設定である。シンプルだが、どの程度のデータで学習し、未知曲で評価したかを明示するのは不可欠である。

具体例・直感:
909 曲をほぼ 818 曲と 91 曲くらいに分けるイメージで、見たことのないテスト曲に対してどこまで generalize できるかを確認している。

^sec05-5-1-04

#### 第5文
sentence_id: sec05-5-1-05

> Training samples are transposed to all 12 keys.

日本語訳:
学習サンプルは 12 のすべてのキーへ移調される。

解説:
要点:
全調への移調によってデータ拡張を行っている。

論文全体での役割:
ポップス生成では、特定のキーに偏った学習をすると表現の一般性が下がる。全調移調は、相対的な音程関係やコード機能を学びやすくするための重要な augmentation である。

具体例・直感:
C major の進行だけを見続けるより、D major や E-flat major にも移した版を見せたほうが、「絶対音高」ではなく「度数関係」や「機能的役割」を学びやすい。

^sec05-5-1-05

#### 第6文
sentence_id: sec05-5-1-06

> In Appendix A, we introduce more details on data processing.

日本語訳:
データ処理の詳細は Appendix A で説明する。

解説:
要点:
前処理の細部は補遺にまとめられている。

論文全体での役割:
Reduced Lead Sheet の定義や各表現への変換手順は、本研究の再現にとって大事だが、本文で全部書くと長くなる。この文は、その詳細が appendix にあることを案内している。

具体例・直感:
本文は料理の完成イメージと主要手順を説明し、appendix は下ごしらえの詳細レシピを置く場所、と考えるとよい。

^sec05-5-1-06

### 5.2 Baseline Settings

#### 第1文
sentence_id: sec05-5-2-01

> We construct two baseline models for whole-song Lead Sheet and Accompaniment generation tasks.

日本語訳:
著者たちは、全曲 Lead Sheet 生成と Accompaniment 生成のために 2 つのベースラインモデルを構築する。

解説:
要点:
比較相手は 2 種類あり、どちらも whole-song の lead sheet / accompaniment 生成タスク向けに用意される。

論文全体での役割:
提案法の優位を示すには、単なる弱い比較対象では足りない。この文は、複数の強めな baseline を自前で whole-song 用に整え、公平な比較を目指していることを示す。

具体例・直感:
「既存の phrase-level 生成器をそのまま比べた」のではなく、「それらを今回の whole-song 課題に適応した版」を作っている。つまり比較の土俵を揃えている。

補足:
本文は「なぜ 2 つなのか」を明示的には説明していないが、直後の記述から意図はかなり読み取れる。第 2 文で著者たちは baseline を diffusion 系と Transformer 系の 2 系統から選んでおり、これは有力な生成モデルの代表的流儀を 1 つずつ押さえるためだと考えられる。もし baseline が 1 つだけなら、「その比較相手にだけ勝ったのではないか」という反論が残りやすい。一方で 2 つあれば、「diffusion だから有利だっただけ」「Transformer が弱かっただけ」といった解釈を弱められる。逆に 4 つ以上に増やすことも理論上は可能だが、この論文の主張はすべての既存法に網羅的勝利することより、階層的・cascaded な設計が代表的な 2 系統に対して有効だと示すことにある。その意味で、2 つは比較の幅と実験コストのバランスを取った最小限の構成だと理解できる。

補足 2:
ここでいう baseline の数は、提案法が持つ 4 つの階層数とは別の話である。4 つの階層 `Form / Reduced Lead Sheet / Lead Sheet / Accompaniment` は提案法の内部表現の段数を指しているのに対し、2 つの baseline は外部比較のために選ばれた既存モデルの系統数を指している。したがって、「4 層あるから baseline も 4 つ必要」という対応関係はない。実際、この論文の実験は higher-level language を直接評価するのが難しいため、主に lower-level の Lead Sheet と Accompaniment に焦点を当てている。そのため baseline 側でも whole-song の Lead Sheet 生成用と Accompaniment 生成用のバージョンを用意しているが、これは 4 層それぞれに 1 つずつ baseline を作っているという意味ではない。

補足 3:
ただし、学習した task-specific model の個数として数えるなら、実際には合計 4 つと見なせる。すなわち、diffusion 系 baseline について Lead Sheet 用 1 つと Accompaniment 用 1 つ、Transformer 系 baseline についても Lead Sheet 用 1 つと Accompaniment 用 1 つがある。したがって、「baseline は 2 つ」と書かれているときの 2 は model family の数であり、「学習した個別モデルはいくつか」と問えば答えは 4 になる。

^sec05-5-2-01

#### 第2文
sentence_id: sec05-5-2-02

> The two models are modified from two state-of-the-art phrase-level generation models: a diffusion-based one, and a Transformer-based one.

日本語訳:
この 2 つのモデルは、最先端の phrase-level 生成モデル 2 種、すなわち diffusion 系と Transformer 系を改変したものである。

解説:
要点:
baseline は、生成モデルとして有力な 2 系統、diffusion と Transformer を代表させている。

論文全体での役割:
提案法の勝ち方が特定のバックボーン依存ではないことを示すために、異なる設計原理の baseline を採用している。これにより「diffusion だから勝っただけ」「Transformer が弱かっただけ」という反論を弱められる。

具体例・直感:
たとえば画像でも CNN 系と Transformer 系の両方と比較すると説得力が上がる。それと同じで、symbolic music generation の有力流儀を 2 本立てで押さえている。

^sec05-5-2-02

#### 第3文
sentence_id: sec05-5-2-03

> Diffusion-based (Polyff.+ph.l.).

日本語訳:
Diffusion 系ベースラインは `Polyff.+ph.l.` である。

解説:
要点:
ここから diffusion 系 baseline の具体的な中身に入る。

論文全体での役割:
読者に比較対象の略称を導入し、この後の表や図でどのモデルを指しているかをわかりやすくする役割もある。

具体例・直感:
`ph.l.` は phrase label の略で、元の Polyffusion に phrase 条件を足したモデルだと読むとよい。

^sec05-5-2-03

#### 第4文
sentence_id: sec05-5-2-04

> We add phrase label control to Polyffusion (Min et al., 2023) as the external condition, and use the iterative inpainting technique to generate full pieces.

日本語訳:
著者たちは Polyffusion に phrase label 制御を外部条件として追加し、iterative inpainting を用いて全曲を生成する。

解説:
要点:
diffusion baseline は、phrase label を条件として使いながら、欠けた区間を順に埋める inpainting 方式で whole-song を作る。

論文全体での役割:
これは「phrase ラベルさえ与えれば既存 diffusion でも十分ではないか」という対抗仮説を試す設定である。提案法の優位が本当に階層言語と cascaded design に由来するのかを検証するための重要な baseline になっている。

具体例・直感:
iterative inpainting は、最初から全曲を一気に作るのでなく、空欄を少しずつ埋めていく方式である。パズルを外枠や一部のピースから順に埋める感覚に近いが、著者はそれより階層的に上から下へ生成するほうが構造保持に有利だと見ている。

^sec05-5-2-04

#### 第5文
sentence_id: sec05-5-2-05

> We train two separate diffusion models for Lead Sheet and Accompaniment generation on POP909, both adopting the same data representations as the proposed method.

日本語訳:
著者たちは POP909 上で Lead Sheet 生成用と Accompaniment 生成用の 2 つの diffusion model を別々に学習し、どちらも提案法と同じデータ表現を採用する。

解説:
要点:
baseline も提案法と同じ表現形式を使い、lead sheet 用と accompaniment 用を分けて学習している。

論文全体での役割:
比較で重要なのは、どこを揃えてどこを変えるかである。この設定ではデータ表現を揃えているため、性能差が表現の違いではなく、階層的生成設計の違いから来ていると解釈しやすくなる。

具体例・直感:
同じ教材・同じ記法で学んだ 2 人に対して、学習手順だけを変えて成績を比べるようなものである。公平性を高めるための工夫と言える。

^sec05-5-2-05

#### 第6文
sentence_id: sec05-5-2-06

> This also serves as an ablation study on the effectiveness of our cascaded model design.

日本語訳:
これは同時に、著者たちの cascaded model 設計の有効性を検証するアブレーションにもなっている。

解説:
要点:
Polyffusion 系 baseline との比較は、外部比較であると同時に、提案法の cascaded design の必要性を見る ablation にもなっている。

論文全体での役割:
論文の核心は「階層表現」だけではなく、「その階層に沿って段階的に生成する」点にもある。この文は、baseline 比較を通してその設計判断の妥当性を検証する意図を明示している。

具体例・直感:
同じ部品を持っていても、1 回で全部組み立てる方法と、上位骨格から順に組む方法では結果が違う。その差を見たい、というのがここでいう ablation である。

^sec05-5-2-06

#### 第7文
sentence_id: sec05-5-2-07

> Transformer-based (TFxl(REMI)+ph.l.).

日本語訳:
Transformer 系ベースラインは `TFxl(REMI)+ph.l.` である。

解説:
要点:
次に Transformer 系 baseline の説明に切り替わる。

論文全体での役割:
diffusion 系だけでなく sequence modeling 系とも比べることで、提案法の優位がより広い比較軸で確かめられる。

具体例・直感:
略称からわかる通り、Transformer-XL と REMI 表現を組み合わせ、そこへ phrase label 条件を加えたモデルだと読めばよい。

^sec05-5-2-07

#### 第8文
sentence_id: sec05-5-2-08

> Naruse et al. (2022) enables phrase label control on the REMI representation (Huang & Yang, 2020) with Transformer-XL as the model backbone.

日本語訳:
Naruse ら (2022) は、REMI 表現に対して Transformer-XL をバックボーンとし、phrase label 制御を可能にしている。

解説:
要点:
この baseline は、既に phrase label control を持つ強い Transformer 系モデルに基づいている。

論文全体での役割:
つまり提案法は、「phrase label を扱えるかどうか」で勝っているわけではない。phrase-level control を持つ既存強手と比べた上で、それでも whole-song structure で優位だと示したいのである。

具体例・直感:
比較対象が単なる無条件 Transformer だと弱すぎるが、ここでは phrase 情報を扱えるモデルを持ってきているので、提案法への要求水準が高い。

^sec05-5-2-08

#### 第9文
sentence_id: sec05-5-2-09

> Similarly, we train two versions for Lead Sheet and Accompaniment generation on POP909.

日本語訳:
同様に、著者たちは POP909 上で Lead Sheet 生成用と Accompaniment 生成用の 2 バージョンを学習する。

解説:
要点:
Transformer 系 baseline も、lead sheet 用と accompaniment 用を分けて準備している。

論文全体での役割:
diffusion 系 baseline と同じ粒度でタスクを揃え、評価を公平にするための設定である。どのモデルも同じ生成対象に向き合うように比較条件が整理されている。

具体例・直感:
片方だけ lead sheet 生成しかできない、という不揃いな比較ではなく、両 baseline とも 2 タスクに対応させているため、結果を横並びで読みやすい。

^sec05-5-2-09

### 5.3 Evaluation

#### 第1文
sentence_id: sec05-5-3-01

> Objective evaluation.

日本語訳:
まず客観評価である。

解説:
要点:
ここから quantitative metric に基づく評価の説明が始まる。

論文全体での役割:
構造の良さを人間の印象だけに頼らず、再現可能な数値でも示すための導入文である。

具体例・直感:
「良さそうに聴こえる」だけでなく、「この軸で測ると高い」と言えるようにする段階だと考えるとよい。

^sec05-5-3-01

#### 第2文
sentence_id: sec05-5-3-02

> For whole-song well-structuredness, we design the Inter-Phrase Latent Similarity (ILS) metric to measure music structure based on content similarity.

日本語訳:
全曲の構造的まとまりを測るために、著者たちは内容類似性に基づく Inter-Phrase Latent Similarity (ILS) 指標を設計する。

解説:
要点:
whole-song の構造の良さを数値化するため、新しい指標 ILS を提案している。

論文全体での役割:
この論文では「structure」が中心概念だが、それをそのまま既存 metrics で測りにくい。そこで著者は、自分たちの仮説に合った評価軸を定義して、モデルの優位を定量的に示そうとしている。

具体例・直感:
良い構造とは、同じ verse 同士は似ていて、verse と chorus は違って聞こえる状態だと考え、その性質を latent similarity で測るのが ILS である。

^sec05-5-3-02

#### 第3文
sentence_id: sec05-5-3-03

> The metric encourages similarity between music with same phrase labels (e.g., two verses), and distinctiveness between music with different phrase labels (e.g., verse and chorus).

日本語訳:
この指標は、同じ phrase label を持つ音楽、たとえば 2 つの verse のあいだの類似性と、異なる phrase label、たとえば verse と chorus のあいだの識別性を重視する。

解説:
要点:
ILS が高いとは、「同じ役割のフレーズは似る」「違う役割のフレーズは違う」という 2 条件が同時に満たされることを意味する。

論文全体での役割:
この文は、論文が想定する「音楽構造」の operational definition を与えている。つまり structure を曖昧な感覚語でなく、反復と対比のバランスとして定義している。

具体例・直感:
2 つの verse が全く別物でも困るし、verse と chorus が同じでも困る。ポップソングらしさは「繰り返しのまとまり」と「役割差の明瞭さ」の両立にある、という考え方である。

^sec05-5-3-03

#### 第4文
sentence_id: sec05-5-3-04

> We leverage pre-trained disentangled VAEs that encode music notes into latent representations and compare cosine similarities in the latent space.

日本語訳:
著者たちは、音符を潜在表現へ符号化する事前学習済み disentangled VAE を用い、その潜在空間で cosine similarity を比較する。

解説:
要点:
表面的な一致ではなく、音楽的特徴を圧縮した latent space 上でフレーズ類似性を測っている。

論文全体での役割:
もし生のノート列をそのまま比較すると、転回や装飾の違いに過敏で、構造類似性をうまく捉えにくい。latent representation を使うことで、より意味的な近さを測ろうとしている。

具体例・直感:
文章を文字単位で比較するのでなく、埋め込み空間で意味の近さを見るのに近い。音楽でも、少し装飾が違っても「同じような輪郭やリズム」と判定しやすくなる。

^sec05-5-3-04

#### 第5文
sentence_id: sec05-5-3-05

> Given a similarity matrix showing pairwise similarity of 2-measure segments within a song, ILS is defined as the ratio between average similarity between phrases of the same types and average similarity between all phrases, and therefore higher values indicate better structure.

日本語訳:
曲内の 2 小節セグメントどうしの pairwise similarity 行列が与えられたとき、ILS は同種フレーズ間の平均類似度と全フレーズ間の平均類似度の比として定義され、したがって値が高いほど構造が良いことを示す。

解説:
要点:
ILS は「同種フレーズが、全体平均よりどれだけ特に似ているか」を表す比である。

論文全体での役割:
この定義により、structure を単なる絶対類似度ではなく、曲全体の中での相対的なまとまりとして評価できる。全体が全部似ているだけの退屈な曲を高く評価しにくい点も重要である。

具体例・直感:
もし全区間がどれも似すぎていたら、verse と chorus の区別がないので構造的とは言いにくい。ILS は「同じもの同士が特に似ているか」を見るので、メリハリのある反復を評価しやすい。

^sec05-5-3-05

#### 第6文
sentence_id: sec05-5-3-06

> We compute ILS on lead melody, chord, and accompaniment.

日本語訳:
著者たちは、lead melody、chord、accompaniment のそれぞれについて ILS を計算する。

解説:
要点:
構造評価は melody だけでなく、和声と伴奏にも分解して行う。

論文全体での役割:
提案法は whole-song 全体の階層構造を扱うので、どの musical dimension で効いているかを切り分けて見る必要がある。この文は、その多面的評価の設計を示している。

具体例・直感:
メロディは似ているが伴奏は毎回バラバラ、あるいはコード進行だけ整っている、といった差を見分けるために、1 本の総合点ではなく要素別スコアを出している。

^sec05-5-3-06

#### 第7文
sentence_id: sec05-5-3-07

> Using pre-trained VAEs from Yang et al. (2019) and Wang et al. (2020b), we compute the latent representations of pitch contour and rhythm (i.e., zp, zr) for lead melody, latent zchd for chord, and latent texture ztxt for accompaniment.

日本語訳:
Yang ら (2019) と Wang ら (2020b) の事前学習済み VAE を用いて、lead melody については pitch contour と rhythm の潜在表現 `zp`, `zr`、chord については `zchd`、accompaniment については texture の潜在表現 `ztxt` を計算する。

解説:
要点:
melody、chord、accompaniment それぞれに対応する異なる latent feature を使って ILS を算出する。

論文全体での役割:
何をもって「似ている」とみなすかを明確にする文である。特に melody では pitch contour と rhythm を分けて見ることで、旋律構造のどの側面が保たれているかまで細かく評価できる。

具体例・直感:
2 つのフレーズが「音の上下の流れ」は似ているがリズムは違う、ということはよくある。`zp` と `zr` を分けることで、そうした違いを別々に測れる。

^sec05-5-3-07

#### 第8文
sentence_id: sec05-5-3-08

> We pre-define four types of common phrases and let models generate 32 samples for each phrase type, resulting in 128 full songs in total.

日本語訳:
著者たちは一般的な 4 種類の phrase type を事前定義し、各 phrase type について 32 サンプルずつ生成し、合計 128 曲の全曲サンプルを得る。

解説:
要点:
ILS は、4 種類の phrase pattern に対して十分な数の全曲サンプルを生成して評価している。

論文全体での役割:
評価が一部の lucky sample だけに依存していないことを示す設定である。複数の phrase template と多数サンプルを使うことで、統計的な傾向として優位性を主張しやすくしている。

具体例・直感:
4 種類の曲構成パターンを用意し、それぞれで 32 曲ずつ作って比べるイメージである。構造の良さが特定の form だけで成立していないかをある程度確認できる。

^sec05-5-3-08

#### 第9文
sentence_id: sec05-5-3-09

> ILSθ, θ ∈ {p, r, chd, txt} are calculated for each song, and we show their mean and standard deviation in Table 2.

日本語訳:
`θ ∈ {p, r, chd, txt}` に対する `ILSθ` を各曲について計算し、その平均と標準偏差を Table 2 に示す。

解説:
要点:
評価結果は、各曲ごとに算出した ILS を集計して平均とばらつきで報告している。

論文全体での役割:
平均だけでなく標準偏差も示すことで、性能の安定性まで含めて結果を読めるようにしている。

具体例・直感:
同じ平均でも、曲によって大きくぶれるモデルと安定して高いモデルでは印象が違う。この文は、その違いを Table 2 で見られることを示している。

^sec05-5-3-09

#### 第10文
sentence_id: sec05-5-3-10

> The results show our model significantly outperforms baselines on the phrase content similarity of chord and accompaniment, indicating its effectiveness in preserving long-term structure.

日本語訳:
結果は、提案モデルが chord と accompaniment のフレーズ内容類似性においてベースラインを有意に上回り、長期構造保持に有効であることを示している。

解説:
要点:
客観評価では、特に chord と accompaniment で構造保持の優位が強く出た。

論文全体での役割:
これは提案法の主要な quantitative claim である。和声や伴奏のような長距離依存が効きやすい要素で差が出ている点は、whole-song hierarchical generation の意義を強く支える。

具体例・直感:
メロディ単体よりも、長い曲の中でコード進行や伴奏パターンを一貫させるほうが難しい。そこで勝っているなら、「長期構造に強いモデル」という主張にかなり説得力が出る。

補足:
Table 2 の `Ground Truth` は、モデルが生成したサンプルではなく、人間が作曲した実データ側の参照値を指すと考えてよい。文脈上、この論文の実験データは POP909 に基づいており、Table 2 では各曲に対して ILS を計算して平均と標準偏差を示している。したがって `Cas.Diff. (ours)` や各 baseline が生成曲の ILS であるのに対し、`Ground Truth` は人間作曲の楽曲に対する ILS、すなわち「実曲ではこの程度の構造的類似性が見られる」という参照上限に近い行として読むのが自然である。ただし、本文だけではそれが POP909 のどの部分集合から計算されたかまでは明示されていないため、厳密には「人間作曲データ由来の参照値」であることまでは確かだが、算出対象の細部までは断定しにくい。

^sec05-5-3-10

#### 第11文
sentence_id: sec05-5-3-11

> Subjective evaluation.

日本語訳:
次に主観評価である。

解説:
要点:
ここから人間の聴取者による評価へ移る。

論文全体での役割:
objective metric が高くても、人間にとって不自然なら生成モデルとしては弱い。この文は、数値評価を listening test で補完する流れへの切り替えを示している。

具体例・直感:
機械的には整っていても「つまらない」「不自然」と感じる曲はあり得るので、最後は人の耳でも確認する必要がある。

^sec05-5-3-11

#### 第12文
sentence_id: sec05-5-3-12

> We design a double-blind online survey that consists of two parts: short-term (8 measures) evaluation of music quality, and whole-song (32 measures) evaluation of both music quality and well-structuredness.

日本語訳:
著者たちは 2 部構成の二重盲検オンライン調査を設計し、短期 8 小節では音楽品質を、全曲 32 小節では音楽品質と構造の両方を評価する。

解説:
要点:
主観評価は、短期断片の品質評価と whole-song の品質・構造評価を分けた二重盲検 survey である。

論文全体での役割:
この設計により、「局所的には良いが全体構造は弱い」「全体構造は良いが局所品質が落ちる」といった可能性を切り分けて検証できる。

具体例・直感:
8 小節なら自然さや音楽らしさを判断しやすく、32 小節なら構成感や繰り返しのまとまりを感じやすい。二重盲検にすることで、どのモデルかを知らずに評価してもらえる。

^sec05-5-3-12

#### 第13文
sentence_id: sec05-5-3-13

> Participants rate Creativity, Naturalness, and Musicality for short-term music segments.

日本語訳:
参加者は短期音楽セグメントについて Creativity、Naturalness、Musicality を評価する。

解説:
要点:
短期評価では、局所的な聴感品質を表す 3 指標で採点する。

論文全体での役割:
短い断片では構造全体は判断しにくいため、創造性・自然さ・音楽らしさといった局所品質の観点に集中している。

具体例・直感:
「メロディがありきたりすぎないか」「不自然なつながりがないか」「音楽として成立して聞こえるか」を聴き分けてもらうイメージである。

^sec05-5-3-13

#### 第14文
sentence_id: sec05-5-3-14

> For whole-song evaluation, we drop Creativity but introduce two more criteria: Boundary Clarity and Phrase Similarity to focus on the structure of the generation.

日本語訳:
全曲評価では Creativity を外す一方、生成構造に焦点を当てるために Boundary Clarity と Phrase Similarity という 2 つの基準を追加する。

解説:
要点:
whole-song 評価では、創造性よりも構造知覚に直接関係する指標を重視する。

論文全体での役割:
この論文の勝負どころは「全曲構造」なので、そこを直接見る指標として Boundary Clarity と Phrase Similarity を追加している。指標設計が論文の主張と一致している点が重要である。

具体例・直感:
Boundary Clarity は「区切りがわかるか」、Phrase Similarity は「同じ役割の部分が似て聞こえるか」に近い。創造性より、曲の設計図が耳に伝わるかどうかを見にいっている。

^sec05-5-3-14

#### 第15文
sentence_id: sec05-5-3-15

> All metrics are rated based on a 5-point scale.

日本語訳:
すべての指標は 5 段階尺度で評価される。

解説:
要点:
評価は統一された 5 段階スケールで行われる。

論文全体での役割:
評価尺度を揃えることで、複数指標や複数モデル間の比較をわかりやすくしている。

具体例・直感:
細かすぎる 10 段階より参加者の迷いが少なく、3 段階より差が出しやすい、実務上ちょうどよいバランスの尺度と考えられる。

^sec05-5-3-15

#### 第16文
sentence_id: sec05-5-3-16

> We constrain whole-song length to 32 measures so that the participants can better memorize the samples and the survey can have a reasonable duration.

日本語訳:
著者たちは、参加者がサンプルをよりよく記憶でき、調査時間も妥当な長さに収まるよう、全曲長を 32 小節に制約する。

解説:
要点:
主観評価の whole-song は、聴取負荷を下げるため 32 小節に短縮されている。

論文全体での役割:
評価設計では、理想的な長さと実験可能性のバランスが必要である。この文は、現実的な survey 運用のための妥協点を説明している。

具体例・直感:
本当に長いフル尺曲を何度も聴いて比較するのは参加者に重い。32 小節なら「全体構造は感じられるが、まだ評価可能な長さ」という中間点になる。

^sec05-5-3-16

#### 第17文
sentence_id: sec05-5-3-17

> These generated pieces still preserve a condensed pop-song structure by specifying Form to contain intro, outro and repetitive verses or choruses.

日本語訳:
それらの生成曲は、Form に intro、outro、反復する verse や chorus を含めることで、縮約されたポップソング構造をなお保っている。

解説:
要点:
32 小節に短縮しても、intro / verse / chorus / outro などのポップスらしい構造は維持されている。

論文全体での役割:
評価のために曲を短くした結果、whole-song 性が失われていないことを補足している。つまり 32 小節版でも、構造評価の対象として意味があると主張している。

具体例・直感:
テレビサイズの曲でも、A メロ・サビ・終わりの感じが残っていれば曲として成立する。それと同じで、短縮版でも構造の骨格は残している。

^sec05-5-3-17

#### 第18文
sentence_id: sec05-5-3-18

> Additionally, for short-term evaluation, we use two more reference models: Polyff. and TFxl(REMI), two baseline models without phrase label conditions.

日本語訳:
さらに短期評価では、phrase label 条件を持たない 2 つの参照モデル `Polyff.` と `TFxl(REMI)` も用いる。

解説:
要点:
短期品質評価では、phrase control なしの参照モデルも追加比較している。

論文全体での役割:
提案法は構造制御を強く入れているため、「制御を増やしたせいで局所品質が落ちていないか」を別途確かめる必要がある。この追加比較はその確認に対応している。

具体例・直感:
条件を多く入れると生成自由度が下がり、ぎこちなくなる可能性がある。そこで phrase label を持たない元モデルも一緒に出して、品質低下がないかを見る。

^sec05-5-3-18

#### 第19文
sentence_id: sec05-5-3-19

> This is to investigate whether the introduction of phrase control causes degradation in music quality.

日本語訳:
これは、phrase control の導入が音楽品質の劣化を引き起こすかどうかを調べるためである。

解説:
要点:
構造制御の導入が品質悪化を招くという懸念を明示的に検証している。

論文全体での役割:
提案法の説得力は、「構造が良い」だけでなく「その代わりに品質を犠牲にしていない」ことにかかっている。この文は、その検証意図をストレートに述べている。

具体例・直感:
ルールを細かく指定しすぎると、出力が窮屈で不自然になることがある。音楽生成でも同じで、その副作用がないかを見ている。

^sec05-5-3-19

#### 第20文
sentence_id: sec05-5-3-20

> For each model, we select three samples for both short-term and whole-song evaluation as well as both lead sheet and accompaniment generation, resulting in 3 × 2 × 2 = 12 groups of samples.

日本語訳:
各モデルについて、短期評価と全曲評価の両方、さらに lead sheet 生成と accompaniment 生成の両方から 3 サンプルずつ選び、合計 `3 × 2 × 2 = 12` グループのサンプルを構成する。

解説:
要点:
主観評価サンプルは、評価粒度と生成対象をまたいで系統的に選ばれている。

論文全体での役割:
どの種類のサンプルだけを都合よく見せたのではなく、short-term / whole-song と lead sheet / accompaniment を均等に含めるよう設計している点を示す。

具体例・直感:
「短期の melody だけ良い」モデルを有利にしないよう、伴奏や whole-song も含めてバランスよく出題している。

^sec05-5-3-20

#### 第21文
sentence_id: sec05-5-3-21

> Each group of samples shares the same prompt (2 measures for 8-measure samples, and 4 measures for 32-measure samples) and phrase labels (for whole-song evaluation).

日本語訳:
各サンプル群は、同じ prompt、すなわち 8 小節サンプルでは 2 小節、32 小節サンプルでは 4 小節の prompt と、全曲評価では同じ phrase label を共有する。

解説:
要点:
比較対象間で prompt と phrase label を揃え、入力条件を公平に保っている。

論文全体での役割:
主観評価でモデル差を正しく見るには、条件差を最小化する必要がある。この文は、評価セットが controlled comparison になっていることを保証している。

具体例・直感:
同じ書き出し 2 小節や同じ form 指定から各モデルに続きを作らせ、その結果だけを比べるイメージである。これならモデル本体の差が見やすい。

^sec05-5-3-21

#### 第22文
sentence_id: sec05-5-3-22

> In the survey, both the group order and the sample order are randomized.

日本語訳:
調査では、サンプル群の順序とサンプル順の両方がランダム化される。

解説:
要点:
提示順バイアスを防ぐため、順序はランダム化されている。

論文全体での役割:
主観評価の信頼性を支える基本操作である。最初や最後に聞いたサンプルが有利になるような偏りを減らす役割がある。

具体例・直感:
同じモデルが毎回 1 番目に出ると印象上のバイアスが乗りやすい。順番を崩すことで、その影響をできるだけ薄めている。

^sec05-5-3-22

#### 第23文
sentence_id: sec05-5-3-23

> A total of 57 people participated in our survey, and the evaluation result is shown in Figure 3.

日本語訳:
合計 57 人が調査に参加し、その評価結果を Figure 3 に示す。

解説:
要点:
主観評価は 57 名の参加者によって行われ、結果は Figure 3 にまとめられている。

論文全体での役割:
サンプル数の明示は、主観評価結果の信頼感に直結する。参加者数を出すことで、結果がごく少人数の印象論ではないことを示している。

具体例・直感:
57 人は大規模とは言えないが、音楽生成の listening test としては一定の意味を持つ人数である。図を見れば各指標の平均傾向を追える。

^sec05-5-3-23

#### 第24文
sentence_id: sec05-5-3-24

> The bar height shows the mean rating, and the error bar shows the 95% confidence interval (computed by within-subject ANOVA).

日本語訳:
棒の高さは平均評価を、エラーバーは 95% 信頼区間を示し、それは within-subject ANOVA によって計算される。

解説:
要点:
Figure 3 は平均点だけでなく、within-subject ANOVA に基づく 95% 信頼区間も示している。

論文全体での役割:
主観評価結果を単なる棒グラフで終わらせず、ばらつきや不確実性も含めて読むための説明である。

具体例・直感:
平均差が少しあっても、誤差範囲が大きければ確かな差とは言いにくい。エラーバーを見ることで、その差がどれくらい安定しているかを判断できる。

^sec05-5-3-24

#### 第25文
sentence_id: sec05-5-3-25

> We show that our model significantly outperforms baselines in the structural metrics of whole-song generation, especially in accompaniment generation.

日本語訳:
著者たちは、提案モデルが全曲生成の構造指標において、特に accompaniment 生成でベースラインを有意に上回ることを示している。

解説:
要点:
主観評価でも、whole-song の構造面では提案法が優位で、とくに accompaniment で差が大きい。

論文全体での役割:
客観評価だけでなく、人間が聴いても構造差が知覚されることを示す重要な結論である。しかも accompaniment で差が大きい点は、階層構造が伴奏設計に強く効いていることを補強する。

具体例・直感:
伴奏は長期的にパターンや境界を支えるので、whole-song structure の差が出やすい。聴取者がその差を感じ取れた、という意味である。

^sec05-5-3-25

#### 第26文
sentence_id: sec05-5-3-26

> Our model consistently outperforms baselines in terms of music quality in both short-term and whole-song generation, proving that the introduction of compositional hierarchy does not hinder the generation quality.

日本語訳:
提案モデルは短期生成と全曲生成の両方で音楽品質の面でも一貫してベースラインを上回り、compositional hierarchy の導入が生成品質を損なわないことを示している。

解説:
要点:
提案法は構造だけでなく、音楽品質でも優位であり、階層導入による品質低下は見られない。

論文全体での役割:
これが Experiments 節の最終結論である。論文全体の主張を一言でまとめると、「階層構造を入れると whole-song structure が良くなり、しかも局所品質は落ちない」になるが、その後半を支えるのがこの文である。

具体例・直感:
よくある失敗は、「構造は整ったが、聴くとぎこちない」である。この結果は、提案法がそうした trade-off に陥っていないことを示している。

^sec05-5-3-26

## 全体の流れ

1. まず、下位 2 層を対象にする実験方針と理由を述べる。
2. 次に、POP909 とその前処理を説明する。
3. さらに、diffusion 系と Transformer 系の 2 種ベースラインを導入する。
4. 客観評価では ILS を設計し、和声と伴奏で長期構造保持が改善したことを示す。
5. 主観評価では短期品質と全曲構造の両方で提案法が優位だと結論づける。
