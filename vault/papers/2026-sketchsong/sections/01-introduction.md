---
paper_id: paper-2026-sketchsong
section_id: introduction
section_order: 1
title: Introduction
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 35
created: 2026-08-08
updated: 2026-08-12
---

# Introduction

## 精読

### 第1文
sentence_id: sec01-01

> Recent advances in generative audio models have substantially improved conditional song synthesis from structured inputs such as lyrics, text descriptions, and reference audio (Lei et al., 2024; Ning et al., 2025; Lei et al., 2025; Yang et al., 2025 ).

日本語訳:
近年の生成音声モデルの進歩により、歌詞、テキスト記述、参照音声のような構造化された入力からの条件付き楽曲生成が大きく改善された。

解説:
要点:
既存研究により、条件付きの歌生成性能が向上していることを述べている。

論文全体での役割:
導入部の背景説明として、研究対象の発展状況を示す。

具体例・直感:
歌詞や説明文、サンプル音源を与えると、それに合った曲を作る技術が以前よりかなり良くなってきた、という前提を置いている。

^sec01-01

### 第2文
sentence_id: sec01-02

> However, generating a convincing complete song requires more than locally realistic sound.

日本語訳:
しかし、説得力のある完全な楽曲を生成するには、局所的に自然な音だけでは足りない。

解説:
要点:
曲全体の生成には局所品質以上の要素が必要だと主張している。

論文全体での役割:
問題設定の転換点として、既存手法の限界を示す。

具体例・直感:
一小節だけ綺麗でも、曲全体として不自然なら良い曲にはならない。

^sec01-02

### 第3文
sentence_id: sec01-03

> A good song needs clear section development, natural changes in energy, and coordinated interactions among vocals and instrumental parts.

日本語訳:
良い曲には、明確なセクション展開、エネルギーの自然な変化、そしてボーカルと伴奏部分の協調的な相互作用が必要である。

解説:
要点:
良い楽曲は構成・ダイナミクス・編成の整合性を備える必要がある。

論文全体での役割:
完全な楽曲に求められる性質を具体化する。

具体例・直感:
Aメロからサビへの流れ、盛り上がりの増減、歌と伴奏のかみ合いが揃って初めて曲らしく聞こえる。

^sec01-03

### 第4文
sentence_id: sec01-04

> These qualities should be maintained throughout the song, rather than only within short local spans.

日本語訳:
これらの質は、短い局所区間の中だけでなく、曲全体を通して維持されるべきである。

解説:
要点:
評価すべき対象は短期整合性ではなく長距離の一貫性だと述べる。

論文全体での役割:
後続の研究課題に向けて、グローバルな観点の必要性を強調する。

具体例・直感:
数秒だけうまくつながっていても、曲の後半で崩れたら全体としては失敗になる。

^sec01-04

### 第5文
sentence_id: sec01-05

> Despite encouraging progress in recent song generation systems, achieving both global coherence and rich arrangement remains challenging.

日本語訳:
近年の楽曲生成システムには有望な進展があるものの、全体的一貫性と豊かな編曲を両立させることは依然として難しい。

解説:
要点:
現状のシステムは改善しているが、曲全体の統一感と編曲の豊かさを同時に満たせていない。

論文全体での役割:
研究ギャップを明示する。

具体例・直感:
曲としてまとまりがあると同時に、音数や役割分担が豊かな状態を作るのが難しい。

^sec01-05

### 第6文
sentence_id: sec01-06

> One central challenge is limited song-level arrangement planning.

日本語訳:
中心的な課題の一つは、楽曲レベルの編曲計画が限られていることである。

解説:
要点:
問題の核心は、曲全体を見通した編曲設計が不足している点だと示す。

論文全体での役割:
核心課題を一文で定義する。

具体例・直感:
曲のどこで何を鳴らすかを最初に計画できないと、場当たり的な生成になりやすい。

^sec01-06

### 第7文
sentence_id: sec01-07

> Prior work has explored hierarchical semantic generation (Agostinelli et al., 2023; Prajwal et al., 2024 ), CoT- or sketch-like intermediate guidance (Lam et al., 2025; Yang et al., 2025 ), and segment-level prompting for structured control (Cai et al., 2025 ).

