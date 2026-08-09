---
paper_id: paper-2026-sketchsong
section_id: experiments
section_order: 4
title: Experiments
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 84
created: 2026-08-08
updated: 2026-08-08
---

# Experiments

## 精読

### Experimental Setup

#### 第1文
sentence_id: sec04-experimental-setup-01

> Dataset. We train SketchSong on a corpus of 1 million songs (approximately 54k hours).

日本語訳:
データセット. 私たちは、約54,000時間に相当する100万曲のコーパスで SketchSong を学習する。

解説:
要点:
大規模な音楽コーパスで学習していることを示している。

論文全体での役割:
Experimental Setup の冒頭で、学習データの規模を明示する。

具体例・直感:
曲数も時間数も大きく、モデルが多様な音楽パターンを学べる前提になっている。

^sec04-experimental-setup-01

#### 第2文
sentence_id: sec04-experimental-setup-02

> Following the automated SongPrep preprocessing pipeline (Tan et al., 2025 ), we construct structured lyrics, section-level structure annotations, and separated tracks for each song.

日本語訳:
Tan et al. (2025) の自動 SongPrep 前処理パイプラインに従い、各楽曲について構造化された歌詞、セクションレベルの構造注釈、分離トラックを構築する。

解説:
要点:
SongPrep を使って、学習に必要な複数種類の注釈を自動生成している。

論文全体での役割:
データ前処理の方法を説明し、後続の実験条件を定義する。

具体例・直感:
単なる音源だけでなく、歌詞や曲構成のラベルも揃えることで、学習信号を豊かにしている。

^sec04-experimental-setup-02

#### 第3文
sentence_id: sec04-experimental-setup-03

> Specifically, we use Demucs (Rouard et al., 2023 ) to decompose each song into four tracks, i.e., vocals, bass, drums, and other instruments.

日本語訳:
具体的には、Demucs (Rouard et al., 2023) を用いて各楽曲をボーカル、ベース、ドラム、その他の楽器の4トラックに分解する。

解説:
要点:
楽曲を4つのステムに分離して利用している。

論文全体での役割:
音源分離の具体的な手法を示す。

具体例・直感:
ボーカルだけ、リズムだけのように役割ごとに音を分けると、各要素を個別に扱いやすくなる。

^sec04-experimental-setup-03

#### 第4文
sentence_id: sec04-experimental-setup-04

> For music structure annotation, we adopt an All-In-One model enhanced with Dual-Path RNN (DPRNN) blocks (Kim and Nam, 2023 ) to predict section boundaries, section labels, and their timestamps.

日本語訳:
音楽構造の注釈については、Dual-Path RNN (DPRNN) ブロックを強化した All-In-One モデル (Kim and Nam, 2023) を採用し、セクション境界、セクションラベル、およびそれらのタイムスタンプを予測する。

解説:
要点:
構造解析用モデルで、曲の区切りやラベルとその時刻を推定している。

論文全体での役割:
構造注釈の生成方法を説明する。

具体例・直感:
曲のどこがサビか、どこで区切れるかをモデルに当てさせて、後段の構造理解に使う。

^sec04-experimental-setup-04

#### 第5文
sentence_id: sec04-experimental-setup-05

> For lyric transcription, we directly use the SongPrep-provided recognition pipeline, which combines WER-FIX-based lyric refinement, a Zipformer ASR model (Yao et al., 2023 ) with a dual-head ASR framework.

日本語訳:
歌詞転写については、SongPrep が提供する認識パイプラインをそのまま使用し、WER-FIX に基づく歌詞の補正、Zipformer ASR モデル (Yao et al., 2023)、および dual-head ASR フレームワークを組み合わせている。

解説:
要点:
歌詞認識は既存の高精度パイプラインをそのまま利用している。

論文全体での役割:
歌詞テキスト生成の手法を説明する。

具体例・直感:
ASR の生出力をそのまま使うのではなく、補正や複数ヘッドの仕組みで誤認識を減らしている。

^sec04-experimental-setup-05

#### 第6文
sentence_id: sec04-experimental-setup-06

> We further apply a wav2vec 2.0-based word alignment module (Baevski et al., 2020 ) to calibrate structural outputs and correct timestamp mismatches.

日本語訳:
さらに、wav2vec 2.0 ベースの単語アライメントモジュール (Baevski et al., 2020) を適用して、構造出力を較正し、タイムスタンプのずれを補正する。

解説:
要点:
単語アライメントで構造ラベルと時刻情報のずれを直している。

論文全体での役割:
出力の整合性を高める後処理・補正手順を示す。

具体例・直感:
歌詞やセクションの境界が少し前後にずれることがあるので、音声に合わせて位置を調整する。

^sec04-experimental-setup-06

#### 第7文
sentence_id: sec04-experimental-setup-07

> In addition, we generate a open-vocabulary text description for each song using Qwen2.5-Omni (Xu et al., 2025a ).

日本語訳:
加えて、Qwen2.5-Omni (Xu et al., 2025a) を用いて、各楽曲に対するオープンボキャブラリのテキスト記述を生成する。

解説:
要点:
楽曲ごとに自由記述のテキスト説明も作っている。

論文全体での役割:
マルチモーダルな補助情報を追加する工程を述べる。

具体例・直感:
ジャンルや雰囲気、楽器感などを自然文で表すことで、曲の意味表現を豊かにしている。

^sec04-experimental-setup-07

#### 第8文
sentence_id: sec04-experimental-setup-08

> Implementation Details. Our implementation follows the two-stage autoregressive framework of LeVo (Lei et al., 2025 ), while introducing song-level sketch planning in the first stage and four-track refinement in the second stage.

日本語訳:
実装詳細. 私たちの実装は LeVo (Lei et al., 2025) の2段階自己回帰フレームワークに従いつつ、第1段階に曲レベルのスケッチ計画を導入し、第2段階で4トラックの精緻化を行う。

解説:
要点:
LeVo をベースに、1段階目で全体計画、2段階目でマルチトラックの細部調整を行う設計にしている。

論文全体での役割:
モデル実装の中核的な構成を説明する。

具体例・直感:
まず曲全体の骨組みを決めてから、各トラックの細部を埋めることで、全体整合性と表現力を両立している。

^sec04-experimental-setup-08

#### 第9文
sentence_id: sec04-experimental-setup-09

> We train both language models from scratch.

日本語訳:
両方の言語モデルをスクラッチから学習する。

解説:
要点:
事前学習済みモデルを流用せず、両方ともゼロから訓練する方針を示している。

論文全体での役割:
実験設定の冒頭として、学習条件の前提を定義する。

具体例・直感:
既存モデルの再利用ではなく、最初から自分たちのデータと目的に合わせて学習する、という意味です。

^sec04-experimental-setup-09

#### 第10文
sentence_id: sec04-experimental-setup-10

> For sketch token construction, we extract MuQ-MuLan audio features from non-overlapping 5-second windows, and train an RVQ codebook over these features.

日本語訳:
スケッチトークンの構築では、重なりのない5秒窓ごとにMuQ-MuLanの音声特徴を抽出し、それらの特徴に対してRVQコードブックを学習する。

解説:
要点:
音声を5秒単位で分割して特徴化し、その上でRVQによる離散化を行う。

論文全体での役割:
スケッチトークン生成パイプラインの具体的な手順を説明する。

具体例・直感:
曲全体を少しずつ切って特徴を取り、そこから代表的なコードに置き換えてトークン列を作るイメージです。

