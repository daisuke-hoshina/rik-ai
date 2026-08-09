---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: preliminaries
section_order: 2
title: Preliminaries
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 16
created: 2026-04-19
updated: 2026-04-19
---

# Preliminaries

この **2 Preliminaries** は、この論文の土台です。流れとしては

1. まず普通の言語モデルと SFT を定義する
2. 次に、SFT の最大尤度学習だけでは人間の好みとずれることがあると説明する
3. その後、RLHF 的な「期待報酬最大化 + KL 正則化」の目的関数を導入する

という構成になっています。式(1)〜(4)は 2–3 ページにあります。

## 精読

### 第1文
sentence_id: sec02-01

> “Given a prompt $x \in \Sigma^*$, a language model $\pi_\theta$ is a distribution over the responses $y \in \Sigma^*$, where $\Sigma$ is the alphabet.”

**和訳**
プロンプト $x \in \Sigma^*$ が与えられたとき、言語モデル $\pi_\theta$ は、応答 $y \in \Sigma^*$ の上の確率分布である。ここで $\Sigma$ はアルファベットである。

**解説**
まず記号の意味を整理しています。
* $\Sigma$: 使える記号の集合（たとえば文字、サブワード、トークンなど）
* $\Sigma^*$: その記号を並べて作れる**あらゆる有限長列**
* $x$: 入力プロンプト
* $y$: 出力応答
* $\pi_\theta$: パラメータ $\theta$ を持つ言語モデル

つまりこの文は、**「言語モデルとは、入力 $x$ を受け取ると、どんな応答 $y$ をどれくらい出しそうかを確率で表すもの」**と言っています。ここで “distribution” と言っているのが大事で、言語モデルは 1 個の答えだけを持つのではなく、たくさんの候補文に確率を割り当てます。なお脚注では、alphabet は「有限で空でない集合」と説明されています。

> “As is standard, we parameterize the conditional distribution over responses given a prompt as an autoregressive language model $\pi_\theta(y \mid x)$ parameterized by $\theta$ as,”

**和訳**
通常どおり、プロンプトが与えられたときの応答の条件付き分布を、パラメータ $\theta$ を持つ自己回帰型言語モデル $\pi_\theta(y \mid x)$ として表す。

**解説**
ここでは「言語モデルの中身」を説明しています。**autoregressive（自己回帰）** とは、**出力文を 1 トークンずつ左から順に生成する**という意味です。

つまり、文全体をいきなり一括で出すのではなく、
* まず 1 トークン目
* 次に、それまでに出したトークンを見て 2 トークン目
* 次に 3 トークン目
というふうに順番に確率を掛け合わせていきます。

**式 (1)**
$$
\pi_\theta(y \mid x) = \pi_\theta(\mathrm{EOS} \mid y, x) \prod_{t=1}^{T} \pi_\theta(y_t \mid y_{<t}, x) \tag{1}
$$

**解説**
これが自己回帰分解です。
* $y = (y_1, y_2, \dots, y_T)$ を応答列とすると
* 各位置 $t$ のトークン $y_t$ の確率を順に掛け合わせ
* 最後に EOS（文の終わり）を出す確率も掛ける
という形です。

たとえば応答が “I agree” の 2 トークン列だとすると、概念的には
$$ \pi_\theta(y \mid x) = \pi_\theta(\text{“I”} \mid x) \cdot \pi_\theta(\text{“agree”} \mid \text{“I”}, x) \cdot \pi_\theta(\mathrm{EOS} \mid \text{“I agree”}, x) $$
のようなイメージです。つまり、**文全体の確率 = 各ステップでその次のトークンを選ぶ確率の積**というのが自己回帰モデルです。

> “where EOS $\notin \Sigma$ is a distinguished end-of-sequence token.”

**和訳**
ここで EOS は $\Sigma$ には含まれない、特別な end-of-sequence トークンである。

**解説**
EOS は「ここで文が終わります」という特殊記号です。重要なのは、EOS が普通の語彙トークンとは別扱いだという点です。だから $\Sigma$ の中の通常トークン列に EOS を足して、モデルは「何を出すか」だけでなく「いつ終わるか」も確率的に決めます。

^sec02-01

### 第2文
sentence_id: sec02-02

> “To deploy a language model to a downstream task, it is usually necessary to additionally fine-tune it on high-quality data.”

**和訳**
言語モデルを下流タスクで使うには、通常、高品質なデータで追加の fine-tuning を行う必要がある。

