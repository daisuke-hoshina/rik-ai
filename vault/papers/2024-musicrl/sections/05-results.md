---
paper_id: paper-2024-musicrl
section_id: results
section_order: 5
title: Results
status: draft
coverage_status: user_authored_note
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Results

## 精読

## 5. Results の狙い

> “We aim to answer … (1)… (2)… (3) …”

この章で著者たちが答えたい問いは 3 つです。

1. `MuLan` と `quality` という自動報酬で RL 微調整すると、`MusicLM` は改善するか。
2. `RLHF` によって、一般ユーザの好みに生成音楽を整列できるか。
3. 自動報酬と嗜好報酬を組み合わせると、さらに良くなるか。

あなたの研究に寄せて言えば、これは

1. `SSM` などの自動構造指標で改善できるか
2. 嗜好で整列できるか
3. 両者をどう組み合わせると強いか

にほぼそのまま対応します。

## 5.1 Quantitative Results

### 見方: `KL` に対して reward を追う

> “track … rewards against the KL divergence …”

定量評価では、学習の進み具合を単なる training step ではなく、**初期モデルからの `KL divergence`** に対して見ています。`KL` は「モデルをどれくらい変形したか」の尺度なので、どの程度ベースから離れるとどれだけ reward が増えるかが見えます。

> “Regardless … single reward … or combination … we evaluate … on all reward signals.”

また、ある 1 つの reward で学習したモデルでも、評価時には `MuLan`、`quality`、`user preference reward model` の **全部を見る**という方針です。これにより、「1つを上げたら別の軸が落ちた」という副作用まで観測できます。

### Figure 4: `MuLan` / `quality` のトレードオフと両取り

> “Figure 4 shows … optimises both quality and MuLan scores.”

Figure 4 は、横軸に `KL`、縦軸に左が `quality score`、右が `MuLan score` を取った図です。著者たちの主張は、「RL 微調整によって両指標は上げられるが、どの reward で学習したかによって伸び方が違う」というものです。

### `quality` reward だけで学習すると

> “quality reward alone … quality … 3.5 MOS to 4.6 … MuLan … 0.58 to 0.61”

`quality` だけを最適化すると、当然 `quality` が最も大きく伸びます。本文では `3.5 -> 4.6 MOS` と書かれており、`MuLan` も `0.58 -> 0.61` と少し上がると説明しています。

直感的には、「音がきれいで自然になると、`MuLan` 埋め込み空間でも少しそれっぽい方向に寄る」という副次効果があり得ます。ただし伸びの主役はあくまで `quality` です。

### `MuLan` reward だけで学習すると

> “only the MuLan reward … MuLan … 0.58 to 0.71 … quality … 3.5 MOS to 4.1”

逆に `MuLan` だけで学習すると、`MuLan score` が大きく伸び、`quality` も少しだけ改善します。つまり「テキストに合う方向に寄せると、音質も多少良くなる」という副次効果はあるが、`quality only` ほどは伸びない、という関係です。

### `MuLan + quality` の線形結合 (`MusicRL-R`)

> “Leveraging both … improves both … quality: 3.5→4.4 … MuLan: 0.58→0.71 … marginally increasing KL”

両方を同時に reward とすると、`quality` と `MuLan` の **両方が大きく改善**します。`KL` はわずかに増えますが、その代わり両軸を取りにいける、という読みです。

> “Given … stable performance … we perform qualitative evaluations only on MusicRL-R.”

この安定した「両取り」の結果を受けて、後の人手評価では `MusicRL-R` を自動 reward 側の代表として主に見ています。

### Figure 4 のオレンジ線と本文数値のズレについて

`quality only` の説明では、Figure 4 のオレンジ線 (`MusicRL-Quality`) を見るのが正しい読み方です。左図では `quality` が大きく上がっているのが見えます。

ただし、右図の `MuLan` に関しては、**本文の `0.58 -> 0.61` と、図の見た目がやや噛み合っていない**ように見えます。図から読むと、オレンジ線は `0.625` 付近から始まり `0.66` 前後まで上がっているように見えます。