日本語訳:
先行研究では、階層的な意味表現の生成 [1, 20]、CoTor のスケッチのような中間ガイダンス [13, 29]、および構造的制御のためのセグメント単位プロンプト [4] が検討されてきた。

解説:
要点:
関連研究は中間表現や段階的制御で生成を助けようとしてきた。

論文全体での役割:
先行研究の流れを整理し、この研究の位置づけにつなぐ。

具体例・直感:
最終音声を直接出すのではなく、設計図やメモを挟むことで制御しやすくしてきた、ということ。

^sec01-07

### 第8文
sentence_id: sec01-08

> These directions suggest that intermediate abstractions can help, yet explicit planning for arrangement development in complete songs remains limited.

日本語訳:
これらの方向性は、中間的な抽象化が有効でありうることを示しているが、完全な楽曲における編曲の発展を明示的に計画する試みは依然として限られている。

解説:
要点:
中間表現の有効性は示されているが、曲全体の編曲を明示的に計画する研究はまだ少ない。

論文全体での役割:
関連研究の限界をまとめ、提案手法の必要性へつなぐ。

具体例・直感:
途中の設計図は役立つが、曲の展開そのものをちゃんと計画する仕組みはまだ十分ではない、という意味。

^sec01-08

### 第9文
sentence_id: sec01-09

> As a result, models often need to handle both high-level arrangement development ( e.g., section progression and dynamic contour) and low-level audio details within the same generation process.

日本語訳:
その結果、モデルは生成プロセスの中で、セクションの進行やダイナミックな輪郭といった高レベルの編曲展開と、低レベルの音声詳細の両方を同時に扱う必要があることが多い。

解説:
要点:
音楽生成では、構成レベルと音響レベルの両方を一つの過程で処理しなければならない。

論文全体での役割:
Introductionで挙げる第1の難しさの具体化。

具体例・直感:
曲全体の流れを作りながら、同時に音の細部も整える必要があるため、片方に偏るともう片方が崩れやすいということ。

^sec01-09

### 第10文
sentence_id: sec01-10

> This can undermine coherence over the full song, leading to weak section transitions, limited dynamic progression, and less purposeful changes in instrumentation.

日本語訳:
これは曲全体にわたる一貫性を損ない、セクション間のつながりの弱さ、ダイナミクスの展開不足、編成の変化に明確な意図が感じられないことにつながる。

解説:
要点:
高レベルと低レベルを同時に扱う難しさは、曲全体の整合性低下を招く。

論文全体での役割:
前文の問題設定に対する帰結の説明。

具体例・直感:
例えばサビへの入り方が唐突だったり、盛り上がりが作れなかったり、楽器の追加や引き算が場当たり的になる。

^sec01-10

### 第11文
sentence_id: sec01-11

> A second challenge lies in how different musical parts are modeled.

日本語訳:
第2の課題は、異なる音楽パートをどのようにモデル化するかにある。

解説:
要点:
次の論点は、音楽の各パートをどう表現するかである。

論文全体での役割:
Introductionで新しい問題軸を提示するつなぎ。

具体例・直感:
曲は一つの音ではなく、ボーカル、ベース、ドラムなど複数の役割があるので、それをどう扱うかが別の難所になる。

^sec01-11

### 第12文
sentence_id: sec01-12

> Existing systems often generate songs as a single mixed signal (Dhariwal et al., 2020; Ning et al., 2025 ), or adopt only coarse vocal–accompaniment decompositions (Lei et al., 2024, 2025 ).

日本語訳:
既存のシステムは、曲を単一の混合信号として生成することが多く、[6, 18]、あるいは大まかなボーカルと伴奏の分解しか採用していないことが多い[15, 16]。

解説:
要点:
従来法は、パートの違いを細かく扱わず、粗い表現にとどまりがちである。

論文全体での役割:
既存手法の限界を示す。

具体例・直感:
全部を一つの波形としてまとめてしまうか、せいぜい歌と伴奏に分ける程度では、各楽器の役割差を十分に表せない。

^sec01-12

### 第13文
sentence_id: sec01-13