^sec04-experimental-setup-10

#### 第11文
sentence_id: sec04-experimental-setup-11

> The RVQ adopts four quantizers ( i.e., $L=4$ ), a codebook size of 4096, and an embedding dimension of 512.

日本語訳:
RVQは4個の量子化器、すなわち $L=4$ を採用し、コードブックサイズは4096、埋め込み次元は512である。

解説:
要点:
RVQの容量と表現力を決める主要ハイパーパラメータを示している。

論文全体での役割:
RVQ構成の定義として、モデル規模を明示する。

具体例・直感:
4段階で順に誤差を量子化し、各段で4096通りの候補から512次元表現を扱う設定です。

^sec04-experimental-setup-11

#### 第12文
sentence_id: sec04-experimental-setup-12

> Its encoder and decoder both contain four ResMLP layers (Touvron et al., 2022 ) with a hidden dimension of 2048.

日本語訳:
エンコーダとデコーダはどちらも、隠れ次元2048の4層のResMLP層（Touvron et al., 2022）を含む。

解説:
要点:
RVQの入出力変換には、同じ深さと幅のResMLPが使われている。

論文全体での役割:
RVQのネットワーク構造を説明する。

具体例・直感:
エンコーダとデコーダを対称的なMLPで作り、十分な表現力を持たせているということです。

^sec04-experimental-setup-12

#### 第13文
sentence_id: sec04-experimental-setup-13

> We train the RVQ for 50 epochs with batch size 512 and learning rate $3\times 10^{-4}$, using cosine reconstruction loss together with commitment loss.

日本語訳:
RVQは、コサイン再構成損失とコミットメント損失を併用し、バッチサイズ512、学習率 $3\times 10^{-4}$ で50エポック学習する。

解説:
要点:
RVQの学習条件と損失関数の組み合わせを具体化している。

論文全体での役割:
RVQの最適化設定を与える。

具体例・直感:
出力を元特徴に近づけるだけでなく、量子化結果にしっかり寄せるようにも学習している、という理解です。

^sec04-experimental-setup-13

#### 第14文
sentence_id: sec04-experimental-setup-14

> The learned code indices are then used as song-level sketch tokens.

日本語訳:
その後、学習されたコードインデックスを曲レベルのスケッチトークンとして用いる。

解説:
要点:
RVQの離散コードが、そのまま曲を表すトークンになる。

論文全体での役割:
特徴抽出から言語モデル入力への橋渡しを説明する。

具体例・直感:
各5秒区間が番号付きの記号列に変換され、それを曲全体の表現として使うイメージです。

^sec04-experimental-setup-14

#### 第15文
sentence_id: sec04-experimental-setup-15

> The two language models are both trained on 64 NVIDIA A100 GPUs with batch size 2 per GPU.

日本語訳:
2つの言語モデルはいずれも、GPUあたりバッチサイズ2で、64台のNVIDIA A100 GPU上で学習する。

解説:
要点:
大規模分散学習の実行環境とミニバッチ設定を示している。

論文全体での役割:
言語モデル学習の計算資源条件を明示する。

具体例・直感:
かなり大きなGPUクラスタで、各GPUには少数のサンプルだけを載せて並列に学習している状況です。

^sec04-experimental-setup-15

#### 第16文
sentence_id: sec04-experimental-setup-16

> For the first-stage language model, both Phase 1 and Phase 2 are trained for 100k steps.

日本語訳:
第1段階の言語モデルについては、Phase 1とPhase 2の両方を10万ステップずつ学習する。

解説:
要点:
第1段階LMの各学習フェーズの反復回数を指定している。

論文全体での役割:
段階的学習スケジュールの詳細を与える。

具体例・直感:
学習を2段階に分け、どちらの段階も同じく十分長く回して性能を作り込む設定です。

^sec04-experimental-setup-16

#### 第17文
sentence_id: sec04-experimental-setup-17

> The second-stage language model is trained for 50k steps.

日本語訳:
第2段階の言語モデルは50kステップ学習する。

解説:
要点:
第2段階モデルの学習回数を示している。

論文全体での役割:
Experimental Setupの学習条件を具体化する文。

具体例・直感:
この段階では、モデルを十分なステップ数だけ追加学習させて性能を詰める。

^sec04-experimental-setup-17

#### 第18文
sentence_id: sec04-experimental-setup-18

> All stages use 4k warmup steps.

日本語訳:
すべての段階で4kステップのウォームアップを用いる。

解説:
要点:
学習の初期安定化のため、全段階で同じウォームアップを設定している。

論文全体での役割:
各段階に共通する最適化設定を述べる文。

具体例・直感:
最初から大きな学習率を当てず、少しずつ上げて学習を安定させる。

^sec04-experimental-setup-18

#### 第19文
sentence_id: sec04-experimental-setup-19

> The embedding layers for conditioning inputs, sketch tokens, and mixed-audio or four-track tokens are all trainable.

日本語訳:
条件入力、スケッチトークン、そして混合オーディオまたは4トラックのトークンの埋め込み層は、すべて学習可能である。

解説:
要点:
入力表現に関わる埋め込みは更新対象にしている。

論文全体での役割:
モデルのどの部分を学習するかを明示する文。

具体例・直感:
条件やトークンの意味づけ自体を、データに合わせて調整できるようにしている。

^sec04-experimental-setup-19

#### 第20文
sentence_id: sec04-experimental-setup-20

> Components not directly related to our two main contributions, including the codec-based waveform decoder pipeline, are kept fixed from the open-source checkpoint of LeVo.

日本語訳:
codecベースの波形デコーダ・パイプラインを含む、私たちの2つの主要な貢献に直接関係しないコンポーネントは、LeVoのオープンソースチェックポイントから固定したままにしている。

解説:
要点:
新規貢献部分以外は凍結し、既存のLeVo実装をそのまま使っている。

論文全体での役割:
提案手法の影響を切り分けるための制御条件を説明する文。

具体例・直感:
土台の再生・復号部分までいじると効果の原因が曖昧になるので、そこは変更しない。

^sec04-experimental-setup-20

#### 第21文
sentence_id: sec04-experimental-setup-21

> Unless otherwise stated, other settings follow LeVo, and more detailed configurations are provided in the supplementary material.

日本語訳:
特に断りのない限り、他の設定はLeVoに従っており、より詳細な設定は補足資料に示している。

解説:
要点:
未記載の実験設定は既存手法に合わせ、詳細は補足に回している。

論文全体での役割:
再現性と記述量のバランスを取る補足文。

具体例・直感:
本文では差分だけを示し、共通部分は元手法に委ねることで読みやすくしている。

^sec04-experimental-setup-21

#### 第22文
sentence_id: sec04-experimental-setup-22

> Evaluation. We evaluate SketchSong with both objective and subjective metrics.

日本語訳:
評価. 私たちはSketchSongを客観指標と主観指標の両方で評価する。

解説:
要点:
評価は自動指標と人手評価の両面で行う。

論文全体での役割:
評価節への導入文。

具体例・直感:
数値だけでは音の自然さや好ましさを取りこぼすので、両方を見る。

^sec04-experimental-setup-22

#### 第23文
sentence_id: sec04-experimental-setup-23

> For objective evaluation, we report Fréchet Audio Distance (FAD) (Kilgour et al., 2018 ) and Phoneme Error Rate (PER).

日本語訳:
客観評価では、Fréchet Audio Distance（FAD）（Kilgour et al., 2018）とPhoneme Error Rate（PER）を報告する。

