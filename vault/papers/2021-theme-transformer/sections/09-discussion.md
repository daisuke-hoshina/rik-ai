---
paper_id: paper-2021-theme-transformer
section_id: discussion
section_order: 9
title: Discussion
status: complete
coverage_status: complete
source_sentence_count: 35
created: 2026-04-18
updated: 2026-04-18
---

# Discussion

## 精読

### subsection 1

#### 第1文
sentence_id: sec09-subsection-1-01

> A.

日本語訳:
A.

解説:
要点:
Discussion 内の小見出し記号で、内容文ではない。

論文全体での役割:
この節の最初の小区切りを示す。

具体例・直感:
本文そのものではなく、議論を区分するためのラベル。

^sec09-subsection-1-01

#### 第2文
sentence_id: sec09-subsection-1-02

> On the Variance of the Generated Theme Regions Table V shows that we can further increase the variance of generated theme regions by increasing the threshold ϵ in ϵ t Pitch class Melody Grooving Theme incon-Theme uncon-Theme gap consistency↑ inconsistency↓ consistency↑ sistency↓ trollability↓ (in # bars) Theme Transformer

日本語訳:
生成されたテーマ領域のばらつきについて。表 V は、DBSCAN で用いる閾値 ϵ を大きくすると、生成されたテーマ領域のばらつきをさらに増やせることを示している。

解説:
要点:
DBSCAN の ϵ を上げると、テーマ領域の変化幅をより大きくできる。

論文全体での役割:
Discussion の導入で、テーマのばらつきをハイパーパラメータで調整できることを示す。

具体例・直感:
クラスタの許容範囲を広げると、学習時に見せる変奏例の幅が広がり、出力も多様になりやすい。

^sec09-subsection-1-02

### 1.8.62±.07.19 ±.25.92 ±.06 0.40±0.28 0.38 ±0.26 9.43 ±3.56

#### 第1文
sentence_id: sec09-1-8-62-01

> Original pieces 0.13 –.65±.05.09 ±.18.74 ±.10 0.05±0.05 0.04 ±0.04 12.24 ±11.32

日本語訳:
元の楽曲

解説:
要点:
Table V の基準となる実データの行を示している。

論文全体での役割:
生成結果と比較するためのベースラインとして、原曲側の指標値を置いている。

具体例・直感:
人間の曲がどれくらいのばらつきや不整合を持つかを先に見ておくことで、モデル出力の自然さを判断しやすくなる。

^sec09-1-8-62-01

### –.65±.05.09 ±.18.74 ±.10 0.31±0.27 0.57 ±0.45 9.91 ±9.29

#### 第1文
sentence_id: sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-01

> TABLE V: Ablation results for different ϵ used in DBSCAN and different temperature ( t) used during sampling. the clustering algorithm DBSCAN and re-training the Theme Transformer.

日本語訳:
表 V: DBSCAN で用いる異なる ϵ と、サンプリング時に用いる異なる温度 t に対するアブレーション結果。DBSCAN によるクラスタリングと Theme Transformer の再学習を組み合わせた条件を比較している。

解説:
要点:
DBSCAN の ϵ と sampling temperature t を変えたときの違いを比較する表。

論文全体での役割:
Discussion の定量的な裏づけとして、ハイパーパラメータが多様性と品質に与える影響を示す。

具体例・直感:
学習側のクラスタ設定と推論側のランダム性を分けて振り、そのトレードオフを見るための表。

^sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-01

#### 第2文
sentence_id: sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-02

> Increasing the value of ϵ allows higher diversity among the segments grouped to the same cluster, and thereby better informs the model what a reasonable variation is at the training time.

日本語訳:
ϵの値を大きくすると、同じクラスタにまとめられるセグメントの多様性が高まり、その結果、学習時にどの程度の変化が妥当かをモデルによりよく伝えられる。

解説:
要点:
ϵを大きくすると、同一クラスタ内の多様性が増え、モデルは許容される変化の幅を学習しやすくなる。

論文全体での役割:
Discussionで、ϵの役割を定性的に説明し、後続の実験結果の解釈につなげる。

具体例・直感:
同じテーマの別バージョンを少し幅広く集めると、「この程度の違いなら同じテーマの範囲」という感覚をモデルがつかみやすくなる。

^sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-02

#### 第3文
sentence_id: sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-03

> We can see from the last two rows of Table V that increasing ϵ from 0.13 to 0.25 indeed increases the inconsistency of the theme regions in the original pieces in the training data from 0.05±0.05 to 0.31±0.27.

日本語訳:
表Vの最後の2行を見ると、ϵを0.13から0.25に増やすことで、学習データ中の元の楽曲におけるテーマ領域の不一致度が、0.05±0.05から0.31±0.27へ実際に増加していることがわかる。

解説:
要点:
ϵを大きくすると、学習データ側のテーマ領域の不一致度が実際に増える。

論文全体での役割:
前文の主張を、表Vの数値で裏づける実証的な証拠を示す。

具体例・直感:
クラスタの許容範囲を広げるほど、集まる例の見た目はそろいにくくなり、ばらつきの指標も大きくなる。

^sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-03

#### 第4文
sentence_id: sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-04

> The second row of Table V shows that, the theme inconsistency of the music gen- erated by the re-trained Theme Transformer (with ϵ = 0.25) is indeed higher than the original Theme Transformer (ϵ = 0.13), but the obtained theme inconsistency (0.42 ±0.23) remains close to that of the original data (0.31 ±0.27).

日本語訳:
表Vの第2行は、再学習したTheme Transformer（ϵ = 0.25）が生成した音楽のテーマ不一致度が、元のTheme Transformer（ϵ = 0.13）より確かに高いことを示しているが、その不一致度（0.42±0.23）は元のデータ（0.31±0.27）にまだ近い。

解説:
要点:
再学習後のモデルは不一致度を高めるが、その値は元データの範囲にまだ近い。

論文全体での役割:
生成結果が学習データの統計的性質を反映していることを示し、過度な逸脱ではないと説明する。

具体例・直感:
モデルはより多様なテーマ変化を出せるようになるが、完全に別物になるわけではなく、元の曲の揺らぎに近い範囲に収まっている。

^sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-04

#### 第5文
sentence_id: sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-05

> Our informal listening shows that settingϵ larger contributes to higher theme variance without much hurting musical quality.

日本語訳:
私たちの非公式な試聴では、ϵを大きくするとテーマのばらつきは増える一方で、音楽の質はあまり損なわれないことがわかった。

解説:
要点:
ϵを増やすとテーマの変動は増えるが、主観的な音楽品質は大きく落ちない。

論文全体での役割:
数値結果だけでなく、人手による印象でも手法の有効性を補強する。

具体例・直感:
同じフレーズでも少し別の言い回しにするようなもので、表現の幅は広がるが、まだ自然に聴こえる。

^sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-05

#### 第6文
sentence_id: sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-06

> In contrast, simply increasing the temperature t of the Transformer decoder during the inference stage (e.g., from

日本語訳:
対照的に、推論段階で Transformer デコーダの温度 t を単に上げるだけでは、たとえば

解説:
要点:
推論時に温度を上げるという単純な方法を、対比として持ち出している。

論文全体での役割:
ε を大きくする方法との対比を導入し、温度調整の話へつなぐ導入部。

具体例・直感:
まず『温度を上げる』という別案を示しているが、まだ具体例の途中で切れている。

^sec09-65-05-09-18-74-10-0-31-0-27-0-57-0-45-9-91-9-29-06

### to 1.8, as shown in Table V) cannot effectively increase

#### 第1文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-01

> the variance of the generated theme regions.

日本語訳:
1.8 まで上げても（Table V に示すように）、効果的に増やせない。

解説:
要点:
温度を 1.8 まで上げても、狙ったばらつきは十分には増えないと言っている。

論文全体での役割:
温度調整では多様性を増やせない、という議論の核心部分。

具体例・直感:
確率分布を少し平らにしても、欲しい方向の多様化にはつながりにくい。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-01

#### 第2文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-02

> Doing so mainly introduces randomness in the inference stage, generating music that might contain unpleasant note combinations that degrade the overall musical quality, according to our informal listening.

日本語訳:
生成されたテーマ領域のばらつき

解説:
要点:
ここで増やしたい対象が、生成されたテーマ領域のばらつきだと補っている。

論文全体での役割:
前文の increase の目的語を補う名詞句。

具体例・直感:
テーマが曲の中でどれだけ散って現れるか、という量を指す。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-02

#### 第3文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-03

> B.

日本語訳:
B.

解説:
要点:
次の小見出しへ入るための見出しラベルで、本文の主張ではない。

論文全体での役割:
Discussion の後半パートに切り替わる区切り。

具体例・直感:
A/B のように章立てを分けるための記号だと考えればよい。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-03

#### 第4文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-04

> On the Quality of Theme Retrieval To have an idea of the performance and limit of the pro- posed “contrastive learning+clustering” based theme retrieval method (denoted as CL hereafter), we invite three annotators with some musical training to annotate the theme and its occur- rences of six random songs from the test set of POP909.

日本語訳:
提案する「対照学習＋クラスタリング」に基づくテーマ検索手法（以下 CL と呼ぶ）の性能と限界を把握するため、音楽訓練を受けた 3 人の注釈者に、POP909 のテストセットからランダムに選んだ 6 曲のテーマとその出現箇所に注釈してもらった。

解説:
要点:
CL の性能と限界を確かめるため、6 曲を対象に人手でテーマ注釈を集めた。

論文全体での役割:
テーマ検索の人手評価設定を導入する文。

具体例・直感:
人間がどこをテーマとみなすかを集めておくと、モデルの検索結果と直接比べられる。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-04

#### 第5文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-05

> 12 We have three annotators to account for the possible subjectivity of the theme labeling.

日本語訳:
テーマラベル付けは主観的になりうるため、注釈者は 3 人にした。

解説:
要点:
テーマ注釈には主観差があるので、複数の注釈者でばらつきを見込んでいる。

論文全体での役割:
評価の前提を補足する脚注。

具体例・直感:
一人の判断に偏らないようにして、主観の違いをならしている。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-05

#### 第6文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-06

> We can then calculate the F1-score, which is the harmonic mean of the recall and precision rates, of our theme retrieval method, using each time the labels from one of the annotators as the “ground truth.” We explain to the annotators the meaning of themes and instructed them that 1) the labeling is by nature subjective so they are feel to use their own judgement; 2) there is no need to align either the beginning or the end of a theme region to the bar lines; 3) a theme region should roughly correspond to a music phrase and its length might be about 2 to 4 bars.