このズレについて、紙面だけから断定はできませんが、考えられる読み方は次の通りです。

- 本文の数値が別集計、あるいは記載ミスである可能性
- 同じ `MuLan score` でも、caption 集合や集計条件が本文と図で異なる可能性

実務的には、**絶対値よりも傾向を優先して読む**のが安全です。つまり「`MusicRL-Quality` は `MuLan` も少し押し上げるが、`MusicRL-MuLan` ほどではない」という関係自体は、本文と図で整合しています。

### Figure 8: `quality` だけを攻めると崩れ始める

> “Figure 8 … after 10,000 … quality reward … user preference … lower scores … reward over-optimisation”

Appendix B の Figure 8 では、`quality reward` だけで長く学習し続けると、途中から **user preference reward model のスコアが下がり始める**と述べています。これは典型的な reward over-optimisation の兆候です。

つまり、「MOS 推定器が高得点を付ける音」に過剰適応すると、人が実際に好む音からはズレることがある、ということです。あなたの `SSM` reward でも、`lag energy` だけを押し上げると意味のない反復に行く、という失敗モードがちょうど対応します。

### Figure 5: `MusicRL-U` / `RU` は嗜好スコアを大きく上げる

> “Figure 5 … user preference reward model … increasing … from -1.5 to over 1.5.”

`user preference reward model` を reward にして RL すると、その reward model 上のスコアは大きく改善します。絶対値そのものに深い意味を持たせるより、「相対改善がかなり大きい」と読むのが重要です。

### 嗜好で学習すると `quality` は上がり、`MuLan` は落ちやすい

> “despite not training on the quality reward, the quality score increases … 3.5 MOS to 4 MOS.”

`MusicRL-U` では、`quality reward` を直接最適化していないのに `quality score` は上がります。つまり、ユーザ嗜好は少なくとも一部で「音が自然で聴きやすい」方向を好んでいます。

> “MuLan score slightly decreases … 0.58 to 0.55.”

一方で `MuLan` は少し下がります。著者の読みは、「嗜好は音質や musicality に強く反応するが、テキスト整合は主要因ではないかもしれない」というものです。

> “over-optimizing … can drastically reduce the MuLan score.”

さらに user preference reward を攻めすぎると、`MuLan` が大きく崩れることもあると警告しています。これは `4.2` で言っていた「嗜好報酬は短い step で過最適化しやすい」の裏付けです。

> “Overall … user preference feedback … enhances audio quality … minimal impact on text adherence.”

総括すると、**user preference feedback は特に audio quality を押し上げるが、text adherence にはあまり効かない**、あるいは少し下げることすらある、というのがこの節の重要な観察です。

### `RU`: まず `R` で整え、その後に嗜好で仕上げる

> “optimizing … user preference … on a model finetuned … on quality and MuLan … improves … significantly”

`MusicRL-RU` では、まず `MuLan + quality` で整えたモデルを作り、その後に嗜好 reward で短く仕上げます。すると user preference reward model のスコアはしっかり伸びます。

> “quality … slightly increases … MuLan … slightly decreases”

その一方で、最後の嗜好フェーズでは `quality` は少し上がり、`MuLan` は少し下がる、という `U` 特有の影響も再現されます。ここから得られる教訓は、「整合性と品質の土台を先に作り、嗜好フェーズは短く使うのが安定」ということです。

## 5.2 Qualitative Results

### Figure 1 は何を示しているか

> “Figure 1 presents human rater evaluations of pairwise comparisons … across MusicLM, MusicRL-R, MusicRL-U and MusicRL-RU.”

Figure 1 は、`MusicLM`、`MusicRL-R`、`MusicRL-U`、`MusicRL-RU` の **あらゆるペア比較**について、人間評価者がどちらを良いと感じたかをまとめた図です。`4.3` で説明された「同じ prompt に対して 2 モデルの出力を比べる」という評価設計がここに反映されています。