> Recent multi-track and stem-aware systems further suggest the value of explicit part modeling (Yao et al., 2025b; Parker et al., 2024; Zhang et al., 2025 ).

日本語訳:
最近のマルチトラック対応およびステム認識システムは、明示的なパートモデリングの価値をさらに示している[19, 31, 34]。

解説:
要点:
より細かいパート単位でのモデル化には有用性があると、近年の研究が示している。

論文全体での役割:
関連研究による問題意識の補強。

具体例・直感:
各トラックを別々に意識して扱うと、曲の構造や役割分担をより自然に学べるという流れ。

^sec01-13

### 第14文
sentence_id: sec01-14

> In practice, different musical parts ( e.g., vocals, bass, drums, and other instruments) do not contribute in the same way.

日本語訳:
実際には、ボーカル、ベース、ドラム、その他の楽器といった異なる音楽パートは、同じようには曲に寄与しない。

解説:
要点:
音楽パートごとに果たす役割は異なる。

論文全体での役割:
パート別モデリングが必要な理由の説明。

具体例・直感:
ボーカルは主旋律、ベースやドラムは土台、他の楽器は色付けなど、役割が違うため同列に扱うのは不自然。

^sec01-14

### 第15文
sentence_id: sec01-15

> Bass and drums strongly shape groove, rhythmic drive, and stylistic feel, while vocals and other instruments carry melody, harmony, and sonic texture.

日本語訳:
ベースとドラムはグルーヴ、リズムの推進力、スタイル感を強く形作る一方、ボーカルやその他の楽器はメロディ、ハーモニー、音色の質感を担う。

解説:
要点:
各パートは、曲の異なる側面を支えている。

論文全体での役割:
パートごとの機能差を具体例で示す。

具体例・直感:
ドラムとベースが曲のノリを作り、歌や他の楽器が旋律や雰囲気を作る、という役割分担の例。

^sec01-15

### 第16文
sentence_id: sec01-16

> Therefore, better song generation benefits from finer part-aware modeling, so that the roles and interactions of different musical parts can be represented more precisely and used to support richer, better-coordinated arrangements.

日本語訳:
したがって、より良い楽曲生成には、より細かなパート認識モデリングが有効であり、それによって異なる音楽パートの役割と相互作用をより正確に表現し、より豊かで、より協調の取れた編曲を支えられる。

解説:
要点:
高精度な曲生成には、パートごとの役割と関係を細かく捉える設計が必要である。

論文全体での役割:
この段落の結論。提案手法の必要性をまとめる。

具体例・直感:
各楽器が何を担当し、どう噛み合うかを細かく理解できれば、曲全体のまとまりや展開が自然になる。

^sec01-16

### 第17文
sentence_id: sec01-17

> To address these issues, we present SketchSong, a hierarchical song generation framework with song-level sketch planning and fine-grained multi-track modeling.

日本語訳:
これらの課題に対処するため、私たちは SketchSong を提案する。これは、曲全体のスケッチ計画と、きめ細かなマルチトラックモデリングを備えた階層的な楽曲生成フレームワークである。

解説:
要点:
課題解決のために、曲全体の構想とトラック単位の詳細生成を両立する新しい枠組みを提案している。

論文全体での役割:
Introductionで提案手法 SketchSong の全体像を初めて提示する中心文。

具体例・直感:
まず曲の大枠を決めてから細部を埋めるので、長い曲でも構成が崩れにくい。

^sec01-17

### 第18文
sentence_id: sec01-18

> For song-level planning, we compress high-level music representations into a low-rate sequence of discrete sketch tokens, and place them between the conditioning inputs and the audio token sequence.

日本語訳:
曲レベルの計画では、高レベルの音楽表現を低レートの離散的なスケッチトークン列に圧縮し、それを条件入力と音声トークン列の間に配置する。

解説:
要点:
高次の音楽情報を圧縮したスケッチを中間表現として挟む設計を採っている。

論文全体での役割:
Sketch planning の具体的な実装方法を説明する文。

具体例・直感:
先に「イントロは静かに、サビで盛り上げる」といった設計図を置き、その後に音を生成するイメージ。

^sec01-18

### 第19文
sentence_id: sec01-19

