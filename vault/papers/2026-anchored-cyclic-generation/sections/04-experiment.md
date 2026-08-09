---
paper_id: paper-2026-anchored-cyclic-generation
section_id: experiment
section_order: 4
title: Experiment
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 51
created: 2026-08-04
updated: 2026-08-08
---

# Experiment

## 精読

### subsection 1

#### 第1文
sentence_id: sec04-subsection-1-01

> To validate the Hi-ACG framework’s effectiveness, we conduct comprehensive objective and subjective experiments evaluating the generation quality.

日本語訳:
Hi-ACG フレームワークの有効性を検証するため、生成品質を評価する包括的な客観評価と主観評価を行う。

解説:
要点:
フレームワークの性能検証のために、複数種類の評価実験を実施することを示している。

論文全体での役割:
この節の冒頭として、実験の目的を提示する。

具体例・直感:
客観評価は数値指標、主観評価は人手評価のようなもので、両方を見ることで生成音楽の良し悪しを多面的に確かめる。

^sec04-subsection-1-01

#### 第2文
sentence_id: sec04-subsection-1-02

> This section presents the experimental setup and evaluation results.

日本語訳:
本節では、実験設定と評価結果を示す。

解説:
要点:
この節の内容が実験条件と結果の報告であることを宣言している。

論文全体での役割:
節全体の見取り図を与える導入文。

具体例・直感:
ここから先で、どのデータを使い、どう学習し、どう評価したかが順に説明される。

^sec04-subsection-1-02

### Dataset

#### 第1文
sentence_id: sec04-dataset-01

> We train our model on the MuseScore dataset and the POP909 dataset.

日本語訳:
我々は MuseScore データセットと POP909 データセットでモデルを学習する。

解説:
要点:
MuseScoreは本来，五線譜を入力・編集・再生し，MIDIやMusicXMLなどを読み書きできるオープンソースの楽譜作成ソフトウェアである。また，ユーザーが作成した楽譜を共有するMuseScore.comというオンラインプラットフォームもある。この論文の“MuseScore dataset”はソフトウェアそのものではなく，MuseScore系の楽譜データから構成された記号音楽コーパスを指している。

論文全体での役割:
まず大規模なMuseScore由来コーパスでモデルを訓練し，その後，909曲のポピュラー音楽からなるPOP909でfine-tuningするという二段階の学習データ構成を示している。

具体例・直感:
ここでモデルへ入力するのは演奏音声や五線譜の画像ではない。編集可能な楽譜に含まれる音高・発音時刻・長さなどの記号情報をpiano rollへ変換し，さらにpiano tokenへ変換して学習する。

注意点:
論文はこのデータを単に“MuseScore dataset”と呼ぶだけで，データセット論文の引用，配布URL，収集元，ライセンス，選別条件を示していない。MuseScore由来の既知のデータセットにはPDMXやMetaScoreなどがあるが，本論文の14万曲がそれらのどの版・部分集合に対応するかは記載されていない。したがって「MuseScore上の楽譜に由来するコーパス」とは理解できるが，厳密なデータセット同定はできない。

^sec04-dataset-01

#### 第2文
sentence_id: sec04-dataset-02

> The MuseScore dataset contains 140,000 two-track piano scores lasting 1-3 minutes.

日本語訳:
MuseScore データセットには、1〜3分の長さを持つ 14万件の2トラックピアノスコアが含まれている。

解説:
要点:
論文が使用したMuseScore由来コーパスは，1曲あたり1〜3分の2トラックのピアノ楽譜14万件で構成される。これは音声録音14万件ではなく，モデルが音符情報を読み取れる記号楽譜データである。

論文全体での役割:
データセットの大きさと性質を示す背景情報。

具体例・直感:
大量のピアノ曲から，旋律，伴奏，和音，リズムなどのパターンを学べる。ただし“two-track”が左右の手を明確に分離したものか，旋律と伴奏の2トラックかなど，トラックの具体的な定義は論文に書かれていない。

再現上の不足:
train／validation／testの分割数，重複除去，品質フィルタ，作曲家やジャンルの分布，著作権・ライセンス処理も報告されていない。そのため，データ規模は分かるが，同じ14万曲を第三者が再構築するための情報は不足している。

^sec04-dataset-02

#### 第3文
sentence_id: sec04-dataset-03

> We convert them to piano rolls in multi-hot array format, with a minimum resolution of 1/16 beat.

日本語訳:
それらを、最小分解能を $1/16$ 拍とする multi-hot 配列形式の piano roll に変換する。

解説:
要点:
元の楽譜をモデル入力向けの表現に変換していることを述べている。

論文全体での役割:
前処理手順の説明。

具体例・直感:
各時刻で鳴っている音を複数同時に表せるので、和音を含むピアノ曲を扱いやすくなる。

^sec04-dataset-03

#### 第4文
sentence_id: sec04-dataset-04

> Each time step preserves 88 pitches corresponding to standard piano keys.

日本語訳:
各時刻は、標準的なピアノ鍵盤に対応する 88 個の音高を保持する。

解説:
要点:
piano roll の音高次元が 88 であることを示している。

論文全体での役割:
表現形式の具体的な次元説明。

具体例・直感:
ピアノの最低音から最高音までを1つずつ並べた配列だと考えると分かりやすい。

^sec04-dataset-04

#### 第5文
sentence_id: sec04-dataset-05

> We encode the piano rolls into piano tokens to train our model.