日本語訳:
そうして、各回ごとにいずれか 1 人の注釈者のラベルを『正解』として用いながら、テーマ検索手法の F1 スコアを計算できる。F1 スコアは再現率と適合率の調和平均である。私たちは注釈者にテーマの意味を説明し、(1) ラベル付けは本質的に主観的なので自分の判断を自由に用いてよいこと、(2) テーマ領域の始点も終点も小節線に合わせる必要はないこと、(3) テーマ領域はおおむね楽句に対応し、その長さは 2〜4 小節程度であること、を指示した。

解説:
要点:
評価指標として F1 を用い、注釈基準をゆるく明示している。

論文全体での役割:
テーマ検索評価の算出法と注釈ガイドラインを定義する文。

具体例・直感:
テーマ境界は厳密に決まりにくいので、1 人の注釈を基準にして比較しつつ、境界は小節線にきっちり縛らない。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-06

#### 第7文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-07

> The annotators use their own MIDI editor to annotate the beat indices that they consider belonging to the theme regions.

日本語訳:
注釈者は、自分がテーマ領域に含まれると考えるビート位置を注釈するために、各自の MIDI エディタを使った。

解説:
要点:
注釈は各自の環境で、ビート単位で行われた。

論文全体での役割:
注釈作業の実施方法を示す文。

