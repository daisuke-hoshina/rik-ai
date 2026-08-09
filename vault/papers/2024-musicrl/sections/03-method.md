---
paper_id: paper-2024-musicrl
section_id: method
section_order: 3
title: Method
status: draft
coverage_status: user_authored_note
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Method

## 精読

最初にだけ正直に言うと、著作権の都合で **節の全文をそのまま長く連続引用**はできません。代わりに、**各文から「短い要点フレーズ」を引用（`...` で省略）→ その文の意味を丁寧に解説**する形で整理します。

## 3.1 MusicLM

### 1

> “MusicLM ... is an autoregressive model ... generating music from text ...”
>
> **解説：**
> `MusicLM` は「テキスト（説明文）→ 音楽」を作る**自己回帰（autoregressive）**モデルです。自己回帰とは、音をトークン列として、左から順に「次トークン」を予測して生成する方式で、`LLM` と同型の発想です。

---

### 2

> “Following ... AudioLM ... relies on two ... audio representations ...”
>
> **解説：**
> `AudioLM` の設計を踏襲し、MusicLM は生成に **2 種類の表現**を使います。ここが音楽生成の肝で、「構造」と「音質」を分担させます。

---

### 3

> “semantic tokens ... quantized representations ... w2v-BERT ...”
>
> **解説：**
> 1 つ目は **semantic tokens（意味トークン）**です。`w2v-BERT` のような**マスク言語モデル系**で得た表現を**量子化（quantize）**して離散化したものです。
> 直感的には、「音の意味・内容・大まかな流れ」を表す“粗い骨格”に近い役割をします。

---

### 4

> “acoustic tokens ... produced by ... SoundStream ...”
>
> **解説：**
> 2 つ目は **acoustic tokens（音響トークン）**です。`SoundStream` のような**ニューラル音声コーデック**が出す離散トークンです。
> こちらは「波形に近い情報」、つまり**音質に直結**する側を担います。

---

### 5

> “semantic tokens ensure ... long-term structural coherence ...”
>
> **解説：**
> 意味トークンは、生成の**長期的な構造的一貫性**を支える、と言っています。曲としてのまとまり、展開、セクション感などを担う側です。
> あなたの研究で言う「長期構造（セクション・反復・階層）」の土台に相当する話です。

---

### 6

> “acoustic tokens allow for high-quality synthesis.”
>
> **解説：**
> 音響トークンは、**高品質な合成（synthesis）**を可能にします。
> つまり「長期構造は semantic、音の細部品質は acoustic」という役割分担になっています。

---

### 7

> “SoundStream uses residual vector quantization (RVQ) ...”
>
> **解説：**
> `SoundStream` は **RVQ（Residual Vector Quantization）** という方式で、高ビットレート、つまり情報量の多い再構成を実現します。

---

### 8

> “a stack of vector quantizers ... each ... operates on the residual ...”
>
> **解説：**
> `RVQ` は「量子化器（VQ）を何段も積む」方式で、
>
> - 1 段目で大まかに表現し、復元誤差（residual）が残る
> - 2 段目はその残差をさらに量子化する
> - これを繰り返す
>
> という **段階的に細部を追加していく** 圧縮です。

---

### 9

> “imposing a hierarchical structure on the acoustic tokens.”
>
> **解説：**
> この段階構造により、`acoustic tokens` 自体が **階層（coarse → fine）** を持つようになります。
> 後で出てくる `coarse acoustic tokens` / `fine acoustic tokens` は、この構造を指しています。

---

### 10

> “MusicLM relies on MuLan ... joint music-text ... for conditioning ...”
>
> **解説：**
> MusicLM はテキスト条件付け（conditioning）に **MuLan** を使います。MuLan は、音楽とテキストを対照学習で同一埋め込み空間に乗せるモデルです。
> 要するに、テキストを「音楽と整合するベクトル表現」にして、生成を誘導します。

---

## 3-stage 構成の説明

### 11

> “introduced as a 3-stage Transformer-based autoregressive model.”
>
> **解説：**
> 元々の MusicLM は **3 段階（3-stage）** の自己回帰 Transformer として提示されました。ここから各段階の役割を説明します。

---

### 12