日本語訳:
我々はモデル学習のために、piano roll を piano token にエンコードする。

解説:
要点:
piano roll をさらにトークン列へ圧縮・離散化して学習することを述べている。

論文全体での役割:
入力表現をモデル用表現へ変換する段階。

具体例・直感:
画像をパッチに分けて扱うのに近く、連続的な音情報を扱いやすい単位にまとめている。

^sec04-dataset-05

#### 第6文
sentence_id: sec04-dataset-06

> For POP909, we similarly convert them into piano roll representations with the same temporal resolution, then transform them into piano tokens.

日本語訳:
POP909 についても同様に、同じ時間分解能で piano roll 表現へ変換し、その後 piano token に変換する。

解説:
要点:
POP909 も MuseScore と同じ前処理パイプラインに通すことを示している。

論文全体での役割:
別データセットへの前処理の適用を説明する。

具体例・直感:
学習データごとに表現を揃えることで、モデルが同じ形式の入力を受け取れる。

^sec04-dataset-06

### Details

#### 第1文
sentence_id: sec04-details-01

> During data preprocessing in our experiments, we set d to 2 and t to 4, with each token corresponding to a patch range of 2×4 elements.

日本語訳:
実験のデータ前処理では、$d=2$ と $t=4$ に設定し、各トークンは $2\times4$ 要素のパッチ範囲に対応する。

解説:
要点:
トークン化の際のパッチ分割サイズを具体的に指定している。

論文全体での役割:
前処理の細かな設定を与える。

具体例・直感:
1つのトークンが小さな音のブロックを代表するので、局所的なパターンをまとめて扱える。

^sec04-details-01

#### 第2文
sentence_id: sec04-details-02

> This results in a piano tokens matrix of size 44×(T 4 ).

日本語訳:
その結果、piano token 行列のサイズは $44\times(T/4)$ になる。

解説:
要点:
前処理後のトークン行列の形状を示している。

論文全体での役割:
表現変換の帰結として、入力サイズを明示する。

具体例・直感:
88音を $d=2$ でまとめると縦方向が $44$ になり、時間方向も $t=4$ で圧縮されるので、行列が小さくなる。

^sec04-details-02

#### 第3文
sentence_id: sec04-details-03

> For model hyperparameters, in the ACG paradigm, the semantic prediction model contains 12 self-attention layers, the semantic reconstruction model contains 6 self-attention layers, and the re-embedding layer consists of 3 fully connected layers, all models use a hidden dimension of 1024.

日本語訳:
モデルのハイパーパラメータとして、ACG パラダイムでは、semantic prediction model は 12 層の self-attention 層を持ち、semantic reconstruction model は 6 層の self-attention 層を持ち、re-embedding layer は 3 層の全結合層から構成され、すべてのモデルで隠れ次元は $1024$ である。

解説:
要点:
各サブモデルの層数と隠れ次元を定義している。ただし，論文はparameter countを直接報告していない。また，parameter数の計算に必要なFFNの中間次元，語彙・位置embeddingの詳細，attention head数，Re-Embedding層の正確な入出力形状なども一部欠けているため，正確な「モデルサイズ」は求められない。

論文全体での役割:
少なくとも，Semantic Predictionの12層とSemantic Reconstructionの6層を合わせて18層，hidden dimension $d=1024$ の比較的大きなTransformerであることは分かる。

具体例・直感:
予測・復元・再埋め込みの各段階に異なる深さを割り当てつつ，表現の幅は1024次元で統一している。GPT系の規模感と比較する場合は，1つのACG Loopがおよそ2億parameter台，Hi-ACG全体がおよそ4億parameter台になる可能性が高い。

parameter数の概算:
decoder-only Transformerの1層について，self-attentionの $Q,K,V,O$ が約 $4d^2$，通常の2層FFNが約 $2d d_{\mathrm{ff}}$ のparameterを持つ。したがって，18層分は概算で

$$
N_{\mathrm{decoder}}
\approx
18\left(4d^2+2d d_{\mathrm{ff}}\right)
$$

となる。標準的な仮定として $d=1024$，$d_{\mathrm{ff}}=4d=4096$ を置くと，

$$
N_{\mathrm{decoder}}
\approx
18\times12\times1024^2
\approx226.5\text{M}
$$

である。さらにRe-Embeddingの3層をすべて $1024\times1024$ の全結合層と仮定すると約3.1Mが加わり，embedding，Projection，LayerNormなどを含めた**1つのACG Loopはおよそ230M parameters**と見積もられる。

Figure 4のSketch LoopとRefinement Loopが同じ規模の独立モデルで，parameterを共有しないと仮定すれば，**Hi-ACG全体では約460M parameters**となる。重みだけの保存容量は，概算で次のとおりである。

| 対象 | Parameters（概算） | FP32 | FP16／BF16 |
|---|---:|---:|---:|
| 1 ACG Loop | 約230M | 約0.92 GB | 約0.46 GB |
| Hi-ACG全体（2 Loop） | 約460M | 約1.84 GB | 約0.92 GB |

これは重みだけの容量であり，学習時にはgradient，optimizer state，activationが加わるため，必要なGPUメモリは大幅に増える。

概算の限界:
この約230M／460Mという値は，論文の報告値ではない。$d_{\mathrm{ff}}=4d$，Re-Embeddingの全層が1024次元，2つのLoopが同じ構成で重みを共有しない，という標準的だが未確認の仮定に基づく。特にFFN次元とLoop間のparameter共有が不明なので，正確なparameter数は著者の実装または追加情報がなければ確定できない。

