---
paper_id: paper-2023-figaro-generating-symbolic-music-with-fine-grained-artistic-control
section_id: experiments
section_order: 6
title: Experiments
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 84
created: 2026-04-18
updated: 2026-04-18
---

# Experiments

## 精読

### subsection 1

#### 第1文
sentence_id: sec06-subsection-1-01

> Recent work on controllable generation has largely focused on single-track symbolic music and to the best of our knowledge, there are no competitive baselines for multi-track music generation with fine-grained control.

日本語訳:
制御可能生成に関する最近の研究は、主に単一トラックの記号音楽に焦点を当てており、私たちの知る限り、細かな制御を伴うマルチトラック音楽生成に対して競争力のあるベースラインは存在しない。

解説:
要点:
既存研究は単一トラック中心で、マルチトラックの細粒度制御を公平に比較できる既存手法がほぼないことを示している。

論文全体での役割:
本節の実験設計の出発点として、比較対象の欠如を明示し、本研究の評価設定の必要性を正当化する。

具体例・直感:
1本の旋律だけ生成するより、ピアノ・ベース・ドラムなど複数楽器を同時に条件付きでコントロールする方が難しく、まず比較できる強いベースラインがない点がボトルネックになる。

^sec06-subsection-1-01

#### 第2文
sentence_id: sec06-subsection-1-02

> To make due, we train two state-of-the-art methods for single-track controllable generation (Choi et al., 2020; Wu & Yang, 2021) on the REMI+ input representation, which allows us to apply them to a multi-track setting.

日本語訳:
これに対応するため、我々は単一トラック向けの最先端2手法（Choiら, 2020；Wu & Yang, 2021）をREMI+入力表現で学習し、この表現を用いることでそれらをマルチトラック設定に適用できるようにした。

解説:
要点:
単一トラック手法をそのまま評価するのではなく、同一の表現形式に再学習することで、マルチトラックでも比較可能なベースラインを作る。

論文全体での役割:
公平な比較のための実験ハイレベル基盤を作り、提案法を先行手法と同条件で比較できるようにする。

具体例・直感:
楽器ごとの情報をREMI+上で整形し、入力フォーマットを統一すれば、単一トラック向けモデルでも複数トラックのデータを扱えるように近づけられる。

^sec06-subsection-1-02

#### 第3文
sentence_id: sec06-subsection-1-03

> We also train an unconditional baseline based on Music Transformer (Huang et al., 2018), which acts as a sanity check: It has no additional information about the target sequence and essentially performs “random guessing”, i.e. it uniformly samples a sequence from the training distribution.

日本語訳:
また、Music Transformer（Huangら, 2018）を基にした無条件ベースラインも学習した。これはサニティチェックとして機能し、ターゲット列に関する追加情報を持たないため、実質的には“ランダム推測”を行うことになり、訓練分布から一様に列をサンプリングする。

解説:
要点:
条件情報を与えない基準線を設け、制御付き生成の最低限の有効性を確認する。

論文全体での役割:
評価における下限（ランダム生成に近い）を提供し、条件付きモデルの改善度合いを測るための基準を与える。

具体例・直感:
目標の特徴を見ないモデルは、単に分布内で当たり外れを当てるだけなので、良くても平均的な音楽を均等抽出する程度。条件付きモデルがこれを上回るかで有効性を判断できる。

^sec06-subsection-1-03

#### 第4文
sentence_id: sec06-subsection-1-04

> If any conditional model performs worse than unconditional on similarity metrics, it is an indication for mode collapse (Dieng et al., 2018).

日本語訳:
もしどの条件付きモデルも類似度指標で無条件モデルより悪ければ、それはモード崩壊の兆候を示している（Diengら, 2018）。

解説:
要点:
条件を与えたはずのモデルが下振れする場合、生成の多様性や分布の表現に異常がある可能性を指摘している。

論文全体での役割:
実験結果の異常検知規準として、無条件ベースラインとの比較を通じてモデル劣化（mode collapse）を解釈する。

具体例・直感:
たとえば同じパターンだけを繰り返すモデルは条件に従っていないとみなせるので、類似度で無条件より悪いなら、条件を使っているという利点が失われていることになる。

^sec06-subsection-1-04

#### 第5文
sentence_id: sec06-subsection-1-05

> Indeed, although the training of MuseMorphose (Wu & Yang, 2021) initially appeared to be successful, quantitative analysis revealed that the model had suffered mode collapse, as evidenced by the small chord and instrument entropy in Table 2 and the worse-than-unconditional performance on some of the style transfer metrics in Table 3a.

日本語訳:
実際、MuseMorphose（Wu & Yang, 2021）の学習は一見はうまく進んでいるように見えたが、定量的分析ではこのモデルがモード崩壊を起こしていることが明らかになった。これは、表2に示されたコード進行と楽器のエントロピーが小さいこと、および表3aのいくつかのスタイル転送指標で無条件モデルよりも悪い性能を示したことによって示される。

解説:
要点:
この文は、表面的には学習が成功しているように見えるモデルでも、エントロピー低下や条件付き性能の劣化で、多様性の欠如（モード崩壊）が起きていることを示している。

論文全体での役割:
MuseMorphoseを評価する部分で、その有効性を否定する根拠を示し、後続の比較先を決めるための問題提起を行う役割。

具体例・直感:
例えば、出力されるコードや楽器の種類が少数に偏ると、見た目の損失は小さくても、モデルは“同じパターン”ばかりを繰り返しているだけという状態です。条件を変えても良くならないなら、条件制御が機能していないサインです。

^sec06-subsection-1-05

#### 第6文
sentence_id: sec06-subsection-1-06

> As this model was originally designed for modelling single-track piano music and the LakhMIDI dataset constitutes a quite drastic domain shift, we instead focus on comparison to Choi et al. (2020).

日本語訳:
このモデルは本来、単一トラックのピアノ音楽をモデリングするために設計されており、LakhMIDIデータセットはかなり大きなドメインシフトを含むため、我々は代わりにChoiら（2020）との比較に焦点を当てる。

解説:
要点:
比較対象は、対象データの性質が大きく異なるMuseMorphoseとは公平性が取れないため、より適切な参照先（Choiら）に限定して比較するべきだと述べている。

論文全体での役割:
実験設計上の公平性と妥当性を担保するため、比較ベースライン選定の理由を明確化する段落。

具体例・直感:
ピアノ向けのモデルを、複数楽器や別形式のデータで評価すると、性能差は学習手法ではなくデータ適合性の問題で歪む可能性があります。家電の設計図を別仕様の住宅に当てはめるのと同じイメージです。

^sec06-subsection-1-06

#### 第7文
sentence_id: sec06-subsection-1-07

> Details on baseline training are given in Appendix E.

日本語訳:
ベースライン学習の詳細は付録Eで示されている。

解説:
要点:
ベースラインの学習設定や再現に必要な実験詳細は本文外に置き、本文を簡潔に保っている。

論文全体での役割:
実験再現性の補足情報の参照先を示し、本文本文の構成を整理するための案内。

具体例・直感:
実装に必要なハイパーパラメータや学習手順は、本文の主張を邪魔しないよう、注目度が高い結論から外して付録にまとめるのが一般的です。

^sec06-subsection-1-07

### Human Input

#### 第1文
sentence_id: sec06-human-input-01

> The question of how well FIGARO can handle human-generated descriptions is both important and tricky to evaluate quantitatively, as both Fexpert and especially Flearned require time and domain knowledge to create (albeit substantially less than composing a piece of music from scratch).

日本語訳:
FIGAROが人手で生成された記述をどの程度処理できるかという問題は、重要である一方、定量的に評価することが難しい。なぜなら、Fexpertと特にFlearnedのどちらも作成には時間と分野知識を要するからである（ただし、楽曲をゼロから作曲するよりは大幅に少ない労力である）。

解説:
要点:
人間が作る説明文を使う実験は有用だが、評価関数自体の作成コストが高く、定量評価が難しいというジレンマを示している。

論文全体での役割:
Human Input実験の動機と制約条件を説明し、このセクションで採る評価設計の背景を示す役割。

具体例・直感:
評価ラベルを作るには「評価軸の設計」「専門知識の取得」「時間」が必要で、手作りの評価は主観やコストに左右されやすい。料理のレシピを複数人で点数化するように、作業の手間と品質が結果の解釈に影響します。

^sec06-human-input-01

#### 第2文
sentence_id: sec06-human-input-02

> We therefore demonstrate the generative capabilities of our model in an interactive demo 6 based on Fexpert.

日本語訳:
したがって、我々はFexpertを用いたインタラクティブデモ6において、モデルの生成能力を示している。

解説:
要点:
この節では、実際の対話型デモを通じて生成モデルの実用的な性能を提示する。

論文全体での役割:
実験(Experiments)におけるHuman Input条件の導入として、モデルの生成能力を可視化する前段として機能する。

具体例・直感:
評価指標だけでなく、ユーザが入力を与えながら実際に音楽が生成される様子を見ることで、モデルが「使える」ことを直感的に確認できる。

^sec06-human-input-02

#### 第3文
sentence_id: sec06-human-input-03

> We provide four hand-crafted examples, namely a simple four-bar piano progression, an 8-bar description containing uncommon instruments, a 9-bar description based on a well-known Jazz standard and a longer 20-bar description demonstrating control over multiple features in parallel with fine-grained instructions over instruments, chords, note density and mean pitch.