> “The first stage learns the mapping between MuLan and semantic tokens.”
>
> **解説：**
> 第 1 段階は、`MuLan`（テキスト条件）から **semantic tokens** を出す、あるいは対応付けを学ぶ段階です。
> つまり「テキスト → 意味骨格」を作るところです。

---

### 13

> “The second stage predicts ... coarse acoustic tokens ... from MuLan and semantic tokens.”
>
> **解説：**
> 第 2 段階は、`MuLan` と `semantic tokens` を条件にして、`SoundStream RVQ` の**最初の数レベル**、すなわち **coarse acoustic tokens** を予測します。
> これは「骨格（semantic）に沿って、荒い音響の形を付ける」段階です。

---

### 14

> “The last stage predicts ... fine acoustic tokens ... from coarse acoustic tokens.”
>
> **解説：**
> 第 3 段階は、`coarse` から残りの RVQ レベル、つまり **fine acoustic tokens** を予測します。
> これは「最後の音質仕上げ（細部復元）」担当だと読むと分かりやすいです。

---

## MusicRL が RL 微調整でどこを触るか

### 15

> “For the purpose of RL finetuning, we choose to optimise the semantic and coarse acoustic ... stages ...”
>
> **解説：**
> RL 微調整では **semantic と coarse acoustic の段階**を最適化対象に選ぶ、と言っています。
> 理由はこの 2 つが、
>
> - 音質
> - テキスト整合
> - 全体の好ましさ（appeal）
>
> に効くからです。
>
> 直感的には、`fine acoustic` は「波形の最終仕上げ」で、RL で触ると不安定になりやすく、計算も重い。一方、`semantic` / `coarse` は「曲としての良さ」と「大枠の音質」を動かせるレバーになっている、という理解です。

---

### 16

> “jointly optimizing semantic and coarse acoustic ... using a single autoregressive stage ... frame-interleaved ...”
>
> **解説：**
> `semantic` と `coarse acoustic` を別々のモデルで最適化すると RL が面倒になります。そこで、**1 つの自己回帰段**で、**フレーム単位に交互（interleaved）**に並べた token 列を扱う設計に変えます。
>
> イメージは、
>
> ```text
> [sem_t1, coarse_t1, sem_t2, coarse_t2, ...]
> ```
>
> のように“交互の列”にして、1 本の policy として RL する形です。

---

### 17

> “this approach increases modeled token sequence length.”
>
> **解説：**
> 交互に並べると、当然トークン列は長くなります。`semantic` 列と `coarse` 列を結合するからです。
> 自己回帰 Transformer は系列長が伸びるほど計算が重く、学習も難しくなるので、次の工夫につながります。

---

### 18

> “We address this with a hierarchical transformer ...”
>
> **解説：**
> 長い系列を扱うために **hierarchical transformer** を使う、と言っています。
> 一般には、
>
> - 粗い時間解像度で長距離依存を見る
> - 細かい時間解像度で局所を詰める
>
> という多段処理で、長系列の計算を現実的にします。

---

### 19

> “instead of ... fine acoustic modelling stage ... we use Soundstorm ... efficient parallel generation.”
>
> **解説：**
> 元の第 3 段階、つまり `fine acoustic` の自己回帰生成をそのまま使わず、**Soundstorm** という並列生成系を使って効率化すると言っています。
> つまり最終仕上げは「RL でいじる対象」から外しつつ、「生成速度・コスト」は別方式で改善しているわけです。

---

### 20

> “For simplicity ... we refer only to ... interleaved semantic and coarse acoustic tokens ... can be finetuned with RL.”
>
> **解説：**
> ここは重要な注意書きです。この論文の中で「`MusicLM`」と言うとき、**元の完全な 3-stage 全部**ではなく、RL で微調整する対象、つまり **interleaved（semantic + coarse）自己回帰段**のことを指す、と定義しています。
> 元論文の MusicLM と、この論文内の「MusicLM」の指し方が少しズレるので、読みながら混乱しやすいポイントです。

---

## 3.1 と SSM 報酬の接続

この 3.1 をあなた視点で読むと、MusicRL が RL で触っているのは実質

- 「長期整合・展開に効く」**semantic 側**
- 「大枠の音質・整合に効く」**coarse acoustic 側**

です。

