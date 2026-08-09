---
paper_id: paper-2024-musicrl
section_id: experimental-setup
section_order: 4
title: Experimental Setup
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 42
created: 2026-04-19
updated: 2026-04-19
---

# Experimental Setup

## 精読

## 4.1 Datasets

### 第1文
sentence_id: sec04-01

> 4.1.

日本語訳:
- `4.1 データセット。`

解説:
この節は、RL 微調整で使う `caption dataset` の作り方を説明する節です。ここで重要なのは、「正解音声つきの教師データ」を用意する話ではなく、**どんな prompt をモデルに与えるか**という入力分布の設計を説明している点です。

要点:
- `4.1` は RL 微調整で使う prompt 集の説明である。

論文全体での役割:
- `3.3` で定義した reward を、実際にどんな caption 分布の上で最適化するかを決める節である。

具体例・直感:
- supervised learning の「入力と正解のペア」ではなく、`caption -> 生成 -> reward` を回すための prompt 集だと考えると分かりやすい。

^sec04-01

### 第2文
sentence_id: sec04-02

> Datasets Given the pretrained reward signals as described in Section 3.3, the RL finetuning step uses a dataset exclusively composed of captions, used for prompting all MusicLM-based models.

日本語訳:
- `3.3 節で述べた事前学習済みの報酬信号がある前提で、RL 微調整では、すべての MusicLM 系モデルへのプロンプトに使う、キャプションだけからなるデータセットを用いる。`

解説:
ここで使う学習データは **caption only** です。つまり、モデルはキャプションを入力として音楽を生成し、その生成音に対して `MuLan score`、`quality score`、`user preference reward model` などの報酬が付きます。学習の中心は「正解を再現すること」ではなく、「同じ caption に対してより高い reward を出す音を生成すること」です。

要点:
- RL 微調整で必要なのは `caption dataset` であり、正解音声つきペアではない。

論文全体での役割:
- MusicRL が supervised finetuning ではなく、reward-driven な post-training であることを明確にしている。

具体例・直感:
- `caption -> MusicLM 生成 -> reward で採点 -> policy 更新` というループを回すための prompt 集合だと見ればよい。

^sec04-02

### 第3文
sentence_id: sec04-03

> Consequently, no ground-truth audio is involved in the finetuning process.

日本語訳:
- `したがって、finetuning の過程では ground-truth audio は一切使われない。`

解説:
これは RL 微調整の性質をはっきり示しています。教師あり学習なら `caption -> 正解音声` の対応が必要ですが、この論文では生成した音そのものを reward で採点すればよいので、対応する正解曲は要りません。

要点:
- `ground-truth audio` が不要である。

論文全体での役割:
- MusicRL の学習を、通常の paired data 学習と区別して位置づけている。

具体例・直感:
- 重要なのは「正解曲を持っているか」ではなく、「生成した曲をどう採点できるか」である。

^sec04-03

### 第4文
sentence_id: sec04-04

> We follow the same procedure as Huang et al. (2023) for synthetically generating captions from three sources.

日本語訳:
- `キャプションを合成的に生成するために、Huang et al. (2023) と同じ手順を 3 つのソースに対して用いる。`

解説:
著者たちは、既存研究と同様に、**人手で全部のキャプションを書くのではなく、複数ソースから synthetic caption を大量生成する**方針を取っています。この時点では「3つの source」と書かれていますが、後でここに実ユーザ prompt も追加されます。

要点:
- caption は 1 つの既存データセットだけでなく、複数ソースから合成的に増やす。

論文全体での役割:
- RL 微調整に十分な量と多様性を持つ prompt distribution をどう確保したかを示す。

具体例・直感:
- reward が優秀でも、毎回似たような prompt でしか学習しなければ、モデルの改善もその狭い分布に閉じてしまう。

^sec04-04

### 第5文
sentence_id: sec04-05

> We use the LaMDA model (Thoppilan et al., 2022) to generate descriptions of 150,000 popular songs.

日本語訳:
- `LaMDA モデル (Thoppilan et al., 2022) を用いて、15 万曲の人気楽曲について説明文を生成する。`

解説:
最初の大きな source は `LaMDA` です。曲名とアーティスト名を与えて、その曲を説明する自然言語を生成させています。ここでの狙いは、ジャンル、ムード、楽器、テンポ感などを含む、**多様な音楽説明文を大量に得ること**です。

要点:
- `LaMDA` を使って有名曲の説明文を大量生成する。

論文全体での役割:
- prompt dataset の大部分を占める synthetic caption source を導入している。

具体例・直感:
- 「曲名とアーティスト名」から、それっぽい音楽説明文を大量に起こして、prompt の母集団を広げるイメージである。

^sec04-05

### 第6文
sentence_id: sec04-06

> After providing song titles and artists, LaMDA’s responses are processed into 4 million descriptive sentences about the music.