日本語訳:
我々は4つの手作り例を提示する。すなわち、単純な4小節のピアノ進行、珍しい楽器を含む8小節記述、有名なジャズ・スタンダードに基づく9小節記述、そして楽器・和音・音符密度・平均ピッチに関してきめ細かい指示を同時に与える長い20小節の記述である。

解説:
要点:
制御テストとして、難度と長さが異なる4種類のヒト作成プロンプトを用意している。

論文全体での役割:
Human Input実験で、FIGAROに与える条件の多様性（短い単純制約から長い複合制約）を網羅するデモ設計を示す。

具体例・直感:
短い4小節の単純条件から始め、次第に楽器や和音・密度・高さといった複数条件を重ねていくことで、モデルの制御耐性を段階的に試している。

^sec06-human-input-03

#### 第4文
sentence_id: sec06-human-input-04

> These example are meant to show several attributes of FIGARO, namely its level of controllability and its ability to generate meaningful outputs even when input descriptions are human-made and present features that rarely appear in the training set.

日本語訳:
これらの例は、FIGAROの2つの特性を示すことを意図している。すなわち、制御可能性の高さ、および入力記述が人間が作成したもので、しかも訓練セットにほとんど現れない特徴を含む場合でも、意味のある出力を生成できる能力である。

解説:
要点:
本実験の主張は、単なる模倣ではなく、制御精度と希少条件下での頑健な生成である。

論文全体での役割:
この節の評価指標として、モデルが「任意の条件に対してどう反応するか」を示す中心的根拠を提示する。

具体例・直感:
訓練データに無い楽器や稀な指示を入れても破綻しないなら、実用的には編集者や作曲者の創造的意図に沿った出力が期待できる。

^sec06-human-input-04

#### 第5文
sentence_id: sec06-human-input-05

> The reader is invited to generate samples based on these descriptions or to come up with their own creations.

日本語訳:
読者は、これらの記述をもとにサンプルを生成するか、自分自身で作品を考案してみることが招待されている。

解説:
要点:
成果の再現性と主観的検証を読者に委ね、読み手自身の創作でモデル性能を試す入口を開いている。

論文全体での役割:
Human Input節の締めとして、提示条件を消費者が実際に試せる実践的アクションへ接続する。

具体例・直感:
論文の主張を受け身で読むのではなく、読者が自分のプロンプトで実験し違いを比較できるため、理解が速く、納得感が高まる。

^sec06-human-input-05

#### 第6文
sentence_id: sec06-human-input-06

> Demonstrating the use of Flearned on human input is less straight-forward as in the absence of a prior model, latent codes need to be extracted from an existing piece of music.

日本語訳:
先行するモデルが存在しないため、Flearned を人間入力上でデモすることは容易ではない。なぜなら、既存の楽曲から潜在コードを抽出しなければならないからである。

解説:
要点:
人間由来入力を扱うには、まず既存音楽から潜在表現を得る前処理が必要で、実験設定に追加コストが生じる。

論文全体での役割:
Human Input節で実験設計上の前提条件と困難さを示し、次の定量評価の根拠を準備している。

具体例・直感:
生演奏や譜面を直接入れるとき、モデル内部で使える"圧縮表現"がなければ、まずその入力を別の既知曲から計算して条件コード化してやる必要がある。

^sec06-human-input-06

#### 第7文
sentence_id: sec06-human-input-07

> We approximate this and the previous setting by using pieces of music from the test set to extract descriptions and perform quantitative evaluation on style transfer and controllable generation in Section 6.2 and 6.3 respectively.

日本語訳:
この課題と前節の設定は、テストセットの楽曲を用いて説明子を抽出することで近似し、6.2節のスタイル転写と6.3節の制御生成においてそれぞれ定量評価を行う。

解説:
要点:
人間入力を用いない代替手段として、テスト曲から抽出した条件情報を使い、2種類の実験設定で評価可能にしている。

論文全体での役割:
Human Inputの制約を受ける実験を、再現可能な形式で6.2・6.3のタスクへ橋渡しする中核文。

具体例・直感:
新規の人手入力収集を避け、同じ分布の既存曲を使うことで「人間的な条件」を近似し、比較しやすい評価を設計している。

^sec06-human-input-07

### Style Transfer

#### 第1文
sentence_id: sec06-style-transfer-01