なので、あなたの **SSM 由来の長期構造報酬**は、まさにこの「semantic 側の長期一貫性」に作用させたい報酬として筋が良いです。逆に、`fine acoustic` のような最終波形の細部を RL で直接いじらないのも、かなり合理的だと読めます。

### なぜ semantic 側がよいか

- 論文自身が、`semantic tokens` は **long-term structural coherence** を担うと言っている。
- `coarse` / `fine acoustic` は主に **音質・音色・細部**寄りなので、SSM を直接当てると「構造報酬のために音響側を歪める」副作用が出やすい。
- したがって、長期構造指標を reward にするなら、まずは `semantic` 側へ寄せて設計するのが自然である。

### 実装イメージ

- 生成した `semantic + coarse` 列のうち、**semantic フレームだけ**を取り出す。
- それを小節単位の表現へ集約する。
  例: 小節ごとの平均埋め込み、token histogram、固定長ベクトル化。
- その小節系列から `SSM` を作り、`novelty`、`lag energy`、`hierarchy` などの指標を計算する。
- そのスコアを **sequence-level reward** として使い、policy gradient / PPO 側に流す。

これは MusicRL の「系列全体に報酬を付ける」という流れとかなり整合的です。

### 先回りしておく落とし穴

- `SSM` 指標は構造の一部しか見ないので、単独最適化するとハックされうる。
- したがって MusicRL 流に、最低限の `text-adherence` や quality、あるいは `KL` 正則化のような制約は別で残した方が安定する。
- つまり最初の設計としては、「`semantic` 側へ SSM reward を入れつつ、他の重要軸は下げない」が最も筋が良い。

---

## 3.2 RL fine-tuning procedure

ここは、**LLM の RL 微調整でよくある定式化**を、そのまま音楽トークン生成に当てはめています。

### 1

> “standard formulation of RL ... finetuning large language models ... (Ziegler et al., 2019)”
>
> **解説：**
> `LLM` を RL で微調整するときの標準形、典型的には *policy + value baseline + KL penalty* を使う、という宣言です。音楽でも「トークン列生成」なので、そのまま持ち込めます。

---

### 2

> “Figure 2 illustrates the RL training loop.”
>
> **解説：**
> 図 2 は、「caption（プロンプト）→ MusicLM が音を生成 → reward 関数で採点 → その報酬が上がるように微調整」というループを示す図です。`Related Work` で出てきた `generate-and-rank` とは違い、ここでは**モデル自体を更新していく**のが本筋です。

---

### 3

> “The agent acts according to its policy πθ ... θ ... parameterize the policy.”
>
> **解説：**
> ここでの「エージェント」は生成モデルそのものです。
>
> - $\pi_\theta$: 方策（policy）で、「次にどのトークンを出すかの確率分布」を出すモデル
> - $\theta$: その重み（パラメータ）

---

### 4

> “The policy is an autoregressive model ... input a0,...,a_{t−1} ... outputs a probability distribution ...”
>
> **解説：**
> 自己回帰なので、時刻 $t$ では「これまで出したトークン列」$a_0, \dots, a_{t-1}$ を見て、次トークンの確率分布を返します。
> 完全に `LLM` の次トークン予測と同じ見方でよいです。

---

### 5

> “a_t ∼ πθ(.|a0 ... a_{t−1})”
>
> **解説：**
> その分布から実際にトークン $a_t$ をサンプルして進めます。温度サンプリングなどがここに入ります。
> つまり、「行動（action）」=`選ぶトークン` という対応づけです。

---

### 6

> “aims at maximizing E_{πθ}[ Σ_t r(a0 ... a_t) ] ... r ... reward function.”
>
> **解説：**
> 目的は **期待累積報酬** を最大化することです。報酬 $r$ は任意に設計でき、ここに
>
> - `MuLan`（テキスト整合）
> - `quality`（音質）
> - `user preference reward model`（嗜好）
>
> などが入ります。
>
> ここで $r$ が「prefix $a_0 \dots a_t$ に対して定義される」書き方になっているのがポイントです。途中でも報酬を付けられる一般形になっていて、実装上は最後にまとめて付ける形も、途中へ小さく配る形も両方取れます。

---

### 7