**解説**
ここで話題が「一般的な言語モデル」から「特定タスクへの適応」に移ります。事前学習済みモデルは一般的な文章能力はありますが、たとえば要約、対話、指示追従、コード生成、安全性重視の応答のような特定用途にうまく合わせるには、追加学習が必要です。それがここでいう **fine-tuning** です。

^sec02-02

### 第3文
sentence_id: sec02-03

> “Given a dataset of prompts and desired responses $(x, y) \sim D_{\mathrm{SFT}}$, the standard fine-tuning objective (to be maximized) is simply the log-likelihood of $D_{\mathrm{SFT}}$”

**和訳**
プロンプトと望ましい応答のデータセット $(x, y) \sim D_{\mathrm{SFT}}$ が与えられたとき、標準的な fine-tuning の目的関数（最大化するもの）は、単純に $D_{\mathrm{SFT}}$ の対数尤度である。

**解説**
ここで **SFT = Supervised Fine-Tuning** が出てきます。SFT では訓練データとして、入力 $x$ とそのとき出してほしい望ましい応答 $y$ のペアを用意します。そしてモデルがその $y$ を高確率で出すように学習します。

**式 (2)**
$$
J^{\mathrm{ML}}(\theta) = \mathbb{E}_{(x,y)\sim D_{\mathrm{SFT}}} \big[ \log \pi_\theta(y \mid x) \big] \tag{2}
$$

**解説**
これは **maximum likelihood（最大尤度）** の目的関数です。意味はとても単純で、**訓練データ中の望ましい応答 $y$ を、モデルがより高い確率で出すようにする**ということです。

$\log \pi_\theta(y \mid x)$ が大きいほど、モデルは「その正解応答 $y$ をもっともらしい」と見なしています。だからその期待値を最大化する、ということです。かなり直感的に言い換えると、SFT は**「この入力には、この出力を出しやすくなれ」**という学習です。

^sec02-03

### 第4文
sentence_id: sec02-04

> “We use $\pi_{\mathrm{SFT}}$ to refer to the language model fine-tuned with this objective on $D_{\mathrm{SFT}}$.”

**和訳**
この目的関数で $D_{\mathrm{SFT}}$ 上に fine-tune された言語モデルを $\pi_{\mathrm{SFT}}$ と呼ぶ。

**解説**
これは単なる記号の約束です。以降この論文では、元の一般モデルではなく、SFT 済みモデルを基準モデルとして扱います。その記号が $\pi_{\mathrm{SFT}}$ です。後で式(4)や DPO の式でも、この $\pi_{\mathrm{SFT}}$ が重要な比較対象になります。

^sec02-04

### 第5文
sentence_id: sec02-05

> “Such a fine-tuning approach can be effective for solving downstream tasks with language models.”

**和訳**
このような fine-tuning 手法は、言語モデルで下流タスクを解くうえで有効でありうる。

**解説**
まず著者は、SFT 自体を否定していません。SFT は実際にとても重要で、普通によく効きます。つまりこの節の主張は**「SFT はダメ」**ではなく、**「SFT は有効だが、それだけでは人間好みの最適化として不十分な面がある」**というものです。

^sec02-05

### 第6文
sentence_id: sec02-06

> “However, there is a disparity between the maximum-likelihood objective and the goal of the downstream task, which is to leverage the language model to generate high-quality responses, as judged by humans.”

**和訳**
しかし、最大尤度目的と下流タスクの目標との間にはずれがある。下流タスクの本当の目標は、人間が高品質だと判断する応答を言語モデルに生成させることである。

**解説**
ここが大事です。SFT の式(2)は「訓練データの正解文らしさ」を上げる目的でした。でも実際に私たちが欲しいのは、**人間から見て高品質な出力**です。この 2 つは似ているけれど、完全には同じではありません。この **objective mismatch** が、後で RLHF や DPO が必要になる理由です。

^sec02-06

### 第7文
sentence_id: sec02-07

> “This misalignment arises partly because the maximum-likelihood objective, Eq. (2), fails to distinguish between major and minor errors.”

**和訳**
この不整合は一部には、最大尤度目的である式(2)が、大きな誤りと小さな誤りを区別できないことから生じる。

**解説**
これは非常に重要な指摘です。最大尤度学習は、基本的には「正解データとどれだけ一致しているか」を見ます。でもそこでは、致命的な間違いと些細な表現の違いが、必ずしも人間の感覚どおりには区別されません。つまり SFT では、**“どの間違いがどれほど深刻か”**という人間側の価値判断が目的関数に入っていません。

^sec02-07

### 第8文
sentence_id: sec02-08