^sec04-details-03

#### 第4文
sentence_id: sec04-details-04

> We trained on the MuseScore data for 30 epochs using 4 NVIDIA RTX 4090 GPUs, then continued fine-tuning our pre-trained model using POP909 data to improve generation performance.

日本語訳:
我々は MuseScore データで 4 台の NVIDIA RTX 4090 GPU を用いて 30 エポック学習し、その後、生成性能を向上させるために事前学習済みモデルを POP909 データで追加微調整した。

解説:
要点:
学習手順として、まず大規模データで学習し、その後別データで微調整する二段階学習を行っている。

論文全体での役割:
学習プロトコルと性能向上の方法を説明する。

具体例・直感:
最初に大きなデータで基本能力を身につけ、次に別データで仕上げることで、よりよい生成結果を狙っている。

^sec04-details-04

### Baseline

#### 第1文
sentence_id: sec04-baseline-01

> We compare against Transformer-based models (Music Transformer, BPE Transformer) and diffusion-based model (Cascaded-Diff), all fine-tuned on the same datasets for fair comparison.

日本語訳:
Transformerベースのモデル（Music Transformer、BPE Transformer）と、拡散ベースのモデル（Cascaded-Diff）を比較対象とし、いずれも公平な比較のため同じデータセットでファインチューニングした。

解説:
要点:
比較実験では、代表的な Transformer 系と拡散系のモデルを同条件で比較する。

論文全体での役割:
実験設定のベースライン説明で、比較対象と公平性を明示する。

具体例・直感:
「相手チーム」を先に揃え、学習データも同じにしてから性能差を見る、ということ。

^sec04-baseline-01

#### 第2文
sentence_id: sec04-baseline-02

> We also conduct ablation studies on Hi-ACG components.

日本語訳:
また、Hi-ACG の各構成要素についてアブレーション実験も行った。

解説:
要点:
各コンポーネントの寄与を切り分けて確認する。

論文全体での役割:
モデル設計の有効性を検証するための補助実験を示す。

具体例・直感:
部品を1つずつ外して、どの部品が効いているかを見る。

^sec04-baseline-02

#### 第3文
sentence_id: sec04-baseline-03

> In tables, “GT" denotes ground truth, “MT" denotes Music Transformer, “BT" denotes BPE Transformer, “CD" denotes Cascaded-Diff, “Full" denotes the complete framework, “SL" denotes the sketch loop, and “SP" denotes the semantic prediction.

日本語訳:
表では、`GT` は ground truth、`MT` は Music Transformer、`BT` は BPE Transformer、`CD` は Cascaded-Diff、`Full` は完全なフレームワーク、`SL` は sketch loop、`SP` は semantic prediction を表す。

解説:
要点:
以後の表記の略語対応を定義している。

論文全体での役割:
結果表の凡例として、表中の略称を読み解けるようにする。

具体例・直感:
表に出る短いラベルが何を指すかを、最初にまとめて説明している。

^sec04-baseline-03

### Objective Evaluation

#### 第1文
sentence_id: sec04-objective-evaluation-01

> To objectively evaluate the music generated by various models, we design specialized music evaluation metrics.

日本語訳:
さまざまなモデルが生成した音楽を客観的に評価するために、音楽に特化した評価指標を設計した。

解説:
要点:
主観評価ではなく、定量的な音楽評価指標を用いる。

論文全体での役割:
評価方法の導入文として、指標設計の目的を述べる。

具体例・直感:
聞いた印象だけでなく、数値で比べられるものさしを作る。

^sec04-objective-evaluation-01

#### 第2文
sentence_id: sec04-objective-evaluation-02

> The evaluation metrics encompass four aspects, assessing both model-generated and real music from pitch, rhythm, harmony, and melody.

日本語訳:
この評価指標は、ピッチ、リズム、ハーモニー、メロディという4つの観点から、モデル生成音楽と実音楽の両方を評価する。

解説:
要点:
評価は単一の尺度ではなく、音楽性の複数側面をカバーする。

論文全体での役割:
評価指標の全体構成を示し、何を測るかを整理する。

具体例・直感:
旋律だけでなく、音の高さや長さ、和音の整合性もまとめて見る。

^sec04-objective-evaluation-02

#### 第3文
sentence_id: sec04-objective-evaluation-03

> Pitch evaluation employs information entropy to quantify note diversity within a musical piece.

日本語訳:
ピッチの評価では、情報エントロピーを用いて、楽曲内の音符の多様性を定量化する。

解説:
要点:
ピッチのばらつきは情報エントロピーで測る。

論文全体での役割:
ピッチ評価の具体的な指標を導入する。

具体例・直感:
同じ音ばかりならエントロピーは低く、いろいろな音が出れば高い。

^sec04-objective-evaluation-03

#### 第4文
sentence_id: sec04-objective-evaluation-04

> The information entropy is calculated as follows, where p(i) represents the probability of note occurrence.

日本語訳:
情報エントロピーは次のように計算する。ここで $p(i)$ は音符が出現する確率を表す。

解説:
要点:
各音の出現確率からエントロピーを計算する。

論文全体での役割:
評価指標の定義式と記号説明を与える。

具体例・直感:
各音がどれくらいの頻度で現れるかを確率として数え、その偏りを測る。

^sec04-objective-evaluation-04

#### 第5文
sentence_id: sec04-objective-evaluation-05