日本語訳:
- `曲名とアーティスト名を入力した後、LaMDA の応答を処理して、音楽についての 400 万件の記述文にする。`

解説:
重要なのは件数です。`15万曲` から最終的に `400万文` 規模の説明文を得ており、ここが caption dataset の量を支えています。この規模があるからこそ、RL の学習中に多様な prompt を投げ続けることができます。

要点:
- `LaMDA` source から約 `4M` の descriptive sentence を得る。

論文全体での役割:
- RL 微調整に必要な caption の量をどう確保したかを具体的な数で示している。

具体例・直感:
- この `4M` が、データセット全体のスケール感を決める主成分である。

^sec04-06

### 第7文
sentence_id: sec04-07

> We split 10,028 captions from MusicCaps (Agostinelli et al., 2023) into 35,333 single sentences describing music.

日本語訳:
- `MusicCaps (Agostinelli et al., 2023) の 10,028 個のキャプションを分割し、音楽を説明する 35,333 個の単文にする。`

解説:
`MusicCaps` は実際の音楽キャプションとして質の高い source ですが、元の caption は複数情報を含む長めの文であることが多いです。そこで 1 文単位に分けることで、短く扱いやすい prompt 群として再利用しています。

要点:
- `MusicCaps` は単文化して prompt として使いやすくしている。

論文全体での役割:
- `LaMDA` 由来の大量 caption だけでなく、既存の音楽キャプションデータセットで分布を補正している。

具体例・直感:
- 1 つの長い説明を、そのまま 1 個として使うのではなく、短いプロンプト候補に分解しているイメージである。

^sec04-07

### 第8文
sentence_id: sec04-08

> Furthermore, we collect 23,906 short-form music tags from MusicCaps.

日本語訳:
- `さらに、MusicCaps から 23,906 個の短い音楽タグを収集する。`

解説:
ここでは、単文キャプションとは別に、`tag` のような短い入力も集めています。実運用では `"lo-fi hip hop"` や `"upbeat workout music"` のような短い prompt が多いので、その分布も押さえたいという意図があります。

要点:
- `MusicCaps` 由来の短い tag で short prompt 分布も補う。

論文全体での役割:
- caption dataset を「長めの説明文」だけに偏らせず、短い user-like prompt にも対応させている。

具体例・直感:
- 文として整った説明だけでなく、検索語やタグに近い入力でも RL が回るようにしている。

^sec04-08

### 第9文
sentence_id: sec04-09

> Additionally, we extend the previous captions with the 300,000 prompts collected from users, as described in Section 3.3.

日本語訳:
- `さらに、3.3 節で述べた、ユーザから収集した 30 万件のプロンプトで既存のキャプション集合を拡張する。`

解説:
この追加はかなり重要です。`LaMDA` や `MusicCaps` だけでは「研究側が用意した caption 分布」に寄りがちですが、ここでは **実際のユーザが入力した prompt text** を入れることで、本番運用時の入力分布に近づけています。論文全体としても、「人間フィードバックを大規模に取り込む」というテーマときれいに繋がっています。

ここは誤解しやすいので、`prompt` と `trophy` を分けて整理しておきます。

- ユーザはまず **自分で prompt を入力**する
- その prompt に対して **2 つの 20 秒候補**が生成される
- その後、ユーザは **どちらかにトロフィーを付ける**ことで preference を表明する

つまり、ユーザインタラクションからは 2 種類のデータが取れます。

- **prompt text**
  `4.1` ではこれを `caption dataset` の拡張に使う
- **trophy / pairwise preference**
  `3.3` ではこれを `user preference reward model` の学習に使う

したがって、「ユーザはトロフィーを付けただけではないのか？」という疑問に対しては、**トロフィーの前に、まず生成要求としてのテキスト prompt を入力している**、が正しい理解です。

なお、論文には `300,000 prompts` と `300,000 pairwise preferences` の両方が出てきますが、本文だけからは「完全に同じ件数の同じレコード」とまでは断定しない方が安全です。安全な読み方としては、**同じ収集フローから prompt text と preference label という別の産物を二重に活用している**と理解するのがよいです。

要点:
- `300k` の実ユーザ prompt を加えて本番分布へ寄せる。

論文全体での役割:
- reward だけでなく prompt 側でも user distribution を取り込んでいることを示す。

具体例・直感:
- ラボ生成 caption だけで学ぶのではなく、サービス上で本当に打たれた prompt を使って RL を回すイメージである。
- 1 回のユーザ操作から、`prompt text` は `4.1` の caption 拡張に、`trophy` は `3.3` の preference 学習に回される、と考えると整理しやすい。

^sec04-09

### 第10文
sentence_id: sec04-10

> We randomly split the data, using 90% for training and 10% for evaluation.

