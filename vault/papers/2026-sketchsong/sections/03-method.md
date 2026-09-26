---
paper_id: paper-2026-sketchsong
section_id: method
section_order: 3
title: Method
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 72
created: 2026-08-08
updated: 2026-08-13
---

# Method

## 精読

### subsection 1

#### 第1文
sentence_id: sec03-subsection-1-01

> We present SketchSong, a hierarchical song generation framework for improving arrangement planning and track-aware refinement in full-song generation.

日本語訳:
我々は、フルソング生成におけるアレンジ計画とトラックを意識した精緻化を改善するための階層的な楽曲生成フレームワーク SketchSong を提案する。

解説:
要点:
SketchSong は、楽曲全体を階層的に生成することで、構成の計画と各トラックの整合的な生成を強化する提案手法である。

論文全体での役割:
Method 節の冒頭として、提案手法の全体像と狙いを一文で示す。

具体例・直感:
まず曲全体の骨組みを作り、その後に細部を詰める方が、いきなり全体を同時に作るより自然で破綻しにくい、という発想。

^sec03-subsection-1-01

#### 第2文
sentence_id: sec03-subsection-1-02

> SketchSong is built on the strong two-stage autoregressive generation paradigm of LeVo (Lei et al., 2025 ), where a first-stage language model generates an intermediate mixed-song representation, and a second-stage language model further refines it into separate vocal and accompaniment tracks.

日本語訳:
SketchSong は、LeVo（Lei et al., 2025）の強力な二段階自己回帰生成パラダイムの上に構築されている。第1段階の言語モデルが中間的な混合楽曲表現を生成し、第2段階の言語モデルがそれをさらに洗練して、ボーカルと伴奏を別々のトラックに分離する。

解説:
要点:
2段階の自己回帰生成で、まず混合表現を作り、その後に個別トラックへ精密化する方針を採用している。

論文全体での役割:
Method全体の導入として、提案手法が既存の2段階枠組みを継承・拡張していることを示す。

具体例・直感:
まずラフスケッチを作り、次にそれを清書してボーカル版と伴奏版に分ける流れを想像すると分かりやすい。

^sec03-subsection-1-02

#### 第3文
sentence_id: sec03-subsection-1-03

> Within this general framework, SketchSong introduces two orthogonal methodological designs.

日本語訳:
この一般的な枠組みの中で、SketchSong は互いに独立な2つの方法論的設計を導入する。

解説:
要点:
提案の核は、別々に効く2つの設計変更で構成されている。

論文全体での役割:
ここから具体的な改良点を2本立てで説明するための導入文。

具体例・直感:
1つの工夫だけでなく、異なる段階に効く2つの独立した工夫を重ねて性能を上げる、という宣言。

^sec03-subsection-1-03

#### 第4文
sentence_id: sec03-subsection-1-04

> First, we incorporate song-level sketch planning into the first generation stage.

日本語訳:
第1に、第1生成段階へ曲レベルのスケッチ計画を組み込む。

解説:
要点:
最初の段階で、楽曲全体の設計図にあたるスケッチを先に立てる。

論文全体での役割:
1つ目の設計変更として、粗い全体計画を先行させることを示す。

具体例・直感:
いきなり本文を書かずにアウトラインを作るように、曲でもまず全体構成を決めるイメージ。

^sec03-subsection-1-04

#### 第5文
sentence_id: sec03-subsection-1-05

> Second, we introduce a fine-grained four-track refinement stage over vocals, bass, drums, and other instruments.

日本語訳:
第2に、ボーカル、ベース、ドラム、その他の楽器に対する細粒度の4トラック精緻化段階を導入する。

解説:
要点:
後段では、4つの主要トラックを個別に細かく整える。

論文全体での役割:
2つ目の設計変更として、最終出力をより分解した単位で洗練することを示す。

具体例・直感:
ミックス全体を1つとして扱うのではなく、役割の違う各パートを分けて丁寧に仕上げる発想。

^sec03-subsection-1-05

#### 第6文
sentence_id: sec03-subsection-1-06

> The overall framework is illustrated in Fig. 2.

日本語訳:
全体の枠組みを Fig. 2 に示す。

解説:
要点:
提案手法の構成は図でまとめて示されている。

論文全体での役割:
読者が方式全体を視覚的に把握するための参照先を示す。

具体例・直感:
文章だけでは追いにくい処理の流れを、図を見れば一目で確認できるという案内。

^sec03-subsection-1-06

#### Figure 2 キャプション
figure_id: sec03-figure-2

> Figure 2: Overview of SketchSong. Given conditioning inputs, the first-stage language model predicts song-level sketch tokens before generating detailed mixed-song audio tokens. The second-stage language model then refines the mixed-song representation into four explicit tracks, i.e., vocals, bass, drums, and other instruments, with additional conditioning from first-stage hidden states which provide sketch-informed arrangement cues.

日本語訳:
図2：SketchSongの概要。条件入力が与えられると、第一段の言語モデルは詳細な混合楽曲音声トークンを生成する前に、楽曲全体レベルのスケッチトークンを予測する。続いて第二段の言語モデルが、第一段の隠れ状態から得られる、スケッチ情報を反映したアレンジ上の手がかりを追加条件として利用し、混合楽曲表現をボーカル、ベース、ドラム、その他の楽器という4つの明示的なトラックへ精緻化する。

解説:
要点:
Figure 2は、SketchSongを**下から上へ**読み、第一段の「計画してからmixed audioを作る処理」と、第二段の「mixed audioを4トラックへ詳細化する処理」を追う図である。

図の読み方:

1. **条件入力**：最下段左のピンク・緑・黄の丸は、それぞれlyrics token、audio prompt token、text prompt tokenである。必須の構造化歌詞に、任意の音声プロンプトやテキスト記述を組み合わせ、第一段へ入力する。
2. **先にスケッチを生成する**：第一段は、開始トークン $\langle s_s\rangle$ と終了トークン $\langle s_e\rangle$ の間に緑のsketch token列を自己回帰生成する。図中の`Plan first`は、詳細音声より先に曲全体の粗い展開を決めることを表す。
3. **mixed audioを生成する**：スケッチ生成後、第一段は同じ系列上で青いmixed tokenを自己回帰生成する。図中の`Generate detailed mixed audio`に対応し、入力順は概念的に $[\mathbf{c};\langle s_s\rangle;\mathbf{s};\langle s_e\rangle;\mathbf{x}_{\mathrm{mix}}]$ となる。
4. **第一段の隠れ状態を取り出す**：第一段の最終層から、条件位置、スケッチ位置、mixed-audio位置の隠れ状態を得る。水色の四角はfirst-stage hidden statesを表し、第二段へ全体計画を伝える経路になる。
5. **`Drop`の意味**：第二段の入力系列にはsketch token位置が存在しないため、スケッチ位置に対応する隠れ状態 $\mathbf{H}_s$ だけを取り除き、条件位置とmixed-audio位置を連結した $\tilde{\mathbf{H}}_1=[\mathbf{H}_c;\mathbf{H}_a]$ を使う。スケッチの影響そのものを捨てるわけではない。$\mathbf{H}_a$ はスケッチを先行文脈として生成されたmixed audio位置の表現なので、sketch-informed arrangement cuesを保持している。
6. **第二段の入力を作る**：第二段では、4トラックの過去トークンをtrack-specific embeddingで埋め込み、加算したmulti-track embedding（灰色の四角）を作る。これと条件系列、さらに第一段由来の $\tilde{\mathbf{H}}_1$ を特徴次元で結合し、MLPによるprojectionを通したものがsecond-stage input（黄色の四角）になる。
7. **4トラックを予測して波形へ戻す**：第二段の言語モデルは、各時点についてvocals（紫）、drums（青）、bass（薄橙）、other（赤）のトークン分布を4つの専用headで予測する。左端の白丸はdelay patternを成立させるignore token、$e$ はEOS tokenである。最後にcodec-based decoderが予測トークンを波形へ復号する。

第一段と第二段の役割:

| 段階 | 主な入力 | 主な出力 | 担当する問題 |
| --- | --- | --- | --- |
| 第一段 | 歌詞・任意のtext/audio prompt | sketch token → mixed audio token | セクション展開、密度、ダイナミクスなど、時間方向の全体計画 |
| 第二段 | 同じ条件、mixed audio、第一段の隠れ状態、過去の4-track token | vocals・bass・drums・other token | 各パートの役割分担と相互作用、トラック方向の詳細化 |

Figure 1との違い:
- Figure 1は「既存手法の何が問題で、SketchSongが何を改善するか」を示す動機の概念図である。
- Figure 2は、その改善を実現するためにtokenとhidden stateがどの順序・経路で流れるかを示すアーキテクチャ図である。

注意点:
- 第二段がmixed audioを4トラックへ「分離処理」しているように見えるが、単なる音源分離器ではない。条件と過去トークンに基づいて4トラックtokenを自己回帰予測する生成モデルである。
- bass、drums、otherは生成系列としては分かれているが、最終復号では専用codecを持たず、同じaccompaniment codecを共有する。この制約はFigure 2だけでは目立たず、後のMethod本文とExperimentsで説明される。
- この図はモデル構造を示すものであり、構成品質や音質の改善量を直接示す実験結果ではない。