> Higher pitch entropy indicates greater pitch diversity with a more uniform distribution.

日本語訳:
ピッチエントロピーが高いほど、ピッチの多様性が大きく、分布はより一様であることを示す。

解説:
要点:
エントロピー値が高いほど音高の偏りが少ない。

論文全体での役割:
指標値の解釈を補足する。

具体例・直感:
特定の音に集中していないほど、音の種類が散らばっている。

^sec04-objective-evaluation-05

#### 第6文
sentence_id: sec04-objective-evaluation-06

> Hpitch =− n∑ i=1 p(i) log2p(i) 
>
> Similar to pitch evaluation, rhythm evaluation employs entropy to measure rhythmic complexity by analyzing the frequency and distribution of various note durations.

日本語訳:
$H_{\mathrm{pitch}} = -\sum_{i=1}^{n} p(i)\log_2 p(i)$。ピッチ評価と同様に、リズム評価でもエントロピーを用い、さまざまな音価の出現頻度と分布を分析してリズムの複雑さを測定する。

解説:
要点:
リズムも、音価分布のエントロピーで複雑さを測る。

論文全体での役割:
ピッチ評価と並ぶ、リズム評価の定義を与える。

具体例・直感:
短い音と長い音がどれくらい混ざっているかを見ると、リズムの単調さが分かる。

^sec04-objective-evaluation-06

#### 第7文
sentence_id: sec04-objective-evaluation-07

> Here, p(j) denotes the probability of each duration type.

日本語訳:
ここで $p(j)$ は各音価タイプが現れる確率を表す。

解説:
要点:
リズム指標でも、各音価の確率分布を使う。

論文全体での役割:
リズム評価式の記号説明を補う。

具体例・直感:
四分音符や八分音符など、それぞれの出やすさを確率で表している。

^sec04-objective-evaluation-07

#### 第8文
sentence_id: sec04-objective-evaluation-08

> Hrhythm =− n∑ j=1 p(j) log2p(j) 
>
> Harmonic consistency evaluates the degree of matching between notes and tonality.

日本語訳:
$H_{\mathrm{rhythm}} = -\sum_{j=1}^{n} p(j)\log_2 p(j)$。ハーモニーの一貫性は、音と調性がどの程度一致しているかを評価する。

解説:
要点:
和声面では、調性との整合性を測る。

論文全体での役割:
評価指標のうちハーモニー評価の説明に入る。

具体例・直感:
曲のキーに対して、出てくる音がどれだけ自然に収まっているかを見る。

^sec04-objective-evaluation-08

#### 第9文
sentence_id: sec04-objective-evaluation-09

> We identify the musical tonality using Music21’s (Cuthbert and Ariza, 2010) key analysis algorithm, then calculate the proportion of notes that belong to the tonal distribution.

日本語訳:
Music21 の `key analysis` アルゴリズム（Cuthbert and Ariza, 2010）を用いて楽曲の調性を特定し、そのうえで、その調性分布に属する音符の割合を計算する。

解説:
要点:
まず調性を推定し、その調に合う音の割合でハーモニー整合性を測る。

論文全体での役割:
ハーモニー評価の具体的な計算手順を示す。

具体例・直感:
曲の“主調”を見つけてから、その調に合う音がどれだけ使われているかを数える。

^sec04-objective-evaluation-09

#### 第10文
sentence_id: sec04-objective-evaluation-10

> The melodic smoothness metric is based on melodic fluency principles in music theory, assessing smoothness by analyzing the size of intervals between adjacent notes in the melody.

日本語訳:
旋律の滑らかさ指標は、音楽理論における旋律の流麗さの原則に基づいており、旋律中の隣接音同士の音程の大きさを分析することで滑らかさを評価する。

解説:
要点:
隣接音の音程差を見れば、旋律がどれだけ滑らかかを定量化できる、という主張です。

論文全体での役割:
客観評価における評価指標の定義を導入する文です。

具体例・直感:
メロディが階段のように少しずつ動くほど滑らかで、急に大きく跳ぶほど不自然に感じやすい、という考え方です。

^sec04-objective-evaluation-10

#### 第11文
sentence_id: sec04-objective-evaluation-11

> Specifically, we define intervals exceeding a perfect fourth as large leaps and calculate the proportion of large leaps in the melody, where more frequent large leaps reduce the perceived musical quality.

日本語訳:
具体的には、完全四度を超える音程を大きな跳躍と定義し、旋律中に占める大きな跳躍の割合を計算する。大きな跳躍が多いほど、知覚される音楽品質は低下する。

解説:
要点:
大きな跳躍の頻度が高いほど、旋律品質は悪いとみなします。

論文全体での役割:
旋律滑らかさ指標の計算方法と、その品質との関係を説明しています。

具体例・直感:
歌いやすい旋律は近い音へ進みやすく、遠い音への飛び跳ねが増えると聴き手に荒く聞こえやすい、という直感です。

^sec04-objective-evaluation-11

#### 第12文
sentence_id: sec04-objective-evaluation-12

> We conduct objective evaluation across three tasks: 30-second short music generation, 2-minute long music generation, and conditional long music generation.

日本語訳:
私たちは、30秒の短い音楽生成、2分の長い音楽生成、条件付き長尺音楽生成という3つのタスクで客観評価を行う。

解説:
要点:
評価は単一設定ではなく、長さと条件の異なる3種類の生成タスクで実施します。

論文全体での役割:
客観評価の対象タスクを一覧化し、評価範囲を示しています。