解説:
要点:
客観評価の主要指標としてFADとPERを採用している。

論文全体での役割:
評価指標を定義する文。

具体例・直感:
FADは生成音の分布が実音に近いかを見て、PERは発話内容がどれだけ正しく伝わるかを見る。

^sec04-experimental-setup-23

#### 第24文
sentence_id: sec04-experimental-setup-24

> To compute PER, we first extract the vocal track with Demucs (Rouard et al., 2023 ) and then transcribe it using Whisper-large-v2 (Radford et al., 2023 ).

日本語訳:
PERを計算するために、まず`Demucs`（Rouard et al., 2023）でボーカルトラックを抽出し、その後`Whisper-large-v2`（Radford et al., 2023）で文字起こしする。

解説:
要点:
PER算出の前処理として、歌声分離と音声認識を順に行っている。

論文全体での役割:
PER算出手順を具体化する文。

具体例・直感:
伴奏があるままだと認識しづらいので、先に歌声だけを取り出してからASRにかける。

^sec04-experimental-setup-24

#### 第25文
sentence_id: sec04-experimental-setup-25

> We also measure the similarity between the generated song and the input text description (denoted as “MuQ-T”) based on pretrained MuQ-MuLan representations (Huang et al., 2022 ).

日本語訳:
また、生成された曲と入力テキスト記述との類似度を、事前学習済みの MuQ-MuLan 表現（Huang et al., 2022）に基づいて測定する。

解説:
要点:
生成結果がテキスト条件にどれだけ合っているかを、MuQ-T という指標で評価する。

論文全体での役割:
実験設定の一部として、条件整合性を測る客観指標を定義している。

具体例・直感:
歌詞や説明文に「悲しいバラード」とあれば、実際の曲がその雰囲気に近いかを埋め込み表現の近さで確かめる、という発想。

^sec04-experimental-setup-25

#### 第26文
sentence_id: sec04-experimental-setup-26

> For aesthetic evaluation, we report: 1) Audiobox-Aesthetic (Tjandra et al., 2025 ), including content enjoyment (CE), content usefulness (CU), production complexity (PC), and production quality (PQ); and 2) SongEval (Yao et al., 2025a ), including coherence, musicality, memorability, clarity, and naturalness.

日本語訳:
美的評価としては、1) Audiobox-Aesthetic（Tjandra et al., 2025）を報告し、これには content enjoyment（CE）、content usefulness（CU）、production complexity（PC）、production quality（PQ）が含まれる。2) SongEval（Yao et al., 2025a）を報告し、これには coherence、musicality、memorability、clarity、naturalness が含まれる。

解説:
要点:
音楽の良さを、美的な観点から複数のサブ指標で評価する。

論文全体での役割:
評価指標の具体的な内訳を示し、主観的な品質評価の枠組みを明確にしている。

具体例・直感:
「聴いて楽しいか」だけでなく、「内容に価値があるか」「自然に聴こえるか」「覚えやすいか」など、複数の観点を分けて採点する。

^sec04-experimental-setup-26

#### 第27文
sentence_id: sec04-experimental-setup-27

> For these objective metrics, we randomly sample 100 Chinese songs and 100 English songs from the validation set to provide conditioning inputs for generating songs.

日本語訳:
これらの客観指標については、検証セットから中国語の曲 100 曲と英語の曲 100 曲をランダムに抽出し、曲生成の条件入力として用いる。

解説:
要点:
客観評価では、検証セットからサンプルを取り出して生成条件に使う。

論文全体での役割:
客観評価のデータ選択方法を説明している。

具体例・直感:
評価用の入力を固定せず、検証データから代表的な中英のサンプルを選んで、その条件で各手法を比べる。

^sec04-experimental-setup-27

#### 第28文
sentence_id: sec04-experimental-setup-28

> For subjective evaluation, we conduct a mean opinion score (MOS) listening test.

日本語訳:
主観評価として、平均意見評価（MOS）のリスニングテストを実施する。

解説:
要点:
人手による評価は MOS 形式で行う。

論文全体での役割:
主観評価の方法を一文で提示している。

具体例・直感:
実際に聴いた人が点数を付け、その平均で曲の印象を測る標準的なやり方。

^sec04-experimental-setup-28

#### 第29文
sentence_id: sec04-experimental-setup-29

> Each listener is randomly assigned 10 test cases, and samples from different methods for the same case share identical conditioning inputs.

日本語訳:
各リスナーには無作為に 10 件のテストケースを割り当て、同一ケースに対する異なる手法のサンプルは、同じ条件入力を共有する。

解説:
要点:
比較の公平性を保つため、同じ条件で複数手法を評価し、各参加者に担当ケースを割り当てる。

論文全体での役割:
主観評価の実施手順と公平な比較条件を説明している。

具体例・直感:
「同じお題」で作った曲同士を比べないと不公平なので、どの手法も同じ入力から生成させて評価する。

^sec04-experimental-setup-29

#### 第30文
sentence_id: sec04-experimental-setup-30

> We invite 5 music experts and 10 amateur listeners to rate generated songs on a 1–5 scale over five dimensions, i.e., overall quality (OVL, focusing on musicality and naturalness), song structure clarity (SSC), arrangement development (AD), instrumental richness (IR), and vocal quality (VQ).

日本語訳:
5 人の音楽専門家と 10 人の非専門のリスナーを招き、生成曲を 1〜5 の尺度で、全体品質（OVL、音楽性と自然さを重視）、曲構造の明瞭さ（SSC）、編曲の発展性（AD）、器楽の豊かさ（IR）、ボーカル品質（VQ）の 5 つの観点から評価してもらう。

解説:
要点:
主観評価は、専門家と一般リスナーの両方に、5 つの観点で 1〜5 点評価させる。

論文全体での役割:
主観評価の参加者構成と評価軸を具体化している。

具体例・直感:
曲全体の印象だけでなく、構成が分かりやすいか、編曲に変化があるか、伴奏が豊かか、歌声が良いかを分けて見る。

^sec04-experimental-setup-30

#### 第31文
sentence_id: sec04-experimental-setup-31

> Comparison Systems. Our primary baseline is LeVo (Lei et al., 2025 ).

日本語訳:
比較システムとして、我々の主要なベースラインは LeVo（Lei et al., 2025）である。

解説:
要点:
比較対象の中心は LeVo である。

論文全体での役割:
ベースライン設定を宣言している。

具体例・直感:
提案手法がどれだけ良いかを見るための、まず第一の比較相手を明示している。

^sec04-experimental-setup-31

#### 第32文
sentence_id: sec04-experimental-setup-32

> Since the original LeVo training data are not publicly available, and LeVo also includes an additional DPO-based post-training stage that is not used in the current SketchSong system, we re-train a LeVo baseline on our own dataset under the same setup for fair comparison.

日本語訳:
元の LeVo の学習データは公開されておらず、さらに LeVo には現在の SketchSong システムでは使っていない DPO に基づく追加の事後学習段階も含まれているため、公平な比較のために、我々は自前のデータセット上で同じ設定のもと LeVo ベースラインを再学習した。

解説:
要点:
LeVo をそのまま使えないので、同じ条件で再学習した版を比較に用いる。

論文全体での役割:
ベースライン比較の公平性を担保するための調整を説明している。

具体例・直感:
元論文のデータや追加学習をそのまま持ち込むと条件が違うので、こちらの環境に合わせて LeVo を再訓練して比べる。