論文全体での役割:
2つの提案要素を1本のデータフローへ統合し、sketch planningの情報がmixed audio生成だけで終わらず、第一段の隠れ状態を介して第二段の4トラック生成まで伝わることを示す中心的な図である。

^sec03-figure-2

### Overview

#### 第1文
sentence_id: sec03-overview-01

> Given structured lyrics, an optional text description, and an optional audio prompt, SketchSong generates a song in a hierarchical coarse-to-fine manner with two autoregressive language models, parameterized by $\theta_{1}$ and $\theta_{2}$, respectively.

日本語訳:
構造化された歌詞、任意のテキスト記述、任意の音声プロンプトが与えられると、SketchSong はそれぞれ $\theta_1$ と $\theta_2$ でパラメータ化された2つの自己回帰言語モデルを用いて、階層的に粗から細へと楽曲を生成する。

解説:
要点:
入力は歌詞と補助条件であり、2つの自己回帰モデルが段階的に楽曲を作る。

論文全体での役割:
Overview として、入力条件と2段階生成の全体的な処理フローを要約する。

具体例・直感:
まず大まかな曲の形を作るモデルと、その結果を細部まで仕上げるモデルを順番に動かす構成。

^sec03-overview-01

#### 第2文
sentence_id: sec03-overview-02

> In the first stage, the model $f_{\theta_{1}}$ performs song-level planning and mixed-audio generation.

日本語訳:
第1段階では、モデル $f_{\theta_1}$ が曲レベルの計画とミックス音声の生成を行う。

解説:
要点:
第1段階モデルは、全体計画と混合音声の両方を担当する。

論文全体での役割:
Overview の最初の具体的処理として、第1段階の役割を定義する。

具体例・直感:
この段階では、曲の構成案を決めながら、まだ分離されていないミックス版の音を作るイメージ。

^sec03-overview-02

#### 第3文
sentence_id: sec03-overview-03

> Rather than directly predicting mixed audio tokens from the conditioning inputs, it first predicts a compact sequence of discrete sketch tokens and then generates mixed audio tokens conditioned on these sketches:
>
> $\mathbf{s}=f_{\theta_{1}}(\mathbf{c}),\qquad\mathbf{x}_{\mathrm{mix}}=f_{\theta_{1}}(\mathbf{c},\mathbf{s}),$ _
>
> _where $\mathbf{c}$ denotes the condition tensors, $\mathbf{s}$ denotes the song-level sketch tokens, and $\mathbf{x}_{\mathrm{mix}}$ denotes the mixed-song audio tokens.

日本語訳:
条件入力から混合音声トークンを直接予測するのではなく、まず圧縮された離散的なスケッチトークン列を予測し、その後、そのスケッチを条件として混合音声トークンを生成する。$s=f_{\theta_1}(c)$、$x_{\mathrm{mix}}=f_{\theta_1}(c,s)$、(1) ここで $c$ は条件テンソル、$s$ は曲全体レベルのスケッチトークン、$x_{\mathrm{mix}}$ は混合曲の音声トークンを表す。

解説:
要点:
第1段階で粗い骨格を先に作り、それを足場にして混合音声を生成する方針を示している。

論文全体での役割:
Overviewで、2段階生成の基本設計を導入する文。

具体例・直感:
先に簡単なメロディや構成図を作ってから、そこに音を肉付けしていくイメージ。

^sec03-overview-03

#### 第4文
sentence_id: sec03-overview-04

> The sketch tokens are constructed offline by extracting MuQ-MuLan (Huang et al., 2022 ) audio features from 5-second non-overlapping windows and mapping these features to discrete code indices with residual vector quantization.

日本語訳:
スケッチトークンは、5秒の非重複ウィンドウから MuQ-MuLan [8] の音響特徴を抽出し、それらの特徴を residual vector quantization によって離散コードのインデックスへ写像することで、事前に構築される。

解説:
要点:
スケッチトークンは学習時に直接作るのではなく、音響特徴からオフラインで離散化して用意する。

論文全体での役割:
Overviewで、スケッチ表現の作り方を説明する文。

具体例・直感:
5秒ごとの音を要約し、その要約を番号付きの記号列に変換しておく感じ。

^sec03-overview-04

#### 第5文
sentence_id: sec03-overview-05

> During inference, the sketch tokens can either be generated by the model itself or provided by the user, enabling controllable generation.

日本語訳:
推論時には、スケッチトークンはモデル自身が生成してもよいし、ユーザが与えてもよく、これにより制御可能な生成ができる。

解説:
要点:
スケッチを外部入力として与えられるため、生成結果をユーザがある程度操作できる。

論文全体での役割:
Overviewで、生成の柔軟性と操作性を示す文。

具体例・直感:
ざっくりした設計図をAIに任せることも、自分で渡すこともできる。

^sec03-overview-05

#### 第6文
sentence_id: sec03-overview-06

> In the second stage, the model $g_{\theta_{2}}$ refines the intermediate mixed representation into four explicit tracks.

日本語訳:
第2段階では、モデル $g_{\theta_2}$ が中間的な混合表現を4つの明示的なトラックへと精緻化する。

解説:
要点:
第2段階の役割は、混合状態の表現を分離された各パートへ分解・洗練すること。

論文全体での役割:
Overviewで、第2段階の機能を要約する文。

具体例・直感:
1つに混ざった下書きを、ボーカル・ベース・ドラム・その他に分けて整えるイメージ。

^sec03-overview-06

#### 第7文
sentence_id: sec03-overview-07

> Specifically, it takes the same conditioning inputs together with the mixed-song representation from the first stage, and predicts four token streams corresponding to vocals, bass, drums, and other instruments:
>
> $\mathbf{x}_{\mathrm{trk}}=g_{\theta_{2}}(\mathbf{c},\mathbf{x}_{\mathrm{mix}}),$
>
> where $\mathbf{x}_{\mathrm{trk}}$ denotes the four-track tokens.

日本語訳:
具体的には、同じ条件入力に第1段階の混合曲表現を加え、ボーカル、ベース、ドラム、その他の楽器に対応する4本のトークン列を予測する: $x_{\mathrm{trk}}=g_{\theta_2}(c,x_{\mathrm{mix}})$、(2) ここで $x_{\mathrm{trk}}$ は4トラックのトークンを表す。

解説:
要点:
第2段階は条件と中間表現を使って、各楽器パートごとのトークンを出力する。

論文全体での役割:
Overviewで、第2段階の入出力対応を数式つきで定義する文。

具体例・直感:
1つの混合案から、各楽器の別々の譜面を起こすようなもの。

^sec03-overview-07

#### 第8文
sentence_id: sec03-overview-08

> This design enables finer part-aware generation and allows the model to represent the roles and interactions of different musical parts more explicitly.

日本語訳:
この設計により、より細かなパート意識的生成が可能になり、異なる音楽パートの役割や相互作用をより明示的に表現できる。

解説:
要点:
トラック分解によって、各パートの役割分担や関係性を明確に扱える。

論文全体での役割:
Overviewで、2段階・多トラック設計の利点を述べる文。

具体例・直感:
ボーカルが前に出る、ドラムが支える、といった関係を分けて考えやすくなる。

^sec03-overview-08

#### 第9文
sentence_id: sec03-overview-09

> After token prediction, we reuse the codec-based decoding pipeline of LeVo (Lei et al., 2025 ) to reconstruct waveforms.

日本語訳:
トークン予測の後には、LeVo [15] の codec ベースのデコード手順を再利用して波形を再構成する。

解説:
要点:
最終的な音声化は、既存のコーデック復号パイプラインを使って行う。

論文全体での役割:
Overviewで、トークンから波形への復元方法を説明する文。

具体例・直感:
文字列から音声を直接作るのではなく、既存の音声復号器で実際の波形に戻す感じ。

^sec03-overview-09

#### 第10文
sentence_id: sec03-overview-10

> Since dedicated codecs for bass, drums, and other tracks are not separately trained in the current system, these three tracks share the accompaniment codec during decoding.

日本語訳:
現行システムではベース、ドラム、その他のトラック専用コーデックを別々には学習していないため、これら3つのトラックはデコード時に伴奏用コーデックを共有する。

解説:
要点:
専用コーデックがないトラックは、共通の伴奏コーデックでまとめて復号する設計になっている。

論文全体での役割:
Overviewで、デコード時の実装上の制約と処理方法を補足する文。

具体例・直感:
専用の復号器がないパートは、同じ伴奏用の復号器を共用して扱う。

^sec03-overview-10

#### 第11文
sentence_id: sec03-overview-11

> Our two designs are complementary: song-level sketch planning improves how the song develops over time, while four-track refinement improves how musical parts are organized within the arrangement.

日本語訳:
2つの設計は相補的である。歌全体のスケッチ計画は楽曲が時間とともにどう展開するかを改善し、4トラックの精緻化はアレンジ内で各音楽パートがどのように整理されるかを改善する。

解説:
要点:
歌全体の進行と、編曲内の各パート配置を別々に改善することで、両者が補完し合う。

論文全体での役割:
section summary

具体例・直感:
前者は「曲の流れ」を決め、後者は「各楽器の並び方」を整える役割だと考えると分かりやすい。

^sec03-overview-11

### Song-Level Sketch Planning

#### 第1文
sentence_id: sec03-song-level-sketch-planning-01