> In this experiment, we extract conditioning sequences by feeding samples drawn from the test set uniformly at random through neural bottlenecks in the case of MuseMorphose, Choi et al. (2020) and 6Online demonstration of FIGARO on Google Colab (https://tinyurl.com/28etxz27) Published as a conference paper at ICLR 2023 Flearned or a symbolic bottleneck in the case ofFexpert.

日本語訳:
本実験では、MuseMorphose（Choi et al., 2020）ではテストセットから一様にランダム抽出したサンプルをニューラルボトルネックに通して条件系列を取り出し、FlearnedあるいはFexpertではシンボリックボトルネックに通して条件系列を取り出す。

解説:
要点:
モデルごとのアーキテクチャに合わせて条件抽出経路を分け、スタイル転写の入力条件を生成する。

論文全体での役割:
Style Transfer実験のデータ生成手順を具体化し、比較実験の条件を統一する。

具体例・直感:
同じ"入力楽曲"でも、モデル内部の表現形式が違うため、取り出し窓口（ニューラルかシンボリックか）を合わせることで公平な比較ができる。

^sec06-style-transfer-01

#### 第2文
sentence_id: sec06-style-transfer-02

> New samples are then generated based on the condition and closeness in style to the original sequence is evaluated using the metrics from Section 5.

日本語訳:
次に、得られた条件にもとづいて新規サンプルを生成し、元の系列とのスタイルの近さを第5節の評価指標で測定する。

解説:
要点:
条件付き生成の結果を、定義済みのスタイル指標で定量的に元系列と比較して性能を評価する。

論文全体での役割:
Style Transfer節の評価プロトコルを示す結論部で、生成と採点の流れを完結させる文。

具体例・直感:
まず条件を与えて作曲し、元曲にどれだけ似た質感・リズム傾向・長期構造になったかを数値で確認する。

^sec06-style-transfer-02

#### 第3文
sentence_id: sec06-style-transfer-03

> Note that many of these metrics are directly present in Fexpert and FIGARO (expert) expectedly does well in that regard.

日本語訳:
これらの指標の多くはFexpertとFIGARO（expert）で直接利用可能であるため、FIGARO（expert）がその点で高い性能を示すのは当然である。

解説:
要点:
評価に使う指標の一部がモデル側で明示的に扱われていると、対応指標の結果は良くなりやすい。

論文全体での役割:
Style Transfer実験において、FIGARO（expert）が高性能に見える理由（事前に指定された情報を使えること）を説明する。

具体例・直感:
家の「レシピ」に塩分量などの条件が明記されているなら、生成される料理はその条件どおりになりやすいのと同じで、直接監督された属性は再現しやすい。

^sec06-style-transfer-03

#### 第4文
sentence_id: sec06-style-transfer-04

> The fact that the results obtained with the expert description adhere to the content of the description itself is a highly desirable feature for controllable music generation.

日本語訳:
専門家記述（expert description）で得られた結果が、記述内容そのものに従っているという事実は、制御可能な音楽生成にとって非常に望ましい特性である。

解説:
要点:
生成が、与えられた説明文の意図どおりに反映されることが、可制御性の核心的価値である。

論文全体での役割:
本節で『制御できること』を目的変数としていることを明示し、その評価観点を正当化する。

具体例・直感:
「速いテンポで」や「ジャズ風で」と指示したらそれに沿って出るなら、ユーザーは結果を積極的に使える。そうでなければ意味のある制御ではない。

^sec06-style-transfer-04

#### 第5文
sentence_id: sec06-style-transfer-05

> However, it also performs well on chroma and grooving similarity, both of which are not directly present.

日本語訳:
しかしながら、これは直接的に与えられていないchroma類似度とgrooving類似度においても高い性能を示している。

解説:
要点:
モデルは明示的に与えられていない属性（音高集合的な色合い・グルーヴ感）についても良好に一致している。

論文全体での役割:
FIGARO（expert）の優位性を、単なる説明適合だけでなく、関連性の高い副次指標への一般化として示す。

具体例・直感:
「説明にない情報まで自然に合っている」ことは、モデルが音楽の内部構造を学習しており、単なるコピーではなくスタイル全体を整えていることを意味する。

^sec06-style-transfer-05

#### 第6文
sentence_id: sec06-style-transfer-06

> Model ∆Hinst ∆Hchord Ground truth (3.763) (4.077) Unconditional −0.521 −0.328 Choi et al. (2020) −0.116 −0.128 Wu & Yang (2021) −1.954 −1.657 FIGARO (expert) −0.031 −0.028 FIGARO (learned) 0.062 0.008 FIGARO −0.102 −0.006 Table 2: Difference in instrument entropy Hinst and chord entropy Hchord between ground truth and modelled distributions.

日本語訳:
表2：地上真値分布とモデル化分布との間の楽器エントロピー$H_{inst}$およびコードエントロピー$H_{chord}$の差。Ground truth：$H_{inst}=3.763$, $H_{chord}=4.077$。Unconditional：$\Delta H_{inst}=-0.521$, $\Delta H_{chord}=-0.328$。Choi et al.（2020）：$\Delta H_{inst}=-0.116$, $\Delta H_{chord}=-0.128$。Wu & Yang（2021）：$\Delta H_{inst}=-1.954$, $\Delta H_{chord}=-1.657$。FIGARO（expert）：$\Delta H_{inst}=-0.031$, $\Delta H_{chord}=-0.028$。FIGARO（learned）：$\Delta H_{inst}=0.062$, $\Delta H_{chord}=0.008$。FIGARO：$\Delta H_{inst}=-0.102$, $\Delta H_{chord}=-0.006$。

解説:
要点:
差分が0に近いほど真値と同じエントロピー分布に近く、FIGARO系（特にexpert）とFIGAROが最も一致度が高い。

論文全体での役割:
Style Transfer実験の定量評価として、主要手法間の分布一致度を比較し、どのモデルが音色・コード多様性を保てるかを示す。

具体例・直感:
エントロピー差が負に大きいと「種類の幅が狭まっている」、正ならやや広がり過ぎている可能性を示す。0付近は“分布がほぼ同じ”で、真値らしさ（多様性のバランス）が保たれている状態に近い。

^sec06-style-transfer-06

#### 第7文
sentence_id: sec06-style-transfer-07

> Model entropies are empirical estimates over samples from the style transfer task.

日本語訳:
モデルのエントロピーは、スタイル転送タスクから得たサンプルを用いた経験的な推定値である。

解説:
要点:
この文は、エントロピーを理論的な真値ではなく、タスクで生成されたサンプル分布から計算した近似値として扱っていることを示している。

論文全体での役割:
実験設定で使用する評価指標の定義を明確化し、後続の比較結果の読み方を支える。

具体例・直感:
理想的には全分布でエントロピーを計算したいが、実験では得られた生成例10本だけで平均を取る、という現実的な推定に近い。

^sec06-style-transfer-07

#### 第8文
sentence_id: sec06-style-transfer-08

> Ground truth values are absolute, deltas are relative to ground truth.

日本語訳:
グラウンドトゥルース値は絶対値で示され、デルタはグラウンドトゥルースとの差分として示される。

解説:
要点:
評価表では、基準値（GT）と、その値からどれだけずれたか（Δ）を別々に表示する、という比較ルールを述べている。

論文全体での役割:
結果の表現方法を統一し、絶対的性能と改善量（または悪化量）を混同しないようにするための記述。

具体例・直感:
たとえばGTが80で、ある手法が90なら絶対値は90、デルタは+10として示される。すると“どの手法がベースラインよりどれだけ良いか”が一目で分かる。

^sec06-style-transfer-08

#### 第9文
sentence_id: sec06-style-transfer-09

> This shows that the expert description can act as a strong inductive bias and helps guide the generation process even beyond what informa- tion is directly represented.

日本語訳:
これは、専門家の記述が強い帰納的バイアスとして機能し、直接表現されている情報を超えて生成過程を導くことを示している。

解説:
要点:
エキスパートの記述が単なる補助情報ではなく、モデルの探索を方向づける主要な先験的制約として働き、未明示の情報もある程度補っている。

論文全体での役割:
この実験の主要な知見を示し、なぜ記述条件付きのアプローチが有効かの理論的根拠を与える。

具体例・直感:
たとえば「より明るい雰囲気で」とだけ指定しても、モデルはその記述の意図を使ってテンポや音色の選択まで誘導され、入力から直接読める情報だけでは再現しにくい傾向にも働く。

^sec06-style-transfer-09

#### 第10文
sentence_id: sec06-style-transfer-10

> By using this de- scription, the degree of control exerted by the user is enhanced and the results match expec- tations.

日本語訳:
この記述を用いることで、ユーザーが与える制御の程度が高まり、結果が期待どおりに一致する。

解説:
要点:
生成結果の振る舞いを使い手がより意図通りに調整できるようになり、実用上の満足度が高まることを主張している。

論文全体での役割:
実験結果を操作性の観点から評価し、方法の有効性を“精度”だけでなく“制御可能性”として示す結論部。

具体例・直感:
設計者が「このフレーズは残して」「色調は落ち着かせて」と指示できると、その意図どおりの出力になりやすくなるため、試行錯誤の回数が減る。

^sec06-style-transfer-10

#### 第11文
sentence_id: sec06-style-transfer-11

> We also observe that adding learned features further improves performance across the board, with FIGARO beating FIGARO (ex- pert) in every category.

日本語訳:
さらに、学習済み特徴を追加すると、全てのカテゴリで性能がさらに向上することも確認できた。これにより、FIGARO（学習特徴追加版）は全カテゴリでFIGARO (expert)を上回っている。

解説:
要点:
学習済みの特徴表現を入れる追加設計は一貫して効果があり、FIGARO(eX-pert)をすべての評価軸で凌駕することを示している。

論文全体での役割:
実験で、提案法の改良版がベース版より堅牢に良いことを示し、後続のハイブリッド評価の妥当性を支える比較結果。

具体例・直感:
料理の例で言えば、レシピ（expert側）に加えて、最近の味覚データで学んだ「補正係数」を入れると、どの料理カテゴリでも総合的に好みが上がる、というイメージ。

^sec06-style-transfer-11

#### 第12文
sentence_id: sec06-style-transfer-12

> The success of this hy- brid approach means that we can preserve the interpretability and inductive bias, yet increase the fidelity of the generated music by exploiting black-box AI.

日本語訳:
このハイブリッド手法の成功は、解釈可能性と帰納的バイアスを保ったまま、ブラックボックスAIを活用して生成音楽の忠実度を高められることを意味する。

解説:
要点:
人間にわかりやすい制約や構造は維持しつつ、表現力の高い生成品質を同時に実現できるという主張。

論文全体での役割:
実験節内で提案手法の設計思想の核心を示し、性能向上と制御可能性の両立を結び付ける結論部の根拠づけ。

具体例・直感:
地図（明示的なルール）が見えるナビに、黒箱の推薦エンジンの予測を併用して、行先の到達精度だけを上げるイメージ。

^sec06-style-transfer-12

#### 第13文
sentence_id: sec06-style-transfer-13

> Our expert description and hybrid models significantly outperform all baselines, and the learned description model outperforms Choi et al. (2020) on most metrics by a slight margin.

日本語訳:
我々のexpert記述モデルとハイブリッドモデルは、すべてのベースラインを大きく上回っており、さらに学習記述モデルはほとんどの指標でChoiら（2020）よりわずかに優れている。

解説:
要点:
提案モデル群が従来手法全体の上位に位置し、特に学習記述モデルが最先端比較対象をも上回ることを示している。

論文全体での役割:
実験結果の主要な優位性を示す中心文で、提案法の有効性を定量的に主張する箇所。

具体例・直感:
単純な強化版だけでなく、「expert型」と「学習型」を適切に使い分けた組み合わせが、ベースラインの点を広い範囲で塗りつぶすように性能を上げているイメージ。

^sec06-style-transfer-13

#### 第14文
sentence_id: sec06-style-transfer-14

> The difference in performance is explained by the conditioning used for Choi et al. (2020), where the conditioning vector is temporally aggregated over the entire sample with any style progres- sion throughout the sequence being lost.

日本語訳:
この性能差は、Choiら（2020）の条件付け方法で説明できる。彼らでは、条件ベクトルがサンプル全体で時間方向に集約されるため、系列内でのスタイルの変化（進行）が失われてしまう。

解説:
要点:
Choiらが弱いのは、長時間列で変化するスタイル情報を捨ててしまう条件設計に起因すると特定している。

論文全体での役割:
比較の原因分析として、なぜ既存手法より今回の方法が有利かを説明するセクション内の解釈パート。

具体例・直感:
楽曲全体を1回だけ平均して“平均的な雰囲気”だけで扱うと、サビで明るくなるなどの時間的変化が消えてしまうのと同じで、時間推移を捨てる条件付けだと表現が鈍る。

^sec06-style-transfer-14

#### 第15文
sentence_id: sec06-style-transfer-15

> We provide a non-cherrypicked collection of samples and encourage the reader to get an impression of the quality and diversity of the music by listening to some of them on SoundCloud7.

日本語訳:
我々は、恣意的に選び出したものではないサンプル群を提示し、読者にSoundCloud上のいくつかの楽曲を聴いて、音楽の品質と多様性を体感してもらうことを推奨する。

解説:
要点:
サンプル提示は選別例を並べるのではなく、全体傾向を示すように意図されている。

論文全体での役割:
Style Transfer実験の評価補助として、定性的な音質・多様性の印象を読者に委ねるための提示方針を示す。

具体例・直感:
「いいやつだけ選ばない」ことで、見えない悪い例や粗い例も含め、モデルの実際の挙動の幅を把握しやすくする。

^sec06-style-transfer-15

#### 第16文
sentence_id: sec06-style-transfer-16

> The full list of results is provided in Table 3a.

日本語訳:
全結果の一覧は表3aに示されている。

解説:
要点:
定性的に述べたサンプル群を、定量的・再現可能な形で表形式に全件収録している。

論文全体での役割:
前文のサンプル提示を裏付ける補助資料として、実験結果の完全性を担保する。

具体例・直感:
本文でいくつか例を見せるだけでなく、全件一覧があることで「都合のよい例だけか？」という疑念を減らせる。

^sec06-style-transfer-16

### Controllable Generation

#### 第1文
sentence_id: sec06-controllable-generation-01

> To evaluate the robustness of our model with respect to out-of-distribution conditions, we combine two sequences x(1) and x(2) (either splicing or mixing the descriptions) and generate samples conditioned on the resulting descriptions.

日本語訳:
モデルの分布外条件に対する頑健性を評価するため、2つの系列$x^{(1)}$と$x^{(2)}$を組み合わせる（説明文をスプライスするか混合する）ことで新しい記述を作り、その記述を条件としてサンプルを生成する。

解説:
要点:
訓練データにない条件を作るため、既存シーケンスの記述を再構成して生成入力を作成している。

論文全体での役割:
Controllable Generation実験において、モデルの条件付き生成の外挿性能を評価する評価プロトコルを定義している。

具体例・直感:
既知の語彙や表現だけでなく、見たことのない組み合わせを与えて、モデルが“ルール”を一般化できるかを試すようなもの。

^sec06-controllable-generation-01

#### 第2文
sentence_id: sec06-controllable-generation-02

> This way, we create examples that have unusual transitions (in the case of splicing) or conflicting information (in the case of mixing) and are not part of the training distribution in general.

日本語訳:
この方法により、スプライシングの場合には通常とは異なる遷移を持つ例、混合の場合には互いに矛盾する情報を含む例を作ることができ、これらは一般に訓練分布に含まれないものとなる。

解説:
要点:
意図的に不自然な継ぎ目や相反する条件を作って、分布外の難例を構成している。

論文全体での役割:
上記の条件生成法が「分布外性」を持つことを明示し、頑健性評価の妥当性を説明している。

具体例・直感:
例えば『静かなピアノ→突然激しい打楽器』のような突然の切り替えや『速いテンポ』と『非常に遅いテンポ』の両方を同時に要求するような矛盾条件を与え、モデルの破綻しやすい場面をつくる。

^sec06-controllable-generation-02

#### 第3文
sentence_id: sec06-controllable-generation-03

> Description splicing.

日本語訳:
説明の継ぎ接ぎ（記述のスプライシング）。

解説:
要点:
2つ以上の説明（条件）をつなぎ合わせて、1つの新しい入力記述を作る操作を示している。

論文全体での役割:
この節の実験で用いる条件生成手法の導入として、入力をどう作るかの共通概念を定義している。

具体例・直感:
2本の短い説明文をパズルのピースのように繋げて1本の長い指示文にし、それをモデルに渡して新しい出力を誘導する発想。

^sec06-controllable-generation-03

#### 第4文
sentence_id: sec06-controllable-generation-04

> For this experiment, we take 16 bars of each sequence and concatenate them into a novel description ˜x = b(1) 1 ∥ · · · ∥ b(1) 16 ∥ b(2) 17 ∥ · · · ∥ b(2) 32.

日本語訳:
この実験では、各シーケンスから16小節を取り出し、それらを新しい記述 \tilde{x} = b_{(1)}^{1} \| \cdots \| b_{(1)}^{16} \| b_{(2)}^{17} \| \cdots \| b_{(2)}^{32} として連結する。

解説:
要点:
16小節ずつ2つのシーケンス片を順番に連結し、長さ32小節の合成条件（記述）を作っている。

論文全体での役割:
「説明スプライシング」を具体化し、可制御生成実験の条件入力設計を数式で定義している。

具体例・直感:
A曲の前半16小節にB曲の次の16小節を接続したレシピを作り、モデルにはそれを“ヒント”として与える。

^sec06-controllable-generation-04

#### 第5文
sentence_id: sec06-controllable-generation-05

> We then input the description F (˜x) to the model and sample the output distribution to generate a “medley” of the input sequences.

日本語訳:
次に、記述 F(\tilde{x}) をモデルに入力し、出力分布をサンプリングして入力シーケンスの「メドレー」を生成する。

解説:
要点:
作成した合成記述を条件としてモデルを使い、確率的サンプリングにより2元のシーケンス要素を混在させた生成結果を作る。

論文全体での役割:
実験手順の核心部分である生成ステップを定義し、条件付け→サンプリングの流れを示す。

具体例・直感:
レシピ（F(\tilde{x})）を料理人（モデル）に渡すと、同じレシピから毎回少し違う新しい料理（メドレー）がいくつも作れる、というイメージ。

^sec06-controllable-generation-05

#### 第6文
sentence_id: sec06-controllable-generation-06

> Importantly, none of the models are finetuned for this specific task.

日本語訳:
重要なのは、これらのモデルはいずれもこの特定タスクのためにファインチューニングされていないという点である。

解説:
要点:
本実験は追加学習を行わず、既存の事前学習済みモデルのままで評価している。

論文全体での役割:
評価の設定を明示し、手法の一般化可能性と公平性を担保する制約条件を示している。

具体例・直感:
新しい道具を使うために特別な再調整をしないで、既存の道具がどこまで仕事をこなせるかをテストする。

^sec06-controllable-generation-06

#### 第7文
sentence_id: sec06-controllable-generation-07

> We see a drop in performance in all evaluation metrics for every model compared to the style transfer task, which is expected due to distributional shifts in the data.

日本語訳:
スタイル転移タスクと比べて、すべての評価指標で全モデルが性能低下を示している。これは、データの分布シフトがあるためで、予想どおりの結果である。

解説:
要点:
分布の違いがある評価設定では、どのモデルも性能が落ちるという、ベースラインとしての共通傾向を示している。

論文全体での役割:
Controllable Generation の実験で、評価条件の難易度変化（分布シフト）を受けて性能が下がることを確認し、後続比較の前提を作っている。

具体例・直感:
訓練時と異なる分布で生成するのは、馴染みのない環境で演奏するようなもので、まずは総じて精度が落ちるのが自然。

^sec06-controllable-generation-07

#### 第8文
sentence_id: sec06-controllable-generation-08

> However, FIGARO and FIGARO (expert) drop significantly less than FIGARO (learned) and Choi et al. (2020), showing that the expert description provides a strong inductive bias and is robust with respect to distribution shifts.

日本語訳:
しかし、FIGAROと FIGARO（expert）は FIGARO（learned）や Choi ら（2020）よりも低下幅が小さい。これは、専門家記述が強い帰納的バイアスを与え、分布シフトに対して頑健であることを示している。

解説:
要点:
明示的な専門家記述を用いた設定が、他手法や学習のみの設定よりも分布シフト下で安定して性能を保つ。

論文全体での役割:
比較実験の核心結果として、提案法の頑健性と inductive bias の有効性を裏付ける。

具体例・直感:
目的やルールを明示した方が、音楽の『文脈ルール』が多少変わっても方向性を保ちやすく、過度な崩れを防げるのと同じ。

^sec06-controllable-generation-08

#### 第9文
sentence_id: sec06-controllable-generation-09

> We sometimes even observe FIGARO turning the hard cut-off points from bar-splicing into smooth transitions, which can be attributed to its capacity to pay attention to future bars and anticipate significant changes in style.

日本語訳:
私たちはさらに、FIGARO が bar-splicing の硬い境界を、なだらかな移行に変える場合があることを観測した。これは、将来の小節（バー）に注意を向けて、スタイルの大きな変化を予測する能力によるものと考えられる。

解説:
要点:
FIGARO は未来文脈を参照して、急な切り替えではなく滑らかな変化として出力を調整できる。

論文全体での役割:
定量比較に加えて、生成品質の主観的・構造的優位性（自然な接続）を示す定性的観察を追加する。

具体例・直感:
バンドの編曲で、次の小節の流れを見越してフェードイン/フェードアウトするように音をつなぐと不自然なギャップが減る。

^sec06-controllable-generation-09

#### 第10文
sentence_id: sec06-controllable-generation-10

> The complete list of results is available in Table 3b.

日本語訳:
結果の完全な一覧は表3bに示されている。

解説:
要点:
主要な数値結果は本文中にないため、全体表で確認できることを示している。

論文全体での役割:
読者に追加の定量根拠への参照先を提示し、議論の透明性を保つ締めの案内文。

具体例・直感:
本文では要点を抜粋し、詳細な数値は表でまとめておくため、必要に応じてそこを見れば再現的に確認できる。

^sec06-controllable-generation-10

#### 第11文
sentence_id: sec06-controllable-generation-11

> We omit Wu & Yang (2021) from these experiments as we do not expect competitive performance due to mode collapse.

日本語訳:
我々はこれらの実験からWu & Yang（2021）を除外する。これは、モード崩壊（mode collapse）により競争力のある性能を期待できないためである。

解説:
要点:
比較実験に含めるモデルの選定として、性能面で不利な結果を招くと見込まれるWu & Yang（2021）を除外している。

論文全体での役割:
Controllable Generationセクションの実験設計（比較対象の定義）で、評価の公平性と解釈可能性を担保するための条件設定。

具体例・直感:
二つの確率的生成経路が収束して少数の出力に偏るようなモデルを無理に比較に入れると、他手法との比較が難しくなるため、事前に除外してしまう。

^sec06-controllable-generation-11

#### 第12文
sentence_id: sec06-controllable-generation-12

> Description mixing.

日本語訳:
説明の混合。

解説:
要点:
この実験では、2種類の説明情報を組み合わせる手法（description mixing）を扱う。

論文全体での役割:
このセクションの実験手法を示す見出し的な記述で、以降の手順説明への導入となる。

具体例・直感:
例えば「楽器」「演奏スタイル」など異なる条件文を混ぜて1つの入力として使う、という基本方針を示している。

^sec06-controllable-generation-12

#### 第13文
sentence_id: sec06-controllable-generation-13

> Description mixing is done by combining Fexpert(x(1)) with Flearned(x(2)) and thus is a scenario that is only applicable to FIGARO, the only model that takes both description types as input.

日本語訳:
説明の混合は、$F_{expert}(x^{(1)})$と$F_{learned}(x^{(2)})$を組み合わせて行われるため、両方の説明タイプを入力として受け取れる唯一のモデルであるFIGAROでのみ適用可能なケースである。

解説:
要点:
この混合方式は、二種類の記述表現を同時に扱えるモデル構造を前提とし、FIGAROに特有の条件下でのみ成立する。

論文全体での役割:
実験手法の具体化で、FIGAROの入力形式の特殊性と適用範囲の制約を明確化している。

具体例・直感:
例えるなら、赤と青の絵の具を両方注ぎ込める調色器を持つモデルだけが混色可能で、片方しか受け付けないモデルでは同じ操作ができない。

^sec06-controllable-generation-13

#### 第14文
sentence_id: sec06-controllable-generation-14

> Note that mixing descriptions in this way potentially provides conflicting information to the model as the two sequences might not agree with each other on certain features which might decrease sample quality or lead to a collapse of the model’s performance in the worst case.

日本語訳:
なお、このように説明を混ぜる場合、2つの系列が特定の特徴について一致しないと、モデルに矛盾した情報を与える可能性がある。その結果、サンプル品質が低下する、または最悪の場合、モデルの性能が崩壊することもありうる。

解説:
要点:
説明混合には、入力間の不整合が出力品質悪化や性能不安定化を生むリスクがあるという注意喚起が含まれる。

論文全体での役割:
手法の限界提示。Controllable Generationにおける信頼性評価のため、なぜ混合が常に有効でないかを説明する。

具体例・直感:
「速いテンポ」と「静かな演奏」を同時に指定すると、モデルはどちらを優先すべきか迷い、曖昧で破綻した生成になりやすいのと同じ。

^sec06-controllable-generation-14

#### 第15文
sentence_id: sec06-controllable-generation-15

> Conflicting information also makes quantitative evaluation more difficult, which is why we focus on qualitative evaluation.

日本語訳:
情報が衝突している場合、定量評価は難しくなるため、本論文では主に定性的評価を重視する。

解説:
要点:
本結果は、定量指標だけでは比較が不安定なため、主に主観的・質的にモデル性能を評価する方針を示している。

論文全体での役割:
実験設計の説明として、評価方法の選択理由を示す。

具体例・直感:
複数条件が重なると数値を1本化しづらいので、「聞いた感じ」「スタイル整合性」など人手評価で判断するのが妥当になる。

^sec06-controllable-generation-15

#### 第16文
sentence_id: sec06-controllable-generation-16

> We find that mixing descriptions in this way is not detrimental to the sample quality and that the model relies on different descriptions for different attributes of the generated sample.

日本語訳:
このように記述を混合して生成しても、生成サンプルの品質は悪化しないことが分かり、さらにモデルは生成サンプルの異なる属性ごとに異なる記述を参照している。

解説:
要点:
複数の説明を同時入力しても品質は保たれ、属性制御が実際に分離して働いていることを示す実験結果である。

論文全体での役割:
本節の中核的な実験知見として、制御性の実現可能性を支持する証拠を与える。

具体例・直感:
たとえば音楽生成で"スタイルは""ジャズ""、"テンポは速い""の2文を入れても、速度を保ったまま全体の音質を落とさず、属性ごとに対応する条件が効いているイメージ。

^sec06-controllable-generation-16

#### 第17文
sentence_id: sec06-controllable-generation-17

> In 7https://tinyurl.com/bdfds8f5 Published as a conference paper at ICLR 2023 Model Fluency Accuracy Fidelity PPL ↓ I ↑ C ↑ TS ↑ ND ↓ P ↑ V ↑ D ↑ sc ↑ sg ↑ Unconditional 1.988.191.048.751 2.192.563.153.312.306.510 Choi et al. (2020) 2.049.658.184.908 1.679.646.574.484.514.688 Wu & Yang (2021) 2.094.179.050 1.00 0.873.492.050.207.312.529 FIGARO (expert) 1.913.957.561.996 0.319.759.658.514.712.637 FIGARO (learned) 1.973.594.195.969 0.738.701.653.546.544.697 FIGARO 1.705.960.593.997 0.238.827.735.748.790.853 (a) Perplexity and similarity metrics for style transfer on LakhMIDI.

日本語訳:
図/表7（ICLR 2023掲載）では、LakhMIDIにおけるスタイル転移実験のPerplexityと類似度指標を比較し、無条件モデル、Choi et al. (2020)、Wu & Yang (2021)、FIGARO（expert／learned／ours）を Fluency、Accuracy、Fidelity、PPL（小さいほど良い）、I、C、TS、ND、P、V、D、sc、sgなどの指標で並べている。

解説:
要点:
モデル比較の定量結果をまとめた表で、提案手法が各種ベースラインに対してどの指標で優位かを示す材料を提供する。

論文全体での役割:
実験セクションの主要な評価表として、提案手法の性能差を可視化する。

具体例・直感:
表は“成績表”の役割で、各列が1つの観点、各行がモデルを表し、最も良い値がどこにあるかを一目で比較できる。

^sec06-controllable-generation-17

#### 第18文
sentence_id: sec06-controllable-generation-18

> Best values are highlighted.

日本語訳:
最良の値は強調表示されている。

解説:
要点:
表の可読性を高め、どのモデル・どの指標で優位かをすぐ判断できるようにするための表示ルールを説明している。

論文全体での役割:
表の解釈を助ける注記として、実験結果の読み取りを容易にする。

具体例・直感:
競争表の優勝者に印を付けるのと同じで、視覚的にどこが優秀かを瞬時に分かるようにしている。

^sec06-controllable-generation-18

#### 第19文
sentence_id: sec06-controllable-generation-19

> Model Fluency Accuracy Fidelity PPL ↓ I ↑ C ↑ TS ↑ ND ↓ P ↑ V ↑ D ↑ sc ↑ sg ↑ Choi et al. (2020) 2.213.441.129.808 1.407.603.396.448.437.643 FIGARO (expert) 1.824.944.524.992 0.384.741.559.497.705.575 FIGARO (learned) 2.186.381.128.829 0.831.649.424.478.446.614 FIGARO 1.782.917.514.988 0.335.807.702.694.748.744 (b) Description splicing perplexity and similarity metrics.

日本語訳:
Model（評価対象モデル） Fluency（流暢性） Accuracy（正確性） Fidelity（忠実性） PPL ↓（小さいほど良い） I ↑（大きいほど良い） C ↑（大きいほど良い） TS ↑（大きいほど良い） ND ↓（小さいほど良い） P ↑（大きいほど良い） V ↑（大きいほど良い） D ↑（大きいほど良い） sc ↑（大きいほど良い） sg ↑（大きいほど良い）
Choi et al. (2020) 2.213.441.129.808 1.407.603.396.448.437.643
FIGARO (expert) 1.824.944.524.992 0.384.741.559.497.705.575
FIGARO (learned) 2.186.381.128.829 0.831.649.424.478.446.614
FIGARO 1.782.917.514.988 0.335.807.702.694.748.744
（b）Description splicing の perplexity と similarity 指標。

解説:
要点:
(b) の表では、Description splicing タスクに対して複数のモデルを同一指標セットで比較し、Fluency／Accuracy／Fidelityと制御関連指標のバランスを示している。

論文全体での役割:
実験節内で、提案モデルと比較対象モデルの総合性能を定量比較する主結果表。

具体例・直感:
PPLは「どれだけ自然か」を測る指標なので小さいほど良く、他の制御指標は大きいほど良い。複数列を同時に見ることで、単一指標だけで見えない性能の得失を把握できる。

^sec06-controllable-generation-19

#### 第20文
sentence_id: sec06-controllable-generation-20

> Best values are highlighted.

日本語訳:
最良値はハイライトされている。

解説:
要点:
各指標列でどのモデルが最も良いかを一目で分かるように、最適値を視覚的に強調している。

論文全体での役割:
表の可読性向上を目的とした注釈で、結果解釈を支える補助説明。

具体例・直感:
数字の羅列が多い表では「どこが勝っているか」が埋もれがちなので、色や太字で最良値を目立たせると比較判断が速くなる。

^sec06-controllable-generation-20

#### 第21文
sentence_id: sec06-controllable-generation-21

> Model Fluency Accuracy Fidelity PPL ↓ I ↑ C ↑ TS ↑ ND ↓ P ↑ V ↑ D ↑ sc ↑ sg ↑ FIGARO (expert) 1.894.955.553.996 0.360.700.646.434.710.639 - w/o instruments 1.980.373.568 1.00 0.424.674.586.436.687.625 - w/o chords 2.023.895.100.995 0.564.672.603.413.294.615 - w/o meta info.

日本語訳:
Model Fluency Accuracy Fidelity PPL ↓ I ↑ C ↑ TS ↑ ND ↓ P ↑ V ↑ D ↑ sc ↑ sg ↑
FIGARO (expert)
1.894.955.553.996 0.360.700.646.434.710.639
- w/o instruments
1.980.373.568 1.00 0.424.674.586.436.687.625
- w/o chords
2.023.895.100.995 0.564.672.603.413.294.615
- w/o meta info.

解説:
要点:
楽器情報・和音情報・メタ情報を取り除いたアブレーション設定を追加し、各入力要素が性能に与える影響を定量評価している。

論文全体での役割:
実験節における要因除去実験の表で、FIGARO (expert) の構成要素依存性を示す。

具体例・直感:
ある情報を与えない設定では、一般に PPLが悪化し（大きくなる）、精度や忠実性関連指標も落ちやすい。どの要素の有無が最も効くかを比較するための実験設計。

^sec06-controllable-generation-21

#### 第22文
sentence_id: sec06-controllable-generation-22

> 1.966.908.536.795 0.878.574.205.334.636.584 (c) Ablation study perplexity and similarity metrics.

日本語訳:
1.966.908.536.795 0.878.574.205.334.636.584
（c）Ablation study の perplexity と similarity 指標。

解説:
要点:
(c) はアブレーション実験結果を示す補足テーブルで、(b) と同じく困難性の高い指標を整理して提示している。

論文全体での役割:
実験節の続きとして、設定変更の影響を別条件/別表で示す比較結果。

具体例・直感:
単発の表ではなく複数パネルで報告することで、1) まず基本比較、2) 構成要素の除去による変化、の両方を確認できる。最後の数値はそのうちの一条件結果を表す。