^sec04-experimental-setup-32

#### 第33文
sentence_id: sec04-experimental-setup-33

> We also include the performance of the released LeVo checkpoint in the experimental results.

日本語訳:
実験結果には、公開済みの LeVo チェックポイントの性能も含める。

解説:
要点:
比較対象として、公開済みの LeVo そのものの性能も結果に載せる。

論文全体での役割:
Experimental Setup での評価対象の明示

具体例・直感:
まず既存モデルの素の実力を入れておくことで、後の比較が公平になる。

^sec04-experimental-setup-33

#### 第34文
sentence_id: sec04-experimental-setup-34

> Beyond LeVo, we compare with several open-source song generation systems, including YuE (Yuan et al., 2025 ), DiffRhythm 2 (Jiang et al., 2025 ), and ACE-Step 1.5 (Gong et al., 2026 ).

日本語訳:
LeVo に加えて、YuE（Yuan et al., 2025）、DiffRhythm 2（Jiang et al., 2025）、ACE-Step 1.5（Gong et al., 2026）を含む、いくつかのオープンソースの楽曲生成システムとも比較する。

解説:
要点:
評価では LeVo 以外にも複数の公開システムを比較対象にする。

論文全体での役割:
Experimental Setup の比較ベースラインの列挙

具体例・直感:
一つのモデルだけでなく、代表的な公開手法群と比べて強さを確かめる。

^sec04-experimental-setup-34

#### 第35文
sentence_id: sec04-experimental-setup-35

> For these open-source baselines, we use their released checkpoints and default configurations.

日本語訳:
これらのオープンソースのベースラインについては、公開されているチェックポイントとデフォルト設定を用いる。

解説:
要点:
公開ベースラインは、提供された重みと標準設定のまま評価する。

論文全体での役割:
Experimental Setup の評価条件の統一

具体例・直感:
各手法を特別に調整せず、配布時点の状態で比べることで条件を揃える。

^sec04-experimental-setup-35

### Objective Results

#### 第1文
sentence_id: sec04-objective-results-01

> Main Results. Table 1 jointly reports results against open-source comparison systems and our internal ablations.

日本語訳:
主な結果. 表 1 では、オープンソースの比較システムと、内部のアブレーションをまとめて報告する。

解説:
要点:
Table 1 は外部ベースラインと内部検証の両方を一括で示す。

論文全体での役割:
Objective Results の導入文

具体例・直感:
どの比較が外部との性能差で、どれが設計検証かを一枚の表で見せる。

^sec04-objective-results-01

#### 第2文
sentence_id: sec04-objective-results-02

> Compared to LeVo trained under our setup, SketchSong improves on most metrics, reducing FAD from 3.73 to 3.06 and PER from 32.3 to 27.8, while improving MuQ-T from 0.29 to 0.32.

日本語訳:
私たちの設定で学習した LeVo と比べると、SketchSong はほとんどの指標で改善し、FAD を 3.73 から 3.06 に、PER を 32.3 から 27.8 に下げ、MuQ-T を 0.29 から 0.32 に向上させている。

解説:
要点:
SketchSong は LeVo より多くの客観指標で良い結果を出し、特に FAD と PER を改善している。

論文全体での役割:
Objective Results の主要な性能差の要約

具体例・直感:
生成音の品質や歌詞の誤りが減り、音楽的な整合性も少し良くなった、という読み方になる。

^sec04-objective-results-02

#### 第3文
sentence_id: sec04-objective-results-03

> It also achieves the best aesthetic scores on CE and PC, and the second-best scores on CU and PQ, among all compared methods.

日本語訳:
また、すべての比較手法の中で、CE と PC では最高の美的スコアを達成し、CU と PQ では 2 位のスコアを達成している。

解説:
要点:
美的評価でも上位で、とくに CE と PC は最良、CU と PQ もほぼ最上位である。

論文全体での役割:
Objective Results の質的評価の強調

具体例・直感:
単に数値誤差が小さいだけでなく、聴感上の印象でも強いことを示している。

^sec04-objective-results-03

#### 第4文
sentence_id: sec04-objective-results-04

> Notably, all open-source comparison systems (except YuE) in Table 1 are evaluated with their released post-trained checkpoints, whereas the current SketchSong does not use additional post-training such as dedicated lyric alignment, text-prompt alignment, or reward-based aesthetic optimization.

日本語訳:
注目すべきことに、表 1 のオープンソース比較システムのうち YuE を除くすべては、公開済みの post-trained チェックポイントで評価している。一方、現在の SketchSong は、専用の lyric alignment、text-prompt alignment、reward ベースの美的最適化のような追加の post-training を使っていない。

解説:
要点:
多くの比較手法は追加学習済みだが、SketchSong はそのような後段の最適化なしで評価されている。

論文全体での役割:
Objective Results の比較条件に関する注意書き

具体例・直感:
相手は仕上げ済み、こちらは仕上げなしに近いので、同条件でも SketchSong の結果はかなり強いと言いたい。

^sec04-objective-results-04

#### 第5文
sentence_id: sec04-objective-results-05

> As a result, while still lagging behind some released systems on PER and several SongEval dimensions, SketchSong is already competitive on FAD and several aesthetic metrics, demonstrating the effectiveness of our design.

日本語訳:
その結果、PER やいくつかの SongEval 次元では公開済みシステムの一部にまだ及ばないものの、SketchSong はすでに FAD といくつかの美的指標で競争力があり、私たちの設計の有効性を示している。

解説:
要点:
未改善の指標は残るが、主要な品質・美的指標では十分競争力があり、設計の妥当性が示された。

論文全体での役割:
Objective Results の結論

具体例・直感:
すべてで一番ではないが、狙った方向の性能はしっかり出ており、設計としては成功している、という締めくくり。

^sec04-objective-results-05

#### 第6文
sentence_id: sec04-objective-results-06

> More comparisons are included in the supplementary.

日本語訳:
より多くの比較結果は補足資料に含めている。

解説:
要点:
本文に載せきれない追加比較は補足資料で示す、という案内である。

論文全体での役割:
Objective Resultsの補足情報への誘導として、本文の結果を支える追加証拠の所在を示す。

具体例・直感:
細かい比較は本文を圧迫するので、必要な読者だけが補足資料で確認できるようにしている。

^sec04-objective-results-06

#### 第7文
sentence_id: sec04-objective-results-07

> Ablation Study. The ablation rows further show that the two proposed components contribute in different ways.

日本語訳:
アブレーション研究。アブレーションの各行は、提案した二つの構成要素が異なる形で寄与していることをさらに示している。

解説:
要点:
二つの提案要素は同じ効き方ではなく、それぞれ別の役割で性能向上に効いている。

論文全体での役割:
アブレーション結果の読み方を示し、以降の各変種の解釈枠組みを与える。

具体例・直感:
部品Aは全体構成を良くし、部品Bは細部の品質を良くする、というように役割分担がある。

^sec04-objective-results-07

#### 第8文
sentence_id: sec04-objective-results-08

> Adding sketch planning on top of LeVo leads to the largest gains on FAD, CE, CU, musicality, and memorability, which is consistent with our motivation that song-level sketch planning mainly improves long-range arrangement development, thus generating songs with clearer progression and stronger overall musicality and memorability.

日本語訳:
LeVo の上にスケッチ計画を追加すると、FAD、CE、CU、musicality、memorability で最も大きな改善が得られ、これは、曲全体レベルのスケッチ計画が主に長距離の編曲展開を改善し、その結果として、より明確な進行と、より強い全体的な musicality と memorability を持つ曲を生成する、という私たちの動機と一致している。