具体例・直感:
拍にそろえてマークすることで、テーマ区間をリズムの格子に沿って記録できる。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-07

#### 第8文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-08

> 12We are aware of two other relevant dataset, the MTD [3] and JKU Pattern Dataset [49]–[51], [53].

日本語訳:
私たちは、関連するデータセットとして MTD [3] と JKU Pattern Dataset [49]–[51], [53] の 2 つを把握している。

解説:
要点:
既存の関連データセットは 2 つある。

論文全体での役割:
既存データの状況を示し、この後に続く限界の説明の前提を置く。

具体例・直感:
まず使えそうなデータはあるが、それだけでは評価条件を満たせない、という入り口の文。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-08

#### 第9文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-09

> However, the former has no labeling of the occurrences of the theme in the entire music piece, and the latter is about musical patterns, which can be of arbitrary length (i.e., can be too short or too long) and do not necessarily correspond to musical themes.

日本語訳:
しかし、前者には楽曲全体における主題の出現位置のラベルがなく、後者は音楽パターンを対象としているが、その長さは任意であり、つまり短すぎたり長すぎたりしうるうえ、必ずしも音楽主題に対応するとは限らない。

解説:
要点:
前者も後者も、主題検索の評価に必要な条件を満たしていない。

論文全体での役割:
既存データセットが不十分である理由を具体的に挙げる中心文。