日本語訳:
- `データはランダムに分割し、90% を学習用、10% を評価用に使う。`

解説:
ここまでの数を単純に足すと、caption 集合は少なくとも `約 4.36M` 規模です。その集合を `90/10` に分けて train/eval に回します。ここでの eval は「正解音声との一致」を見るためではなく、RL の過程や後段の比較評価のための holdout と考えるとよいです。

要点:
- caption dataset をランダムに `90/10` 分割する。

論文全体での役割:
- RL finetuning で使う caption corpus の規模と train/eval protocol を確定している。

具体例・直感:
- この節のポイントは、`ground-truth audio` ではなく **prompt distribution の設計**が学習結果を左右することにある。`SSM` reward を使う RL でも、reward だけでなく「どんな prompt / context で叩くか」が同じくらい重要になる。

^sec04-10

### 第11文
sentence_id: sec04-11

> 4.2.

日本語訳:
- `4.2 学習手順。`

解説:
この節は、**RL の設定自体は固定し、報酬関数だけを変えて比較する**実験設計を説明する節です。ここを押さえると、後の `MusicRL-MuLan`、`MusicRL-Quality`、`MusicRL-R`、`MusicRL-U`、`MusicRL-RU` の差が「ほぼ reward の差」だと読めるようになります。

要点:
- `4.2` は各 RL 微調整モデルの比較条件を定義する節である。

論文全体での役割:
- reward 設計が結果差につながることを解釈しやすくするための土台である。

具体例・直感:
- 同じ optimizer と同じ学習枠組みで、採点ルールだけを入れ替える比較実験だと考えると分かりやすい。

^sec04-11

### 第12文
sentence_id: sec04-12

> Training procedure In the following experiments, we RL-finetune the MusicLM model with the same RL algorithm and the same hyperparameters.

日本語訳:
- `以下の実験では、同じ RL アルゴリズムと同じハイパーパラメータで MusicLM を RL 微調整する。`

解説:
ここが実験設計の核です。学習率、`KL` の強さ、最適化の枠組みなどを固定し、モデルごとの違いをできるだけ **reward function の違い**に押し込めています。だから後で性能差が出たときに、「どの reward が効いたか」を比較しやすくなります。

要点:
- RL アルゴリズムとハイパラは条件間で共通である。

論文全体での役割:
- fair comparison のために、reward 以外の要因を揃えている。

具体例・直感:
- 複数の損失関数を比べるときに optimizer や batch size を変えないのと同じ発想である。

^sec04-12

### 第13文
sentence_id: sec04-13

> The common decoding scheme is temperature sampling with temperature 𝑇 = 0.99.

日本語訳:
- `共通のデコード方式として、温度 $T = 0.99$ の temperature sampling を用いる。`

解説:
生成時の decoding も条件間で統一しています。温度は多様性と品質のトレードオフを調整するつまみで、`0.99` はほぼ `1.0` に近い値です。極端に保守的にもランダムにも寄せず、探索性を残した設定と読めます。

要点:
- 全モデルで同じ decoding 設定を使う。

論文全体での役割:
- reward の比較に decoding の違いが混ざらないようにしている。

具体例・直感:
- もし温度を条件ごとに変えると、報酬ではなく sampling の違いで結果が変わってしまう。

^sec04-13

### 第14文
sentence_id: sec04-14

> The temperature was chosen with subjective inspection to have a good quality-diversity tradeoff for the generations of MusicLM.

日本語訳:
- `この温度は、MusicLM の生成において quality と diversity のトレードオフが良くなるよう、主観的な試聴で選んだ。`

解説:
ここは厳密な自動最適化ではなく、著者たちが実際に聴いて決めています。音楽生成では「完全に客観的な最適温度」を決めにくいので、実務上はこのように subjective inspection で決めることが多いです。

要点:
- 温度 `0.99` は主観試聴に基づいて決められている。

論文全体での役割:
- decoding hyperparameter の選定基準を明示し、再現時の読み違いを防いでいる。

具体例・直感:
- 温度を上げすぎると散漫になり、下げすぎると無難で似た出力ばかりになる。その中間点を耳で選んだと考えればよい。

^sec04-14

### 第15文
sentence_id: sec04-15

> The RL-finetuned models differs only with the reward function employed during their training process.

日本語訳:
- `RL 微調整した各モデルは、学習中に用いた報酬関数だけが異なる。`

解説:
この一文が比較の読み方を決めます。`MusicRL-MuLan`、`MusicRL-Quality`、`MusicRL-R`、`MusicRL-U`、`MusicRL-RU` の違いは、基本的には「何で採点したか」です。つまり、この節の比較は **reward ablation / reward design comparison** だと理解するのが正しいです。

要点:
- モデル間の差は本質的に reward function の差である。

論文全体での役割:
- 実験結果を reward 設計の比較として解釈できるようにしている。