> Direct autoregressive song generation requires the first-stage model to organize high-level arrangement development ( e.g., section progression, dynamic contour, and layer evolution) while also predicting dense audio tokens within the same generation process, which makes long-range arrangement control difficult.

日本語訳:
直接的な自己回帰型の楽曲生成では、第1段階モデルが高レベルのアレンジ展開、たとえばセクションの進行、ダイナミクスの輪郭、レイヤーの変化を整理すると同時に、同じ生成過程の中で高密度な音声トークンも予測しなければならないため、長距離のアレンジ制御が難しい。

解説:
要点:
高レベル構成と低レベル音声トークンの同時予測は、長い時間スケールの制御を難しくする。

論文全体での役割:
問題設定の提示

具体例・直感:
曲の章立てを考えながら、同時に全フレーズの細部まで埋める必要があるので、全体設計が崩れやすい。

^sec03-song-level-sketch-planning-01

#### 第2文
sentence_id: sec03-song-level-sketch-planning-02

> To provide explicit planning guidance before detailed audio synthesis, we introduce song-level sketch planning, a low-rate discrete intermediate representation inserted between the conditioning inputs and the mixed-audio token sequence in the first-stage model.

日本語訳:
詳細な音声合成の前に明示的な計画ガイダンスを与えるため、私たちは song-level sketch planning を導入する。これは、条件入力と第1段階モデルにおける混合音声トークン列の間に挿入される、低レートの離散的な中間表現である。

解説:
要点:
詳細生成の前段に、低頻度の離散スケッチ表現を挟んで計画を明示化する。

論文全体での役割:
手法の提案

具体例・直感:
まず曲の設計図を粗く作ってから、その後で細部の音を埋めるイメージ。

^sec03-song-level-sketch-planning-02

#### 第3文
sentence_id: sec03-song-level-sketch-planning-03

> Song-Level Sketch Tokens. We construct song-level sketch tokens offline from MuQ-MuLan (Huang et al., 2022 ) audio features.

日本語訳:
song-level sketch tokens は、MuQ-MuLan の音声特徴からオフラインで構築する。

解説:
要点:
スケッチトークンは、MuQ-MuLan 特徴量を事前抽出して作る。

論文全体での役割:
実装方法の導入

具体例・直感:
生の音からその場で作るのではなく、先に特徴を計算しておいて離散化する。

^sec03-song-level-sketch-planning-03

#### 第4文
sentence_id: sec03-song-level-sketch-planning-04

> Specifically, for each training song, we extract a sequence of MuQ-MuLan feature vectors from non-overlapping 5-second windows, corresponding to a sketch frame rate of $0.2$ Hz.

日本語訳:
具体的には、各学習曲について、重ならない5秒窓から MuQ-MuLan の特徴ベクトル列を抽出し、これをスケッチのフレームレート $0.2\,\mathrm{Hz}$ に対応させる。

解説:
要点:
5秒ごとの非重複窓で特徴を取り出し、低い時間分解能のスケッチ系列にする。

論文全体での役割:
手法の具体化

具体例・直感:
5秒に1回だけ状態を記録するので、細かな音よりも曲の大まかな流れが残る。

^sec03-song-level-sketch-planning-04

#### 第5文
sentence_id: sec03-song-level-sketch-planning-05

> We choose MuQ-MuLan features because, as audio representations learned with audio-text contrastive supervision, they capture higher-level musical semantics than codec tokens while remaining temporally aligned with the evolving content of a song.

日本語訳:
MuQ-MuLan 特徴を選ぶのは、音声-テキスト対照学習で学習された音声表現として、コーデックトークンよりも高次の音楽的意味を捉えつつ、曲の進行する内容と時間的に整列しているからである。

解説:
要点:
MuQ-MuLan 特徴は、細かな波形記号よりも高次の音楽意味を表し、時間対応も保てる。

論文全体での役割:
特徴量選択の根拠

具体例・直感:
音の細部そのものではなく、「ここはサビっぽい」「密度が上がった」といった意味に近い情報を持つ。

^sec03-song-level-sketch-planning-05

#### 第6文
sentence_id: sec03-song-level-sketch-planning-06

> This makes them suitable for representing coarse arrangement information such as section development, changes in density, and dynamic progression.

日本語訳:
このため、これらはセクションの展開、密度の変化、ダイナミクスの進行のような、粗いアレンジ情報を表現するのに適している。

解説:
要点:
MuQ-MuLan 特徴は、粗い編曲構造の表現に向いている。

論文全体での役割:
特徴量の適性説明

具体例・直感:
楽器が増える、盛り上がる、静かになるといった曲全体の変化を表しやすい。

^sec03-song-level-sketch-planning-06

#### 第7文
sentence_id: sec03-song-level-sketch-planning-07

> We then train a residual vector quantizer (RVQ) on these MuQ-MuLan audio features and use the resulting code indices as sketch tokens.

日本語訳:
その後、これらの MuQ-MuLan 音声特徴上で residual vector quantizer（RVQ）を学習し、その結果得られるコードインデックスをスケッチトークンとして用いる。

解説:
要点:
特徴量を RVQ で量子化し、そのコード番号を離散スケッチとして使う。

論文全体での役割:
離散化方法の説明

具体例・直感:
連続値の特徴を、辞書の番号のような離散ラベルに変換して、モデルが扱いやすくする。

補足：RVQは具体的に何を学習するか:

ここで学習するのはMuQ-MuLan自体ではなく、事前に抽出した連続的なMuQ-MuLan特徴を離散コードへ圧縮する量子化器である。処理は次の順序で進む。

1. 楽曲を重なりのない5秒区間に分割する。
2. 各区間をMuQ-MuLanへ入力し、高水準の音楽特徴 $\mathbf{x}_t$ を抽出する。
3. RVQのencoderが $\mathbf{x}_t$ を512次元の潜在表現 $\mathbf{z}_t$ へ変換する。
4. 4段の量子化器が、直前の段で表現しきれなかった残差を順番に近似する。
5. 4段で選択したコードベクトルを加算し、decoderで元のMuQ-MuLan特徴を再構成する。
6. 再構成特徴が元特徴に近づき、encoder出力が選択コードの近傍に留まるようにencoder、decoder、codebookを学習する。
7. 学習後は、各段で選択されたコード番号をsketch tokenとして保存する。

残差量子化の概念:

まず、encoder出力を最初の残差とする。

$$
\mathbf{r}^{(0)}_t=\mathbf{z}_t
$$

RVQの各段 $\ell=1,\ldots,4$ では、現在の残差に最も近いcodebook vectorを選ぶ。

$$
k_t^{(\ell)}
=
\arg\min_k
\left\|
\mathbf{r}^{(\ell-1)}_t-\mathbf{e}^{(\ell)}_k
\right\|
$$

選択したベクトルで表せた分を引き、残りを次段へ渡す。

$$
\mathbf{r}^{(\ell)}_t
=
\mathbf{r}^{(\ell-1)}_t-\mathbf{e}^{(\ell)}_{k_t^{(\ell)}}
$$

4段のコードベクトルの和が量子化表現になる。

$$
\mathbf{q}_t
=
\sum_{\ell=1}^{4}
\mathbf{e}^{(\ell)}_{k_t^{(\ell)}}
$$

したがって、5秒区間1個は、4段で選ばれた4個の整数からなる

$$
\mathbf{s}_t
=
\left[k_t^{(1)},k_t^{(2)},k_t^{(3)},k_t^{(4)}\right]
$$

へ変換される。第1段で特徴の大まかな成分を表し、第2〜4段で残差を細かく補正する、と考えると分かりやすい。各段のcodebookには4096個の候補がある。

学習損失:

- **Cosine reconstruction loss**：復元特徴 $\hat{\mathbf{x}}_t$ の向きを元のMuQ-MuLan特徴 $\mathbf{x}_t$ に近づける。概念的には次の形である。

$$
\mathcal{L}_{\mathrm{rec}}
=
1-\cos\!\left(\mathbf{x}_t,\hat{\mathbf{x}}_t\right)
$$

- **Commitment loss**：encoder出力が選択した離散コードから離れ続けないようにし、連続表現をcodebookへ安定して割り当てられるようにする。

論文に明記された学習設定:

- RVQ段数：4
- 各codebookのサイズ：4096
- embedding次元：512
- encoder／decoder：隠れ次元2048の4層ResMLP
- 学習回数：50 epochs
- batch size：512
- learning rate：$3\times10^{-4}$
- 損失：cosine reconstruction lossとcommitment loss

第一段言語モデルとの違い:
RVQは次の音や次のsketch tokenを予測するモデルではなく、5秒区間の特徴を離散コードへ変換するautoencoder型の圧縮器である。まずRVQを独立に学習して各MuQ-MuLan特徴にコード番号を割り当て、その後、第一段言語モデルがそのコード番号の系列を自己回帰的に予測する。

論文に書かれていない点:
optimizerの種類、commitment lossの係数、codebookを通常の勾配で更新するかEMAで更新するかは、本文には明記されていない。上記の残差選択式はRVQの一般的な動作を説明したものであり、論文が提示した実装式ではない。

^sec03-song-level-sketch-planning-07

#### 第8文
sentence_id: sec03-song-level-sketch-planning-08