^sec06-controllable-generation-22

#### 第23文
sentence_id: sec06-controllable-generation-23

> Best/worst values are highlighted/emphasized.

日本語訳:
最良値と最悪値は強調表示されている。

解説:
要点:
結果表では、性能が最も高い組み合わせと低い組み合わせを目立つように示している。

論文全体での役割:
実験結果を読みやすくし、どのモデル設定が優位かを一目で比較できるようにするための記述。

具体例・直感:
試験結果を見たとき、太字・色付けされた値が大体の勝者・敗者になるので、本文を読まずに主要な傾向を掴みやすくなる。

^sec06-controllable-generation-23

#### 第24文
sentence_id: sec06-controllable-generation-24

> Table 3: We compare our models to the unconditional baseline based on Huang et al. (2018), (Choi et al., 2020) and MuseMorphose (Wu & Yang, 2021) on perplexity (PPL) and similarity metrics.

日本語訳:
表3では、我々のモデルを、Huangら（2018）、Choiら（2020）、およびMuseMorphose（Wu & Yang、2021）に基づく無条件ベースラインと、PPL（困惑度）と類似度指標で比較する。

解説:
要点:
提案モデルを既存手法と同一条件下で比較し、困惑度・類似度の両面で性能を評価している。

論文全体での役割:
「制御可能な生成」セクションで、提案手法の優位性を定量的に示す主要な評価設定を提示している。