> “For instance, when fine-tuning a language model to perform summarization, a significant error might involve hallucination, while a minor one might involve a failure to employ the appropriate synonyms (Stiennon et al., 2020).”

**和訳**
たとえば要約タスクで言語モデルを fine-tune するとき、重大な誤りは hallucination かもしれないし、小さな誤りは適切な同義語を使えていないことかもしれない。

**解説**
ここは具体例です。要約で
* **hallucination**: 元文にない事実を勝手に付け足す → かなり重大
* **synonym の不適切さ**: もう少し自然な言い換えがあった → 比較的小さい誤り
人間から見ると、この 2 つは深刻さが全然違います。でも最大尤度学習は、その違いを直接は表現しません。これはまさに、**人間の品質評価をそのまま最適化しているわけではない**という話です。

^sec02-08

### 第9文
sentence_id: sec02-09

> “Training with the maximum-likelihood objective encourages the model to assign nonzero probability mass to all responses in $D_{\mathrm{SFT}}$, even those of lower quality.”

**和訳**
最大尤度目的で学習すると、モデルは $D_{\mathrm{SFT}}$ に含まれるすべての応答に、たとえ質が低いものでも 0 でない確率質量を割り当てるよう促される。

**解説**
これも重要です。SFT データには、完全無欠な応答だけでなく、まあまあ良い、少し不自然、望ましいがベストではないといった応答も含まれうります。最大尤度学習は、それら全部を「出すべきもの」として確率を上げようとします。つまり SFT は、**「データに入っている応答を再現する」**方向には強いですが、**「その中で特に高品質なものを強く選好する」**とは限らないわけです。この問題意識が、次の reward 最大化へつながります。

^sec02-09

### 第10文
sentence_id: sec02-10

> “To address this issue, one can optimize the expected reward of language model generations instead of using the maximum-likelihood objective.”

**和訳**
この問題に対処するために、最大尤度目的の代わりに、言語モデル生成の期待報酬を最適化することができる。

**解説**
ここで発想が切り替わります。SFT では「正解文を再現しやすくする」でした。ここからは、**モデルが実際に生成した出力に、高い reward が付くようにする**という目的に変わります。これはより直接的に**“人間が良いと思う出力を出させたい”**という目標に近いです。

^sec02-10

### 第11文
sentence_id: sec02-11

> “Consider a reward function $r(x, y)$, estimated from quality assessments performed by humans.”

**和訳**
人間が行った品質評価から推定された reward function $r(x,y)$ を考える。

**解説**
ここで reward function が導入されます。入力 $x$ と応答 $y$ を受け取って、その応答がどれくらい良いかを数値で返す関数が $r(x,y)$ です。この reward は、人間の評価をもとに作られます。つまり reward model は、人間の好みを近似する採点器です。

^sec02-11

### 第12文
sentence_id: sec02-12

> “The reward function assigns real values to prompt–response pairs; we will discuss in §3 how such a reward model can be learned from human feedback.”

**和訳**
reward function は prompt–response のペアに実数値を割り当てる。こうした reward model を人間フィードバックからどう学習するかは §3 で議論する。

**解説**
ここでは reward の形式だけを述べています。つまり $r(x,y)$ は高品質なら大きい値、低品質なら小さい値を返す実数関数です。この段階では「どう学習するか」はまだ先送りで、今はあくまで**“そういう reward があると仮定したら、どんな目的関数を書くか”**を準備しています。

^sec02-12

### 第13文
sentence_id: sec02-13

> “Our objective is to make sure that the responses generated by the language model have high quality.”

**和訳**
我々の目的は、言語モデルが生成する応答が高品質であるようにすることである。

**解説**
これはとても素朴ですが、本質的です。SFT では「データの応答を高確率にする」でした。ここではより直接的に、**生成された応答そのものの品質を上げたい**と言い直しています。

^sec02-13

### 第14文
sentence_id: sec02-14

> “Therefore, we can directly optimize the expected reward of the responses generated by the language model,”

**和訳**
したがって、言語モデルが生成する応答の期待報酬を直接最適化できる。

**解説**
ここで RLHF 的な目的関数のコアが出てきます。「高品質」を reward で数値化したなら、その平均値を上げればよい、という考えです。

**式 (3)**
$$
J_{\mathrm{RL}}(\theta) = \mathbb{E}_{x\sim D, y\sim \pi_\theta(\cdot \mid x)} \big[ r(x,y) \big] \tag{3}
$$