解説:
要点:
スケッチ計画は長いスパンでの構成を改善し、その効果が複数の指標で最も大きく現れている。

論文全体での役割:
Objective Resultsの中心的な解釈で、提案したスケッチ計画の有効性を指標ベースで裏づける。

具体例・直感:
先に曲の大まかな設計図を作ると、途中で迷わず、サビや展開が通った曲になりやすい、というイメージである。

^sec04-objective-results-08

#### 第9文
sentence_id: sec04-objective-results-09

> By contrast, introducing fine-grained multi-track modeling on top of LeVo’s dual-track paradigm most clearly improves production complexity and production quality, matching our expectation that finer part decomposition mainly benefits arrangement richness and production realism.

日本語訳:
対照的に、LeVo の二重トラック・パラダイムの上にきめ細かなマルチトラック・モデリングを導入すると、production complexity と production quality が最も明確に改善される。これは、より細かい部分分解が主に編曲の豊かさと制作のリアリズムに役立つ、という私たちの予想と一致している。

解説:
要点:
細粒度のマルチトラック化は、曲の制作面や編曲の豊かさを改善する方向に効いている。

論文全体での役割:
Objective Resultsの対比説明として、スケッチ計画とは別の提案要素の効きを示す。

具体例・直感:
楽器やパートを細かく分けて扱うと、音の重なりや質感を丁寧に作り込めるので、より本格的な仕上がりになる。

^sec04-objective-results-09

#### 第10文
sentence_id: sec04-objective-results-10

> When combined, the full SketchSong model achieves the best overall trade-off across these two dimensions.

日本語訳:
両者を組み合わせると、完全版の SketchSong がこの二つの観点の間で最も良い全体的なバランスを達成する。

解説:
要点:
二つの要素を併用すると、構成面と制作面の両方をうまく両立できる。

論文全体での役割:
アブレーションの総括として、完全版モデルの優位性をまとめる。

具体例・直感:
片方だけだと強みが偏るが、両方入れると曲の流れと音作りを同時に改善できる。

^sec04-objective-results-10

#### 第11文
sentence_id: sec04-objective-results-11

> At the same time, the “+ Multi-track modeling” variant alone does not improve FAD and only yields limited gain on PER.

日本語訳:
同時に、「+ Multi-track modeling」だけの変種は FAD を改善せず、PER もわずかにしか向上しない。

解説:
要点:
マルチトラック化単独では、少なくともこの指標群では効果が限定的である。

論文全体での役割:
各構成要素の限界を示し、単独導入だけでは十分でないことを明らかにする。

具体例・直感:
細かく分けるだけでは全体の構成が良くならず、改善幅が小さく見えることがある。

^sec04-objective-results-11

#### 第12文
sentence_id: sec04-objective-results-12

> We attribute this to two reasons.

日本語訳:
私たちはこれを二つの理由に帰する。

解説:
要点:
次に、その結果が起きた理由を二点に分けて説明する。

論文全体での役割:
結果の解釈から原因説明へつなぐ導入文である。

具体例・直感:
現象の背景を整理して、なぜその指標が伸びたのかを順番に説明する前置きである。

^sec04-objective-results-12

#### 第13文
sentence_id: sec04-objective-results-13

> First, multi-track modeling mainly refines the accompaniment, so its direct effect on vocal transcription accuracy is limited.

日本語訳:
第一に、マルチトラック・モデリングは主として伴奏を洗練するため、ボーカルの書き起こし精度への直接的な効果は限定的である。

解説:
要点:
この手法は伴奏側の改善が中心なので、歌声認識そのものにはあまり効かない。

論文全体での役割:
「PER への改善が小さい」理由の第一説明として、モデリング対象の違いを述べる。

具体例・直感:
伴奏を細かくしても、歌声の文字起こし精度は直接は上がりにくい、ということだ。

^sec04-objective-results-13

#### 第14文
sentence_id: sec04-objective-results-14

> Second, in the current system only the second-stage language model is made four-track-aware, while the generated bass, drums, and other tracks are still decoded by the shared LeVo accompaniment codec and then remixed with a simple $1/3$ amplitude scaling for each stream.

日本語訳:
第二に、現在のシステムでは第2段階の言語モデルだけが4トラック対応になっており、生成されたベース、ドラム、その他のトラックは、なお共有の LeVo 伴奏コーデックでデコードされたあと、各ストリームを単純に $1/3$ で振幅スケーリングして再ミックスされている。

解説:
要点:
第2段階のモデルだけが4トラックを意識しており、最終的な各パートの扱いはまだ共有コーデックと単純な再ミックスに依存している。

論文全体での役割:
Objective Results節で、現行設計の制約を指摘する役割。

具体例・直感:
別々の楽器を作っても、最後に一律で薄めて混ぜるだけだと、各パートのバランス調整が粗くなりやすい。

^sec04-objective-results-14

#### 第15文
sentence_id: sec04-objective-results-15

> This likely leads to less natural mixtures after remixing and can hurt FAD.

日本語訳:
このため、再ミックス後のミックスがあまり自然でなくなり、FAD を悪化させる可能性が高い。

解説:
要点:
単純な再ミックスは音の自然さを損ない、指標上の品質低下につながりうる。

論文全体での役割:
前文の設計上の制約が、なぜ性能に響くかを説明する役割。

具体例・直感:
音量を機械的に揃えて混ぜると、実際の楽曲らしいまとまりが崩れてしまうことがある。

^sec04-objective-results-15

#### 第16文
sentence_id: sec04-objective-results-16

> Training a dedicated multi-track codec and diffusion decoder for separated tracks is a promising direction for improving overall generation quality, which we point to as future work.

日本語訳:
分離されたトラックのために専用のマルチトラック・コーデックと拡散デコーダを学習することは、全体的な生成品質を改善する有望な方向であり、私たちはそれを今後の課題として示している。

解説:
要点:
専用のマルチトラック生成基盤を学習すれば、品質改善が期待できるので、それを future work としている。

論文全体での役割:
Objective Results節の結論として、今後の改善方向を提示する役割。

具体例・直感:
各楽器を最初から分けて扱える仕組みがあれば、最後の仕上がりもより自然にできる可能性がある。

^sec04-objective-results-16

### Subjective Results

#### 第1文
sentence_id: sec04-subjective-results-01

> Table 2 reports the MOS listening test results.

日本語訳:
表2は MOS のリスニングテスト結果を示している。

解説:
要点:
主観評価の結果は表2にまとめられている。

論文全体での役割:
Subjective Results節の導入として、評価表を指し示す役割。

具体例・直感:
まず、どの表を見ればリスナー評価の結果が分かるかを示している。

^sec04-subjective-results-01

#### 第2文
sentence_id: sec04-subjective-results-02

> Compared with LeVo trained under our setup, SketchSong improves the overall quality score from 3.60 to 3.68 and the instrumental richness score from 3.56 to 3.84, indicating that the proposed design yields a clear perceptual benefit in both overall listening experience and arrangement richness.

日本語訳:
私たちの設定で学習した LeVo と比べると、SketchSong は全体品質スコアを 3.60 から 3.68 に、楽器的な豊かさのスコアを 3.56 から 3.84 に改善しており、提案手法が全体的な聴取体験とアレンジの豊かさの両方で明確な知覚的 લાભ益をもたらすことを示している。