具体例・直感:
ただし新規性を主張するには、1つの指標だけでなく複数観点（言語的自然さのようなPPL、音楽内容の一致を測る各類似度）で比較する必要がある。

^sec06-controllable-generation-24

#### 第25文
sentence_id: sec06-controllable-generation-25

> Similarity metrics include instrument F1-score (I), chord F1-score (C) and time signature accuracy (TS) as well as note density NRMSE (ND), pitch MOA (P), velocity MOA (V), duration MOA (D), chroma similarity sc and grooving similarity sg. general terms, the model seems to rely on the expert description for attributes including instruments, harmonics and time signature (one might call these “low-fidelity” attributes) and on the learned description for attributes including texture and rhythmic intensity (“high-fidelity” attributes).

日本語訳:
類似度指標には、楽器F1（I）、コードF1（C）、拍子表記精度（TS）に加えて、ノート密度NRMSE（ND）、音高MOA（P）、ベロシティMOA（V）、音価MOA（D）、クロマ類似度sc、グルーヴィング類似度sgが含まれる。一般に、モデルは楽器、和声音（ハーモニー）、拍子といった属性には専門家記述に依存し（これらは「低忠実度」属性と呼べる）、テクスチャやリズム強度といった属性には学習記述に依存する（これらは「高忠実度」属性）。

