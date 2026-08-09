---
paper_id: paper-2024-musicrl
section_id: understanding-human-feedback-through-the-lens-of-the-reward-model
section_order: 6
title: Understanding Human Feedback Through the Lens of the Reward Model
status: draft
coverage_status: user_authored_note
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Understanding Human Feedback Through the Lens of the Reward Model

## 精読

## 6. Understanding Human Feedback Through the Lens of the Reward Model

> “analyse reward model accuracy … uncover … elements that influence user preferences”

**解説：**
この章では、嗜好報酬モデルの **accuracy の出方や、その落ち方** を分析することで、ユーザが何を根拠に「どちらが好きか」を選んでいるのかを推定します。重要なのは、主観的な選好そのものを直接分解するのではなく、**報酬モデルが何で当たり、何で当たらなくなるか**を使って、選好要因を逆に読むという発想です。

> “What is the user paying attention to when rating the audio?”

**解説：**
この章の研究質問はとても明快で、「ユーザは何に注意して音を評価しているのか？」です。`MusicRL-U` や `MusicRL-RU` が効いたとしても、その理由が `text adherence` なのか、`audio quality` なのか、もっと別の `musicality` なのかを見極めたいわけです。

> “categorise … into three components … (1) text adherence, (2) audio quality, and (3) musicality.”

**解説：**
著者たちは、ユーザ選好を大きく 3 要素に分けて考えます。

1. `text adherence`
   prompt にどれくらい合っているか
2. `audio quality`
   ノイズや破綻の少なさ、音の自然さ
3. `musicality`
   ノリ、展開、フック、雰囲気、聴いて気持ちいい感じなどの広い概念

この 3 分解はかなり重要で、`MuLan` は主に 1、`quality predictor` は主に 2 を見ますが、3 はそれらでは捉え切れない残差として立ち上がってきます。

> “defining and modelling musicality is a complex task … focus on human feedback … beyond rule-based limitations.”

**解説：**
特に `musicality` は定義もモデル化も難しいので、ルールベースで全部捉えようとするのではなく、**human feedback を使う方向が正当化される**と述べています。

あなたの文脈に引きつけると、`SSM` 指標はこの `musicality` のうち、少なくとも **長期構造** や **反復の気持ちよさ** に関する一部を近似できる可能性があります。ただし、それだけで `musicality` 全体を捉えられるわけではないので、人間嗜好で補う必要がある、という読みになります。

## 6.1 Importance of the text input

### テキストを落としても accuracy があまり落ちない

> “drop text tokens while training the reward model. Accuracy remains stable … Figure 6.”

**解説：**
最初の実験では、嗜好報酬モデルの入力から **text token を削除**して学習し直します。もしユーザが主に「prompt に合っているか」で選んでいるなら、text を落とすと精度は大きく下がるはずです。

ところが、Figure 6 では **accuracy がほとんど落ちない**。これは強い示唆で、少なくともこのデータセットでは、ユーザ選好の主要因は text adherence ではない可能性が高いことを意味します。

もちろん「テキストが完全に無関係」とまでは言えません。正確には、**テキストを消しても reward model の予測性能が大きく悪化しない程度には、主要因ではなさそう**ということです。

ここはかなり重要なので、何をやっているのかを具体的に書いておきます。報酬モデルは本来、

$$
s = R_\phi(\text{text}, \text{audio})
$$

のように、`caption text` と `audio token sequence` の両方を見て、各候補にスカラー score を出します。そして、ペア $(A, B)$ に対して人間が `A` を選んだなら、

$$
s(A) > s(B)
$$

となるように学習します。

`No Text` 実験では、これを

$$
s = R_\phi(\text{audio})
$$

に変えます。つまり、**報酬モデルの入力から text 部分だけを丸ごと外す**わけです。それでもペア比較 accuracy がほとんど落ちない、というのが Figure 6 の観察です。

直感的には、たとえば prompt が `"upbeat workout music"` で、2 候補が次のようだったとします。

- 候補 A: ノリが良く、音もクリアで、展開も気持ちよいが、`workout` 感はそこまで強くない
- 候補 B: prompt にはより素直に沿っているが、少し単調で、聴感上は退屈

このときユーザが `A` を選ぶなら、実質的には **「prompt 一致度」より「聴いて気持ちいいか」**を優先していることになります。こうした選び方なら、報酬モデルは text を見なくても、audio 側の特徴だけから勝敗をかなり当てられます。

また、この結果には少なくとも 2 つの解釈があります。

- ユーザが本当に総合的な好み、特に音側の `musicality` や `quality` を重視している
- 同じ prompt に対する 2 候補なので、そもそも両方ともある程度 prompt に沿っており、差が主に音側に出ている