> “KL regularized version of the REINFORCE algorithm ...”
>
> **解説：**
> 学習アルゴリズムは **REINFORCE（方策勾配）** に **KL 正則化** を足したものです。
>
> - `REINFORCE`: 報酬が高かったサンプル列の確率を上げる
> - `KL` 正則化: 元のモデルから離れすぎないようにする
>
> つまり「良い方向へ寄せたいが、元の MusicLM の能力を壊したくはない」という設計です。

---

## ここから式 $J(\theta)$ の意味

### 8

> “Given a trajectory (a_t)^T_{t=0} ... s_t=(a0...a_{t−1}) ... objective ...”
>
> **解説：**
>
> - **trajectory**: 生成されたトークン列全体
> - **$s_t$**: 時刻 $t$ の状態で、それまでの生成履歴（prefix）
>
> この記法にして、方策勾配の目的関数 $J(\theta)$ を書いています。

---

### 9

> “Σ_t log πθ(a_t|s_t) ( Σ_{i=t}^T r(s_i) − Vφ(s_t) )”
>
> **解説：**
> これが「**報酬が高かった行動の確率を上げる**」部分です。
>
> - $\log \pi_\theta(a_t \mid s_t)$: その時刻に実際に選んだトークンの log 確率
> - $\sum_{i=t}^T r(s_i)$: 時刻 $t$ 以降の累積報酬（return）
> - $V_\phi(s_t)$: baseline
>
> したがって括弧内は **return - baseline** で、一般に **advantage** と呼ばれます。
>
> - advantage $> 0$: その選択の確率を上げる
> - advantage $< 0$: その選択の確率を下げる

---

### 10

> “− α Σ_t Σ_{a∈A} [ log( πθ(a|s_t) / πθ0(a|s_t) ) ]”
>
> **解説：**
> これは「**参照モデル $\pi_{\theta_0}$ から離れすぎると罰する**」項です。
>
> - $\pi_{\theta_0}$: 初期の `MusicLM`、つまり元の方策
> - $\alpha$: 罰の強さ
> - $A$: 行動空間、つまり取り得るトークン集合
>
> 紙面上は log 比の総和として書かれていますが、著者が言いたい意味は明確に **KL regularization** です。各時刻の分布が初期モデルと大きく違う方向へ動くのを抑えます。

---

### 11

> “J(θ) = (1 − α)[…] − α[…]”
>
> **解説：**
> ここでは単純に、「報酬最適化」と「元モデルからの乖離抑制」を **トレードオフ** させています。
> $\alpha$ を大きくするとより保守的、小さくするとより攻めるが崩れやすい、という理解でよいです。

---

## baseline（価値関数）の意味

### 12

> “Vφ ... used to decrease the variance ... trained to estimate the mean return ...”
>
> **解説：**
> `REINFORCE` は分散が大きく、学習がブレやすいので、**baseline（価値関数）**を入れて安定化します。
> $V_\phi(s_t)$ は「この状態から先、平均するとどれくらい報酬が取れそうか」を予測します。つまり **mean return** の推定器です。

---

### 13

> “min_φ E_{πθ} Σ_t ( Σ_{k=t}^T r(s_k) − Vφ(s_t) )^2”
>
> **解説：**
> 価値関数は、教師信号として **実際に得た return** を使い、二乗誤差で回帰します。
>
> - ターゲット: $\sum_{k=t}^T r(s_k)$
> - 予測: $V_\phi(s_t)$

---

### 14

> “Both the policy and the value function are initialized ... MusicLM checkpoint ... θ0.”
>
> **解説：**
> 方策（生成モデル）だけでなく、価値関数も含めて **MusicLM の初期チェックポイント $\theta_0$ から初期化**して開始します。
> ゼロから RL を回すのではなく、元の能力を保ちながら「好みの方向へ寄せる」という、RLHF 的な作法です。

---

## 3.2 と SSM reward の接続

この節の枠組みだと、あなたの **SSM 系の複数指標**は全部 $r(\cdot)$ の中に入ります。
ただし SSM 系は性質が混ざるので、**「最終だけ」+「途中にも配る」** のハイブリッドがいちばん自然です。

### まず大枠: 報酬を 2 階建てにする

- **terminal / episode-level reward**:
  曲全体が出たあとに 1 回だけ入る報酬。`lag_hierarchy_index`、長期反復の健全性、全体構造の目標一致などはこちら向きです。