解説:
要点:
評価は広い音楽特性（構成要素的指標と表現的指標）で行われ、実験的には低レベルの属性は与えられた説明（expert）で、より詳細な属性は生成モデルが学習した記述で扱われていることが示唆される。

論文全体での役割:
この論文の制御信号がどの側面を直接支配し、どの側面を生成モデルで補完するかを示す、結果解釈の中核。

具体例・直感:
例えば「ピアノを使え」「拍子は4/4にしろ」といった指定は簡単に従いやすい一方で、「ざらついたタッチ感」や「強いグルーヴ」は、モデルに事前学習された音楽的文脈を利用して埋める必要がある、という構造と一致する。

^sec06-controllable-generation-25

#### 第26文
sentence_id: sec06-controllable-generation-26

> This is not surprising as the expert description is designed to make this kind of low-fidelity information readily available and the learned description is intended to “fill in the gaps” of the expert description.

日本語訳:
これは驚くべきことではない。というのも、専門家記述はこの種の低忠実度情報を容易に参照できるよう設計されており、学習記述は専門家記述の欠けた部分を埋めることを目的としているからである。

解説:
要点:
低忠実度情報は明示指定に任せ、残りを学習表現に補完させる設計思想と結果が整合している。

論文全体での役割:
提案された2系統の記述（expert/learned）の役割分担を理論的に正当化し、実験結果の解釈を裏づける結論文。

具体例・直感:
料理で言えば、レシピ（材料と分量）を明示し、味付けの微妙なバランスはAIに任せるのに近い。人が書いた定義で大まかな制御をし、モデルが微細な表現を補う設計。

^sec06-controllable-generation-26

#### 第27文
sentence_id: sec06-controllable-generation-27

> We invite the reader to examine how the models combines two pieces of music into one by listening to some of the samples on SoundCloud.

日本語訳:
我々は、読者に対して SoundCloud のサンプルをいくつか聴くことで、モデルがどのように2曲を1曲に統合しているかを確認してもらうことを提案する。

解説:
要点:
この実験では、2つの音楽断片を1つに変換するモデルの挙動を、聴覚的デモで示している。

論文全体での役割:
実験節において、定量評価だけでは捉えにくい生成品質を補完する定性的エビデンスを提示する役割を担う。

具体例・直感:
音楽モデルの成果は数字だけでは分かりにくいため、実際の音を聴かせることで「うまく融合できているか」を直感的に判断できる。

^sec06-controllable-generation-27

#### 第28文
sentence_id: sec06-controllable-generation-28

> We also provide evaluation metrics with respect to the two source samples in Appendix F.

日本語訳:
また、2つの元サンプルに関しての評価指標については付録 F に示している。

解説:
要点:
生成結果を各入力元と比較するための定量的指標を付録に明示し、主張を検証可能にしている。

論文全体での役割:
本節の主張（統合生成の妥当性）を、定性的デモと合わせて補強するための追加実験データを提供する部分。

具体例・直感:
サンプルを聴いて良い印象かどうかだけでなく、両方の元曲との整合性や保持度を数値で示して、主張の再現性を高める。

^sec06-controllable-generation-28

### Ablation Study

#### 第1文
sentence_id: sec06-ablation-study-01

> To evaluate which parts of the expert description are essential, we group it into three components: instruments, chords and meta-information.

日本語訳:
専門家記述のどの部分が本質的であるかを評価するために、それを楽器、和音、メタ情報の3つの構成要素に分類した。

解説:
要点:
説明文を構成する情報のうち、どの種類が生成性能に重要かを検証するためのablation条件を定義している。

論文全体での役割:
Ablation Studyの設計段階として、後続の除去実験の比較軸を明確にする基盤を与える。

具体例・直感:
レシピを「材料」「味の組み合わせ」「その他の調理条件」に分け、どれを外すと結果が悪化するかを順に試すのに近い。

^sec06-ablation-study-01

#### 第2文
sentence_id: sec06-ablation-study-02

> Instruments and chords include all tokens with information about instruments and chords respectively while all other tokens (time signature, note density and mean pitch, velocity and duration) are classified as meta-tokens.

日本語訳:
楽器と和音には、それぞれ楽器と和音の情報を含むすべてのトークンを含め、時間署名、音符密度、平均音高、ベロシティ、持続時間などの他のトークンはメタトークンとして分類される。

解説:
要点:
実験で使用するトークン分類を具体化し、ablation時に各カテゴリを一貫して扱えるようにしている。

論文全体での役割:
Ablation条件の定義を厳密にし、再現性のある比較を可能にするための方法論的な記述。

具体例・直感:
楽器名や和音進行の情報を主役グループにし、テンポ感や音量・長さのような周辺情報は「設定条件」としてまとめる、という分け方をしている。

^sec06-ablation-study-02

#### 第3文
sentence_id: sec06-ablation-study-03

> We train separate models with one part of the description removed and compare the performance to FIGARO (expert), which receives the full expert description as input.

日本語訳:
私たちは、記述の一部を取り除いたモデルを別々に学習し、完全なエキスパート記述を入力として受け取るFIGARO（エキスパート）と性能を比較した。

解説:
要点:
図に対する除去実験（ablation）として、各説明要素を一つずつ欠落させた条件とフル条件の性能差を測定し、各要素の寄与を検証している。

論文全体での役割:
実験のAblation Studyとして、各入力要素の有無が最終性能に与える影響を直接比較する設計の説明。全体論文では、提案モデルの設計妥当性を下支えする根拠実験。