どちらにせよ、**text adherence が強い決定要因ではなさそう**という結論には近づきます。

さらに数値感覚で言うと、元の報酬モデル精度が `60%` 前後だとすると、もし text がかなり重要なら `No Text` にした時点で `52%` 前後まで大きく落ちてもおかしくありません。ところが「ほぼ安定」しているので、その `60%` の情報源は主に audio 側にあった、と読むのが自然です。

### `No Text` は社内評価ではなく、ユーザ投票データ側の分析

ここは混乱しやすいので、学習データと評価データの役割を分けておきます。

- `MusicRL-U` を作るための **報酬モデル** は、ユーザのトロフィー投票から作った pairwise preference data で学習される
- 一方、`4.3` / `5.2` の **社内評価** は、できあがった `MusicRL-U` や `MusicRL-RU` が本当に良くなったかを測るための外部評価である

つまり、`No Text` の話は **ユーザ投票データで学習した報酬モデルの input ablation** であって、社内評価者が text を見ていない、という意味ではありません。

この区別も重要です。

- ユーザ投票側では、ユーザは自分で prompt を入力し、その prompt に対する 2 候補のうち好みの方にトロフィーを付ける
- ただし、評価観点は特に指示されておらず、`overall subjective taste` を取る設計になっている
- 社内評価側では、評価者に `text adherence`、`audio quality`、`overall appeal` を考慮して採点するよう指示している

なので、「社内評価では整合も考慮しているのに、No Text でも精度が落ちないのは矛盾ではないか？」という疑問に対しては、**見ているデータ源が違うので矛盾しない**、が正しい答えになります。

### `MuLan` が高い方を選ぶかを直接調べる

> “how often … highest MuLan score corresponds to the preferred one … only match 51.6% … close to random”

**解説：**
次に著者たちは、もっと直接的に「`MuLan score` が高い方をユーザは選んでいるのか？」を調べます。もし text adherence が強く効いているなら、`MuLan` が高い方がかなりの確率で勝つはずです。

結果は **51.6%**。これはほぼランダム (`50%`) に近く、`MuLan` だけでは user preference をほとんど予測できないことを示しています。

要するに、この実験が言っているのは、

- `No Text` にしても reward model の精度は大きく落ちない
- `MuLan` が高い方を選ぶわけでもない

ので、**text adherence はこの選好データにおける主要因ではなさそう**、ということです。

### 5.1 の観察とも整合する

> “adherence … was not a primary driver … aligns with … Section 5.1 … MusicRL-U … no significant improvement … measured by MuLan”

**解説：**
この結論は、`5.1` で見た「`MusicRL-U` は quality は少し上げるが、`MuLan` はあまり上げない、あるいは少し下げることすらある」という観察と整合しています。

つまり、

- user preference reward で学ぶ
- でも `MuLan` はあまり伸びない
- `No Text` でも報酬モデル精度は落ちない

という 3 つの事実が、同じストーリーを指しています。**嗜好報酬だけで RL すると、条件整合を守る保証は弱い**ということです。

この読みが、`RU` のように

1. まず `MuLan + quality` で土台を作る
2. 最後に嗜好で仕上げる

という段階設計を支持しています。

## 6.2 Importance of the audio quality

### 音質なら短い断片でも分かるはず、という出発点

> “Since audio quality remains relatively consistent … a few seconds … sufficient …”

**解説：**
著者たちはまず、「音質は曲の途中で急変しにくいので、数秒聴けば判断できるはず」という仮説を置きます。たしかにアーティファクトや録音の粗さは、数秒でもかなり分かることが多いです。

もしユーザが主に音質だけで選んでいるなら、reward model に与える音を `10s` から `5s` や `3s` に短くしても、精度はあまり落ちないはずです。

### 音を短くすると preference prediction が落ちる

> “train reward models … 10, 5, and 3 seconds … accuracy … decreases … dropping from 60 to 56% … 3-5 seconds”

**解説：**
実際に input audio を `10s / 5s / 3s` に短くすると、reward model の accuracy は下がります。論文中では、おおよそ **`60%` から `56%`** へ落ちると説明されています。

この下がり方が重要です。もしユーザが音質だけで選んでいるなら、数秒でも十分なはずなのに、実際には短くすると予測が難しくなる。つまり、**ユーザ選好には短い断片では見えにくい別の音楽要素**も効いているということです。

直感的には、

- 展開の自然さ
- 聴いていて飽きない感じ
- フレーズやノリの気持ちよさ

のようなものは、数秒では判断しにくい、という話です。

### `quality predictor` だけで好みを当てられるか