> In general, let each sketch frame be quantized by $L$ RVQ layers, so that the $t$-th sketch frame is represented as:
>
> $$
> \mathbf{s}_{t}
> =
> \left[
> s_{t}^{(1)},
> s_{t}^{(2)},
> \ldots,
> s_{t}^{(L)}
> \right]
> $$
>
> The full song-level sketch sequence is written as
>
> $$
> \mathbf{s}
> =
> \left\{
> \mathbf{s}_{1},
> \mathbf{s}_{2},
> \ldots,
> \mathbf{s}_{T}
> \right\}.
> $$

日本語訳:
一般に、各スケッチフレームは $L$ 層のRVQによって量子化され、$t$ 番目のスケッチフレームは次のように表される。

$$
\mathbf{s}_{t}
=
\left[
s_{t}^{(1)},
s_{t}^{(2)},
\ldots,
s_{t}^{(L)}
\right]
$$

曲全体のスケッチ列は次のように書く。

$$
\mathbf{s}
=
\left\{
\mathbf{s}_{1},
\mathbf{s}_{2},
\ldots,
\mathbf{s}_{T}
\right\}.
$$

解説:
要点:
各スケッチフレームを $L$ 層の離散コードで表し、それを時系列として曲全体に並べる定義を与えている。

論文全体での役割:
Song-Level Sketch Planning の基本表現を定義する。

具体例・直感:
1フレームを1個の値ではなく、複数段のコード列で符号化し、それを時間方向に $T$ 個並べたものだと考えればよい。

^sec03-song-level-sketch-planning-08

#### 第9文
sentence_id: sec03-song-level-sketch-planning-09

> Sketch-Conditioned First-Stage Generation. As illustrated in Eq. 1, the first-stage model first predicts the sketch sequence from the conditioning inputs, and then generates mixed audio tokens conditioned on the predicted sketch.

日本語訳:
スケッチ条件付きの第1段階生成。式(1)に示すように、第1段階モデルはまず条件入力からスケッチ系列を予測し、その後、その予測されたスケッチを条件としてミックス音声トークンを生成する。

解説:
要点:
第1段階は、先にスケッチを作り、そのスケッチに基づいて詳細な音声トークンを生成する二段構成である。

論文全体での役割:
第1段階の生成フローを説明し、スケッチが中間表現として機能することを示す。

具体例・直感:
まず曲の粗い設計図を作り、それを見ながら細部の音を描く流れ。設計図なしでいきなり完成音を出すより安定しやすい。

^sec03-song-level-sketch-planning-09

#### 第10文
sentence_id: sec03-song-level-sketch-planning-10

> In our implementation, the sketch sequence is inserted after the condition representations and before the mixed-audio token sequence.

日本語訳:
実装では、スケッチ系列は条件表現の後ろ、ミックス音声トークン系列の前に挿入する。

解説:
要点:
入力系列の並べ方を具体化しており、条件のあとにスケッチ、そのあとに音声トークンを置く。

論文全体での役割:
実装上の系列構成を明示して、モデルへの入力順序を定義する。

具体例・直感:
文章の前置きの後に要点のメモを置き、最後に本題を書くような並び。モデルはこの順序から「まず計画、次に生成」を学ぶ。

^sec03-song-level-sketch-planning-10

#### 第11文
sentence_id: sec03-song-level-sketch-planning-11

> For each sketch frame, we first apply a delay pattern following MusicGen (Copet et al., 2023 ) to the code indices of the $L$ RVQ layers.

日本語訳:
各スケッチフレームについて、まず $L$ 層の RVQ のコードインデックスに対して、MusicGen [5] に従う遅延パターンを適用する。

解説:
要点:
delay pattern とは、音声そのものを遅らせるのではなく、RVQ の各層のコード列を層ごとに 1 ステップずつ後ろへずらして配置する方法である。

論文全体での役割:
RVQ では第 1 層が特徴の大まかな成分を表し、後続層が前段までの量子化誤差（残差）を補う。各層をずらすことで、後段の層を予測するときに、同じフレームの前段コードを過去の文脈として参照できる。一方、全層を完全に直列化する場合よりも、複数層のコードを効率よく並列に扱える。

具体例・直感:
本論文の $L=4$ の場合、モデル上のステップ $u$ には概念的に

$$
\left[s_u^{(1)},\ s_{u-1}^{(2)},\ s_{u-2}^{(3)},\ s_{u-3}^{(4)}\right]
$$

を配置する。範囲外の位置には PAD などの特殊値を置く。たとえば最初の数ステップは、

| モデル上のステップ | RVQ 層 1 | RVQ 層 2 | RVQ 層 3 | RVQ 層 4 |
|---|---|---|---|---|
| 0 | $s_0^{(1)}$ | PAD | PAD | PAD |
| 1 | $s_1^{(1)}$ | $s_0^{(2)}$ | PAD | PAD |
| 2 | $s_2^{(1)}$ | $s_1^{(2)}$ | $s_0^{(3)}$ | PAD |
| 3 | $s_3^{(1)}$ | $s_2^{(2)}$ | $s_1^{(3)}$ | $s_0^{(4)}$ |

となる。したがって、元のフレーム $t$ の 4 個のコード $s_t^{(1)},s_t^{(2)},s_t^{(3)},s_t^{(4)}$ は、モデル上ではそれぞれステップ $t,t+1,t+2,t+3$ に現れる。ここでずらすのは楽器トラックの開始時刻ではなく、同じスケッチフレームを表す RVQ 各層のコード位置である。次文で説明されるように、各ステップでは、この遅延配置後の各層の埋め込みを加算して 1 個のスケッチ表現にする。

^sec03-song-level-sketch-planning-11

#### 第12文
sentence_id: sec03-song-level-sketch-planning-12

> We then convert the delayed indices of each layer into token embeddings, and sum the resulting layer embeddings to form the sketch representation for that frame.

日本語訳:
次に、各層の遅延済みインデックスをトークン埋め込みに変換し、その結果得られた層ごとの埋め込みを足し合わせて、そのフレームのスケッチ表現を作る。

解説:
要点:
層ごとの離散コードを埋め込みに変換し、和を取って1フレームの表現に圧縮する。

論文全体での役割:
スケッチフレームの最終埋め込み生成方法を定義する。

具体例・直感:
各楽器トラックの特徴ベクトルを集めて、1つの総合メモにまとめる感じ。

^sec03-song-level-sketch-planning-12

#### 第13文
sentence_id: sec03-song-level-sketch-planning-13

> We further introduce learnable sketch-boundary embeddings, i.e., the start of sketch tokens
>
> $$
> \langle\mathbf{s}_{\mathrm{s}}\rangle
> $$
>
> and the end of sketch tokens
>
> $$
> \langle\mathbf{s}_{\mathrm{e}}\rangle,
> $$
>
> so that the first-stage model processes the sequence in the following order:
>
> $$
> \left[
> \mathbf{c};\;
> \langle\mathbf{s}_{\mathrm{s}}\rangle;\;
> \mathbf{s}^{\mathrm{emb}}_{1},\ldots,\mathbf{s}^{\mathrm{emb}}_{T};\;
> \langle\mathbf{s}_{\mathrm{e}}\rangle;\;
> \mathbf{x}_{\mathrm{mix}}
> \right],
> $$
>
> where
>
> $$
> \mathbf{s}^{\mathrm{emb}}_{t}
> $$
>
> denotes the summed embedding derived from the $L$ RVQ-layer indices in $\mathbf{s}_{t}$.

日本語訳:
さらに、学習可能なスケッチ境界埋め込み、すなわちスケッチトークンの開始 $\langle\mathbf{s}_{\mathrm{s}}\rangle$ と終了 $\langle\mathbf{s}_{\mathrm{e}}\rangle$ を導入し、第1段階モデルが次の順序で系列を処理するようにする：

$$
\left[
\mathbf{c};\;
\langle\mathbf{s}_{\mathrm{s}}\rangle;\;
\mathbf{s}^{\mathrm{emb}}_{1},\ldots,\mathbf{s}^{\mathrm{emb}}_{T};\;
\langle\mathbf{s}_{\mathrm{e}}\rangle;\;
\mathbf{x}_{\mathrm{mix}}
\right]
$$

ここで $\mathbf{s}^{\mathrm{emb}}_{t}$ は、$\mathbf{s}_{t}$ に含まれる $L$ 層の RVQ インデックスから得られる和ベクトル埋め込みを表す。

解説:
要点:
スケッチ列の前後に専用トークンを置き、条件 $\mathbf{c}$ と混合音 $\mathbf{x}_{\mathrm{mix}}$ の間にスケッチを明示的に挟んで学習する。

論文全体での役割:
スケッチをどこに挿入し、モデルにどう読ませるかという入力フォーマットを定義する。

具体例・直感:
文章の前に見出しと後書きを付けるように、音楽列にも「ここからスケッチ」「ここで終わり」という目印を入れて、モデルに区切りを教える。

補足：スケッチ埋め込みと混合音声トークンの関係:

上の式のセミコロンは、ベクトル間の演算ではなく、各ブロックを系列方向に連結することを表す。第 $n$ スケッチフレームの埋め込み

$$
\mathbf{s}^{\mathrm{emb}}_{n}
$$