> In this way, the model first predicts a sketch with high-level semantics before generating detailed audio, providing an explicit plan for arrangement development.

日本語訳:
この方法により、モデルは詳細な音声を生成する前に、まず高レベルな意味を持つスケッチを予測し、編曲の発展に向けた明示的な計画を与える。

解説:
要点:
詳細生成の前にスケッチを作らせることで、編曲の進行を明示的に制御できる。

論文全体での役割:
スケッチ導入の利点を説明し、設計の意義を強調する文。

具体例・直感:
旅行でいきなり各スポットを決めるのではなく、先に行程表を作ると全体の流れが見えやすいのと同じ。

^sec01-19

### 第20文
sentence_id: sec01-20

> We adopt a two-phase training strategy that first learns sketch prediction and then optimizes the full sketch-conditioned mixed-audio generation process.

日本語訳:
私たちは二段階の学習戦略を採用し、まずスケッチ予測を学習させ、その後、スケッチ条件付きの完全な混合音声生成 प्रक्रियाを最適化する。

解説:
要点:
学習は、スケッチ予測の事前学習と、スケッチ条件付き生成の本学習の二段階で行う。

論文全体での役割:
モデルの学習手順を示す文で、実装可能性を具体化している。

具体例・直感:
先に骨組みの描き方を覚えさせ、次にその骨組みを使って本番の曲作りを練習させる。

^sec01-20

### 第21文
sentence_id: sec01-21

> For track-aware modeling, we explicitly represent four tracks ( i.e., vocals, bass, drums, and other instruments), enabling more precise modeling of musical roles and cross-part interactions.

日本語訳:
トラック認識を伴うモデリングでは、ボーカル、ベース、ドラム、その他の楽器という4つのトラックを明示的に表現し、音楽的役割とトラック間相互作用をより正確にモデル化できるようにする。

解説:
要点:
4つの役割を明示的に分けることで、各パートの機能と相互作用を精密に扱える。

論文全体での役割:
track-aware modeling の導入と、その効用を説明する文。

具体例・直感:
バンドをまとめて1つの音として扱うのではなく、ボーカル、低音、リズム、伴奏を別々に見れば役割分担が分かりやすい。

^sec01-21

### 第22文
sentence_id: sec01-22

> These two components are complementary: sketch planning improves how a song develops over time, while multi-track modeling improves how musical parts are organized within the arrangement.

日本語訳:
この2つの要素は相補的である。スケッチ計画は楽曲が時間とともにどう展開するかを改善し、多トラックモデリングは編曲の中で各音楽パートがどのように配置されるかを改善する。

解説:
要点:
スケッチ計画と多トラックモデリングは、別々の側面を補い合う。

論文全体での役割:
本手法の構成要素同士の関係を整理し、統合の妥当性を示す。

具体例・直感:
曲の「展開の流れ」を決める役と、「各楽器の役割分担」を決める役が別なので、両方を組み合わせると強い、という発想である。

^sec01-22

#### Figure 1 キャプション
figure_id: sec01-figure-1

> Figure 1: Limitations of existing song generation systems versus SketchSong. (a) Existing systems typically exhibit limited song-level planning and entangled instrumental roles inside accompaniment. (b) SketchSong introduces song-level sketch planning and fine-grained multi-track modeling, leading to clearer arrangement development and richer musical instrumentation.

日本語訳:
図1：既存の楽曲生成システムとSketchSongの比較。（a）既存システムは一般に、楽曲全体レベルの計画が限定的であり、伴奏内で各楽器の役割が絡み合っている。（b）SketchSongは、楽曲全体レベルのスケッチ計画と細粒度のマルチトラックモデリングを導入し、より明確なアレンジ展開と、より豊かな楽器編成を実現する。

解説:
要点:
この図は、SketchSongが解く2つの問題を、**時間方向**と**トラック方向**に分けて示した概念図である。

図の読み方:

1. **左上（既存手法の時間方向）**：`intro → verse → chorus → bridge`という区間名はあるが、`Weak section transition`、`Unclear buildup`、`Flat dynamic change`と示されている。つまり、区間の切り替わり、サビへ向かう盛り上がり、音量・密度の変化を、曲全体の計画として十分に組み立てられていない。
2. **右上（SketchSongの時間方向）**：各区間の前に`Sketch Planning`が置かれ、`Gentle guitar strumming`、`Deep male vocal, a simple pad enters`、`Bright vocals with multi-layer orchestration`、`Soft strings with steady drum beats`のような高水準の方針が区間ごとに割り当てられている。詳細な波形を生成する前に、「どの区間で、どのような編成・密度・雰囲気にするか」を決める設計を表す。
3. **左下（既存手法のトラック方向）**：ボーカル以外を大きな`Accompaniment`としてまとめ、その内部にpad、bass、drum、other instrumentsが重なっている。伴奏内部の各楽器を明示的に分けないため、役割と相互作用が絡み合うという問題を表す。
4. **右下（SketchSongのトラック方向）**：`Vocals`、`Bass`、`Drums`、`Other`を別々の系列として扱い、区間ごとに鳴る位置や長さを変えている。これにより、verseではbassとdrumsを抑え、chorusでは複数パートを厚くする、といった編成上の役割分担をモデル化しやすくする。
5. **上下を合わせて読む**：上段のスケッチ計画が「曲が時間とともにどう展開するか」を決め、下段の4トラック化が「その時点で各パートが何を担当するか」を決める。Figure 1は、第22文の「2つの要素は相補的」という主張を視覚化している。

本文との対応:
- 第6〜10文：左上の問題と、右上のsong-level sketch planningに対応する。
- 第11〜16文：左下のcoarse track modelingの問題に対応する。
- 第17〜22文：右側のSketchSongによる2つの改善策と、その相補関係に対応する。

注意点:
Figure 1は、提案の動機と設計思想を説明する**概念図**であり、生成結果そのものや定量的な優位性を示す実験図ではない。実際に構成の明瞭さや楽器の豊かさが改善したかは、Experimentsの客観評価、MOS、アブレーション、およびFigure 3・4で検証される。

論文全体での役割:
Introductionで提示した2つの課題と2つの解決策を一対一に対応づけ、以降のMethodを「時間方向の計画」と「トラック方向の詳細化」という2軸で読むための案内図になっている。

^sec01-figure-1

### 第23文
sentence_id: sec01-23

> We instantiate SketchSong in a two-stage song generation pipeline, following the strong mixed-to-track refinement paradigm used in a recent hierarchical song generation system (Lei et al., 2025 ).

日本語訳:
私たちは、最近の階層的楽曲生成システム [15] で用いられている、強力な mixed-to-track refinement パラダイムに従い、SketchSong を二段階の楽曲生成パイプラインとして具体化する。

解説:
要点:
既存の有力な mixed-to-track refinement の枠組みに沿って、SketchSong を二段階構成で実装する。

論文全体での役割:
提案手法を既存研究の系譜に位置づけ、実装方針を示す文。

具体例・直感:
まず混ざった全体像を作り、その後に各トラックへ分解して磨き込む流れ。

^sec01-23

### 第24文
sentence_id: sec01-24

> The first stage generates mixed audio tokens guided by song-level sketches, and the second stage refines the mixed audio tokens into finer-grained four-track tokens.

日本語訳:
第1段階では曲レベルのスケッチに導かれて混合音声トークンを生成し、第2段階ではその混合音声トークンをより細かな4トラックのトークンへと洗練する。

解説:
要点:
生成は、スケッチ条件付きの混合生成から、4トラックへの細粒度化へと進む二段構えである。

論文全体での役割:
パイプラインの入出力関係を明確にし、全体の処理フローを説明する文。

具体例・直感:
最初に曲全体のラフ版を作り、その後に各楽器のパート譜へ細かく整えるような流れ。

^sec01-24

### 第25文
sentence_id: sec01-25

> We evaluate SketchSong on song generation benchmarks using both objective metrics and human listening tests.

日本語訳:
SketchSong を、客観指標と人手によるリスニングテストの両方を用いて、楽曲生成ベンチマーク上で評価する。

解説:
要点:
評価は自動指標だけでなく、実際の聴取品質も確認している。

論文全体での役割:
実験設定の説明として、この節で何を評価したかを示す。