> “how often … highest quality score is preferred … quality predictor achieves 53.3% accuracy”

**解説：**
次に、「`quality score` が高い方を人は選ぶのか？」を直接見ます。結果は **53.3%**。`MuLan` の **51.6%** よりは高いので、`audio quality` は `text adherence` よりは user preference に近い指標だと言えます。

ただし、`53.3%` はまだ弱いです。reward model 全体の精度 `60%` 前後には届きません。したがって、**音質は嗜好に効くが、主因ではない**と読むのが自然です。

### 6.2 の結論

> “audio quality is not the only driver … better signal than text adherence … consistent with … Section 5.1 … improves … quality score …”

**解説：**
この節のまとめは次の通りです。

- `audio quality` は `text adherence` よりは user preference に効く
- でもそれだけでは説明できない
- `5.1` でも、user preference で学習すると `quality score` が少し上がるという観察と整合する

したがって、最終的な選好には `text adherence` と `audio quality` を超えた要素、すなわち **`musicality`** がかなり効いていると考えられます。

## あなたの研究への読み替え

この章の結論を 1 枚にまとめると、

- `text adherence`: 主要因ではなさそう
- `audio quality`: 多少効くが主要因ではなさそう
- `musicality`: user preference を説明する大きな残差

ということです。

あなたの `SSM` 指標は、この `musicality` の中でも特に **長期構造** に焦点が当たります。なので、この章はむしろ「整合と音質だけでは足りない」という論文側の主張を通して、**構造的 musicality を測る指標を入れる余地**を強く示している、と読めます。

また、`No Text` でも精度が落ちにくいという事実は、嗜好 reward 単独で RL すると **条件整合が崩れやすい**ことの裏返しでもあります。ここでもやはり、

- まず条件整合と品質の土台を作る
- その後に嗜好や musicality 系 reward を短く当てる

という `MusicRL-RU` 型の段階設計が自然に導かれます。

## `SSM` で近似できる `musicality` をどう立てるか

ここまでの議論をあなたの研究計画に翻訳すると、論文が `musicality` と呼んでいる大きな残差を、さらに

- `SSM` で近似しやすい部分
- `SSM` では取りにくい部分

に分けて考えるのが自然です。

### `SSM` で近似しやすい musicality 成分

`SSM` が得意なのは **長期時間構造** です。具体的には次のような成分が入ります。

1. **反復の質**
   ただ繰り返すだけでなく、意味のある反復になっているか。`8/16/32` 小節スケールでの再帰パターンは `SSM` で捉えやすいです。
2. **セクション境界の自然さ**
   `A -> B -> A` のようなまとまりが感じられるか、境界が多すぎたり少なすぎたりしないか。`novelty` や block structure で近似しやすい部分です。
3. **階層性**
   `4` 小節のまとまりの上に `8/16` 小節の大きな単位が重なっているか。`lag energy` の複数スケール比較や `lag_hierarchy_index` で狙いやすいです。
4. **変化と安定のバランス**
   ずっと同じで退屈でも、ずっと変わって散漫でもない中間を取れているか。これは `novelty` 系や長短 lag のバランスで近似しやすいです。

### `SSM` では近似しにくい musicality 成分

一方で、`SSM` だけでは捉えにくい要素もあります。

- 音色そのものの快感
- ミックスの気持ちよさ
- 微細なタイミングによるグルーヴ
- 演奏表情やダイナミクス

つまり、`SSM` は `musicality` 全体ではなく、**structural musicality** や **long-term structural pleasantness** を切り出す道具として位置づけるのが筋が良いです。

### 研究課題としての立て方

この読みをそのまま研究課題にすると、たとえば

- `MuLan` と `quality` で説明できない user preference の残差を、`SSM` 由来の長期構造指標でどこまで説明できるか
- `SSM` 指標の中でも、どの成分が好みに効くのか
- それを reward に使うと、どのような Goodhart / reward hacking が起きるのか

を問う形になります。

この立て方の良いところは、`MusicRL` の結論を否定するのではなく、**MusicRL が残した “musicality の中身” という空白を、長期構造の観点から具体化する** という発展関係を作れることです。

## 全体の流れ

- この章は、reward model を使って「ユーザが何を見て好みを付けているか」を逆算する章である。
- `6.1` では、text を落としても精度があまり落ちず、`MuLan` も `51.6%` とほぼランダムであることから、`text adherence` は主要因ではないと読む。
- `6.2` では、短い audio crop で精度が下がり、`quality predictor` も `53.3%` にとどまることから、`audio quality` は効くが主因ではないと読む。
- したがって、user preference を説明する大きな残差として `musicality` がある、というのがこの章の結論になる。