具体例・直感:
- 同じ学生に同じ課題を出し、採点基準だけを変えると、どの基準が行動をどう変えるか見やすいのと同じである。

^sec04-15

### 第16文
sentence_id: sec04-16

> MusicRL-R.

日本語訳:
- `MusicRL-R。`

解説:
ここからは、まず **自動報酬系**のモデル群を説明しています。`R` は `reward` あるいは `raters` を連想させる名前ですが、実質的には `MuLan` と `quality` を使った報酬設計群です。

要点:
- ここから `MusicRL-R` 系列の説明に入る。

論文全体での役割:
- `MuLan` / `quality` / その結合を使う自動報酬側の実験に切り替わる。

具体例・直感:
- まずは人間嗜好ではなく、設計した reward だけでどこまで改善できるかを見るフェーズである。

^sec04-16

### 第17文
sentence_id: sec04-17

> We RL-finetune MusicLM for 20,000 training steps (1) with the MuLan reward, (2) with the quality reward, and (3) with a linear combination of the MuLan and the quality reward: the resulting models are respectively calledMusicRL-MuLan, MusicRL-Quality, andMusicRL-R.

日本語訳:
- `MusicLM を 20,000 ステップ RL 微調整し、(1) MuLan 報酬、(2) quality 報酬、(3) MuLan 報酬と quality 報酬の線形結合、の 3 条件を試す。得られたモデルをそれぞれ MusicRL-MuLan、MusicRL-Quality、MusicRL-R と呼ぶ。`

解説:
ここでは 3 本のモデルを作っています。

- `MuLan` だけで最適化したもの
- `quality` だけで最適化したもの
- 両者の線形結合で最適化したもの

これにより、「テキスト整合だけで十分か」「音質だけで十分か」「両方を同時に見るとどうなるか」を切り分けられます。

要点:
- `20k` steps で `MuLan only`、`quality only`、`MuLan + quality` の 3 条件を作る。

論文全体での役割:
- 自動 reward の単独効果と結合効果を比較する ablation を定義している。

具体例・直感:
- 複数報酬の研究では、最初に「単独で何を押し上げるのか」と「足し算するとどう変わるのか」を分けて見るのが重要である。

^sec04-17

### 第18文
sentence_id: sec04-18

> Throughout our experiments, we normalize the quality reward from[1; 5] to [0; 1] as preliminary experiments have shown that the combination of the MuLan and the quality reward gives the best results when both rewards are on the same scale.

日本語訳:
- `すべての実験を通して、quality 報酬は [1, 5] から [0, 1] に正規化する。予備実験により、MuLan 報酬と quality 報酬を組み合わせるときは、両者が同じスケールにある方が良い結果になると分かったためである。`

解説:
これは複数 reward を足し合わせるときの基本テクニックです。`quality` はもともと `MOS` 予測なので `1-5` スケールですが、`MuLan` は別スケールです。そのまま足すと片方が数値的に支配しやすいので、**スケールを揃えてから線形結合**しています。

要点:
- reward 結合の前に `quality` を `[0, 1]` に正規化している。

論文全体での役割:
- `MusicRL-R` の線形結合が素朴な足し算ではなく、スケール調整込みで設計されていることを示す。

具体例・直感:
- あなたの `SSM` 複数指標を足す場合でも、`lag energy` と `novelty` の値域が違えば、そのままでは重み以前に数字の大きい方が勝ってしまう。

^sec04-18

### 第19文
sentence_id: sec04-19

> We still display in figures the un-normalized scores.

日本語訳:
- `ただし、図では正規化前のスコアを表示する。`

解説:
これは可視化上の注意書きです。学習の中では正規化した値を使う一方、図では読者が元の尺度感を理解しやすいように un-normalized score を見せています。

要点:
- 学習用の reward と、図示用の score 表示は分けている。

論文全体での役割:
- 学習手順と図の見え方のズレを先回りで説明している。

具体例・直感:
- 内部計算では標準化しても、論文の図では人が解釈しやすい元スケールを残す、という実務的な配慮である。

^sec04-19

### 第20文
sentence_id: sec04-20

> MusicRL-U.

日本語訳:
- `MusicRL-U。`

解説:
ここからは **ユーザ嗜好報酬モデル** を使う RLHF 側のモデル説明に切り替わります。`U` は `Users` に由来する命名だと理解すると読みやすいです。

要点:
- ここから `MusicRL-U` の設定説明に入る。

論文全体での役割:
- 自動 reward 系 (`R`) から user preference 系 (`U`) へ実験条件が切り替わる。

具体例・直感:
- `MuLan` や `quality` のような設計報酬ではなく、人間の好みを予測した reward で学ぶフェーズである。

^sec04-20

### 第21文
sentence_id: sec04-21