具体例・直感:
答え合わせに必要な正解位置がない、あるいは対象が主題そのものではないので、そのままでは性能測定に使いにくい。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-09

#### 第10文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-10

> Moreover, both of them consist only of classical music.

日本語訳:
さらに、どちらもクラシック音楽のみで構成されている。

解説:
要点:
両データセットともジャンルがクラシックに偏っている。

論文全体での役割:
データの分布偏りという追加の弱点を補強する。

具体例・直感:
クラシックだけで学習・評価すると、他の音楽への一般化が不安になる。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-10

#### 第11文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-11

> As a result, we need to create our own labeled data to quantify the performance of theme retrieval.

日本語訳:
その結果、主題検索の性能を定量化するためには、独自にラベル付きデータを作成する必要がある。

解説:
要点:
性能評価のためには、著者ら自身でラベル付きデータを用意しなければならない。

論文全体での役割:
既存データの限界をまとめ、独自データセット作成へ結論づける。

具体例・直感:
評価したいなら、正解付きの問題集を自分で作る必要がある、ということ。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-11

#### 第12文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-12

> We evaluate not only CL but also the following methods: • CL w/o Note Dur. : the ablated version of CL with only the “Pitch shift on scale” augmentation. • CL w/o Pitch Shift: the ablated version of CL without the “Pitch shift on scale” augmentation. • Correlative-matrix (CM) [70], a string-based musical pattern mining method that represents melody pitches in morphetic symbols and searches for closed patterns in the resulting melody string.

日本語訳:
CL だけでなく、以下の手法も評価する。・CL w/o Note Dur.：『Pitch shift on scale』拡張だけを残した CL のアブレーション版。・CL w/o Pitch Shift：『Pitch shift on scale』拡張を外した CL のアブレーション版。・Correlative-matrix（CM）[70]：メロディの音高を morphetic 記号で表し、得られたメロディ文字列から閉パターンを探索する、文字列ベースの音楽パターンマイニング法。

解説:
要点:
CL のアブレーション版と CM を含めて、比較対象の手法を並べている。

論文全体での役割:
Discussion で、提案法の比較実験に使うベースラインを定義する。

具体例・直感:
提案法の一部を外した版と従来法を並べ、どの設計要素が効いているかを見る。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-12

#### 第13文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-13

> It considers the longest sub- string that has less than 30 notes and that repeats at least twice in a song as the theme. • COSIATEC [51], a geometric-based musical pattern min- ing method that views the melody notes as dots in a 2-dimensional space of {onset, pitch} and then extracts the “translational equivalence class” (TEC) groups from the melody.

日本語訳:
・CM は、曲の中で 30 音未満かつ少なくとも 2 回繰り返される最長の部分文字列をテーマとみなす。・COSIATEC [51]：メロディ音を {onset, pitch} の 2 次元空間上の点として見なし、メロディから平行移動同値クラス（TEC）群を抽出する、幾何学ベースの音楽パターンマイニング法。

解説:
要点:
CM のテーマ定義と、COSIATEC のパターン抽出の考え方を説明している。

論文全体での役割:
Discussion で、既存法のテーマ抽出ルールを具体化して比較条件を揃える。

具体例・直感:
短く繰り返すフレーズをテーマにしたり、音符の並びを座標としてまとめたりする方法だと考えるとよい。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-13

#### 第14文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-14

> We choose the TEC group with the highest compactness ratio in a song as the theme.

日本語訳:
各曲では、コンパクトネス比が最も高い TEC 群をテーマとして選ぶ。

解説:
要点:
COSIATEC では、最もまとまりの強い TEC 群を代表テーマにする。

論文全体での役割:
Discussion で、COSIATEC の出力からテーマを決める基準を明示する。

具体例・直感:
いくつか候補があっても、いちばん密にまとまった群をその曲のテーマとして採用する。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-14

#### 第15文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-15

> Moreover, we remove the patterns with overlapping time span, since the theme regions should not collide with each other.

日本語訳:
さらに、テーマ領域どうしが重ならないように、時間範囲が重複するパターンを取り除く。