は、原則として曲の第 $n$ 番目の 5 秒区間に対応する低レートの表現であり、その区間のセクション、音の密度、ダイナミクスなどの粗い音楽情報を保持する。一方、

$$
\mathbf{x}_{\mathrm{mix}}
$$

は、曲全体の詳細な mixed-song audio token の系列である。したがって、両者の関係は、同じものを別の記号で表しているのではなく、「粗い曲全体の計画を条件として、詳細な混合音声トークン列を生成する」という関係である。概念的には、

$$
p\!\left(
\mathbf{x}_{\mathrm{mix}}
\mid
\mathbf{c},
\mathbf{s}^{\mathrm{emb}}_{1:T}
\right)
$$

と表せる。個々の混合音声トークンに生成順の添字 $m$ を付けると、自己回帰生成は、

$$
p\!\left(
\mathbf{x}_{\mathrm{mix}}
\mid
\mathbf{c},
\mathbf{s}^{\mathrm{emb}}_{1:T}
\right)
=
\prod_m
p\!\left(
x_{\mathrm{mix},m}
\mid
\mathbf{c},
\mathbf{s}^{\mathrm{emb}}_{1:T},
x_{\mathrm{mix},<m}
\right)
$$

と解釈できる。全スケッチ埋め込みが混合音声トークン列より前に置かれるため、各混合音声トークンは、因果的自己注意を通じて曲全体のスケッチを参照できる。第 $n$ スケッチ埋め込みは、時間的に対応する 5 秒区間内の多数の音声トークンを主に導くものと解釈できるが、本文は両者の厳密な 1 対 1 対応や局所的な注意制約を定義していない。そのため、これは「1 個のスケッチ埋め込みを 1 個の音声トークンへ変換する」処理ではなく、全スケッチ系列が曲全体の詳細生成を条件付ける構成である。

^sec03-song-level-sketch-planning-13

#### 第14文
sentence_id: sec03-song-level-sketch-planning-14

> This design encourages the model to establish a coarse song-level plan before generating detailed mixed audio tokens.

日本語訳:
この設計により、詳細なミックス音声トークンを生成する前に、モデルが曲全体の粗い計画を立てやすくなる。

解説:
要点:
スケッチを先に作る設計は、細部生成の前に大局的な構成を定めることを促す。

論文全体での役割:
方法の効果を説明し、スケッチ条件の意義をまとめる。

具体例・直感:
先に全体の構成を決めてから細部を詰めると、途中で曲の方向性がぶれにくい。

^sec03-song-level-sketch-planning-14

#### 第15文
sentence_id: sec03-song-level-sketch-planning-15

> Two-Phase Training. As learning song-level planning and detailed mixed-audio generation simultaneously is difficult, we adopt a two-phase training strategy, i.e., the model first learns to predict a good sketch and then learns to generate audio conditioned on that sketch.

日本語訳:
二段階学習。曲レベルの計画と詳細なミックス音声生成を同時に学習するのは難しいため、我々は二段階の学習戦略を採用する。すなわち、まず良いスケッチを予測することを学び、その後、そのスケッチに条件づけられた音声生成を学習する。

解説:
要点:
計画生成と詳細生成を同時に学習するのではなく、スケッチ学習と音声生成学習を段階的に分ける。

論文全体での役割:
学習戦略の全体方針を提示し、後続の訓練手順の根拠を与える。

具体例・直感:
いきなり完成品を学ぶのではなく、まず下書き、次に清書を練習するほうが習得しやすい。

^sec03-song-level-sketch-planning-15

#### 第16文
sentence_id: sec03-song-level-sketch-planning-16

> The two phases described below both optimize the first-stage language model.

日本語訳:
以下で述べる2つの段階は、どちらも第1段階の言語モデルを最適化する。

解説:
要点:
2段階の学習はいずれも、まず第1段階の言語モデルを改善することを目的にしている。

論文全体での役割:
この小節の冒頭で、後続のPhase 1とPhase 2が同じ基盤モデルを対象にした段階的学習であることを示す。

具体例・直感:
最初に同じ土台モデルを整え、その上で次の学習段階に進む、という前提を置いている。

^sec03-song-level-sketch-planning-16

#### 第17文
sentence_id: sec03-song-level-sketch-planning-17

> In Phase 1, we optimize the model to predict the sketch sequence from the conditioning inputs alone.

日本語訳:
Phase 1では、条件入力だけからスケッチ系列を予測するようにモデルを最適化する。

解説:
要点:
第1段階では、条件からスケッチを直接当てる学習を行う。

論文全体での役割:
Phase 1の学習目標を定義し、スケッチ予測を先に学ばせる構成を説明する。

具体例・直感:
完成曲をいきなり作るのではなく、まず設計図だけを条件から描けるようにする。

^sec03-song-level-sketch-planning-17

#### 第18文
sentence_id: sec03-song-level-sketch-planning-18

> In other words, the model learns the mapping from the condition tensors ( i.e., structured lyrics with an optional text description or audio prompt) to song-level sketch tokens before learning mixed-audio generation.

日本語訳:
言い換えると、モデルは混合音声生成を学ぶ前に、条件テンソル、つまり構造化された歌詞と、任意のテキスト説明または音声プロンプトから、曲レベルのスケッチトークンへの対応関係を学習する。

解説:
要点:
第1段階では、条件情報から曲全体のスケッチ表現への写像を先に学習する。

論文全体での役割:
Phase 1で何を入力にし、何を出力として学ぶのかを具体化している。

具体例・直感:
歌詞や説明、音声のヒントから、曲の骨組みだけを先に作れるようにする段階。

^sec03-song-level-sketch-planning-18

#### 第19文
sentence_id: sec03-song-level-sketch-planning-19

> In this phase, we use only the sketch-token cross-entropy loss $\mathcal{L}_{\mathrm{sk}}$ as supervision, i.e., $\mathcal{L}_{\mathrm{P1}}=\mathcal{L}_{\mathrm{sk}}$.

日本語訳:
この段階では、監督信号としてスケッチトークンのクロスエントロピー損失 $L_{\text{sk}}$ だけを用いる。したがって、$L_{P1}=L_{\text{sk}}$ である。

解説:
要点:
Phase 1の損失関数はスケッチ予測のクロスエントロピーのみである。

論文全体での役割:
Phase 1の目的関数を数式で明示し、学習信号をスケッチに限定していることを示す。

具体例・直感:
この段階では、スケッチが正しいかどうかだけを採点している。

^sec03-song-level-sketch-planning-19

#### 第20文
sentence_id: sec03-song-level-sketch-planning-20

> In Phase 2, we train the full sketch-conditioned mixed-audio generation process with joint sketch and audio supervision.

日本語訳:
Phase 2では、スケッチと音声の両方を監督信号として用いて、スケッチ条件付きの混合音声生成過程全体を学習する。

解説:
要点:
第2段階では、スケッチを条件にした実際の音声生成まで含めて学習する。

論文全体での役割:
Phase 2の学習範囲を示し、スケッチ予測から最終音声生成へ拡張することを説明する。

具体例・直感:
下書きだけでなく、その下書きを使って実際の音を組み立てる段階。

^sec03-song-level-sketch-planning-20

#### 第21文
sentence_id: sec03-song-level-sketch-planning-21

> That is, the model is trained on the full mapping from condition tensors to sketch tokens and then to mixed audio tokens.

日本語訳:
つまり、モデルは条件テンソルからスケッチトークンへ、さらにそこから混合音声トークンへという全体の写像を学習する。

解説:
要点:
Phase 2では、条件からスケッチ、スケッチから音声という段階的な変換を学ぶ。

論文全体での役割:
Phase 2で学ぶ生成経路を一文で要約し、階層構造を強調する。

具体例・直感:
まず設計図を作り、その設計図を見ながら完成品を作る流れを学ぶ。

^sec03-song-level-sketch-planning-21

#### 第22文
sentence_id: sec03-song-level-sketch-planning-22

> Let $\mathcal{L}_{\mathrm{mix}}$ denote the token-level cross-entropy loss over mixed audio tokens, and the objective of Phase 2 is: $\mathcal{L}_{\mathrm{P2}}=\mathcal{L}_{\mathrm{mix}}+\lambda_{\mathrm{sk}}\mathcal{L}_{\mathrm{sk}},$ where $\lambda_{\mathrm{sk}}$ denotes the weight of the sketch-token loss.

日本語訳:
$\mathcal{L}_{\mathrm{mix}}$ を混合音声トークンに対するトークンレベルの交差エントロピー損失とすると、Phase 2 の目的関数は $\mathcal{L}_{\mathrm{P2}}=\mathcal{L}_{\mathrm{mix}}+\lambda_{\mathrm{sk}}\mathcal{L}_{\mathrm{sk}}$ であり、ここで $\lambda_{\mathrm{sk}}$ はスケッチトークン損失の重みを表す。

解説:
要点:
第2段階では、混合音の再構成損失に加えてスケッチ損失も重み付きで最適化する。

論文全体での役割:
Phase 2 の学習目標を数式で定義する。

具体例・直感:
正解の音を当てるだけでなく、スケッチもきちんと再現するように、2つの損失を足し合わせて学習するイメージ。

^sec03-song-level-sketch-planning-22

#### 第23文
sentence_id: sec03-song-level-sketch-planning-23