具体例・直感:
料理で、材料を一つずつ抜いたレシピを作って味（指標）を比べるのと同じで、どの材料が重要かを見極める。

^sec06-ablation-study-03

#### 第4文
sentence_id: sec06-ablation-study-04

> As one would expect, removing each component reduces the performance significantly in the respective metrics, indicating that each component carries useful information not entirely inferable through the remaining components.

日本語訳:
予想どおり、各構成要素を取り除くと、対応する各評価指標において性能は有意に低下し、残る構成要素だけからは完全に推測できない有用な情報が各構成要素に含まれていることを示している。

解説:
要点:
各成分は重複しない独自情報を持つため、どれかを欠くとそれを直接補えず性能が落ちる。

論文全体での役割:
Ablation結果を通じて『各説明要素は単独でも価値がある』ことを示す主張。論文の手法側で使う特徴設計の意味を保証する。

具体例・直感:
AとBとCの3本のパーツで同じ課題を解くとき、どれか一つが壊れると機能が落ちるが、他で全部補えるわけではないという状態。

^sec06-ablation-study-04

#### 第5文
sentence_id: sec06-ablation-study-05

> Interestingly, our experiments show that removing any component slightly decreases the over-all performance even in metrics that we would not necessarily expect to be affected.

日本語訳:
興味深いことに、私たちの実験では、どの構成要素を取り除いても、必ず影響が出ると必ずしも予想されていない指標においても、全体性能がわずかに低下することが示された。

解説:
要点:
除去の影響は想定対象の指標に限定されず、全体に波及する相関・依存が存在する。

論文全体での役割:
Ablation Studyの重要な観察結果として、要素間の独立性仮説を否定し、モデル内部の表現が相互依存的であることを示している。

具体例・直感:
車のエンジンの一部を外すと、燃費だけでなく加速やアイドリングにも少し影響するように、構造全体が連動している。

^sec06-ablation-study-05

#### 第6文
sentence_id: sec06-ablation-study-06

> Removing instrument information, for example, increases the error for note density, pitch, velocity and duration, indicating that the instruments also carry mutual information about those features.

日本語訳:
例えば、楽器情報を除去すると、音符密度、音高、ベロシティ、音価の誤差が増加することが分かり、楽器情報がそれらの特徴量にも相互情報を持っていることを示している。

解説:
要点:
楽器情報は目標とする他の音楽特徴の予測にも有効で、単一タスクの補助情報にとどまらない。

論文全体での役割:
Ablation解析の具体例で、特徴間の情報共有を明示する証拠。全体の結果の一般化可能性を高める。

具体例・直感:
楽器がピアノかバイオリンかで、音の長さや高さ・強さの傾向も変わりやすいのと同じで、楽器カテゴリは複数特徴の背景因子として働く。

^sec06-ablation-study-06

#### 第7文
sentence_id: sec06-ablation-study-07

> This seems plausible considering the fact that different styles (or genres) of music usually identifies a set of instruments that is common for said style.

日本語訳:
これはもっともらしく思える。なぜなら、異なる音楽のスタイル（またはジャンル）では、通常、そのスタイルで共通して用いられる楽器セットが存在するからである。

解説:
要点:
異なるスタイルの楽曲は固有の楽器集合を持つという前提が妥当だと述べ、実験結果の解釈の根拠を示している。

論文全体での役割:
この節のアブレーション議論を正当化する背景説明として、楽器構成の共通性を根拠に据える。

具体例・直感:
例えば、ジャズではサックスやピアノがよく登場し、演歌では弦楽器中心になるなど、ジャンルごとの楽器傾向を使えばモデルの成分の重要度を予測しやすい。

^sec06-ablation-study-07

#### 第8文
sentence_id: sec06-ablation-study-08

> Similar arguments can be made for the other two components.

日本語訳:
同様の議論は、残りの2つの構成要素にも当てはまる。

解説:
要点:
他の2つの要素についても、今回と同じ論理で寄与度や効果を説明できると主張している。

論文全体での役割:
個別の要素だけでなく、複数構成の比較全体にわたる説明の一般性を示す文。

具体例・直感:
たとえばA, B, Cの3要素のうちAだけでなく、Bを外した場合やCを外した場合も同様に振る舞いの変化を比較して、各要素の役割を検証する、というスタイル。

^sec06-ablation-study-08

#### 第9文
sentence_id: sec06-ablation-study-09

> The full list of results is available in Table 3c.

日本語訳:
全結果の一覧は表3cで確認できる。

解説:
要点:
本文には要点だけを示し、詳細な数値結果は表にまとめている。

論文全体での役割:
実験結果の完全なエビデンスへの参照を示す記述で、簡潔な本文説明を補完する。

具体例・直感:
本文中では『増加した/低下した』などの傾向だけを示し、読者は表3cで全設定の比較値を見て再確認できる。

^sec06-ablation-study-09

#### 第10文
sentence_id: sec06-ablation-study-10

> Published as a conference paper at ICLR 2023

日本語訳:
ICLR 2023で会議論文として発表された。

解説:
要点:
本研究はICLR 2023で採択された査読付き会議論文であることを示している。

論文全体での役割:
文献の信頼性や文脈の位置付けを明示する、節末または注記的な情報。

具体例・直感:
単なる内部メモではなく、主要国際会議で公開された成果なので、同分野の比較対象として扱いやすい。

^sec06-ablation-study-10

### Subjective Evaluation

#### 第1文
sentence_id: sec06-subjective-evaluation-01

> Finally, we evaluate the subjective quality of generated samples through a listening study, comparing our best model to the baselines.

日本語訳:
最後に、生成サンプルの主観的品質を聴取調査で評価し、我々の最良モデルをベースライン手法と比較した。

解説:
要点:
この節では、客観指標ではなく、人間の主観的評価を用いて生成音の品質を比較する。

論文全体での役割:
実験部の評価章として、提案手法の実効性を最終的に人間の耳で検証する位置づけを示す。

具体例・直感:
数値損失が小さくても、聞いて気持ちよいとは限らないため、ベストモデルが「人にとって本当に良い音か」を確かめる最終試験を行う。

^sec06-subjective-evaluation-01

#### 第2文
sentence_id: sec06-subjective-evaluation-02

> In this experiment we are not interested in how closely the generated samples follows the prescribed condition, but instead try to quantify the perceived quality of samples by recording pairwise preferences.

日本語訳:
この実験では、生成サンプルが与えられた条件をどれだけ厳密に満たすかには関心がなく、代わりにペアワイズ比較によってサンプルの知覚上の品質を定量化することを目指した。

解説:
要点:
評価基準を条件適合性から主観的な聴感品質へ切り替えている。

論文全体での役割:
実験設計の意図を明確化し、次に示す評価タスク（好みの二者択一）を正当化する部分。

具体例・直感:
例えば『条件どおり』は同じでも、片方は自然で滑らか、もう片方はぎこちない場合に、研究者は後者より前者を高評価にしたい、という考え方。

^sec06-subjective-evaluation-02

#### 第3文
sentence_id: sec06-subjective-evaluation-03

> To this end, we have conducted a survey where participants were asked to indicate their preference between 20 second excerpts of two samples chosen uniformly at random.8 In total, we gathered 7569 comparisons by 691 unique participants, whose expertise ranged everything between non-musicians and professional musicians, although no prior musical knowledge was required.

日本語訳:
その目的のため、参加者にランダムに一様に選ばれた2つのサンプル（各20秒抜粋）のどちらを好むかを選んでもらうアンケートを実施した。8 その結果、691名のユニークな参加者から合計7,569件の比較結果を収集できた。参加者の経験は、非音楽家からプロの音楽家まで幅広かったが、事前の音楽知識は必要としなかった。

解説:
要点:
20秒クリップのランダムペアを用いた大規模な聴取比較で、専門性の偏りを避けつつ好みデータを大量に収集した。

論文全体での役割:
評価の再現性・統計的信頼性を担保するためのデータ規模と被験者設計を示す。

具体例・直感:
音楽の専門家だけでなく一般リスナーも含めると、実世界での聴感に近い評価が得られる。たくさんの比較対があるほど、わずかなノイズを平均化できる。

^sec06-subjective-evaluation-03

#### 第4文
sentence_id: sec06-subjective-evaluation-04

> In two types of questions, participants had to choose 1) between a real sample and a generated sample or 2) between two generated samples.

日本語訳:
質問形式は2種類あり、参加者には1)実音声サンプルと生成サンプルのどちらを選ぶか、あるいは2)二つの生成サンプルのどちらを選ぶかを尋ねた。

解説:
要点:
評価を『実在性比較』と『生成モデル同士比較』の2軸で設計した。

論文全体での役割:
評価プロトコルの核心部分を示し、この実験がベースラインとの絶対比較と候補モデル間の相対比較の両方を実施していることを示す。

具体例・直感:
実音声との比較で“本物っぽさ”を測り、生成同士の比較で“どの生成法がより良いか”を測る。どちらか一方だけだと見落としが出る。

^sec06-subjective-evaluation-04

#### 第5文
sentence_id: sec06-subjective-evaluation-05

> Generated samples are taken from the style transfer task.

日本語訳:
生成サンプルは、スタイル転送タスクで得られたものを用いる。

解説:
要点:
主観評価は、スタイル転送タスクから生成された出力だけを比較対象として扱っている。