解説:
要点:
SketchSong はベースラインより全体品質と楽器の豊かさを向上させ、聴感上の利点がある。

論文全体での役割:
Subjective Results節の中心となる比較結果を述べる役割。

具体例・直感:
聞いたときの印象として、曲全体の出来と編曲の厚みの両方が良くなったと評価されている。

^sec04-subjective-results-02

#### 第3文
sentence_id: sec04-subjective-results-03

> It also remains competitive on song structure clarity, arrangement development, and vocal quality.

日本語訳:
また、曲構造の明瞭さ、アレンジの発展性、ボーカル品質についても競争力を保っている。

解説:
要点:
改善した項目だけでなく、他の主観評価項目でも性能を維持している。

論文全体での役割:
前文の改善が一部の指標に偏っていないことを補足する役割。

具体例・直感:
ある項目だけ良くなって他が悪化するのではなく、全体としてバランスが取れている。

^sec04-subjective-results-03

#### 第4文
sentence_id: sec04-subjective-results-04

> The subjective ablations again reveal complementary effects of the two designs.

日本語訳:
主観的なアブレーションでも、2つの設計が相補的に効いていることが改めて示される。

解説:
要点:
2つの設計要素はそれぞれ別の面で効き、互いに補完し合っている。

論文全体での役割:
アブレーション結果の解釈をまとめる役割。

具体例・直感:
片方だけでは足りないが、両方を組み合わせると評価が伸びるタイプの関係を示している。

^sec04-subjective-results-04

#### 第5文
sentence_id: sec04-subjective-results-05

> Adding sketch planning yields the clearest gains on song structure clarity, arrangement development, and vocal quality, which aligns with the role of sketch planning in clarifying section progression and improving perceived song development.

日本語訳:
スケッチ計画を加えると、曲構造の明瞭さ、アレンジの発展性、ボーカル品質で最も大きな改善が得られ、これはスケッチ計画がセクション進行を明確にし、曲の発展をより強く知覚させる役割と一致している。

解説:
要点:
スケッチ計画は特に構成・発展・ボーカル品質を改善し、その効果は段落進行を整理する役割と整合的である。

論文全体での役割:
Subjective ablation の中で、スケッチ計画の効能を具体的に解釈する役割。

具体例・直感:
先に曲の流れを決めておくと、各セクションのつながりが分かりやすくなり、聞き手にも完成度の高い展開として伝わりやすい。

^sec04-subjective-results-05

#### 第6文
sentence_id: sec04-subjective-results-06

> Adding multi-track modeling most clearly improves instrumental richness, suggesting that explicit bass, drums, and other-instrument modeling helps listeners perceive denser and more structured accompaniment without reducing much vocal quality.

日本語訳:
マルチトラックモデリングを加えると、器楽の豊かさが最も明確に改善する。これは、ベース、ドラム、その他の楽器を明示的にモデリングすることで、聴き手がより密で構造化された伴奏として知覚しやすくなり、しかも歌声の品質は大きく損なわれないことを示唆している。

解説:
要点:
マルチトラック化は、歌声品質をあまり犠牲にせずに伴奏の豊かさを高める。

論文全体での役割:
主観評価の結果をまとめ、手法改善の効果を示す段落。

具体例・直感:
伴奏を1つにまとめて扱うより、ベースやドラムを分けて学習すると、各楽器の役割が分かれ、音が厚く聞こえやすい、という直感です。

^sec04-subjective-results-06

#### 第7文
sentence_id: sec04-subjective-results-07

> The full SketchSong model combines these advantages, achieving the best overall quality and instrumental richness while remaining close to the best sketch-only variant on structure-related metrics.

日本語訳:
SketchSongの完全版モデルはこれらの利点を組み合わせ、全体品質と器楽の豊かさで最良の結果を達成しつつ、構造に関する指標ではスケッチのみの最良変種にかなり近い性能を保っている。

解説:
要点:
完全版SketchSongは総合性能で最良であり、構造面も高水準を維持する。

論文全体での役割:
主観評価の締めくくりとして、最終モデルの総合優位性を述べる。

具体例・直感:
一番音が良いだけでなく、曲の骨格も崩しにくいので、見た目の制約と音質の両立ができている、という意味です。

^sec04-subjective-results-07

### Case Studies on Generated Audio and Sketch Controllability

#### 第1文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-01

> Mel-Spectrogram Visualization. Fig. 3 provides a qualitative case study to further illustrate how SketchSong affects the generated audio.

日本語訳:
メルスペクトログラムの可視化。図3は、SketchSongが生成音にどのように影響するかをさらに示すための定性的なケーススタディを提供する。

解説:
要点:
図3で生成結果の可視化例を示し、モデルの効果を直感的に説明する。

論文全体での役割:
ケーススタディ節の導入文。

具体例・直感:
数値評価だけでなく、スペクトログラムを見て本当に狙った音になっているかを確認する流れです。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-01

#### 第2文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-02

> From the perspective of fine-grained multi-track modeling, the contrast is clear.

日本語訳:
細粒度のマルチトラックモデリングという観点から見ると、その違いは明確である。

解説:
要点:
細かく楽器を分けて扱うかどうかで、結果の差がはっきり現れる。

論文全体での役割:
比較結果への導入として、次に示す違いの見方を提示する。

具体例・直感:
楽器ごとに分けて考えると、何がうまく分離できていて何が混ざっているかが見えやすくなる、ということです。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-02

#### 第3文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-03

> In the LeVo result, the separated bass spectrogram spreads across almost the full frequency range, which is not physically plausible for a bass-dominant track, since bass content should mainly concentrate in low frequencies.

日本語訳:
LeVoの結果では、分離されたベースのスペクトログラムがほぼ全周波数帯に広がっており、ベース主体のトラックとしては物理的にもっともらしくない。ベースの成分は主に低周波に集中すべきだからである。

解説:
要点:
LeVoではベースの分離が不自然で、低域に集中していない。

論文全体での役割:
比較対象の弱点を具体例で示し、提案法の必要性を補強する。

具体例・直感:
ベース音なのに高音域まで広がっているなら、他の楽器の成分まで混ざっていると考えられる、という見方です。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-03

#### 第4文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-04

> This suggests that bass-related content is entangled with other instrumental components and is therefore difficult to separate cleanly, matching the coarse-track motivation illustrated in Fig. 1 (a).

日本語訳:
これは、ベース関連の成分が他の楽器成分と絡み合っており、きれいに分離するのが難しいことを示している。これは、図1(a)で示した粗いトラック化の動機とも一致する。

解説:
要点:
ベースは他楽器と混ざりやすく、粗い分け方では分離が難しい。

論文全体での役割:
先の観察を一般化し、粗いトラック設計の限界を説明する。

具体例・直感:
ベースだけを単独で抜き出そうとしても、ギターやシンセと帯域が重なっていて境界が曖昧になりやすい、ということです。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-04

#### 第5文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-05

> By contrast, in SketchSong the separated bass, drums, and other-instrument tracks are much more clearly organized: the bass is mainly concentrated in low frequencies, while the drums cover a broader frequency range, which is reasonable because drums include both low-frequency kick components and high-frequency percussive content such as hi-hats and cymbals.

日本語訳:
これに対してSketchSongでは、分離されたベース、ドラム、その他の楽器トラックがはるかに明確に整理されている。ベースは主に低周波に集中し、ドラムはより広い周波数帯を覆っている。これは、ドラムに低域のキック成分と、ハイハットやシンバルのような高域の打楽器成分の両方が含まれるため、妥当である。