> We RL-finetune MusicLM for 5000 training steps with the user preference reward model to obtain a model that we callMusicRL-U.

日本語訳:
- `ユーザ嗜好報酬モデルを用いて MusicLM を 5,000 ステップ RL 微調整し、得られたモデルを MusicRL-U と呼ぶ。`

解説:
`MusicRL-U` は、`3.3` で学習した preference reward model をそのまま reward として使った RLHF モデルです。`R` 系の `20,000` steps と比べて `5,000` steps と短めですが、後の説明を見ると、user preference reward は比較的早く過最適化しやすいと考えられています。

要点:
- `MusicRL-U` は user preference reward model で `5k` steps 学習する。

論文全体での役割:
- 大規模ユーザ嗜好を報酬にした RLHF 条件を定義している。

具体例・直感:
- `MusicRL-U` は「ユーザが好きそうか」を直接最適化するモデルである。

^sec04-21

### 第22文
sentence_id: sec04-22

> MusicRL-RU.

日本語訳:
- `MusicRL-RU。`

解説:
ここからは **段階学習版** の説明です。`R` で土台を整えたあとに `U` で仕上げる、というこの論文の最終形が `RU` です。

要点:
- ここから sequential training の設定説明に入る。

論文全体での役割:
- `R` と `U` をどう組み合わせるかという、本論文の最重要比較に入る。

具体例・直感:
- いきなり人間好みだけで学ぶのではなく、まず基礎点を作ってから最後に嗜好で寄せる発想である。

^sec04-22

### 第23文
sentence_id: sec04-23

> To combine all the reward signals, we RL-finetuneMusicRL-R for 1000 training steps on the user preference reward model.

日本語訳:
- `すべての報酬信号を組み合わせるために、MusicRL-R を出発点として、ユーザ嗜好報酬モデルでさらに 1,000 ステップ RL 微調整する。`

解説:
ここで大事なのは、`RU` はベースの `MusicLM` から直接始めるのではなく、**すでに `MuLan + quality` で整えた `MusicRL-R` を起点にする**ことです。その上で、最後に短い追加学習を入れて human preference に寄せています。

要点:
- `MusicRL-RU` は `MusicRL-R` から `1k` steps の追加学習で作る。

論文全体での役割:
- 同時最適化ではなく段階的最適化を採ることを具体的な training recipe として示す。

具体例・直感:
- まず「テキストに合う・破綻が少ない」モデルを作り、そのあとで「より好まれる」方向へ短く仕上げるイメージである。

^sec04-23

### 第24文
sentence_id: sec04-24

> For this experiment, the KL regularization is computed between MusicRL: Aligning Music Generation to Human Preferences the model being finetuned andMusicRL-R.

日本語訳:
- `この実験では、KL 正則化は、いま微調整しているモデルと MusicRL-R の間で計算する。`

解説:
ここはかなり重要です。通常の RL 微調整では `KL` の基準は元の `MusicLM` ですが、`RU` 段階では基準を **`MusicRL-R` に切り替える**と言っています。つまり「元のベースモデルから離れすぎない」ではなく、「R で作った良い土台から離れすぎない」ように縛っているわけです。

要点:
- `RU` 段階では `KL` の参照先が `MusicRL-R` になる。

論文全体での役割:
- 段階学習の安定化をどう実装しているかを示す。

具体例・直感:
- あなたの複数 `SSM` reward RL でも、「直前の良いモデル」を KL の anchor にする設計はそのまま参考になる。

^sec04-24

### 第25文
sentence_id: sec04-25

> The resulting model is calledMusicRL-RU.

日本語訳:
- `このようにして得られたモデルを MusicRL-RU と呼ぶ。`

解説:
命名自体は短い一文ですが、意味としては「`R` を土台にして `U` で仕上げた最終モデル」です。以後の評価で最も重要な比較対象になります。

要点:
- `R -> U` の sequential model が `MusicRL-RU` である。

論文全体での役割:
- 後の human evaluation で登場する最終モデル名を確定している。

具体例・直感:
- `RU` という名前そのものが、学習順序をそのまま表している。

^sec04-25

### 第26文
sentence_id: sec04-26

> We find that the sequential approach of first finetuning on MuLan and quality and then finetuning on the user preference reward outperforms learning from the three rewards at the same time.

日本語訳:
- `まず MuLan と quality で微調整し、その後に user preference reward で微調整する逐次的なやり方は、3 つの報酬を同時に学習する方法よりも優れていることが分かった。`

解説:
ここがこの節の最重要メッセージです。著者たちは、「全部の reward を一度に混ぜればよい」とは言っていません。むしろ、

- 先に `MuLan + quality` で土台を作る
- 最後に `user preference` で仕上げる

という **段階学習の方が良い** と明示しています。

要点:
- 同時最適化より sequential optimization の方が良い。