具体例・直感:
短い曲では局所的な自然さ、長い曲では全体のまとまりや破綻の少なさ、条件付きでは続き方のうまさを見る、という切り分けです。

^sec04-objective-evaluation-12

#### 第13文
sentence_id: sec04-objective-evaluation-13

> Short music generation primarily reflects local musical quality, while long music generation assesses fluency, structure, and compositional completeness.

日本語訳:
短い音楽生成は主に局所的な音楽品質を反映し、長い音楽生成は流暢さ、構造、作曲としての完結性を評価する。

解説:
要点:
短尺と長尺では、見ている品質の種類が異なります。

論文全体での役割:
各タスクが何を測るのかを説明し、後続の結果解釈の前提を与えています。

具体例・直感:
短い断片は音のつながりの自然さ、長い曲は途中で崩れないかや終わりまで設計されているかを見ます。

^sec04-objective-evaluation-13

#### 第14文
sentence_id: sec04-objective-evaluation-14

> Conditional music generation shows the model’s ability to continue music from given input, demonstrating music understanding and completion capabilities.

日本語訳:
条件付き音楽生成は、与えられた入力から音楽を継続するモデルの能力を示し、音楽理解と補完能力を実証する。

解説:
要点:
入力を受けて自然に続けられるかが、条件付き生成では重要だということです。

論文全体での役割:
条件付き生成タスクの意味づけを述べています。

具体例・直感:
途中まで書かれた曲の続きを、雰囲気や調性を保ったまま自然に書き足せるかを見るイメージです。

^sec04-objective-evaluation-14

#### 第15文
sentence_id: sec04-objective-evaluation-15

> Because LLM-based evaluation is not yet a widely accepted primary protocol for symbolic music generation, we treat it as supplementary evidence rather than a main claim and report those results in Appendix E.

日本語訳:
LLMベースの評価は、記号音楽生成においてまだ広く受け入れられた主要な手法ではないため、私たちはそれを主張の中心ではなく補足的な証拠として扱い、その結果は付録Eに示す。

解説:
要点:
LLM-based evaluationとは，生成した音楽を人間だけでなくLarge Language Modelにも提示し，評価基準を記したpromptに従って品質スコアを出させる方法である。“LLM-as-a-judge”とも呼ばれる。この論文ではQwen3-235B-A22Bを評価者として使用し，旋律（melody），リズム（rhythm），編曲（arrangement）を考慮して，生成音楽へ1〜5点のMOS-styleスコアを付けている。高いほど良い評価である。

論文全体での役割:
統計的な自動指標と人間による聴取評価に加え，別のモデルによる総合的な品質判断を参考情報として加えている。ただし著者らは，記号音楽生成におけるLLM-as-a-judgeは標準的な主要評価法ではないとして，中心的な性能根拠には使用していない。

具体例・直感:
人間の採点であれば，評価者が曲を聴いて「旋律の自然さ，リズム，編曲を総合して5点中4点」と回答する。LLM-based evaluationでは，その評価者の役割をLLMに担当させる。MOS-styleは人間のMean Opinion Scoreに似た1〜5の尺度を使うという意味であり，ここでは人間の平均点そのものではない。

この論文での手順:

1. Hi-ACG，ベースライン，Ground Truthなどの音楽サンプルを用意する。
2. Qwen3-235B-A22Bへ音楽と評価指示を与える。
3. 旋律，リズム，編曲を考慮した1〜5点の総合スコアを出させる。
4. 30秒無条件生成，2分無条件生成，2分条件付き生成について結果を集計する。

Appendix EのTable 5では，Hi-ACG Fullのスコアは30秒無条件生成で3.10，2分無条件生成で3.17，2分条件付き生成で3.30である。Ground Truthはそれぞれ3.50，3.55，3.55であり，Fullは正解楽曲には届かないが，多くの比較モデルより高いという参考結果になっている。

重要な記載不足:
論文は，Qwen3へ音楽をどの形式で入力したかを説明していない。音声として聴かせたのか，MIDI／piano token／ABC記譜などをテキスト化したのか，piano roll画像を使ったのかが不明である。また，実際の評価prompt，1〜5点のrubric，各条件の評価曲数，複数回採点したか，temperature，提示順序，モデル名を隠したか，スコアの平均方法も記載されていない。そのため，数値を第三者が同じ条件で再現することはできない。

なぜ補助評価に留めるのか:
LLMの点数はpromptや入力表現に左右され，音楽的な聴感を人間と同じように判断できる保証もない。また，評価対象と評価モデルの学習データの重複，採点のばらつき，モデル固有の好みなどのbiasもあり得る。したがって，この論文でも客観指標や79人による人間の聴取評価を置き換えるものではなく，それらを補完する参考値として扱っている。

^sec04-objective-evaluation-15

#### Table 1 キャプション
table_id: sec04-table-1

> Table 1: Objective evaluation results for 30-second unconditional music generation. Performance improves when the Pitch, Rhythm, Harmony, and Melody values are closer to the ground truth.

日本語訳:
表1：30秒の無条件音楽生成における客観評価結果。Pitch，Rhythm，Harmony，Melodyの値がground truthに近いほど，性能が高い。