具体例・直感:
数値スコアだけでは曲としての良さを見落とすので、人の耳でも確認するということ。

^sec01-25

### 第26文
sentence_id: sec01-26

> Experiments show that SketchSong consistently improves over our baseline and remains competitive with strong open-source systems, even without additional post-training for preference optimization or alignment.

日本語訳:
実験により、SketchSong は追加の選好最適化やアライメントのための事後学習を行わなくても、ベースラインを一貫して上回り、強力なオープンソースシステムに対しても競争力を保つことが示された。

解説:
要点:
提案法は追加学習なしでも強く、既存手法より安定して優れている。

論文全体での役割:
主要結果を述べ、提案法の有効性を示す。

具体例・直感:
後から人手好みに合わせる調整をしなくても、最初からかなり良い曲を出せているという意味。

^sec01-26

### 第27文
sentence_id: sec01-27

> More importantly, the empirical results align well with our design motivations: song-level sketch planning mainly improves long-range arrangement development, section clarity, and perceived musical progression, while fine-grained multi-track modeling mainly enhances instrumental richness and production-related quality.

日本語訳:
さらに重要なのは、実験結果が設計上の意図とよく一致していることである。つまり、楽曲レベルのスケッチ計画は主に長距離の構成展開、セクションの明瞭さ、そして知覚される音楽的進行を改善し、一方で細粒度のマルチトラックモデリングは主に楽器の豊かさと制作品質を高める。

解説:
要点:
二つの構成要素はそれぞれ別の品質を改善しており、設計意図どおりに効いている。

論文全体での役割:
結果の解釈として、各モジュールの役割分担を説明する。

具体例・直感:
曲の骨組みを作る部分と、個々の楽器の作り込みを良くする部分が、別々の効き方をしている。

^sec01-27

### 第28文
sentence_id: sec01-28

> Together, these results suggest that the two components are not redundant, but complementary in how they improve complete-song generation.

日本語訳:
これらの結果を合わせると、この二つの構成要素は冗長なのではなく、完全な楽曲生成において互いに補完し合っていると示唆される。

解説:
要点:
スケッチ計画とマルチトラックモデルは重複ではなく相補的である。

論文全体での役割:
全体結論として、提案要素の組み合わせの妥当性をまとめる。

具体例・直感:
片方だけでは足りず、構成の良さと音作りの良さを別々に支えているということ。

^sec01-28

### 第29文
sentence_id: sec01-29

> In summary, the main contributions of this work are as follows.

日本語訳:
要するに、本研究の主な貢献は以下のとおりである。

解説:
要点:
ここから論文の貢献点を列挙することを宣言している。

論文全体での役割:
導入部の締めとして、貢献の要約に入る。

具体例・直感:
長い説明の後で、「この論文は何を新しくしたのか」を箇条書きで整理する前置きになっている。

^sec01-29

### 第30文
sentence_id: sec01-30

> • We introduce song-level sketch planning for song generation by inserting compact discrete sketch tokens before audio generation, enabling a coarse-to-fine process that provides explicit guidance for arrangement development. 
>
> • We propose fine-grained multi-track modeling with four explicit tracks–vocals, bass, drums, and other instruments–to better capture the roles and interactions of different musical parts. • We integrate these approaches into a hierarchical song generation framework.

日本語訳:
要するに、本研究の主な貢献は次のとおりである。・楽曲生成のために、音声生成の前にコンパクトな離散スケッチトークンを挿入することで、粗から細への過程を可能にし、アレンジ展開に明示的なガイダンスを与える、楽曲レベルのスケッチ計画を導入する。・ボーカル、ベース、ドラム、その他の楽器という四つの明示的なトラックを用いて、異なる音楽パートの役割と相互作用をよりよく捉える、細粒度のマルチトラックモデリングを提案する。・これらの手法を階層的な楽曲生成フレームワークに統合する。

解説:
要点:
本研究の新規性は、スケッチ計画、マルチトラック化、そしてそれらを統合した枠組みにある。

論文全体での役割:
この節のまとめとして、論文の貢献点を箇条書きで整理する。

具体例・直感:
まず曲の設計図を作り、その後に各パートを細かく作る流れを、全体の生成パイプラインに組み込んだということ。