### `MusicRL-R` vs `MusicLM`

> “MusicRL-R wins 65% … ties 22.1% … loses 12.9%.”

まず `MusicRL-R` は `MusicLM` に対して、

- `win = 65%`
- `tie = 22.1%`
- `loss = 12.9%`

という結果です。

> “This translates into a 83% win rate …”

ここでいう `win rate` は `4.3` の定義どおり、

$$
\text{win rate} = \frac{\text{win}}{\text{win} + \text{loss}}
$$

です。実際に計算すると、

$$
\frac{65}{65 + 12.9} = \frac{65}{77.9} \approx 0.834
$$

なので、本文の `83%` は整合しています。

### `MusicRL-U` vs `MusicLM`

> “MusicRL-U … achieves a 74% win rate against MusicLM.”

`MusicRL-U` も `MusicLM` より明確に好まれており、tie 除外勝率で `74%` です。つまり user preference reward だけで学習しても、人手評価でベースを上回ることが分かります。

### `MusicRL-RU` vs `MusicLM`

> “best performing … MusicRL-RU … 87% win rate.”

最も強いのは `MusicRL-RU` で、`MusicLM` に対して `87%` の勝率を取ります。`4.2` と `5.1` で主張されていた「段階学習が効く」という話が、人手評価でも裏付けられた形です。

### RL 済みモデル同士でも `RU` が上

> “MusicRL-RU … 66% against MusicRL-R … 62% against MusicRL-U.”

`RU` はベースモデルに勝つだけではありません。

- `RU vs R` で `66%`
- `RU vs U` で `62%`

と、**RL 後の強いモデル同士を比べても `RU` が優位**です。

### 統計的有意性

> “statistically significant … post-hoc … Wilcoxon signed-rank test …”

著者たちは、これらの差が偶然ではないことを示すために、事後分析として `Wilcoxon signed-rank test` を使っています。これは主観評価のように分布の仮定が怪しいデータでも使いやすいノンパラメトリック検定です。

### Table 1: 平均 `MOS` と総勝ち数

> “Table 1 summarises … average mean opinion score (MOS) and number of wins …”

Figure 1 がペア比較の勝率を見せるのに対し、Table 1 はモデルごとの

- 平均 `MOS`
- 総勝ち数 (`wins`)

を要約します。

> “all RL-finetuned models outperform MusicLM … MusicRL-RU … best …”

結論は単純で、`R / U / RU` はどれも `MusicLM` より高く、その中で `RU` が最も良いという並びです。

### `R` と `U` は概ね同等

> “MusicRL-R and MusicRL-U perform comparably …”

面白いのは、`R` と `U` が評価者から見ると概ね同程度だという点です。`5.1` では `U` は `MuLan` をあまり伸ばさないという定量傾向が見えていましたが、**総合的な人手評価では `R` と `U` は拮抗し、その上に `RU` が来る**という構図になっています。

## 5.3 Takeaway

### 結論の 3 点

> “(1) MusicRL-R … improves … MusicLM”

第 1 の結論は、**自動報酬 (`text adherence + quality`) での RL 微調整が `MusicLM` を改善する**ということです。これは `5.1` の定量結果と `5.2` の人手評価の両方で支えられています。

> “(2) MusicRL-U … leverage generic user preferences … improve MusicLM”

第 2 の結論は、**大規模ユーザ嗜好データでも `MusicLM` を改善できる**ということです。つまり、専門評価者ベースの proxy reward だけでなく、一般ユーザの pairwise preference でも RLHF は効きます。

> “(3) MusicRL-RU outperforms … reward signals are complementary …”

第 3 の結論が最重要で、**`R` と `U` は補完的であり、組み合わせると最も強い**という主張です。`RU` が `MusicLM` にも `R/U` にも勝つという `5.2` の結果が、その根拠になっています。

### Figure 6: 嗜好報酬モデルの ablation

Figure 6 は、「reward model が何を見て user preference を当てているか」を探る実験です。