論文全体での役割:
- `MusicRL-RU` を論文の最終候補として正当化する中核結果である。

具体例・直感:
- 複数 reward を全部同時に押すと、速く効く reward に引っ張られやすい。だから順番を付けた方が安定する。

^sec04-26

### 第27文
sentence_id: sec04-27

> We hypothesize this comes from the fact that it takes a small number of gradient steps (under 2000) before over optimizing on the user preference reward while it takes around 10,000 steps to optimise the other rewards.

日本語訳:
- `著者らは、その理由として、user preference reward には 2,000 ステップ未満で過最適化し始める一方、他の報酬を最適化するには約 10,000 ステップかかるためだと仮説づけている。`

解説:
この仮説は実務的にかなり大事です。報酬ごとに「効く速さ」が違うので、全部を同時に最適化すると、**早く効くが崩れやすい reward** が学習を支配してしまいます。user preference reward は魅力的ですが、過最適化も速い。対して `MuLan` や `quality` は改善に時間がかかる。だから順番に分けた方がよい、という説明です。

要点:
- reward ごとに最適化速度と過最適化のしやすさが異なる。

論文全体での役割:
- なぜ `RU` が同時最適化より良いのかを mechanistic に説明している。

具体例・直感:
- あなたの `SSM` 複数報酬でも、短周期反復のようにすぐ効く reward は最後に短く当てる方が安定する可能性がある。

^sec04-27

### 第28文
sentence_id: sec04-28

> Moreover, using the user preference reward model in a final stage in this matter may allow the model to align better on the human preferences.

日本語訳:
- `さらに、このように最後の段階で user preference reward model を使うことで、モデルは人間の好みによりよく整列できる可能性がある。`

解説:
この一文は、`RU` の狙いを一番素直に述べています。`MuLan` と `quality` で基礎的な整合性と音質を確保し、その上で最後に user preference で仕上げることで、**人間が本当に好む方向へ微調整しやすくなる**という考え方です。

要点:
- user preference reward は最終仕上げとして使うと効きやすい。

論文全体での役割:
- `RU` を「最終段の alignment」として位置づけている。

具体例・直感:
- `R` が土台作り、`U` が仕上げ、という役割分担で読むと全体像が整理しやすい。

^sec04-28

### 第29文
sentence_id: sec04-29

> 4.3.

日本語訳:
- `4.3 評価。`

解説:
この節は、`MusicRL` を何で評価するかをまとめる節です。ここで定量評価の指標と、人手による定性的評価の設計が定義されます。

要点:
- `4.3` は定量評価と人手評価のプロトコルを説明する節である。

論文全体での役割:
- 後の `5. Results` をどう読むべきかの前提を与える。

具体例・直感:
- どの軸で点数を見るのか、誰がどうやって聴き比べるのかを先に固定している。

^sec04-29

### 第30文
sentence_id: sec04-30

> Evaluation The main metrics we report in our experiments are the quality reward, the MuLan reward, and the user preference reward model.

日本語訳:
- `実験で報告する主な指標は、quality reward、MuLan reward、そして user preference reward model である。`

解説:
追跡する主指標は 3 つに絞られています。

1. `quality reward`: 音質を測る `MOS predictor` のスコア
2. `MuLan reward`: テキスト整合を測る埋め込み類似度
3. `user preference reward model`: ペア嗜好から学習した嗜好スコア

重要なのは、たとえば `MuLan` で学習したモデルでも、`MuLan` だけでなく `quality` や `preference` も全部測ることです。これにより、副作用やトレードオフを見逃しにくくなります。

要点:
- 定量評価は `quality`、`MuLan`、`preference` の 3 軸で行う。

論文全体での役割:
- 各 RL モデルの違いを単一指標でなく多面的に比較できるようにしている。

具体例・直感:
- 「ある reward を上げたら、別の軸が落ちた」という現象を拾うための設計である。

^sec04-30

### 第31文
sentence_id: sec04-31

> We report the metrics either against the training step to show progress along the training, or against the KL divergence to the base model.

日本語訳:
- `指標は、学習の進み具合を示すために training step に対して、あるいはベースモデルへの KL divergence に対して報告する。`

解説:
指標の推移は 2 通りの横軸で見ます。

- `training step`: 時間とともにどう改善したか
- `KL divergence`: ベースモデルからどれだけ変わったか

RL では、単に長く学習したから良いとは限らず、モデルを変えすぎると崩れることがあります。そのため、`KL` 軸で見るのは実務上かなり重要です。

要点:
- 進捗は `step` 軸と `KL` 軸の両方で可視化する。

論文全体での役割:
- 学習の進み具合と、ベースからの変形量を分けて観察できるようにする。

具体例・直感:
- 同じ `10k steps` でも、更新幅が大きい run と小さい run では意味が違うので、`KL` も合わせて見る。