^sec01-30

### 第31文
sentence_id: sec01-31

> Experiments show that SketchSong consistently improves over our baseline on both objective metrics and human listening tests, while ablations further indicate that sketch planning benefits structure-related qualities and multi-track modeling benefits arrangement richness and production quality.

日本語訳:
実験では、SketchSong は客観指標と人手によるリスニングテストの両方でベースラインを一貫して上回り、さらにアブレーションにより、スケッチ計画は構造関連の品質に、マルチトラックモデリングはアレンジの豊かさと制作品質にそれぞれ有効であることが示された。

解説:
要点:
総合実験とアブレーションの両方から、提案法の有効性と各要素の役割分担が確認された。

論文全体での役割:
節末の総括として、主要結果と補助的検証を再度強調する。

具体例・直感:
全体として良いだけでなく、どの部品が何を改善したかまで切り分けて確かめた、という意味。

^sec01-31

### 第32文
sentence_id: sec01-32

> We introduce song-level sketch planning for song generation by inserting compact discrete sketch tokens before audio generation, enabling a coarse-to-fine process that provides explicit guidance for arrangement development.

日本語訳:
私たちは、音声生成の前に圧縮された離散的なスケッチトークンを挿入することで、歌生成のための楽曲レベルのスケッチ計画を導入し、編曲の発展に明示的な指針を与える粗密統合的な生成過程を可能にする。

解説:
要点:
離散スケッチトークンを先に作ることで、曲全体の設計図を与えながら段階的に生成する方法を提案している。

論文全体での役割:
第1の貢献として、全体構成を先に決める新しい生成方式を示す。

具体例・直感:
先に「サビはここ、静かな部分はここ」という簡単な設計図を作ってから、細部の音を埋めていくイメージである。

^sec01-32

### 第33文
sentence_id: sec01-33

> We propose fine-grained multi-track modeling with four explicit tracks–vocals, bass, drums, and other instruments–to better capture the roles and interactions of different musical parts.

日本語訳:
私たちは、ボーカル、ベース、ドラム、その他の楽器という4つの明示的なトラックを用いた、きめ細かな多トラックモデリングを提案し、さまざまな音楽パートの役割と相互作用をよりよく捉える。

解説:
要点:
楽曲を4トラックに分けて扱うことで、各パートの役割関係をより正確に学習する。

論文全体での役割:
第2の貢献として、編曲の内部構造を細かく表現する設計を提示する。

具体例・直感:
歌、低音、リズム、その他を別々に扱うことで、どの楽器が主役でどこを支えているかを学びやすくする、という考え方である。

^sec01-33

### 第34文
sentence_id: sec01-34

> We integrate these approaches into a hierarchical song generation framework.

日本語訳:
私たちは、これらの手法を階層的な歌生成フレームワークに統合する。

解説:
要点:
提案した2つの手法を一つの階層的枠組みにまとめる。

論文全体での役割:
個別の工夫を統合した全体アーキテクチャを示す。

具体例・直感:
まず大まかな曲の骨組みを作り、その後に各トラックの細部を埋める、という二段階の流れにまとめている。

^sec01-34

### 第35文
sentence_id: sec01-35

> Experiments show that SketchSong consistently improves over our baseline on both objective metrics and human listening tests, while ablations further indicate that sketch planning benefits structure-related qualities and multi-track modeling benefits arrangement richness and production quality.

日本語訳:
実験により、SketchSong はベースラインを一貫して上回り、客観指標と人手による試聴評価の両方で優れていることが示された。また、アブレーション結果から、スケッチ計画は構成に関わる品質に有効であり、多トラックモデリングは編曲の豊かさと制作品質に有効であることも示された。

解説:
要点:
提案法は性能向上を確認でき、さらに各構成要素が異なる品質向上に効いている。

論文全体での役割:
主張の有効性を実験で裏づける、結果要約の文である。

具体例・直感:
全体として曲の出来が良くなり、特に曲構成はスケッチ計画で、音の厚みや完成度は多トラック化で改善する、という役割分担が見えている。

^sec01-35

## 全体の流れ

- arXiv公式HTMLの構造化本文でPDF抽出順を照合・補正済み。