> “learned either with no text tokens (No Text) … or … cropped … audio (10s, 5s, 3s)”

やっている ablation は主に 2 種類です。

- `No Text`: caption text を落として、音だけで好みを予測させる
- `Audio crop`: 音声入力を `10s / 5s / 3s` に短く切る

### テキストを落としても精度はあまり落ちない

> “dropping the text tokens does not significantly impact the accuracy …”

これはかなり重要です。caption を消しても reward model の精度が大きく落ちないということは、少なくともこの preference dataset では、**text adherence が主な決定因子ではない**可能性を示しています。

もちろん「テキストが全く関係ない」とまでは言えませんが、「テキストを入れても精度が大きく上がらない」という意味で読むのが安全です。

### 音を短くすると精度が落ちる

> “cropping the audio substantially degrades performance.”

一方で、音を短くするほど preference prediction は大きく悪化します。これは、ユーザが好みを判断するのに **ある程度の時間幅のある音楽情報**を使っていることを示唆します。

直感的には、数秒の断片だけでは

- 展開の自然さ
- ノリやグルーヴ
- 聴いていて気持ちよい構造

のようなものが見えにくい、ということです。

### そこからの解釈

> “This suggests that text adherence and audio quality are not the primary factors …”

著者たちの解釈は、「人の好みは `text adherence` と `audio quality` だけでは説明しきれない」というものです。

- `No Text` でも大きく落ちない
- 短い audio crop では落ちる
- `MuLan predictor` や `quality predictor` 単独では精度が低い

これらを合わせると、user preference には別の音楽的要因、すなわち論文の言う `musicality` が効いていると考えるのが自然です。

### `SSM` 報酬の文脈での読み

これは、あなたの `SSM` 研究にとってむしろ追い風です。もし user preference が `text adherence` と `audio quality` だけで説明できないなら、その残差の有力候補として **長期構造、反復、セクション感、階層性**のような情報が入る余地があります。

また、audio crop を短くすると精度が落ちるという観察は、「嗜好に効く情報が時間的に広がっている」ことを示しており、`SSM` のような長時間構造指標と相性が良い読み方です。

## 全体の流れ

### 設計差が結果にどう現れたか

- `MusicRL-R` は、最初から `MuLan score` と `quality score` を reward として狙っているので、改善の方向がかなり素直である。論文でも、quality と MuLan の両方を安定して押し上げる系統として読める。
- `MusicRL-U` は、user preference reward model を最適化するため、人が好む方向には進むが、その方向は必ずしも `text-adherence` と一致しない。結果として、音質は上がりやすい一方で MuLan はあまり伸びない、あるいは少し下がることがある。
- `MusicRL-RU` は両者の合わせ技で、まず R で proxy 指標を整えたうえで U で人間の好みに寄せるため、最終的に human rater 評価では最良になる。

### U が text-adherence より別の要素を拾っているという読み

- user preference で学習した `MusicRL-U` では、quality は `3.5 MOS -> 4.0 MOS` 程度まで上がる一方、MuLan は `0.58 -> 0.55` に少し下がるという観察がある。これは「ユーザの好み」が text-adherence と完全には一致しないことを示している。
- reward model の ablation でも、`No Text` にしても精度が大きく落ちず、逆に audio を短く切ると精度が大きく下がる。つまり user preference reward model は、caption の一致度だけでなく、音側の情報から強く判断している。
- さらに quality predictor は MuLan よりは user preference に近いが、それでも十分ではない。論文の結論は、**text-adherence と quality は user preference の一部しか説明していない** というものになる。

### 読み方のまとめ

- R 系は「設計した指標を上げるとどうなるか」を見る系統で、改善の方向が解釈しやすい。
- U 系は「ユーザが実際に好きなものは何か」を直接拾う系統で、proxy metric には還元しにくい `musicality` 側の要素を回収している可能性が高い。
- そのため、この論文の main takeaway は「U が R を置き換える」というより、**R だけでは届かない主観的な部分を U が補完し、最終的に `RU` が最も強い** という点にある。