解説:
要点:
SketchSongでは各楽器の周波数分布がより自然で、役割分担が明確である。

論文全体での役割:
提案法の定性的優位性を示す中心的な比較結果。

具体例・直感:
ベースは低音、ドラムは低音から高音まで広く出るので、見た目の分布が楽器の性質に合っているかで分離の良さを判断している、ということです。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-05

#### 第6文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-06

> This indicates that fine-grained multi-track modeling helps the model generate more explicit and separable instrumental roles, especially for bass and drums.

日本語訳:
これは、細粒度のマルチトラックモデリングが、特にベースとドラムにおいて、より明示的で分離しやすい楽器の役割をモデルに生成させるのに役立つことを示している。

解説:
要点:
細かく分けて学習すると、楽器ごとの役割をはっきり生成できる。

論文全体での役割:
ケーススタディの結論として、提案手法の効果を要約する。

具体例・直感:
楽器を大まかにまとめるのではなく、役割ごとに分けて学習すると、ベースはベースらしく、ドラムはドラムらしく鳴りやすくなる、という直感です。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-06

#### 第7文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-07

> The same case also reveals the effect of song-level sketch planning on arrangement development over time.

日本語訳:
この同じ事例は、曲全体のスケッチ計画が、時間の経過に伴うアレンジの発展にどのような影響を与えるかも示している。

解説:
要点:
曲全体のスケッチ計画が、アレンジの時間的な展開を左右する。

論文全体での役割:
事例分析の説明を補強し、スケッチ計画の効果を読み取らせる導入文。

具体例・直感:
先に曲の設計図を置くと、曲の途中でどこを厚くし、どこを抑えるかが自然に決まりやすい。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-07

#### 第8文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-08

> In the LeVo result, the spectrograms of different instrumental tracks remain relatively flat across the full duration, with little obvious structural change along the time axis.

日本語訳:
LeVo の結果では、異なる楽器トラックのスペクトログラムが曲全体を通して比較的平坦で、時間軸に沿った明確な構造変化がほとんど見られない。

解説:
要点:
LeVo では、曲の区間ごとの構造変化が弱い。

論文全体での役割:
ベースラインの挙動を示す比較対象。

具体例・直感:
最初から最後まで、似たような編成と密度が続いている状態に近い。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-08

#### 第9文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-09

> In other words, the instrumental energy tends to remain spread over the whole song without clear section-dependent variation.

日本語訳:
言い換えれば、楽器のエネルギーは曲全体に広がったままで、セクションごとの差が明確ではない。

解説:
要点:
LeVo はセクション依存の変化を作れていない。

論文全体での役割:
直前文の言い換えで、ベースラインの限界を強調する。

具体例・直感:
イントロやサビで音の置き方を変えず、ずっと同じ密度で鳴っているイメージ。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-09

#### 第10文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-10

> In SketchSong, however, the time-varying structure is much more apparent.

日本語訳:
一方、SketchSong では時間変化する構造がはるかに明瞭である。

解説:
要点:
SketchSong では、区間ごとの構造変化がはっきり現れる。

論文全体での役割:
提案手法の優位性を示す対比の導入。

具体例・直感:
曲の流れに応じて、スペクトログラムに段差や塊が見えるような状態。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-10

#### 第11文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-11

> For example, in the other-instrument track, the intro section (roughly 0:00–0:20) and the chorus sections (around 0:50–1:10) show fuller and richer spectral coverage, reflecting denser instrumentation and stronger emotional buildup; these sections are also accompanied by more active bass and drums.

日本語訳:
たとえば、他の楽器トラックでは、イントロ区間（おおよそ 0:00–0:20）とサビ区間（おおよそ 0:50–1:10）で、より充実した豊かなスペクトル分布が見られ、より密な編成と強い感情の高まりを反映している。これらの区間では、ベースとドラムもより सक्रियに伴っている。

解説:
要点:
イントロとサビでは編成が厚くなり、感情の盛り上がりも強い。

論文全体での役割:
区間ごとの具体例で、スケッチ制御の効果を裏づける。

具体例・直感:
盛り上げたい場所で楽器を増やし、リズム隊も強めて、曲の山を作っている。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-11

#### 第12文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-12

> By contrast, in the verse sections (roughly 0:20–0:50 and 1:10–1:30), the spectral energy is noticeably sparser and mainly concentrated in the mid-to-low range, which is consistent with a softer pad-like accompaniment and the near absence of bass and drums.

日本語訳:
対照的に、ヴァース区間（おおよそ 0:20–0:50 と 1:10–1:30）では、スペクトルエネルギーは明らかに疎で、主に中低域に集中している。これは、より柔らかいパッド風の伴奏と、ベースおよびドラムがほぼ存在しないことと整合的である。

解説:
要点:
ヴァースでは編成が薄く、柔らかい伴奏になっている。

論文全体での役割:
前文のサビとの対比で、区間差を明確にする。

具体例・直感:
歌い手やメロディを目立たせるために、背景を薄くして余白を作っている。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-12

#### 第13文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-13

> This suggests that sketch planning helps the model organize section-level development more purposefully, leading to clearer changes in density, instrumentation, and emotional progression across the song.

日本語訳:
これは、スケッチ計画がモデルにセクションレベルの発展をより意図的に整理させ、曲全体にわたって密度、編成、感情の進行により明確な変化をもたらすことを示唆している。

解説:
要点:
スケッチ計画は、曲のセクション構成を意図的に整理する助けになる。

論文全体での役割:
事例観察から得られる結論。

具体例・直感:
曲の設計図があると、どこで盛り上げ、どこで引くかを計画的に作り分けられる。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-13

#### 第14文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-14

> Sketch Control. To further verify that song-level sketch planning provides user-level controllability, we compare three inference modes while keeping the same text prompt fixed: hip-hop.

日本語訳:
スケッチ制御。ユーザーレベルの制御性をさらに検証するため、同じテキストプロンプトをヒップホップに固定したまま、3 つの推論モードを比較する。

解説:
要点:
テキスト条件を固定し、スケッチ制御の効き方を比較実験で確かめる。

論文全体での役割:
スケッチ制御の評価実験へ移る導入文。

具体例・直感:
言葉の条件を同じにして、スケッチだけを変えれば、その制御効果を切り分けて見られる。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-14

#### 第15文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-15

> In Mode-G, the model predicts its own sketch from the text prompt and then generates songs conditioned on that sketch.

日本語訳:
Mode-Gでは、モデルはテキストプロンプトから自分自身のスケッチを予測し、そのスケッチを条件として曲を生成する。

解説:
要点:
テキストから予測したスケッチを使って、そのまま生成に接続する設定である。

論文全体での役割:
モード定義の説明で、以降の比較実験の基準となる。

具体例・直感:
まず文章をもとにラフな設計図を作り、その設計図に従って最終的な音楽を作る流れだと考えると分かりやすい。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-15

#### 第16文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-16

> In Mode-A, the text prompt remains unchanged, but the sketch is replaced with a fixed sketch extracted from a soulful ballad song.

日本語訳:
Mode-Aでは、テキストプロンプトは変えず、スケッチだけをソウルフルなバラード曲から抽出した固定スケッチに置き換える。

解説:
要点:
テキストは同じまま、スケッチだけを別曲由来のものに差し替える設定である。