解説:
要点:
重複する時間帯のパターンを除外して、テーマ候補の衝突を防ぐ。

論文全体での役割:
Discussion で、テーマ抽出後の重複排除ルールを定義する。

具体例・直感:
同じ時間帯をまたぐ候補を残すとテーマがぶつかるので、先に重なりを消して整理する。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-15

#### 第16文
sentence_id: sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-16

> We provide the MIDI files and pianoroll-like graphical vi- sualization of the theme regions labeled by the three an- notators and predicted by all the implemented methods at The average F1 scores for the implemented methods across the six songs and three annotators turn out to be 0.378 (CL),

日本語訳:
三人の注釈者がラベル付けしたテーマ区間と、実装したすべての手法が予測したテーマ区間について、MIDI ファイルとピアノロール風の可視化を提供する。6曲・3人の注釈者にわたる実装手法の平均 F1 スコアは 0.378（CL）、

解説:
要点:
比較用の可視化資料を示し、平均 F1 による評価結果に入っている。

論文全体での役割:
Discussion での結果提示の導入

具体例・直感:
人手ラベルと予測を並べると、どの手法がどの区間を当てたかが直感的に分かる。

^sec09-to-1-8-as-shown-in-table-v-cannot-effectively-increase-16

### (CL w/o Note Dur.), 0.336 (CL w/o Pitch Shift), 0.345

#### 第1文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-01

> (CM), and 0.297 (COSIATEC), respectively.

日本語訳:
0.336（CL w/o Note Dur.）、0.345（CL w/o Pitch Shift）、0.297（CM）、および 0.297（COSIATEC）となった。

解説:
要点:
CL が最も高く、Note Dur. や Pitch Shift を外すと性能が下がり、既存法より上回っている。

論文全体での役割:
Discussion での定量比較のまとめ

具体例・直感:
F1 が高いほど人手ラベルとの重なりが大きく、提案法の要素が効いていると分かる。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-01

#### 第2文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-02

> We see that CL indeed reaches the highest average F1 score, but the two-sided paired t-test shows that the performance difference between CL and any other methods is not significant from a statistical point of view, except for the difference between CL and ‘CL w/o Not Dur.’ (p-value<0.05).

日本語訳:
CL は平均 F1 スコアで確かに最も高いが、両側対応の t 検定では、CL と他のどの手法との性能差も統計的には有意ではなく、CL と「CL w/o Note Dur.」との差だけが有意である（p値 < 0.05）。

解説:
要点:
平均 F1 では CL が最良だが、統計検定で有意差が確認できるのは一部の比較だけである。

論文全体での役割:
定量評価の結果を慎重に解釈し、単純な順位づけを避けるための説明。

具体例・直感:
平均値が少し高くても、試行ごとのばらつきが大きければ偶然の差に見えることがある。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-02

#### 第3文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-03

> We further perform a qualitative analysis of the theme retrieval results, finding that the methods CL, CM and COSI- ATEC actually have their strengths and weaknesses and it is hard to say which method performs the best.

日本語訳:
さらにテーマ検索結果を定性的に分析すると、CL、CM、COSI-ATEC にはそれぞれ長所と短所があり、どの手法が最良かを断定するのは難しいことが分かる。

解説:
要点:
実例ベースで見ると、各手法に得手不得手があり、総合的な優劣は一概に決められない。

論文全体での役割:
数値指標だけでは見えない比較を補い、Discussion をバランスよく締める役割。

具体例・直感:
ある手法は特定のケースに強く、別の手法は別の失敗をしにくい、というふうに見え方が分かれる。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-03

#### 第4文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-04

> A strength of CL is that we can easily alter the theme variation of a song by tuning theϵ parameter of DBSCAN (see Section IX-A), which is not available for CM and COSIATEC.

日本語訳:
CL の強みは、DBSCAN の ϵ パラメータを調整することで、曲のテーマのバリエーションを容易に変えられる点であり、これは CM や COSIATEC ではできない（第 IX-A 節参照）。

解説:
要点:
DBSCAN の ϵ を調整すれば、CL は抽出されるテーマのまとまり方を簡単に変えられるが、CM と COSIATEC にはその柔軟性がない。

論文全体での役割:
Discussion で CL の操作性という利点を示し、既存手法との差を明確にする。