- **shaping / prefix-level reward**:
  生成途中の prefix にも小さく加点・減点する報酬。`novelty curve` の適正範囲、短周期反復の早期抑制、境界過密の防止などはこちら向きです。

この 2 つを合わせて、

$$
R_{\mathrm{total}} = \lambda_T R_{\mathrm{terminal}} + \sum_t \lambda_S r_{\mathrm{shaping}}(t)
$$

のように置くのが自然です。

### prefix 側の SSM をどう作るか

素直なやり方は、prefix ごとに SSM を作って、**差分報酬**にすることです。

- $t$ 小節まで生成したら、小節特徴列 $F_{1:t}$ を作る
- そこから `SSM` $S_{1:t,1:t}$ を計算する
- 指標 $m(F_{1:t})$ を計算する
- shaping 報酬を

$$
r_t = m(F_{1:t}) - m(F_{1:t-1})
$$

と置く

こうすると、増分だけを報酬にできるので、同じ性質で二重取りするハックを避けやすいです。

### どの指標を terminal に寄せるか

全体統計に近いものは terminal 寄りに置く方が安全です。

- `lag_hierarchy_index`
- `16+ lag energy`
- 全体構造の目標一致（たとえば AABA らしさ）

逆に、局所でも意味が安定しやすいものは shaping に向いています。

- `novelty` の適正レンジ
- boundary 過密の抑制
- `4` 小節周期の過剰突出の早期抑制

### RL 的な読み替え

- MusicRL がやっているように、最初は **KL を強め** にして始める方が、構造ハックや崩壊を防ぎやすい。
- reward は単純な足し算だけでなく、最低限守るべき品質や整合については **下限制約** として扱う方が安定する。
- したがって、あなたの設計としては「semantic 側で SSM reward を計算しつつ、他の重要軸は `KL` や制約で守る」が最も MusicRL と相性が良い。

---

## 3.3 Reward functions

3.3 は、**RL で最大化する「報酬」をどう作ったか** の核心です。ここでは `text adherence`、`acoustic quality`、`user preference` の 3 系統を順に作っています。

### Text adherence（テキスト整合）

> “reward model for text adherence ... pretrained MuLan ... embeddings”
>
> **解説：**
> `MuLan` という既存の学習済みモデルを使って、「テキストにどれだけ合っているか」を**報酬として数値化**します。MuLan は音とテキストを同じ埋め込み空間に置くモデルです。

> “MuLan is a contrastive audio-text embedding model ... weakly-associated ... text annotations”
>
> **解説：**
> `MuLan` は対照学習（contrastive learning）で、音楽クリップと自由文アノテーションを使って学習されています。ここで重要なのは、厳密な 1 対 1 キャプション対ではなく、**弱い対応関係（weakly-associated）**でも学習できる設計だという点です。

> “compute the cosine similarity ... [−1; 1] ... MuLan score”
>
> **解説：**
> テキスト埋め込みと生成音の埋め込みの**コサイン類似度**を計算し、その値域は $[-1, 1]$ です。これを `MuLan score` と呼びます。方向が近いほど `+1` に近くなり、「内容が合っている」と見なします。

> “models generate 30-second ... MuLan ... 10-second ... divide ... into three segments ... average”
>
> **解説：**
> ただし MuLan は 10 秒クリップで学習されているのに、生成は 30 秒です。そこで 30 秒を **10 秒 × 3 区間**に分け、各区間の `MuLan score` を計算して平均します。
> これは「評価器が想定する長さ」と「実際の生成長」のミスマッチを、**分割評価して平均**する実務的な解決法です。

### Acoustic quality（音質）

> “acoustic quality ... professional recording ... contaminated with artifacts”
>
> **解説：**
> 音質とは、「プロ録音っぽく聴こえるか」「アーティファクトや歪みがあるか」という軸として定義されています。

> “reference-free quality estimator ... predict ... Mean Opinion Score (MOS ... 1 to 5) ... 20 second”
>
> **解説：**
> 音質は、**reference-free** の品質推定器で測ります。入力は 20 秒の音楽クリップ、出力は人間の **MOS（1〜5）** を予測するスコアです。つまり「人間が付ける音質点」を自動推定器で近似しているわけです。