論文全体での役割:
スケッチが生成結果に与える影響を切り分けるための対照条件を示す。

具体例・直感:
曲の指示文は同じでも、下絵だけをバラード風に差し替えると、出来上がりもその雰囲気に寄るかを試している。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-16

#### 第17文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-17

> In Mode-B, the text prompt also remains unchanged, but the sketch is replaced with a fixed sketch extracted from a rock & roll song. Fig. 4 visualizes how these different sketch conditions influence the final generated audio through MuQ-MuLan-based analyses.

日本語訳:
Mode-Bでもテキストプロンプトは変えず、スケッチだけをロックンロール曲から抽出した固定スケッチに置き換える。図4は、こうした異なるスケッチ条件が、MuQ-MuLanに基づく分析を通じて最終的な生成音声にどのように影響するかを可視化している。

解説:
要点:
スケッチの出自を変えるだけで生成音声がどう変わるかを、分析付きで示している。

論文全体での役割:
Mode-Aとの比較条件を定義し、図4の結果解釈につなげる。

具体例・直感:
同じ文章でも、ロック風の下絵に差し替えると、出来上がる曲の方向性が変わるかを見る実験である。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-17

#### 第18文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-18

> The left and middle panels show reference-audio similarity under the three modes.

日本語訳:
左と中央のパネルは、3つのモードにおける参照音声との類似度を示している。

解説:
要点:
評価対象は各モードでの参照音源への近さである。

論文全体での役割:
図の読み方を説明し、各モード比較の軸を提示する。

具体例・直感:
生成結果が元の参考曲にどれだけ似たかを、2つの見方で並べて比較している。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-18

#### 第19文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-19

> In the left panel, we compute the MuQ-MuLan audio-feature similarity between each generated song and the original soulful ballad reference song.

日本語訳:
左パネルでは、各生成曲と元のソウルフルなバラードの参照曲との間の MuQ-MuLan 音響特徴類似度を計算している。

解説:
要点:
ソウルフルなバラード参照曲にどれだけ近いかを特徴空間で測定している。

論文全体での役割:
左パネルの評価指標を具体化する。

具体例・直感:
音そのものではなく、埋め込み特徴の近さで「バラードっぽさ」を数値化している。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-19

#### 第20文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-20

> Mode-A consistently produces the highest similarity, even though the text prompt itself does not describe a soulful ballad.

日本語訳:
テキストプロンプト自体はソウルフルなバラードを記述していないにもかかわらず、Mode-A が一貫して最も高い類似度を示す。

解説:
要点:
スケッチを差し替えるだけで、テキストに書かれていないバラード風の特徴が強く反映される。

論文全体での役割:
Mode-A の効果を示す主要結果である。

具体例・直感:
文章が別の内容でも、バラード由来の下絵を入れると、最終曲がバラード寄りになることを示している。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-20

#### 第21文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-21

> In the middle panel, we instead compute the similarity to the original rock & roll reference song, and Mode-B becomes the highest.

日本語訳:
中央パネルでは、代わりに元のロックンロールの参照曲との類似度を計算しており、Mode-B が最も高くなる。

解説:
要点:
ロックンロール参照曲への近さは、Mode-B で最大になる。

論文全体での役割:
Mode-B の効果を示す対応結果である。

具体例・直感:
ロック風の下絵に変えると、生成結果もロックっぽさを強く持つようになる。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-21

#### 第22文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-22

> This indicates that replacing the sketch alone can strongly steer the style of the generated song toward the reference associated with that sketch, even when the text prompt remains unchanged and does not explicitly match the injected sketch style.

日本語訳:
これは、スケッチだけを置き換えても、テキストプロンプトが変わらず、注入したスケッチのスタイルと明示的には一致していなくても、そのスケッチに対応する参照へ生成曲のスタイルを強く誘導できることを示している。

解説:
要点:
スケッチは、テキストが同じでも生成スタイルを強く制御できる。

論文全体での役割:
この小節の結論として、スケッチによる可制御性の強さをまとめる。

具体例・直感:
説明文を変えなくても、設計図だけ入れ替えると、仕上がりの曲調をかなり強く操作できるということだ。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-22

#### 第23文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-23

> The right panel further shows that sketch replacement also changes the energy profile of the generated audio.

日本語訳:
右側のパネルは、スケッチを置き換えると生成音声のエネルギープロファイルも変化することをさらに示している。

解説:
要点:
スケッチの差し替えが、音の強さや密度の傾向にまで影響することを示している。

論文全体での役割:
結果の具体例を補強する観察結果。

具体例・直感:
同じ曲生成でも、設計図であるスケッチを変えると、全体の盛り上がり方や音圧の出方が変わる、という直感に対応する。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-23

#### 第24文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-24

> Comparing the MuQ-MuLan feature energy of the generated songs conditioned on the soulful ballad sketch and the rock & roll sketch, the rock-conditioned results exhibit substantially higher energy than the soulful-ballad-conditioned results.

日本語訳:
ソウルフルなバラードのスケッチとロックンロールのスケッチを条件に生成した曲の MuQ-MuLan 特徴量のエネルギーを比較すると、ロック条件の結果はソウルフルなバラード条件の結果よりかなり高いエネルギーを示している。

解説:
要点:
ロックのスケッチは、バラードよりも高エネルギーな生成結果を誘導している。

論文全体での役割:
スケッチ条件の違いが出力へ与える影響を定量比較する証拠。

具体例・直感:
静かなバラード指定では落ち着いた出力になり、ロック指定ではドラムや演奏が前に出るような力強い出力になっている、という理解でよい。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-24

#### 第25文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-25

> This is consistent with the expected difference between the two sketch styles and further supports that the sketch does not merely affect a subtle latent representation, but has a strong and measurable impact on the final generated audio.

日本語訳:
これは、二つのスケッチスタイルの間に期待される違いと一致しており、さらにスケッチが単に微妙な潜在表現に影響するだけではなく、最終的な生成音声に強く測定可能な影響を与えることを裏づけている。

解説:
要点:
スケッチは単なる弱い条件付けではなく、最終出力をはっきり変える強い制御信号である。

論文全体での役割:
前文の数値差を解釈し、この節の主張へつなぐ説明。

具体例・直感:
スケッチは内部表現の細かな調整にとどまらず、出来上がる曲の雰囲気そのものを目に見える形で変える“操作レバー”だと考えればよい。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-25

#### 第26文
sentence_id: sec04-case-studies-on-generated-audio-and-sketch-controllability-26

> Taken together, these results provide direct evidence that song-level sketch planning functions as an effective control interface: users can modify the overall style and high-level musical development of the generated song by replacing the sketch, even under the same text prompt.

日本語訳:
総合すると、これらの結果は、曲レベルのスケッチ計画が有効な制御インターフェースとして機能することを直接示している。ユーザは、同じテキストプロンプトの下でも、スケッチを差し替えることで生成曲の全体的なスタイルや高レベルの音楽的展開を変更できる。

解説:
要点:
スケッチ差し替えによって、同じテキスト条件でも曲全体の方向性を制御できる。

論文全体での役割:
この小節の結論。実験結果をまとめて、手法の有効性を宣言する。

具体例・直感:
歌詞や説明文は同じでも、曲の設計図を変えれば、穏やかな展開にも、力強い展開にも切り替えられるということ。

^sec04-case-studies-on-generated-audio-and-sketch-controllability-26

## 全体の流れ

- arXiv公式HTMLの構造化本文でPDF抽出順を照合・補正済み。