| Model | Pitch | Rhythm | Harmony | Melody |
|---|---:|---:|---:|---:|
| GT | 1.92 | 1.43 | 0.87 | 0.52 |
| MT | 1.95 | 1.66 | 0.94 | 0.41 |
| BT | 3.16 | 1.74 | 0.90 | 0.55 |
| CD | 3.26 | 2.36 | 0.91 | 0.66 |
| w/o SL & SP | 2.44 | 1.80 | 0.94 | 0.40 |
| w/o SL | 1.32 | 1.71 | 0.84 | 0.62 |
| Full | 1.43 | 1.69 | 0.89 | 0.60 |

解説:
この表は30秒という短い曲で，音高分布，リズム分布，調性との整合，旋律の跳躍傾向が実楽曲GTへどれだけ近いかを見る。4指標は尺度が異なるため，単純合計や「大きい方が良い」という読み方はできない。

PitchとRhythmではMTがGTに最も近い。HarmonyではFullの0.89がGTの0.87に最も近く，MelodyではBTの0.55がGTの0.52に最も近い。したがって，30秒生成においてFullが全客観指標で最良という結果ではない。短区間では既存モデルも局所統計を再現でき，Hi-ACGの長期構造上の利点がまだ表れにくいと解釈できる。

略称:
GTは実楽曲，MTはMusic Transformer，BTはBPE Transformer，CDはCascaded-Diff，SLはSketch Loop，SPはSemantic Prediction，Fullは全構成を備えたHi-ACGである。

^sec04-table-1

#### Table 2 キャプション
table_id: sec04-table-2

> Table 2: Objective evaluation results for 2-minute unconditional music generation. Performance improves when the Pitch, Rhythm, Harmony, and Melody values are closer to the ground truth.

日本語訳:
表2：2分の無条件音楽生成における客観評価結果。Pitch，Rhythm，Harmony，Melodyの値がground truthに近いほど，性能が高い。

| Model | Pitch | Rhythm | Harmony | Melody |
|---|---:|---:|---:|---:|
| GT | 2.20 | 1.06 | 0.90 | 0.50 |
| MT | 3.49 | 3.19 | 0.92 | 0.29 |
| BT | 3.16 | 1.74 | 0.90 | 0.55 |
| CD | 3.38 | 2.30 | 0.91 | 0.90 |
| w/o SL & SP | — | — | — | — |
| w/o SL | 1.56 | 0.84 | 0.83 | 0.41 |
| Full | 2.43 | 1.03 | 0.90 | 0.47 |

解説:
2分へ長くすると，従来モデルのPitchとRhythmがGTから大きく離れる一方，FullはPitch 2.43対GT 2.20，Rhythm 1.03対GT 1.06まで近づいている。HarmonyはFullとBTがGTと同じ0.90で，MelodyはFullの0.47がGTの0.50に最も近い。

表1との比較では，Fullの優位性が長尺条件で明確になる。これは，短い局所パターンだけでなく，2分間にわたる音高・リズム・旋律の統計を崩さず保つうえで，階層化とSemantic Predictionが有効だという論文の主張に対応する。“w/o SL & SP”のダッシュは数値が報告されていないことを表すが，未評価なのか生成に失敗したのかは説明されていない。

^sec04-table-2

#### Table 3 キャプション
table_id: sec04-table-3

> Table 3: Objective evaluation results for 2-minute conditional music generation. Performance improves when the Pitch, Rhythm, Harmony, and Melody values are closer to the ground truth.

日本語訳:
表3：2分の条件付き音楽生成における客観評価結果。Pitch，Rhythm，Harmony，Melodyの値がground truthに近いほど，性能が高い。

| Model | Pitch | Rhythm | Harmony | Melody |
|---|---:|---:|---:|---:|
| GT | 2.20 | 1.06 | 0.90 | 0.50 |
| MT | 3.73 | 3.53 | 0.96 | 0.37 |
| BT | 3.89 | 3.20 | 0.88 | 0.66 |
| CD | — | — | — | — |
| w/o SL & SP | — | — | — | — |
| w/o SL | 2.69 | 1.90 | 0.99 | 0.33 |
| Full | 2.19 | 1.27 | 0.91 | 0.43 |

解説:
この表は，冒頭などの音楽入力を条件として与え，その続きを2分まで生成する能力を見る。FullはPitch 2.19対GT 2.20，Harmony 0.91対GT 0.90とほぼ一致し，RhythmとMelodyも報告された生成モデルの中でGTに最も近い。

“w/o SL”は全指標でFullよりGTから離れており，入力された音楽の特徴を長く保ちながら続きを生成するにはSketch Loopが重要であることを示唆する。CDと“w/o SL & SP”の数値がない理由は論文に書かれていないため，ダッシュを0点や失敗値として解釈してはいけない。

^sec04-table-3

### Subjective Evaluation

#### 第1文
sentence_id: sec04-subjective-evaluation-01

> In music generation tasks, subjective evaluation often provides a more intuitive reflection of the quality of the generated music’s impact on listeners.

日本語訳:
音楽生成タスクでは、主観評価は生成された音楽が聴き手に与える印象の質を、より直感的に反映することが多い。

解説:
要点:
聴き手の印象を知るには、主観評価が有効だという主張です。

論文全体での役割:
主観評価を導入し、客観指標だけでは捉えにくい側面を補います。

具体例・直感:
数値が良くても聴いてみると退屈だったり、その逆もあるため、実際の聴感を人が評価する必要がある、ということです。

^sec04-subjective-evaluation-01

#### 第2文
sentence_id: sec04-subjective-evaluation-02

> We also conducted a comparison between our model and the baseline in subjective evaluation.