> “train ... mix of human-created and MusicLM-generated ... rated by 3 raters”
>
> **解説：**
> この推定器は教師ありで訓練されます。教師データは、
>
> - 人間が作った音源
> - `MusicLM` が生成した音源
>
> の混合データに対して、各クリップを **3 人** が評価したものです。

> “raters ... judge only the acoustic quality ... avoid confounding ... musicality”
>
> **解説：**
> 評価者には「**音質だけ**を見る」よう依頼し、`musicality` と混ざらないようにしています。これは報酬の意味をできるだけ分離する工夫です。

> “refer to this metric as the quality score”
>
> **解説：**
> この MOS 予測値を `quality score` と呼びます。

> “generate 30-second ... compute ... first 20 seconds ... last 20 seconds ... average”
>
> **解説：**
> 生成は 30 秒なので、**先頭 20 秒**と**末尾 20 秒**で `quality score` を出し、その平均を使います。完全に分割するというより、「20 秒評価器」を 30 秒へ折衷的に適用している形です。

### User preferences（ユーザ嗜好）

> “deploy ... MusicLM ... AITK web-based interface ... large scale userbase”
>
> **解説：**
> `MusicLM` を **AI Test Kitchen（AITK）** の Web UI で一般ユーザに提供し、大規模ユーザベースからフィードバックを集めます。

> “collect feedback through pairwise comparisons ... generate two 20s ... assign a trophy”
>
> **解説：**
> フィードバックは **pairwise comparison** です。ユーザがプロンプトを書いたら、**20 秒の候補を 2 つ**生成し、好みの方にトロフィーを付けてもらいます。絶対評価よりノイズが少ない、RLHF の定番設計です。

> “absence of specific instructions ... not to bias users ... overall subjective taste”
>
> **解説：**
> 重要なのは、ユーザに「何を基準に選べ」とは指示しないことです。音質だけや text-adherence だけに誘導せず、**総合的な主観**をそのまま取る狙いがあります。

> “only consider preferences ... listen to both generations”
>
> **解説：**
> 2 つとも聴いた比較だけを採用します。片方しか聴いていないようなノイズ比較を除くためです。

> “After filtering ... dataset ... 300,000”
>
> **解説：**
> フィルタ後、pairwise preference dataset は **300,000 件** になります。

> “minimizes the biases ... human raters ... Appendix C”
>
> **解説：**
> 著者らは、このデータ収集方法が、少数のラボ評価者に依存するバイアスを減らすと主張しています。

### Reward model（嗜好報酬モデル）の学習

> “takes as input ... caption’s text and ... audio tokens ... outputs a scalar score”
>
> **解説：**
> 嗜好を reward として使うために、**reward model** を学習します。入力は **caption の text + audio tokens**、出力は **スカラー 1 個**です。

> “trained with a Bradley-Terry Model ... enables learning ... ELO score from pairwise preferences”
>
> **解説：**
> 学習には **Bradley–Terry** 型のペア比較モデルを使います。直感的には、各候補に「好まれやすさ」の 1 次元スコアを割り当て、その差から「どちらが選ばれるか」を当てる形です。

> “initialized with the MusicLM checkpoint ... starting from scratch ... not ... better than chance”
>
> **解説：**
> 報酬モデルは **MusicLM の checkpoint で初期化**します。ゼロから学習すると、好み予測がチャンスレベルを超えなかったからです。

ここで `chance level` と言っているのは、**RL 後の生成モデルではなく、reward model 自体の preference prediction accuracy** のことです。つまり、

- `MusicLM` 初期化なしの reward model:
  「人間が A と B のどちらを選ぶか」をほぼ当てられず、`50%` 前後にとどまる
- `MusicLM` 初期化ありの reward model:
  音楽理解の基礎表現を持った状態から始められるので、意味のある preference prediction ができる

という対比です。

この点は誤解しやすいので、具体的に整理しておきます。

- 報酬モデルはタスクとしては `MusicLM` と別物です。`MusicLM` は次トークン生成モデル、reward model はスカラー採点器です。
- ただし、入力はどちらも **text + audio token sequence** であり、必要な表現もかなり近いです。
- そのため実装上は、**MusicLM の Transformer 本体の重みを土台として流用し、その上に reward head を付けた別モデル**として作れます。

直感的には、