> This phase teaches the model to use the predicted sketch sequence as an intermediate planning scaffold for mixed-audio generation.

日本語訳:
この段階は、予測されたスケッチ系列を、混合音声生成のための中間的な計画用の足場として使うことをモデルに教える。

解説:
要点:
Phase 2では、スケッチを中間計画として活用することを学習させる。

論文全体での役割:
スケッチが単なる補助出力ではなく、生成のための計画表として機能することを締めくくる。

具体例・直感:
完成品を直接作るのではなく、まず骨組みを足場にしてから細部を埋めるイメージ。

^sec03-song-level-sketch-planning-23

#### 第24文
sentence_id: sec03-song-level-sketch-planning-24

> At inference time, SketchSong supports two modes.

日本語訳:
推論時には、SketchSong は 2 つのモードをサポートする。

解説:
要点:
推論段階での利用形態が 2 通りあることを示している。

論文全体での役割:
この小節の導入として、以降の生成フローの前提を示す。

具体例・直感:
まず通常の自動生成で使うか、あるいはスケッチを与えて制御するか、という入口の分岐を提示している。

^sec03-song-level-sketch-planning-24

#### 第25文
sentence_id: sec03-song-level-sketch-planning-25

> In the default mode, the first-stage model autoregressively predicts the song-level sketch sequence from the condition tensors, and then generates mixed audio tokens conditioned on that sketch.

日本語訳:
デフォルトモードでは、第1段階のモデルが条件テンソルから歌全体のスケッチ系列を自己回帰的に予測し、その後、そのスケッチを条件としてミックス音声トークンを生成する。

解説:
要点:
標準設定では、まず全体設計図としてのスケッチを作り、それを足がかりに音声を生成する二段階方式である。

論文全体での役割:
デフォルト推論パイプラインの中心的な説明を与える。

具体例・直感:
先に曲の骨組みを文章で決めてから、そこに沿って実際の音を埋めていくイメージ。

^sec03-song-level-sketch-planning-25

#### 第26文
sentence_id: sec03-song-level-sketch-planning-26

> Alternatively, a user can provide a custom sketch sequence, or extract one from a reference song, which exposes song-level planning as an explicit control interface for arrangement-aware generation.

日本語訳:
あるいは、ユーザはカスタムのスケッチ系列を与えたり、参照曲からそれを抽出したりでき、その結果、歌全体のプランニングを編曲を意識した生成のための明示的な制御インターフェースとして使える。

解説:
要点:
スケッチはモデル任せだけでなく、ユーザが明示的に操作できる制御手段でもある。

論文全体での役割:
対話的・条件付き生成の可能性を示し、方法の柔軟性を強調する。

具体例・直感:
完成イメージを自分で指定したり、お手本曲から設計図を抜き出して再利用したりできる。

^sec03-song-level-sketch-planning-26

### Fine-Grained Multi-Track Modeling

#### 第1文
sentence_id: sec03-fine-grained-multi-track-modeling-01

> While song-level sketch planning improves how a song develops over time, full-song generation also requires finer modeling of how individual musical parts are organized in the arrangement.

日本語訳:
歌全体のスケッチプランニングは曲の時間的な展開を改善するが、フルソング生成には、編曲の中で個々の音楽パートがどのように配置されるかをより細かくモデル化することも必要である。

解説:
要点:
曲全体の流れだけでは不十分で、各パートの配置まで扱う必要がある。

論文全体での役割:
次の段階として、マルチトラックの細粒度モデリングが必要な理由を導入する。

具体例・直感:
曲の起承転結を作れても、ボーカルやドラムがどこで鳴るかまで分からないと完成度が上がらない。

^sec03-fine-grained-multi-track-modeling-01

#### 第2文
sentence_id: sec03-fine-grained-multi-track-modeling-02

> A mixed-song representation alone does not explicitly distinguish the roles of different musical parts within the accompaniment.

日本語訳:
ミックス済みの楽曲表現だけでは、伴奏の中で異なる音楽パートの役割を明示的に区別できない。

解説:
要点:
単一の混合表現では、各パートの機能分担が見えにくい。

論文全体での役割:
混合表現の限界を述べ、分離された表現の必要性を補強する。

具体例・直感:
1つの音の塊だけでは、メロディ担当とリズム担当を区別しにくい、ということ。

^sec03-fine-grained-multi-track-modeling-02

#### 第3文
sentence_id: sec03-fine-grained-multi-track-modeling-03

> We therefore model the second stage with four explicit tracks, i.e., vocals, bass, drums, and other instruments.

日本語訳:
そこで私たちは、第2段階をボーカル、ベース、ドラム、その他の楽器という4つの明示的なトラックでモデル化する。

解説:
要点:
第2段階では、役割の異なる4トラックを個別に扱う。

論文全体での役割:
提案手法の第2段階の設計方針を明確にする。

具体例・直感:
曲を 1 本の線で扱うのではなく、主要なパートごとに分けて考える。

^sec03-fine-grained-multi-track-modeling-03

#### 第4文
sentence_id: sec03-fine-grained-multi-track-modeling-04

> Four-Track Target Streams. Let $\mathbf{x}_{\mathrm{trk}}\!=\!\{\mathbf{x}_{\mathrm{voc}},\!\mathbf{x}_{\mathrm{bass}},\!\mathbf{x}_{\mathrm{drums}},\!\mathbf{x}_{\mathrm{other}}\}$ denote the four target token streams.

日本語訳:
4トラックのターゲット系列。$\mathbf{x}_{\mathrm{trk}}\!=\!\{\mathbf{x}_{\mathrm{voc}},\!\mathbf{x}_{\mathrm{bass}},\!\mathbf{x}_{\mathrm{drums}},\!\mathbf{x}_{\mathrm{other}}\}$ を4つのターゲットトークン系列と定義する。

解説:
要点:
ボーカル、ベース、ドラム、その他の4つを予測対象の系列として定義している。

論文全体での役割:
マルチトラック予測の出力対象を明示する導入文。

具体例・直感:
曲を4つのパートに分けて、それぞれ別々の答えを出す設定だと考えればよい。

^sec03-fine-grained-multi-track-modeling-04

#### 第5文
sentence_id: sec03-fine-grained-multi-track-modeling-05

> Given the same condition tensors $\mathbf{c}$ as in the first stage, i.e., the representations derived from structured lyrics and an optional text description or audio prompt, the second stage takes the intermediate mixed-song tokens $\mathbf{x}_{\mathrm{mix}}$ as upstream context and predicts these four streams autoregressively.

日本語訳:
第1段階と同じ条件テンソル、すなわち構造化された歌詞と任意のテキスト記述または音声プロンプトから得られる表現を与えたうえで、第2段階は中間のミックス済み楽曲トークン $x^{\mathrm{mix}}$ を上流の文脈として受け取り、これら4つのストリームを自己回帰的に予測する。

解説:
要点:
第2段階は同じ条件に加えて中間の混合トークンを参照し、4トラックを順に生成する。

論文全体での役割:
第2段階の入力と生成条件を定義し、階層的生成の接続を説明する。

具体例・直感:
まず全体の下書き $x^{\mathrm{mix}}$ を持たせ、その上で各パートを少しずつ展開していく。

^sec03-fine-grained-multi-track-modeling-05

#### 第6文
sentence_id: sec03-fine-grained-multi-track-modeling-06

> This finer decomposition is motivated by the fact that a single accompaniment stream entangles multiple instrumental layers, and explicitly separating important instruments ( e.g., bass and drums) enables more explicit part-aware arrangement refinement.

日本語訳:
このより細かい分解は、1本の伴奏ストリームの中に複数の楽器レイヤーが絡み合っているという事実に基づいている。さらに、ベースやドラムのような重要な楽器を明示的に分離することで、各パートを意識したより明確なアレンジの洗練が可能になる。

解説:
要点:
単一の伴奏をそのまま扱うと情報が混ざるため、重要な楽器を分けて扱う必要がある。

論文全体での役割:
この節の設計方針を正当化する動機づけを与える。

具体例・直感:
ミックスされた伴奏からベースとドラムを別々のトラックとして取り出すと、各パートの役割を見ながら直しやすくなる、という感覚。

^sec03-fine-grained-multi-track-modeling-06

#### 第7文
sentence_id: sec03-fine-grained-multi-track-modeling-07

> Sketch-Informed Hidden-State Conditioning. To inject arrangement information from song-level sketch planning into the second stage, we condition the second-stage language model on the hidden states of the first-stage language model.

日本語訳:
曲全体のスケッチ計画から得られるアレンジ情報を第2段に注入するために、第2段の言語モデルを第1段の言語モデルの隠れ状態で条件付けする。

解説:
要点:
第2段は第1段の隠れ状態を使って、上位のアレンジ情報を受け取る。

論文全体での役割:
スケッチ情報を第2段へ渡す条件付け機構を導入する。

具体例・直感:
第1段が全体設計図を圧縮して持ち、第2段がその設計図を参照しながら具体化するイメージ。

^sec03-fine-grained-multi-track-modeling-07

#### 第8文
sentence_id: sec03-fine-grained-multi-track-modeling-08

> Specifically, during second-stage training, we feed the sequence constructed in Eq. 4 into the frozen first-stage language model using ground-truth sketch tokens $\mathbf{s}$ and ground-truth mixed-song tokens $\mathbf{x}_{\mathrm{mix}}$, and extract its last-layer hidden states.