日本語訳:
また，主観評価において，我々のモデルとベースラインの比較も行った。

解説:
要点:
人間による主観評価でも，Hi-ACGと比較モデルの生成品質を比較する。

論文全体での役割:
客観指標だけでなく，実際に音楽を聴いた評価者が感じる品質についてもベースラインと比較することを示している。

具体例・直感:
数値上の音高・リズム分布だけでは捉えにくい，自然さ，滑らかさ，豊かさを聴感で比較する段階である。

^sec04-subjective-evaluation-02

#### 第3文
sentence_id: sec04-subjective-evaluation-03

> The subjective evaluation employed the MOS method, where evaluators rate each music sample on a scale from 1 to 5, with higher scores indicating superior musical quality.

日本語訳:
主観評価ではMOS法を用い，評価者は各音楽サンプルを1〜5の尺度で採点した。点数が高いほど，音楽品質が優れていることを表す。

解説:
要点:
人間の評価者が各曲を5段階で採点し，その平均によって知覚品質を比較する。

論文全体での役割:
主観評価の尺度を定義している。Table 1〜3とは異なり，Table 4のMOS値はGTへの近さではなく，数値自体が高いほど良い。

具体例・直感:
1は低品質，5は高品質という評価を複数人から集め，平均点を比較するイメージである。

^sec04-subjective-evaluation-03

#### 第4文
sentence_id: sec04-subjective-evaluation-04

> Evaluators were blinded to which model generated each music sample.

日本語訳:
評価者には，各音楽サンプルをどのモデルが生成したか分からないようにした。

解説:
要点:
モデル名による先入観を避けるため，評価を盲検化した。

論文全体での役割:
主観評価の公平性を高める実験手続きを説明している。

具体例・直感:
「これは提案モデルの曲だ」と知って高く採点するようなbiasを抑える。

^sec04-subjective-evaluation-04

#### 第5文
sentence_id: sec04-subjective-evaluation-05

> The evaluators were 79 volunteers with music education backgrounds, including 46 males and 33 females.

日本語訳:
評価者は音楽教育の背景を持つ79人のボランティアで，男性46人，女性33人だった。

解説:
要点:
音楽について一定の知識を持つ79人が評価に参加した。

論文全体での役割:
評価者数と背景を示し，主観評価の実施規模を説明している。

具体例・直感:
音楽に慣れた評価者に聴いてもらうことで，曲の自然さや表現力を判断しやすくしている。

^sec04-subjective-evaluation-05

#### 第6文
sentence_id: sec04-subjective-evaluation-06

> Table 4 reports the subjective evaluation results on long-form music generation.

日本語訳:
表4は，長尺音楽生成における主観評価結果を示す。

解説:
要点:
次のTable 4が人間による長尺生成の評価結果であることを示している。

論文全体での役割:
評価方法の説明から結果表へ移る導入文である。

具体例・直感:
ここからはOverall，Smoothness，Richnessの平均点を比較する。

^sec04-subjective-evaluation-06


#### Table 4 キャプション
table_id: sec04-table-4

> Table 4: Subjective evaluation results for long-form music generation. We report mean human ratings on overall quality, smoothness, and richness for ground-truth music (GT), baseline systems, and ablated variants of our method. The full model consistently receives the highest scores among all generated systems.

日本語訳:
表4：長尺音楽生成における主観評価結果。Ground Truth音楽（GT），ベースライン，および提案手法のアブレーション版について，全体品質，滑らかさ，豊かさに対する人間の平均評価を示す。Fullモデルは，すべての生成システムの中で一貫して最高得点を得ている。

| Score | GT | MT | BT | CD | w/o SL & SP | w/o SL | Full |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 3.31 | 1.96 | 2.05 | 2.91 | 1.85 | 2.52 | 3.02 |
| Smoothness | 3.58 | 1.77 | 1.93 | 2.97 | 1.82 | 2.58 | 3.10 |
| Richness | 3.52 | 1.83 | 2.06 | 2.94 | 1.76 | 2.50 | 3.11 |

解説:
Table 1〜3とは異なり，この表は1〜5のMOSなので高いほど良い。Overallは総合品質，Smoothnessはフレーズ間のつながりや急な変化の少なさ，Richnessは音楽表現の多様さ・豊かさを表す。

GTが3指標すべてで最高だが，生成モデルの中ではFullがOverall 3.02，Smoothness 3.10，Richness 3.11で最高である。最も強いベースラインCDとの差はOverallで+0.11，Smoothnessで+0.13，Richnessで+0.17であり，特にRichnessの差が大きい。

“w/o SL & SP”は全指標で最も低く，“w/o SL”はそこから回復するがFullには届かない。この結果は，Semantic PredictionだけでなくSketch Loopも人間が感じる滑らかさと豊かさに寄与するというアブレーションの根拠になっている。ただし，平均値だけが示され，標準偏差，信頼区間，有意差検定，評価曲数は報告されていないため，差の統計的な確実性は判断できない。

^sec04-table-4

#### 第7文
sentence_id: sec04-subjective-evaluation-07

> Among all generated systems, the full Hi-ACG model achieves the best performance across all three dimensions, obtaining an overall score of 3.02, a smoothness score of 3.10, and a richness score of 3.11.

日本語訳:
生成されたすべてのシステムの中で、完全版 Hi-ACG モデルが3つの観点すべてで最良の性能を示し、総合スコア3.02、滑らかさスコア3.10、豊かさスコア3.11を得た。