^sec04-31

### 第32文
sentence_id: sec04-32

> This is typically used as a proxy to measure the distance to the base checkpoint and thus the retention of the original capabilities of the model (Christiano et al., 2017; Roit et al., 2023).

日本語訳:
- `これは通常、ベース checkpoint からの距離、ひいてはモデルの元々の能力をどれだけ保持しているかを測る proxy として用いられる。`

解説:
`KL divergence` は、「今のモデルの出力分布が元の `MusicLM` とどれだけ違うか」を表す距離のような量です。

- `KL` が小さい: 元モデルに近いので、元の能力や自然さを保持しやすい
- `KL` が大きい: reward 最適化は進むかもしれないが、能力劣化や破綻のリスクも上がる

LLM の RLHF でも `KL` で縛るのは定番で、音楽生成でも同じ発想を使っています。

要点:
- `KL` はベースモデルからの距離と能力保持の proxy である。

論文全体での役割:
- `KL` 軸を採用する理由を理論的に補っている。

具体例・直感:
- reward は上がっていても `KL` が大きすぎると「別物のモデル」になっている可能性がある。

^sec04-32

### 第33文
sentence_id: sec04-33

> For the qualitative evaluation, we use 101 diverse, internally-collected prompts, representing a balanced range of musical genres (see Appendix A for the full list).

日本語訳:
- `定性的評価には、ジャンルのバランスを取った、社内で収集した 101 個の多様なプロンプトを用いる（完全な一覧は Appendix A）。`

解説:
人手評価では、評価用 prompt セットを固定しています。しかもジャンルが偏らないようにしてあるので、特定のスタイルだけ得をする評価になりにくい設計です。

要点:
- 人手評価は固定の `101` prompt で行う。

論文全体での役割:
- qualitative evaluation の再現性と比較可能性を確保する。

具体例・直感:
- あなたの研究でも、固定の評価条件セットを持つとモデル更新ごとに比較しやすい。

^sec04-33

### 第34文
sentence_id: sec04-34

> We use these prompts to generate audio samples from each evaluated model.

日本語訳:
- `これらのプロンプトを用いて、評価対象の各モデルから音声サンプルを生成する。`

解説:
同じ prompt 集を全モデルに投げることで、モデル比較が公平になります。prompt ごとの難しさの違いがモデル比較に混ざらないようにするためです。

要点:
- 全モデルに同じ prompt 集合を適用する。

論文全体での役割:
- モデル比較の条件を揃える。

具体例・直感:
- 「モデル差」だけを見たければ、入力条件は固定する必要がある。

^sec04-34

### 第35文
sentence_id: sec04-35

> We select raters for their experience listening to varied musical styles (>6 years) and fluency in written English.

日本語訳:
- `評価者は、多様な音楽スタイルを聴いてきた経験（6 年超）と、書き言葉としての英語の理解力を基準に選ぶ。`

解説:
評価者に求めているのは、

- 音楽をある程度聴き分けられること
- prompt の英語文意を誤解しにくいこと

の 2 点です。音楽評価と text adherence 評価の両方をさせるので、この条件付けは合理的です。

要点:
- raters は音楽経験と英語理解で選抜される。

論文全体での役割:
- 評価者の質をある程度コントロールして、評価ノイズを減らしている。

具体例・直感:
- 音を聴き分けられても prompt を読めなければ text adherence は評価しづらいし、その逆も同様である。

^sec04-35

### 第36文
sentence_id: sec04-36

> During the qualitative evaluation, raters are presented with two audio clips generated by different models using the same text prompt.

日本語訳:
- `定性的評価では、同じ text prompt に対して、異なるモデルが生成した 2 つの音声クリップを評価者に提示する。`

解説:
これは典型的な A/B 比較です。同じ prompt に対して 2 モデルの出力だけを変えるので、評価者は「どちらのモデルの出力が良いか」を比較しやすくなります。

要点:
- 人手評価は同一 prompt 上の 2 モデル比較で行う。

論文全体での役割:
- prompt の違いによる難易度差を排除して、モデル差を見やすくしている。

具体例・直感:
- prompt が違うと評価の土台が揃わないので、同一 prompt 比較はかなり大事である。

^sec04-36

### 第37文
sentence_id: sec04-37

> We ask raters to rate each clip on a scale of 1 to 5, considering adherence to the text prompt, acoustic quality and overall appeal to the audio clip.

日本語訳:
- `評価者には、各クリップについて、text prompt への整合、音質、そして全体的な魅力を考慮しながら、1 から 5 の尺度で評価してもらう。`

解説:
評価の観点は 3 つです。

1. `text adherence`
2. `acoustic quality`
3. `overall appeal`

ここでは単に「どっちが勝ちか」だけでなく、`1-5` の絶対評価も取っているので、後で `MOS` 平均のような表にまとめることができます。