日本語訳:
具体的には、第2段の学習時に、式 4 で構築した系列を、正解のスケッチトークンと正解の混合曲トークン $x^{\mathrm{mix}}$ を用いて固定済みの第1段言語モデルに入力し、その最終層の隠れ状態を抽出する。

解説:
要点:
学習時には固定された第1段に正解系列を通し、その最終層表現を取り出して使う。

論文全体での役割:
第1段から条件付け用の特徴を得る手順を説明する。

具体例・直感:
正解の材料を第1段に通して、そこから中間表現だけを取り出し、第2段の参考情報にする。

^sec03-fine-grained-multi-track-modeling-08

#### 第9文
sentence_id: sec03-fine-grained-multi-track-modeling-09

> We denote the resulting hidden-state sequence as: $\mathbf{H}_{1}=f_{\theta_{1}}^{\mathrm{hid}}(\mathbf{c},\mathbf{s},\mathbf{x}_{\mathrm{mix}})=\left[\mathbf{H}_{\mathrm{c}};\;\mathbf{H}_{\mathrm{s}};\;\mathbf{H}_{\mathrm{a}}\right],$ where $\mathbf{H}_{\mathrm{c}}$, $\mathbf{H}_{\mathrm{s}}$, and $\mathbf{H}_{\mathrm{a}}$ denote the hidden states corresponding to the condition, sketch, and mixed-audio segments, with their sequence lengths denoted as $T_{c}$, $T_{s}$, and $T_{a}$, respectively.

日本語訳:
結果として得られる隠れ状態系列を $\mathbf{H}_{1}=f_{\theta_{1}}^{\mathrm{hid}}(\mathbf{c},\mathbf{s},\mathbf{x}_{\mathrm{mix}})=\left[\mathbf{H}_{\mathrm{c}};\;\mathbf{H}_{\mathrm{s}};\;\mathbf{H}_{\mathrm{a}}\right]$ と表す。ここで $\mathbf{H}_{\mathrm{c}}$、$\mathbf{H}_{\mathrm{s}}$、$\mathbf{H}_{\mathrm{a}}$ はそれぞれ条件、スケッチ、混合音声の各セグメントに対応する隠れ状態を表し、その系列長はそれぞれ $T_{c}$、$T_{s}$、$T_{a}$ である。

解説:
要点:
条件・スケッチ・混合音声を通した1段目モデルの内部表現を、3区間に分けて表している。

論文全体での役割:
第1段階モデルがどの情報をどう保持しているかを示す中間表現の説明。

具体例・直感:
入力を3つのブロックに分け、それぞれの内容をモデル内部で別々に持っているとイメージすると理解しやすい。

^sec03-fine-grained-multi-track-modeling-09

#### 第10文
sentence_id: sec03-fine-grained-multi-track-modeling-10

> Since the input of the second-stage language model does not contain sketch tokens, we discard the sketch segment and use the aligned hidden-state sequence $\tilde{\mathbf{H}}_{1}=[\mathbf{H}_{\mathrm{c}};\;\mathbf{H}_{\mathrm{a}}]$, with a length of $T_{c}+T_{a}$.

日本語訳:
第2段の言語モデルの入力にはスケッチトークンが含まれないため、スケッチ区間を捨て、整列した隠れ状態系列 $\tilde{H}_1=[H_c;H_a]$ を用いる。この系列長は $T_c + T_a$ である。

解説:
要点:
第2段に存在しないスケッチ部分は除去し、入力に対応する部分だけ残す。

論文全体での役割:
第1段の表現を第2段入力に合わせて整形する。

具体例・直感:
第2段が見ない区間の表現は使えないので、必要な前後部分だけを残す。

^sec03-fine-grained-multi-track-modeling-10

#### 第11文
sentence_id: sec03-fine-grained-multi-track-modeling-11

> Multi-Track Input and Prediction.

日本語訳:
マルチトラック入力と予測。

解説:
要点:
ここからマルチトラックを入力し予測する部分に入ることを示している。

論文全体での役割:
小節見出しとして、以降の説明がトラック単位の処理に移ることを示す。

具体例・直感:
章立てのタイトルで、「これから複数トラックをどう扱うか」を説明する合図だと考えればよい。

^sec03-fine-grained-multi-track-modeling-11

#### 第12文
sentence_id: sec03-fine-grained-multi-track-modeling-12

> For the second-stage language model, the token streams of vocals, bass, drums, and other instruments are first embedded by four track-specific embedding layers, respectively, and then summed to form a multi-track representation.

日本語訳:
第2段の言語モデルでは、ボーカル、ベース、ドラム、その他の楽器のトークン系列をそれぞれ4つのトラック専用埋め込み層で埋め込み、その後に加算してマルチトラック表現を形成する。

解説:
要点:
各トラックを個別に埋め込み、それらを足し合わせて統合表現を作る。

論文全体での役割:
第2段のマルチトラック入力の作り方を示す。

具体例・直感:
各楽器パートを別々の辞書でベクトル化してから足し合わせ、1つの合成表現にする。

^sec03-fine-grained-multi-track-modeling-12

#### 第13文
sentence_id: sec03-fine-grained-multi-track-modeling-13

> This multi-track representation is concatenated after the condition sequence to form an intermediate second-stage sequence.

日本語訳:
このマルチトラック表現を条件系列の後ろに連結して、中間的な第2段系列を形成する。

解説:
要点:
マルチトラック表現を条件情報の後ろに並べて、途中の入力系列を作る。

論文全体での役割:
条件情報と楽器情報を順序付きで結合する段階を示す。

具体例・直感:
まず条件を置き、その後ろに各楽器の情報を続けることで、1本の系列として扱う。

^sec03-fine-grained-multi-track-modeling-13

#### 第14文
sentence_id: sec03-fine-grained-multi-track-modeling-14

> We then concatenate this intermediate sequence with $\tilde{\mathbf{H}}_{1}$ along the feature dimension and map the result back to the hidden size expected by the second-stage model through an MLP, yielding the final input sequence of the second-stage model.

日本語訳:
次に、この中間系列を $\tilde{H}_1$ と特徴次元に沿って連結し、その結果を MLP で第2段モデルが期待する隠れ次元へ戻すことで、第2段モデルの最終入力系列を得る。

解説:
要点:
中間系列と第1段由来の隠れ状態を特徴次元で結合し、MLPで所望の次元に射影する。

論文全体での役割:
第2段に入る最終入力を構成する融合処理を説明する。

具体例・直感:
2種類の情報を横に並べてから、MLPで読みやすい幅に整形して第2段へ渡す。

^sec03-fine-grained-multi-track-modeling-14

#### 第15文
sentence_id: sec03-fine-grained-multi-track-modeling-15

> In this way, the second-stage language model is jointly conditioned on the condition tensors, the multi-track token context, and the first-stage hidden representation of sketch-conditioned mixed-song generation.

日本語訳:
このように、第2段階の言語モデルは、条件テンソル、マルチトラックのトークン文脈、そしてスケッチ条件付き混合曲生成における第1段階の隠れ表現を同時に条件として受け取る。

解説:
要点:
第2段階モデルは、複数の条件情報をまとめて入力として使う。

論文全体での役割:
第2段階の入力条件を定義し、マルチトラック生成の条件付けの仕組みを説明する。

具体例・直感:
譜面の下書きだけでなく、前段の要約表現も見ながら編曲するイメージ。

^sec03-fine-grained-multi-track-modeling-15

#### 第16文
sentence_id: sec03-fine-grained-multi-track-modeling-16

> The output hidden states of the second-stage language model are denoted by $\mathbf{H}_{2}$.

日本語訳:
第2段階の言語モデルの出力隠れ状態を $H_2$ と表す。

解説:
要点:
以降で使う出力表現の記号を定義している。

論文全体での役割:
後続の予測ヘッドや損失関数の説明のための記法整理。

具体例・直感:
モデルが最後に出した特徴ベクトルのまとまりを $H_2$ と呼んでいる。

^sec03-fine-grained-multi-track-modeling-16

#### 第17文
sentence_id: sec03-fine-grained-multi-track-modeling-17

> We apply four track-specific linear heads to $\mathbf{H}_{2}$ to predict the token distributions of vocals, bass, drums, and other instruments.

日本語訳:
私たちは $H_2$ に4つのトラック専用の線形ヘッドを適用し、ボーカル、ベース、ドラム、その他の楽器のトークン分布を予測する。

解説:
要点:
1つの共有表現から、4トラックそれぞれの出力を別々に予測する。

論文全体での役割:
第2段階の出力層構成を示し、トラック別予測の方法を説明する。

具体例・直感:
共通の本体のあとに、ボーカル用・ベース用など4本の判定器を付ける感じ。

^sec03-fine-grained-multi-track-modeling-17

#### 第18文
sentence_id: sec03-fine-grained-multi-track-modeling-18