具体例・直感:
ϵ がクラスタの広さを決めるので、値を変えると「同じテーマ」とみなす範囲が広がったり狭まったりする。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-04

#### 第5文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-05

> However, we found qualitatively that the performance of CL is largely limited by the na ¨ıve melody segmentation method we adopted—as described in Section IV-B, we simply sliced a song into two- bar fragments without overlaps at the bar lines, and used those two-bar fragments as candidates of the theme regions.

日本語訳:
しかし、定性的には、CL の性能は、私たちが採用した単純なメロディ分割法によって大きく制約されていることが分かった。第 IV-B 節で述べたように、私たちは曲を小節線で重なりなく 2 小節フラグメントに単純に切り分け、その 2 小節フラグメントをテーマ領域の候補として用いた。

解説:
要点:
CL の性能は、かなり粗い 2 小節単位の分割に強く左右される。

論文全体での役割:
Discussion で CL の限界を認め、改善余地がセグメンテーションにあることを示す。

具体例・直感:
フレーズの途中で機械的に切ると、後段の抽出が良くても材料そのものが欠けやすい。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-05

#### 第6文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-06

> As a result, for some songs the theme regions might be incomplete chord progression or minor melody, missing the essential part.

日本語訳:
その結果、曲によっては、テーマ領域が不完全なコード進行や副次的なメロディ片になってしまい、肝心な部分が抜け落ちる可能性がある。

解説:
要点:
粗い分割のせいで、テーマ候補が曲の肝を外した断片になることがある。

論文全体での役割:
前文の問題点を具体化して、分割誤差が品質低下につながることを説明する。

具体例・直感:
小節の境界と実際のフレーズ境界がずれると、主題の途中だけが残ってしまう。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-06

#### 第7文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-07

> Both CM and COSIATEC do not have this two-bar segmentation assumption and can sometimes retrieve segments with musically better sense than CL.

日本語訳:
CM と COSIATEC にはこの 2 小節分割の前提がないため、CL よりも音楽的に自然なセグメントを返せることがある。

解説:
要点:
固定の 2 小節切り出しをしない手法では、より自然な境界で区間を見つけられる場合がある。

論文全体での役割:
CL の弱点を相対化し、競合手法が別の強みを持つことを示す。

具体例・直感:
楽譜上の小節境界より、実際のフレーズの切れ目のほうが自然なことがある。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-07

#### 第8文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-08

> We note that, however, the general idea of combining contrastive learning and clustering for theme retrieval can work with arbitrary melody segmentation method.

日本語訳:
ただし、テーマ検索のために対照学習とクラスタリングを組み合わせるという基本的な考え方は、任意のメロディ分割法でも機能しうることを指摘しておく。

解説:
要点:
提案の核となる発想は、特定の分割法に強く依存しない。

論文全体での役割:
手法の一般性を補足し、Discussionで主張の射程を広げる。

具体例・直感:
メロディの区切り方が少し違っても、「学習して似たものをまとめる」という枠組み自体はそのまま使える、という感覚です。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-08

#### 第9文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-09

> While we adopt a na¨ıve melody segmentation method in our current implemen- tation, we should investigate replacing it with a better melody segmentation method in the future, ideally a method that can accurately segment a music piece into musically meaningful phrases.

日本語訳:
現在の実装では単純なメロディ分割法を採用しているが、将来的には、より優れたメロディ分割法への置き換えを検討すべきであり、理想的には、楽曲を音楽的に意味のあるフレーズへ正確に分割できる手法が望ましい。

解説:
要点:
現行実装の弱点として分割法が粗いことを認め、改善方向を示している。

論文全体での役割:
限界と今後の課題を述べる。

具体例・直感:
いまは機械的に区切っているが、本当は曲のまとまりをうまく見つけて切れる方法のほうが、テーマ抽出には役立つ、という話です。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-09

#### 第10文
sentence_id: sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-10

> This holds the promise of further improving the performance of Theme Transformer.

日本語訳:
それによって、Theme Transformer の性能をさらに向上できる可能性がある。

解説:
要点:
より良い分割法は、モデル性能の追加改善につながる見込みがある。

論文全体での役割:
改良案の効果を締めくくる。

具体例・直感:
フレーズ境界が適切になれば、モデルが主題をつかみやすくなり、結果として精度が上がる、という直感です。

^sec09-cl-w-o-note-dur-0-336-cl-w-o-pitch-shift-0-345-10

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