- `MusicLM` 本体: 音楽トークン列と言語条件を理解する大きな特徴抽出器
- reward model: その特徴抽出器の上に「好まれやすさ」を読む head を載せた採点器

という関係です。

from scratch が難しいのは、reward model が単に二択を覚えるだけではなく、

- どの token pattern が不自然か
- どの展開がジャンルらしいか
- caption と音の対応をどう見ればよいか

といった **音楽理解の基礎表現**を必要とするからです。MusicLM 初期化は、その基礎表現を最初から持たせるための工夫だと読むと分かりやすいです。

したがって、この記述から直接言えるのは「**from scratch の reward model では RL に渡す報酬がほぼノイズになる**」ということです。`from scratch で RL した生成モデルが chance level だった` とまでは、この箇所だけでは断定しない方が正確です。

> “split ... train ... 285,000 ... evaluation ... 15,000”
>
> **解説：**
> データは train `285,000` / eval `15,000` に分けています。

> “After training for 10,000 steps ... batches of 32 pairs ... achieves 60% ... accuracy ... Figure 6”
>
> **解説：**
> `32` ペア / batch で `10,000` steps 学習し、評価で **60% accuracy** を達成します。ここでの accuracy は、「ペア比較で reward model が人間が選んだ方を当てる割合」です。

### 報酬モデルの事前チェック（人間同士の一致率）

> “internal ... human evaluation on 156 audio comparisons ... 60% ... aligned”
>
> **解説：**
> ユーザデータ中の `156` 比較について内部人間評価を行うと、**60% 一致**だったと述べています。

> “comparable to ... reward model ... low agreement ... subjectivity ...”
>
> **解説：**
> この一致率が reward model の 60% 精度と同程度だ、という点から、「そもそも音楽の好みは人間同士でもかなりブレる」と解釈しています。

> “compared to ... summarization ... 73-77% ...”
>
> **解説：**
> 要約の嗜好データでは一致率が `73–77%` ともっと高い、という既存研究と比べて、音楽の主観性を強調しています。

> “When finetuning ... average the scores ... first and last 20 seconds”
>
> **解説：**
> user preference reward で RL 微調整するときも、30 秒生成に合わせて **先頭 20 秒と末尾 20 秒の score 平均**を使います。`quality score` と同じく、評価器の想定長さと生成長のミスマッチを吸収する工夫です。

### 3.3 から得られる SSM reward 設計上の示唆

この節から、そのまま SSM reward に移植できる型が少なくとも 3 つあります。

- **長さのミスマッチは、分割して平均する**:
  MuLan の `10` 秒評価を `30` 秒生成へ合わせる考え方は、長い楽曲に対する SSM 指標を安定に使うときにもそのまま使えます。
- **評価軸を意図的に分離する**:
  `quality` では音質だけを見せて `musicality` と混ぜないようにしていました。SSM reward でも「構造だけを見る」設計を意識した方が、報酬の意味が崩れにくいです。
- **嗜好信号はノイズが大きい前提で扱う**:
  reward model の精度が `60%` でも、人間同士の一致率も同程度なら、十分に使える signal だと考えられます。完璧一致を要求しない、という姿勢が重要です。

## 全体の流れ

- 3.1 前半では、MusicLM が `semantic tokens` と `acoustic tokens` を分担させる設計であることを説明しています。前者は長期構造、後者は音質を主に担います。
- 中盤では、元の MusicLM が `MuLan -> semantic -> coarse acoustic -> fine acoustic` という 3-stage 構成を持つことを整理しています。
- 後半では、MusicRL が RL で触る対象を `semantic + coarse acoustic` に絞り、それを interleaved な 1 本の自己回帰 policy として最適化する形へ作り替えていることを述べています。
- 3.2 では、その生成モデルを policy と見なし、`REINFORCE + value baseline + KL regularization` で reward 最大化する標準的な RL 微調整の形を導入しています。
- 3.3 では、実際に最大化する reward を `MuLan`、`quality predictor`、`user preference reward model` から構成し、それぞれ長さのミスマッチや主観性の強さに対する具体的な工夫を入れていることを説明しています。
- あなたの文脈では、`SSM` のような長期構造 reward をまず `semantic` 側に効かせ、報酬は terminal と shaping の 2 階建てで設計する、という読みがもっとも自然です。