> Let $\mathcal{L}_{\mathrm{voc}}$, $\mathcal{L}_{\mathrm{bass}}$, $\mathcal{L}_{\mathrm{drums}}$, and $\mathcal{L}_{\mathrm{other}}$ denote the corresponding token-level cross-entropy losses, and the training objective is computed as: $\mathcal{L}_{\mathrm{trk}}=\frac{1}{4}\left(\mathcal{L}_{\mathrm{voc}}+\mathcal{L}_{\mathrm{bass}}+\mathcal{L}_{\mathrm{drums}}+\mathcal{L}_{\mathrm{other}}\right).$ Thus, the second stage is supervised only by the four-track prediction loss, while the intermediate mixed-song representations provide coarse musical context and sketch-informed arrangement cues through the hidden-state conditioning from the first-stage language model.

日本語訳:
対応するトークン単位のクロスエントロピー損失を $L_{\mathrm{voc}}$、$L_{\mathrm{bass}}$、$L_{\mathrm{drums}}$、$L_{\mathrm{other}}$ とし、学習目的は $L_{\mathrm{trk}} = \frac{1}{4}\left(L_{\mathrm{voc}} + L_{\mathrm{bass}} + L_{\mathrm{drums}} + L_{\mathrm{other}}\right)$ として計算する。したがって、第2段階は4トラック予測損失のみで監督される一方、中間の混合曲表現は、第1段階言語モデルからの隠れ状態条件付けを通じて、大まかな音楽的文脈とスケッチに基づく編曲の手がかりを与える。

解説:
要点:
第2段階の損失は4トラックの平均クロスエントロピーであり、監督信号はそれだけに限定される。

論文全体での役割:
損失関数を定義し、第2段階がどの情報で学習されるかを明確にする。

具体例・直感:
4パートの採点を平均して全体点にし、前段の表現は作曲の大枠のガイドとして使う。

^sec03-fine-grained-multi-track-modeling-18

### Training and Inference

#### 第1文
sentence_id: sec03-training-and-inference-01

> SketchSong is trained in a stage-wise manner.

日本語訳:
SketchSong は段階的に学習される。

解説:
要点:
モデル全体は一括ではなく、段階を分けて訓練する。

論文全体での役割:
学習手順全体の方針を最初に述べる。

具体例・直感:
まず下書きを覚え、その後に本番の生成を学ぶ流れ。

^sec03-training-and-inference-01

#### 第2文
sentence_id: sec03-training-and-inference-02

> We first optimize the first-stage language model with the aforementioned two-phase training strategy.

日本語訳:
まず、前述の2段階学習戦略を用いて第1段階の言語モデルを最適化する。

解説:
要点:
第1段階モデルを先に、2段階の手順で学習する。

論文全体での役割:
第1段階の訓練順序を示す。

具体例・直感:
先に骨組みを作ってから、より複雑な生成へ進む。

^sec03-training-and-inference-02

#### 第3文
sentence_id: sec03-training-and-inference-03

> In Phase 1, the model predicts sketch tokens from the conditioning inputs, and is supervised only by $\mathcal{L}_{\mathrm{P1}}$.

日本語訳:
Phase 1 では、モデルは条件入力からスケッチトークンを予測し、$L_{P1}$ のみで監督される。

解説:
要点:
Phase 1 はスケッチトークン予測だけを学ぶ段階である。

論文全体での役割:
第1段階の前半を説明し、学習目標を限定する。

具体例・直感:
条件を見てラフなスケッチを当てる練習だけをする。

^sec03-training-and-inference-03

#### 第4文
sentence_id: sec03-training-and-inference-04

> We then continue training the same model in Phase 2 on the full sketch-conditioned mixed-audio generation process, where the model is supervised by $\mathcal{L}_{\mathrm{P2}}$ in Eq. 5.

日本語訳:
その後、同じモデルを Phase 2 で、スケッチ条件付きの完全な混合音生成 प्रक्रियाに対して継続学習し、式 (5) の $L_{P2}$ で監督する。

解説:
要点:
Phase 2 では同じモデルを本格的な混合音生成に適応させ、$L_{P2}$ で学習する。

論文全体での役割:
第1段階の後半を説明し、スケッチから完全生成への接続を示す。

具体例・直感:
ラフ案を学んだあと、その案を使って完成版を出せるようにする。

^sec03-training-and-inference-04

#### 第5文
sentence_id: sec03-training-and-inference-05

> After the first-stage model is trained, we then train the second-stage language model for four-track prediction with the loss defined in Eq. 7 while keeping the first-stage model frozen for hidden-state conditioning.

日本語訳:
第1段階モデルの学習後、式$7$で定義された損失を用いて、第1段階モデルの隠れ状態を条件付けに使うために固定したまま、第2段階の言語モデルを4トラック予測向けに学習する。

解説:
要点:
第1段階を固定し、その出力を条件として第2段階を学習する。

論文全体での役割:
学習手順の後半を説明し、2段階構成の役割分担を明確にする文。

具体例・直感:
先に作った基盤表現をそのまま使い、後段のモデルだけを追加学習するイメージ。

^sec03-training-and-inference-05

#### 第6文
sentence_id: sec03-training-and-inference-06

> At inference time, SketchSong supports two modes at the first stage.

日本語訳:
推論時には、SketchSongは第1段階で2つの動作モードをサポートする。

解説:
要点:
推論時の第1段階には複数の使い方がある。

論文全体での役割:
推論フローの導入として、以降の2モードを予告する文。

具体例・直感:
生成を自動で始める方法と、ユーザーが途中スケッチを与える方法の両方がある。

^sec03-training-and-inference-06

#### 第7文
sentence_id: sec03-training-and-inference-07

> In the default mode, the first-stage model predicts a song-level sketch sequence from the condition tensors, and then generates mixed-song audio tokens conditioned on that sketch.

日本語訳:
デフォルトモードでは、第1段階モデルが条件テンソルから曲全体のスケッチ系列を予測し、その後、そのスケッチを条件としてミックス音のオーディオトークンを生成する。

解説:
要点:
通常は、まずスケッチを自動生成し、それを元に音声トークンを作る。

論文全体での役割:
標準的な推論経路を具体的に説明する文。

具体例・直感:
まず曲の設計図を描いてから、その設計図に従って音を埋めていく流れ。

^sec03-training-and-inference-07

#### 第8文
sentence_id: sec03-training-and-inference-08

> Alternatively, a user can provide a sketch sequence, in which case the first-stage model directly generates mixed-song audio tokens conditioned on the user-specified sketch.

日本語訳:
あるいは、ユーザーがスケッチ系列を与えることもでき、その場合は第1段階モデルが、ユーザー指定のスケッチを条件としてミックス音のオーディオトークンを直接生成する。

解説:
要点:
ユーザー指定のスケッチを使って、スケッチ予測を省略して直接生成できる。

論文全体での役割:
対話的・制御可能な推論経路を示す文。

具体例・直感:
ユーザーがラフな指示書を渡し、その通りに音を作らせる感じ。

^sec03-training-and-inference-08

#### 第9文
sentence_id: sec03-training-and-inference-09

> After the first stage finishes, the second-stage language model takes the same conditioning inputs together with the mixed-song representation generated by the first stage, and autoregressively predicts four-track tokens for vocals, bass, drums, and other instruments.

日本語訳:
第1段階が終わると、第2段階の言語モデルは、第1段階で生成されたミックス音表現と同じ条件入力を受け取り、ボーカル、ベース、ドラム、その他の楽器について4トラックのトークンを自己回帰的に予測する。

解説:
要点:
第2段階は、第1段階の結果と同じ条件を使い、各トラックを順に予測する。

論文全体での役割:
2段階パイプラインの後段を説明し、マルチトラック分解の役割を示す文。

具体例・直感:
1つにまとめた音像を見ながら、そこから各パートを順番に書き起こしていくイメージ。

^sec03-training-and-inference-09

#### 第10文
sentence_id: sec03-training-and-inference-10

> Finally, we reuse the same MuCodec-based waveform reconstruction pipeline as LeVo (Lei et al., 2025 ) to decode the predicted multi-track tokens into audio.

日本語訳:
最後に、予測されたマルチトラックトークンを音声に復号するために、LeVo [15] と同じMuCodecベースの波形再構成パイプラインを再利用する。

解説:
要点:
トークンから音声への復号は、既存のMuCodec系パイプラインを流用する。

論文全体での役割:
生成されたトークンを最終音声へ戻す段階を説明する文。

具体例・直感:
モデルが出した記号列を、既存の復号器で実際の波形に変換する。

^sec03-training-and-inference-10

#### 第11文
sentence_id: sec03-training-and-inference-11

> The vocal stream is decoded with the vocal codec, whereas the bass, drums, and other streams are decoded with the accompaniment codec, since dedicated codecs for these three tracks are not separately trained in the current system.

日本語訳:
ボーカルストリームはボーカル用コーデックで復号し、ベース、ドラム、その他のストリームは伴奏用コーデックで復号する。これは、現在のシステムではこの3トラック専用のコーデックを個別に学習していないためである。

解説:
要点:
トラックごとに使うコーデックを分けており、専用コーデックがないトラックは伴奏用でまとめて扱う。

論文全体での役割:
復号時の実装上の制約と、そのための設計を補足する文。

具体例・直感:
歌声だけは専用の辞書で戻し、それ以外の楽器は共通の辞書でまとめて復元する。

^sec03-training-and-inference-11

## 全体の流れ

- arXiv公式HTMLの構造化本文でPDF抽出順を照合・補正済み。