要点:
- 評価は `1-5` 点で、整合・音質・総合魅力を考慮して行う。

論文全体での役割:
- pairwise win/loss だけでなく、絶対評価の平均も報告できるようにしている。

具体例・直感:
- Figure 1 の勝率だけでなく、Table 1 の `MOS` もこの設計から出てくる。

^sec04-37

### 第38文
sentence_id: sec04-38

> Each comparison is performed by three different raters, totaling 303 ratings per model comparison.

日本語訳:
- `各比較は 3 人の異なる評価者によって行われ、1 つのモデル比較あたり合計 303 件の評価になる。`

解説:
`101` prompt に対して、それぞれ `3` 人が評価するので、

$$
101 \times 3 = 303
$$

です。音楽評価は主観のブレが大きいので、複数人で平均化するのはかなり重要です。

要点:
- 1 モデル比較あたり `303 ratings` を確保する。

論文全体での役割:
- rater ごとの主観差を平均化する。

具体例・直感:
- 1 人だけの評価だと偶然の好みが強く入るので、`3 raters` でならす。

^sec04-38

### 第39文
sentence_id: sec04-39

> From these ratings, we compute a win rate metric which is defined as𝑤𝑖𝑛/(𝑤𝑖𝑛 + 𝑙𝑜𝑠𝑠).

日本語訳:
- `これらの評価から、win/(win + loss) と定義される win rate 指標を計算する。`

解説:
ここでいう `win rate` は、**tie を分母から除外した勝率**です。つまり、

$$
\text{win rate} = \frac{\text{win}}{\text{win} + \text{loss}}
$$

です。tie が多い比較でも、勝敗がついた分だけで「どちらが優勢か」を見られる利点があります。

要点:
- `win rate` は `tie` を除いた勝率である。

論文全体での役割:
- `5.2` の human evaluation 結果の読み方を定義している。

具体例・直感:
- tie が多いなら比較が難しいという別情報も残しつつ、勝敗だけの優劣も計算できる。

^sec04-39

### 第40文
sentence_id: sec04-40

> 4.4.

日本語訳:
- `4.4 チェックポイント選択。`

解説:
この節は、RL 学習のどの時点の checkpoint を最終モデルとして採用するかを説明する節です。RL では後半で reward over-optimisation が起こりやすいので、checkpoint 選択はかなり重要です。

要点:
- `4.4` は early stopping と checkpoint 選択の節である。

論文全体での役割:
- 結果で使われる `MusicRL-R / U / RU` の採用時点を定義する。

具体例・直感:
- 最後の step が最良とは限らないので、どこで止めるかを明示する必要がある。

^sec04-40

### 第41文
sentence_id: sec04-41

> Checkpoint selection For all RL-finetuned models, we select the best checkpoint by inspecting the quantitative results and listening to the music generations.

日本語訳:
- `すべての RL 微調整モデルについて、最良の checkpoint は、定量結果を確認し、さらに生成音を実際に聴くことで選ぶ。`

解説:
ここは実務的で大事です。著者たちは、数値だけで checkpoint を決めていません。

- `MuLan`
- `quality`
- `preference score`

などの推移を見つつ、**実際に試聴**して選んでいます。音楽生成では、数値上は良く見えても聴感上は崩れていることがあるので、耳での確認は合理的です。

要点:
- checkpoint は定量結果と実聴の両方で選ぶ。

論文全体での役割:
- reward over-optimisation を避けながら、最終モデルを選ぶ方針を示す。

具体例・直感:
- RL は後半で崩れることがあるので、「一番後ろの checkpoint」を自動採用しない。

^sec04-41

### 第42文
sentence_id: sec04-42

> ForMusicRL-R, MusicRL-U, andMusicRL-RU we respectively choose the checkpoint after 10,000 training steps, 2000 training steps, and 1000 training steps.

日本語訳:
- `MusicRL-R、MusicRL-U、MusicRL-RU については、それぞれ 10,000 step、2,000 step、1,000 step 後の checkpoint を採用する。`

解説:
採用した時点は、

- `MusicRL-R`: `10,000 steps`
- `MusicRL-U`: `2,000 steps`
- `MusicRL-RU`: `1,000 steps`

です。これは `4.2` の説明とよく整合しています。`MuLan + quality` を使う `R` は比較的長く育てられる一方、`user preference reward` を使う `U` や `RU` は早い段階で過最適化しやすいため、短めで止めています。

要点:
- `R` は長め、`U` と `RU` は短めの step で採用する。

論文全体での役割:
- 各モデルの最終比較に使う checkpoint を具体的に確定する。

具体例・直感:
- あなたの `SSM` reward RL でも、構造 reward は長めに、嗜好 reward は短めに early stop する設計が有力である。

^sec04-42

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