**解説**
これは**現在のモデル $\pi_\theta$ が実際に生成する応答の平均 reward**を表しています。読み方はこうです。
1. まず prompt $x$ をデータ集合 $D$ から取る
2. その $x$ に対して、今のモデル $\pi_\theta$ から応答 $y$ をサンプルする
3. その応答に reward $r(x,y)$ を付ける
4. その平均を最大化する
つまり、SFT が**「与えられた正解応答を真似る」**のに対して、式(3)は**「自分が出した応答の報酬を上げる」**という目的です。

> “where $D = \{x^{(n)}\}_{n=1}^{N}$ is a multiset of prompts.”

**和訳**
ここで $D = \{x^{(n)}\}_{n=1}^{N}$ は prompt の multiset である。

**解説**
$D$ は入力プロンプト集です。“multiset” というのは、同じ prompt が複数回含まれていてもよい集合、くらいに理解して大丈夫です。要するに、式(3)は**いろいろな prompt に対して、モデルが平均してどれだけ良い応答を出せるか**を見ています。

^sec02-14

### 第15文
sentence_id: sec02-15

> “To prevent reward hacking (Amodei et al., 2016) and to make sure that we do not diverge too much from the supervised fine-tuned model $\pi_{\mathrm{SFT}}$, a regularization term is often added to the objective (Stiennon et al., 2020),”

**和訳**
reward hacking を防ぎ、また supervised fine-tuned model $\pi_{\mathrm{SFT}}$ からあまり離れすぎないようにするために、しばしば正則化項を目的関数に加える。

**解説**
ここが RLHF の実務上とても大事な部分です。reward だけを上げようとすると、モデルは**reward model の穴を突くような不自然な出力**に走ることがあります。これが **reward hacking** です。また、SFT モデルにはもともと流暢さ、一般知識、基本的な指示追従などの性質があります。reward 最適化でそこから大きく離れすぎると、別の問題が起こりえます。そこで、$\pi_{\mathrm{SFT}}$ からの逸脱を抑えるために KL 項を入れます。

**式 (4)**
$$
J_{\mathrm{RL}}(\theta) = \mathbb{E}_{x\sim D, y\sim \pi_\theta(\cdot \mid x)} \big[ r(x,y) \big] - \beta \mathbb{D}_{\mathrm{KL}} \big[ \pi_\theta(y \mid x) \parallel \pi_{\mathrm{SFT}}(y \mid x) \big] \tag{4}
$$

**解説**
この式は、第1項で reward を上げたいが、第2項で $\pi_{\mathrm{SFT}}$ から離れすぎたくないという**綱引き**です。$\beta$ はこのバランスを決める重みです。式を見ると、$\beta$ が大きいほど KL 項の影響が強くなるので、一般により保守的に、元の SFT モデルから離れにくくなります。とても直感的に言うと、reward だけ見ると「攻めすぎる」、KL だけ強いと「何も変わらない」ので、その間のよいバランスを探す、という目的関数です。

^sec02-15

### 第16文
sentence_id: sec02-16

> “The above objective is optimized using proximal policy optimization (PPO; Schulman et al., 2017) or another actor–critic algorithm (Mnih et al., 2016; Glaese et al., 2022).”

**和訳**
上の目的関数は、PPO（proximal policy optimization）や、他の actor–critic アルゴリズムを用いて最適化される。

**解説**
ここで著者は、「これが従来 RLHF の標準的な最適化法だ」と説明しています。つまり、目標は式(4)で、それを解く手段が PPO などの RL アルゴリズムです。そしてこのあと 4 節で DPO が出てきて、**“実はこの RLHF 目的を、reward model 学習や RL を明示的にやらずに扱える”**という話につながっていきます。

^sec02-16

## 全体の流れ

2 Preliminaries が言っていることは、かなり明快です。
まず、普通の言語モデルは自己回帰的に応答列の確率を定義し、SFT では式(2)の最大尤度を最大化することで「望ましい応答を出しやすくする」と説明しています。次に、その最大尤度目的は重大な誤りと軽微な誤りを区別しにくく、人間が望む「高品質な生成」を直接最適化してはいないと指摘します。そこで、式(3)の期待報酬最大化、さらに式(4)の KL 正則化付き期待報酬最大化という RLHF の標準目的を導入しています。

この節は、後の DPO/ODPO を理解するための土台です。特に重要なのは、
* **式(2): SFT / maximum likelihood**
* **式(4): RLHF / reward + KL**
の対比です。DPO は後で、**式(4)の考え方を、もっと直接的に pairwise preference から扱う方法**として現れます。