解説:
要点:
Full Hi-ACG が全指標で最高だった。

論文全体での役割:
主観評価の主要結果を述べる

具体例・直感:
総合的な良さだけでなく、流れの自然さや表現の豊かさでも一番評価されている。

^sec04-subjective-evaluation-07

#### 第8文
sentence_id: sec04-subjective-evaluation-08

> It consistently outperforms all baseline methods, indicating that our framework produces music that is not only preferred in overall quality, but also perceived as more coherent and musically expressive by human listeners.

日本語訳:
これは一貫してすべてのベースライン手法を上回っており、我々の枠組みが総合品質で好まれるだけでなく、人間の聴取者にはより一貫性があり、より音楽的に表現力が高いと知覚されていることを示している。

解説:
要点:
ベースライン全体に対する優位性を示している。

論文全体での役割:
提案法の効果を解釈する

具体例・直感:
単に点が高いだけでなく、曲としてまとまっていて表情も豊かに聞こえる。

^sec04-subjective-evaluation-08

#### 第9文
sentence_id: sec04-subjective-evaluation-09

> Although a gap to ground-truth music still remains, the full model is substantially closer to GT than the competing systems, especially in smoothness and richness, suggesting that Hi-ACG is more effective at maintaining long-range continuity while generating diverse musical content.

日本語訳:
正解音楽との差はまだ残るものの、完全版モデルは競合システムよりも GT にかなり近く、とくに滑らかさと豊かさで優れている。これは、Hi-ACG が多様な音楽コンテンツを生成しながら、長距離の連続性を維持するのにより効果的であることを示唆している。

解説:
要点:
GT に近く、長距離の連続性と多様性を両立している。

論文全体での役割:
GT 比較から性能を解釈する

具体例・直感:
途中で不自然に切れにくく、しかも単調になりすぎない曲を作れている。

^sec04-subjective-evaluation-09

#### 第10文
sentence_id: sec04-subjective-evaluation-10

> Notably, CD is the strongest baseline in subjective evaluation, but it still falls short of the full Hi-ACG model on all three criteria.

日本語訳:
注目すべきことに、CD は主観評価では最も強いベースラインだが、それでも3つの基準すべてで完全版 Hi-ACG に及ばない。

解説:
要点:
最強ベースラインの CD でも Full には届かない。

論文全体での役割:
ベースライン比較を補強する

具体例・直感:
かなり強い比較対象に対しても、提案法が上回っている。

^sec04-subjective-evaluation-10

#### 第11文
sentence_id: sec04-subjective-evaluation-11

> This indicates that the advantage of our method is not limited to a single perceptual aspect; instead, it improves both structural continuity and musical richness in a consistent manner.

日本語訳:
これは，本手法の利点が単一の知覚的側面に限られず，構造的な連続性と音楽的な豊かさの両方を一貫して改善することを示している。

解説:
要点:
Hi-ACGは滑らかさだけ，または豊かさだけに特化した改善ではない。

論文全体での役割:
CDとの比較結果を，複数の知覚品質を同時に改善したものとして解釈している。

具体例・直感:
長く自然につながるだけでなく，単調にならず表現も豊かな曲を生成できるという主張である。

^sec04-subjective-evaluation-11

#### 第12文
sentence_id: sec04-subjective-evaluation-12

> The relatively large gains in smoothness further suggest that the proposed framework is particularly effective in reducing abrupt transitions and preserving coherence over long musical horizons.

日本語訳:
比較的大きなSmoothnessの向上は，提案フレームワークが急激な遷移を抑え，長い音楽的時間範囲にわたって一貫性を保つうえで特に有効であることをさらに示唆している。

解説:
要点:
Smoothnessの改善を，長尺生成での不自然な切り替わりの減少と結び付けている。

論文全体での役割:
主観評価からHi-ACGの長期的な一貫性を解釈する。

具体例・直感:
フレーズごとに雰囲気が突然飛ぶのではなく，曲が自然につながって聴こえることを表す。

^sec04-subjective-evaluation-12

#### 第13文
sentence_id: sec04-subjective-evaluation-13

> The ablation results show a similar trend: removing both SL and SP leads to the largest performance drop, while removing only SL partially recovers the scores but still remains clearly below the full model.

日本語訳:
アブレーション結果も同様の傾向を示す。SLとSPの両方を除くと性能低下が最も大きく，SLだけを除いた場合はスコアが部分的に回復するが，依然としてFullモデルを明確に下回る。

解説:
要点:
SLとSPの両方が主観品質へ寄与している。

論文全体での役割:
Table 4のアブレーション列を解釈し，各構成要素の必要性を示している。

具体例・直感:
両機能を外すと最も悪化し，Sketch Loopだけを外しても完全には回復しない。

^sec04-subjective-evaluation-13

#### 第14文
sentence_id: sec04-subjective-evaluation-14

> These findings verify that both components contribute to human-perceived quality, and that their combination is important for producing smooth and rich long-form musical structures.

日本語訳:
これらの結果は，両方の構成要素が人間の知覚する品質に寄与し，その組合せが滑らかで豊かな長尺音楽構造を生成するために重要であることを確認している。

解説:
要点:
Sketch LoopとSemantic Predictionを組み合わせることが重要である。

論文全体での役割:
アブレーションと主観評価から得られた結論をまとめる。

具体例・直感:
片方だけでも効果はあるが，両方を備えたFullで初めて滑らかさと豊かさが最大になる。

^sec04-subjective-evaluation-14

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