論文全体での役割:
主観評価実験の前提となるデータ源を明示し、評価対象が明確で再現可能であることを保証する。

具体例・直感:
例えば、同じ条件で訓練された複数モデルから同一タスクの出力だけを取り出して比較することで、モデル間の優劣が公平に見える。

^sec06-subjective-evaluation-05

#### 第6文
sentence_id: sec06-subjective-evaluation-06

> Question type 1) ranks the different methods on how good generated samples are compared to real, human-composed music.

日本語訳:
質問タイプ1は、生成サンプルが実際の人間作曲音楽と比べてどれほど良いかについて、各手法を順位付けする。

解説:
要点:
この質問形式は、生成音楽の主観的な「人間らしさ・自然さ」を尺度化するための相対評価を行っている。

論文全体での役割:
実験で扱う評価基準（指標）の定義であり、以降の勝率比較結果を解釈する土台を作る。

具体例・直感:
聞き手が二つの曲を聞いてどちらが“本物らしいか”を選ぶ、というトーナメント投票に近い形で品質を測るイメージ。

^sec06-subjective-evaluation-06

#### 第7文
sentence_id: sec06-subjective-evaluation-07

> In this respect, FIGARO beats all other baseline with a win rate of 39.3% compared to the next best model by Choi et al. (2020), which has a win rate of 33.2%.

日本語訳:
この点では、FIGAROは全てのベースラインより勝率が高く、勝率39.3%で、次点のChoiら(2020)（33.2%）を上回った。

解説:
要点:
FIGAROは該当する主観評価質問において最も高い勝率を達成し、他の手法を上回っている。

論文全体での役割:
提案手法の性能優位性を示す主要な定量結果として、読者に効果を示す。

具体例・直感:
多数の比較試行で、FIGAROが「人間作曲に近い」と選ばれる確率が最も高く、勝率で約6％ポイント上積みされたことを意味する。

^sec06-subjective-evaluation-07

#### 第8文
sentence_id: sec06-subjective-evaluation-08

> As evidenced by the fact that the unconditional baseline (Huang et al., 2018) and Choi et al. (2020) are very close in terms of win rates, sample quality and reconstruction accuracy are not necessarily correlated, highlighting the need for a dedicated evaluation of sample quality.

日本語訳:
無条件ベースライン（Huangら、2018）とChoiら（2020）が勝率においてほぼ同等であることから、サンプル品質と再構成精度は必ずしも相関しないことが分かり、サンプル品質を専用に評価する必要性が示されている。

解説:
要点:
再構成誤差が低いことと、聞いて良いと感じられることは別物であり、品質評価は独立して行うべきだと示唆している。

論文全体での役割:
主観評価導入の正当化を与え、単一の再構成指標では不十分であるという論文の主張を支える。

具体例・直感:
たとえば、数値的には正確に再現できてもメロディや表現が不自然で聞きにくい場合があり、逆に再構成は粗くても“音楽っぽく”聞こえることがある。

^sec06-subjective-evaluation-08

#### 第9文
sentence_id: sec06-subjective-evaluation-09

> Win rates of the different models are displayed in Figure 4 with 90% confidence intervals obtained Figure 4: Win rates of generated samples against real samples.

日本語訳:
異なるモデルの勝率は、実サンプルに対する生成サンプルの勝率を示す図4に示されており、90%信頼区間は正規近似によって求められている。

解説:
要点:
本節では主観評価の結果を図4で可視化し、各モデルの勝率と統計的な不確実性（90%信頼区間）を同時に示している。

論文全体での役割:
実験結果の提示を通じて、主観評価での比較優位性を定量的に示すための記述。

具体例・直感:
人間評価で「どのモデルが良いか」を単なる1値だけでなく、ばらつきも含めて比較する。例えば、平均勝率が高くても区間が広ければ偶然の影響が大きいと読める。

^sec06-subjective-evaluation-09

#### 第10文
sentence_id: sec06-subjective-evaluation-10

> We compare FIGARO, Huang et al. (2018), Choi et al. (2020) and Wu & Yang (2021).

日本語訳:
我々は、FIGARO、Huangら（2018）、Choiら（2020）、および Wu・Yang（2021）を比較する。

解説:
要点:
評価では、提案手法のみでなく複数の既存手法をベースラインとして同じ条件下で比較する。

論文全体での役割:
新規手法の有効性を検証するための比較対象の明示。論文全体では、提案モデルの優位性を主張するための実験設計の根拠になる。

具体例・直感:
新しい料理を評価するときに、既存の人気料理と同じ食材・分量で味比べをするのと同じで、単なる主観ではなく比較可能な判断ができる。

^sec06-subjective-evaluation-10

#### 第11文
sentence_id: sec06-subjective-evaluation-11

> Real samples are from the test set. through normal approximation.

日本語訳:
実サンプルはテストセットから取られている。信頼区間は正規近似法で算出した。

解説:
要点:
主観評価で使う“本物”の比較対象は未学習のテストデータに基づき、統計処理には正規近似を用いていることを明記している。

論文全体での役割:
評価の公平性と統計的妥当性を担保する実験設定の補足。

具体例・直感:
学習に使っていないデータを参照することで、モデルが見たことのある例を“そのまま当てる”ような過大評価を防げる。区間推定は「この勝率がどれだけぶれうるか」を示す保険線の役割。

^sec06-subjective-evaluation-11

#### 第12文
sentence_id: sec06-subjective-evaluation-12

> While Choi et al. (2020) is able to adhere to the prescribed con- dition as shown in Section 6.2, the quality of generated samples is approximately on par with the unconditional model.

日本語訳:
ただし、Choiら（2020）は、6.2節で示した指定条件の順守には成功しているものの、生成サンプルの品質は無条件モデルとほぼ同等である。

解説:
要点:
Choiらの手法は条件制御はできるが、品質向上の点では無条件生成モデルと大差なく、条件を満たしても生成品質は限定的であると述べている。

論文全体での役割:
比較実験の中で、条件忠実性と品質のトレードオフを示す批判的観察。提案手法の価値を対比させる重要な証拠。

具体例・直感:
「レストランで指定した料理名に沿った見た目は作れるが、味は並みの水準」という状態に近い。条件を守れても、全体の自然さ・音質・リアリティが上がらなければ実用価値は高くない。

^sec06-subjective-evaluation-12

#### 第13文
sentence_id: sec06-subjective-evaluation-13

> FIGARO on the other hand is able to surpass the unconditional base- line in sample quality, while also providing con- trollable generation capabilities.

日本語訳:
一方で、FIGARO はサンプル品質に関して無条件ベースラインを上回ることができるだけでなく、制御可能な生成能力も提供できる。

解説:
要点:
FIGARO は従来の無条件ベースラインより高品質であり、かつ生成の制御性も併せ持つモデルである。

論文全体での役割:
この節の主張では、主観評価において品質と制御性という二つの観点で FIGARO の優位性を示し、他モデルとの差別化軸を明確にしている。

具体例・直感:
"高品質なサンプルを作るだけでなく、"長さ・スタイル"のような条件を指定して狙った方向に生成できる"ことが実験上確認された"という意味で、使いやすさと性能の両立を示す例えだ。

^sec06-subjective-evaluation-13

#### 第14文
sentence_id: sec06-subjective-evaluation-14

> Question type 2) is used to construct a pairwise ranking of mod- els by applying the Wilcoxon signed-rank test on the study results.

日本語訳:
質問タイプ2は、調査結果に対してウィルコクソン符号付き順位検定を適用することで、モデル間のペアワイズ順位を構成するために用いられる。

解説:
要点:
主観評価では、各モデルを二者比較し、対応のある統計検定で順位を算出する手順を採用している。

論文全体での役割:
この文は実験評価の方法を定義しており、以降の順位比較結果の根拠となる統計的手順を確立している。

具体例・直感:
各回答をペアで比べるたびにどちらが良いかを数値化し、単なる平均の勝敗ではなく、全ペアを通じた有意性を考慮して順番をつける。

^sec06-subjective-evaluation-14

#### 第15文
sentence_id: sec06-subjective-evaluation-15

> In this ranking, our model beats each of the baselines with a p-value of < 10−7.

日本語訳:
この順位付けにおいて、我々のモデルは各ベースラインを、$p < 10^{-7}$ という有意水準で上回っている。

解説:
要点:
提示した統計検定では、我々のモデルが各比較対象ベースラインよりも有意に高い評価を得ている。

論文全体での役割:
実験結果を定量的に強調する核心部分で、主観評価での優位性を確信度高く主張するための主張文。

具体例・直感:
確率が $10^{-7}$ 未満ということは、偶然の揺らぎでこの差が出る可能性がほぼ無視できるほど小さいという意味で、"かなり確実に勝っている" という読みを与える。

^sec06-subjective-evaluation-15

#### 第16文
sentence_id: sec06-subjective-evaluation-16

> The complete ranking and test results can be found in Appendix G.

日本語訳:
完全なランキングと検定結果は付録Gに示されている。

解説:
要点:
主要結果の全データや詳細統計は本文から付録へ整理されており、参照可能である。

論文全体での役割:
本文では要点を簡潔に示し、詳細な数値表や補足根拠は付録で確認できることを明示するクロージング文。

具体例・直感:
論文は本文で主張を圧縮し、詳しい数値は付録に置くため、必要なら再現性確認のために付録Gへ戻って精査する構成になっている。

^sec06-subjective-evaluation-16

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
