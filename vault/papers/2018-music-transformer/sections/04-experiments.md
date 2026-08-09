---
paper_id: paper-2018-music-transformer
section_id: experiments
section_order: 4
title: Experiments
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 78
created: 2026-04-18
updated: 2026-04-18
---

# Experiments

## 精読

### J.S. Bach Chorales

#### 第1文
sentence_id: sec04-j-s-bach-chorales-01

> J.S.

日本語訳:
J.S.

解説:
要点:
小節見出しの一部で、J.S. Bach を指す。

論文全体での役割:
実験小節名の導入。

具体例・直感:
作曲家名の略記で、後続の "Bach Chorales" につながる断片。

^sec04-j-s-bach-chorales-01

#### 第2文
sentence_id: sec04-j-s-bach-chorales-02

> Bach chorales is a canonical dataset used for evaluating generative models for music 3 (e.g., Allan & Williams, 2005; Boulanger-Lewandowski et al., 2012; Liang, 2016; Hadjeres et al., 2016; Huang et al., 2017).

日本語訳:
Bach コラールは、音楽生成モデルの評価に用いられる標準的なデータセットである（例: Allan & Williams, 2005; Boulanger-Lewandowski et al., 2012; Liang, 2016; Hadjeres et al., 2016; Huang et al., 2017）。

解説:
要点:
Bach コラールが既存研究で広く使われる基準データである。

論文全体での役割:
この実験設定の妥当性を示す背景説明。

具体例・直感:
画像分類でいう定番ベンチマークのように、多くの手法比較の土台になっている。

^sec04-j-s-bach-chorales-02

#### 第3文
sentence_id: sec04-j-s-bach-chorales-03

> It consists of score-based four-part chorales.

日本語訳:
これは、楽譜に基づく4声のコラールから成る。

解説:
要点:
データは4声体の楽譜データで構成される。

論文全体での役割:
データセットの中身の説明。

具体例・直感:
ソプラノ、アルト、テナー、バスの4パートが同時に進む形式。

^sec04-j-s-bach-chorales-03

#### 第4文
sentence_id: sec04-j-s-bach-chorales-04

> We first discretize the scores onto a 16th-note grid, and then serialize it by iterating through all the voices within a time step and then advancing time (see A.1 for more details).

日本語訳:
まず楽譜を16分音符グリッド上に離散化し、その後、各時刻内の全声部を順にたどってから時間を進めることで系列化する（詳細はA.1参照）。

解説:
要点:
楽譜をトークン列に変換する具体的な前処理を説明している。

論文全体での役割:
モデル入力の表現方法を定義する実験設定。

具体例・直感:
各拍ごとに4声を順に読み上げ、読み終えたら次の時刻へ移るイメージ。

^sec04-j-s-bach-chorales-04

#### 第5文
sentence_id: sec04-j-s-bach-chorales-05

> As there is a direct correspondence between position in sequence and position on the timing/instrument grid in a piece, adding relative position representations could make it easier to learn this grammar.

日本語訳:
系列中の位置と、楽曲内のタイミング／楽器グリッド上の位置とが直接対応しているため、相対位置表現を加えるとこの文法を学習しやすくなる可能性がある。

解説:
要点:
相対位置表現がこの表現形式の規則学習を助けるという仮説。

論文全体での役割:
提案手法が有効な理由の説明。

具体例・直感:
隣接関係や何声目かが相対距離で分かれば、並びの規則を覚えやすい。

^sec04-j-s-bach-chorales-05

#### 第6文
sentence_id: sec04-j-s-bach-chorales-06

> We indeed see relative attention drastically improve negative log-likelihood (NLL) over baseline Transformer (Table 2).

日本語訳:
実際、相対注意によって、ベースラインの Transformer と比べて負の対数尤度（NLL）が大幅に改善されることが分かった（表2）。

解説:
要点:
相対注意が定量評価を大きく改善した。

論文全体での役割:
主要な実験結果の提示。

具体例・直感:
並びの規則を表しやすくなり、次の音の予測誤差が下がった。

^sec04-j-s-bach-chorales-06

#### 第7文
sentence_id: sec04-j-s-bach-chorales-07

> This improvement is also reflected in sample quality.

日本語訳:
この改善は、生成サンプルの品質にも反映されている。

解説:
要点:
定量改善は生成品質の改善にもつながる。

論文全体での役割:
数値結果と生成例を結びつける橋渡し。

具体例・直感:
損失が下がるだけでなく、実際に出てくる音楽も自然になる。

^sec04-j-s-bach-chorales-07

#### 第8文
sentence_id: sec04-j-s-bach-chorales-08

> The samples now maintain the necessary timing/instrument grid, always advancing four steps before advancing in time.

日本語訳:
生成サンプルは必要なタイミング／楽器グリッドを保つようになり、常に4ステップ進んでから時間が進む。

解説:
要点:
相対注意により系列化の基本規則が守られるようになった。

論文全体での役割:
生成挙動の具体的改善点の説明。

具体例・直感:
4声を1セットとして扱い、途中で時刻がずれなくなったということ。

^sec04-j-s-bach-chorales-08

#### 第9文
sentence_id: sec04-j-s-bach-chorales-09

> As local timing is maintained, the model is able to capture timing on a more global level, giving rise to regular phrasing, as shown in Figure 3.

日本語訳:
局所的なタイミングが保たれることで、モデルはより大域的なレベルのタイミングも捉えられるようになり、その結果、図3に示すように規則的なフレージングが生じる。

解説:
要点:
局所整合性の改善が大域的な楽句構造の形成にも寄与する。

論文全体での役割:
相対注意の効果を音楽構造の観点から解釈する説明。

具体例・直感:
足元の拍が崩れないので、フレーズの切れ目も整いやすい。

^sec04-j-s-bach-chorales-09

#### 第10文
sentence_id: sec04-j-s-bach-chorales-10

> Figure 3: Unconditioned samples from Transformer without (left) and with (right) relative self- attention.

日本語訳:
図3: 相対自己注意なし（左）とあり（右）の Transformer による無条件生成サンプル。

解説:
要点:
図が比較している条件を示している。

論文全体での役割:
図注として比較対象を明確化する。

具体例・直感:
左右を見比べれば、相対自己注意の有無の差が分かる。

^sec04-j-s-bach-chorales-10

#### 第11文
sentence_id: sec04-j-s-bach-chorales-11

> Green vertical boxes indicate the endings of (sub)phrases where cadences are held.

日本語訳:
緑の縦枠は、終止が保持される（小）フレーズの終わりを示している。

解説:
要点:
図中で注目すべきフレーズ終端を示している。

論文全体での役割:
図の読み方の補足。

具体例・直感:
文章でいえば句点の位置を枠で示しているようなもの。

^sec04-j-s-bach-chorales-11

#### 第12文
sentence_id: sec04-j-s-bach-chorales-12

> In addition to relative attention, we also explored enhancing absolute timing through concatenating instead of adding the sinusoids to the input embeddings.

日本語訳:
相対注意に加えて、入力埋め込みに正弦波を加算する代わりに連結することで、絶対的なタイミングを強めることも検討した。

解説:
要点:
絶対位置情報の与え方も別案として試した。

論文全体での役割:
追加の手法改良の紹介。

具体例・直感:
位置情報を混ぜ込むのでなく、別の手掛かりとして明示的に渡す発想。

^sec04-j-s-bach-chorales-12

#### 第13文
sentence_id: sec04-j-s-bach-chorales-13

> This allows the model to more directly learn its absolute positional mapping.

日本語訳:
これにより、モデルは自らの絶対位置対応をより直接的に学習できる。

解説:
要点:
連結方式は絶対位置の学習をしやすくする。

論文全体での役割:
追加改良の狙いの説明。

具体例・直感:
位置情報が薄まらず見える形で入るので、何拍目かを覚えやすい。

^sec04-j-s-bach-chorales-13

#### 第14文
sentence_id: sec04-j-s-bach-chorales-14

> This further improves performance for both the baseline and relative transformer (Table 2).

日本語訳:
これにより、ベースラインと相対 Transformer の両方で性能がさらに改善する（表2）。

解説:
要点:
絶対位置の強化はどちらのモデルにも有効だった。

論文全体での役割:
追加改良の効果を示す結果。

具体例・直感:
相対位置だけでなく絶対位置も補うと、予測材料が増えてさらに良くなる。

^sec04-j-s-bach-chorales-14

#### 第15文
sentence_id: sec04-j-s-bach-chorales-15

> We compare against COCONET as it is one of the best-performing models that has also been evaluated on the 16-note grid using the canonical dataset split.

日本語訳:
COCONET は、標準的なデータセット分割を用いた16分音符グリッド上で評価されている高性能モデルの一つであるため、比較対象とした。

解説:
要点:
比較相手として COCONET を選んだ理由を述べている。

論文全体での役割:
ベースライン選定の妥当性説明。

具体例・直感:
同じ条件で強い既存手法と比べることで、公平な比較になる。

^sec04-j-s-bach-chorales-15

#### 第16文
sentence_id: sec04-j-s-bach-chorales-16

> To directly compare, we re-evaluated COCONET to obtain note-wise losses on the validation set 4.

日本語訳:
直接比較するため、検証セット上の音符単位の損失を得る目的で、COCONET を再評価した。

解説:
要点:
比較指標をそろえるために COCONET を同条件で再評価した。

論文全体での役割:
評価手順の公平性を補足する説明。

具体例・直感:
採点基準を合わせ直してから勝負させた、ということ。

^sec04-j-s-bach-chorales-16

#### 第17文
sentence_id: sec04-j-s-bach-chorales-17

> For the Transformer models (abbreviated as TF), we implemented our attention mechanisms in the Tensor2Tensor framework (Vaswani et al., 2018).

日本語訳:
Transformer モデル（TF と略記）については、Tensor2Tensor フレームワーク（Vaswani et al., 2018）で我々の注意機構を実装した。

解説:
要点:
実装基盤とモデル略記を明示している。

論文全体での役割:
再現性のための実装詳細。

具体例・直感:
どのコード基盤で実験したかを示して、追試しやすくしている。

^sec04-j-s-bach-chorales-17

#### 第18文
sentence_id: sec04-j-s-bach-chorales-18

> We use 8 heads, and keep the query, key (att) and value hidden size (hs) fixed within a config.

日本語訳:
8個のヘッドを用い、クエリ、キー（att）、およびバリューの隠れ次元は各設定内で固定した。

解説:
要点:
注意機構の基本ハイパーパラメータを示している。

論文全体での役割:
モデル設定の詳細。

具体例・直感:
比較を公平にするため、設定ごとに主要な次元数は固定している。

^sec04-j-s-bach-chorales-18

#### 第19文
sentence_id: sec04-j-s-bach-chorales-19

> We tuned number of layers (L in {4,5,6}), attention hidden size (att in {256, 512}) and pointwise feedforward hidden size (ff in {512, 1024}).

日本語訳:
層数（L ∈ {4,5,6}）、注意の隠れ次元（att ∈ {256, 512}）、および位置ごとのフィードフォワード隠れ次元（ff ∈ {512, 1024}）を調整した。

解説:
要点:
探索したハイパーパラメータの範囲を示している。

論文全体での役割:
実験のチューニング条件の説明。

具体例・直感:
モデルの深さと幅をいくつか試して、最も良い設定を探した。

^sec04-j-s-bach-chorales-19

### Generalizing Relative Attention To Capture Relational Information

#### 第1文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-01

> A musical event bears multiple attributes, such as timing, pitch, instrument etc.

日本語訳:
音楽イベントは、タイミング、音高、楽器など、複数の属性を持つ。

解説:
要点:
音楽イベントは多面的な関係情報を含む。

論文全体での役割:
相対注意の一般化に向けた次節の導入。

具体例・直感:
1つの音にも『いつ』『どの高さ』『誰が鳴らすか』など複数の側面がある。

^sec04-generalizing-relative-attention-to-capture-relational-information-01

#### 第2文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-02

> To capture more relational information, we extend relative attention to capture pairwise distances on additional attributes.

日本語訳:
より多くの関係情報を捉えるために、相対注意を拡張し、追加の属性における位置どうしの距離も扱えるようにする。

解説:
要点:
相対注意に、位置以外の属性間距離も取り込む拡張を提案している。

論文全体での役割:
Experiments節内で、関係情報を増やす手法拡張の狙いを述べる文。

具体例・直感:
音符の並び順だけでなく、時間差や音高差まで見て注意を計算するイメージ。

^sec04-generalizing-relative-attention-to-capture-relational-information-02

#### 第3文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-03

> We learn separate relative embeddings for timingEt and also pitchEp.

日本語訳:
時間のための相対埋め込み E^t と、音高のための相対埋め込み E^p を、それぞれ別々に学習する。

解説:
要点:
時間差と音高差に専用の相対埋め込みを用意する。

論文全体での役割:
拡張手法の具体的な表現設計を説明する文。

具体例・直感:
「どれだけ後か」と「どれだけ高いか」を別々のものさしで表す。

^sec04-generalizing-relative-attention-to-capture-relational-information-03

#### 第4文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-04

> Et has entries corresponding to how many sixteenth notes apart are two positions, whileEp embeds the pairwise pitch interval.

日本語訳:
E^t には、2つの位置が16分音符何個分だけ離れているかに対応する項目があり、E^p は音同士の音程差を埋め込む。

解説:
要点:
E^t は時間距離、E^p は音高間隔を表す。

論文全体での役割:
各相対埋め込みが何を符号化するかを定義する文。

具体例・直感:
前者は拍のずれ、後者は何半音上か下かを表す表のようなもの。

^sec04-generalizing-relative-attention-to-capture-relational-information-04

#### 第5文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-05

> However this approach is not directly scalable beyond J.S.

日本語訳:
しかし、この方法は J.S. Bach コラールを超える規模には、そのままでは直接スケールしない。

解説:
要点:
提案拡張にはスケーラビリティの限界がある。

論文全体での役割:
手法の利点だけでなく制約も示す転換文。

具体例・直感:
小さめのデータでは使えても、長い系列や大規模データでは重くなる。

^sec04-generalizing-relative-attention-to-capture-relational-information-05

#### 第6文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-06

> Bach Chorales because it involves explicitly gathering relative embeddings forRt andRp, resulting in a memory complexity ofO(L2D) as in Shaw et al. (2018).

日本語訳:
それは、R^t と R^p の相対埋め込みを明示的に集める必要があり、その結果、Shaw ら (2018) と同様にメモリ計算量が O(L^2D) になるからである。

解説:
要点:
時間・音高の相対埋め込みを明示的に扱うため、メモリ量が系列長の二乗で増える。

論文全体での役割:
スケーラビリティ不足の理由を数式的に説明する文。

具体例・直感:
各位置どうしの関係を広く持つので、系列が長くなると急にメモリを食う。

^sec04-generalizing-relative-attention-to-capture-relational-information-06

#### 第7文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-07

> This is due to relative information being computed based on content as opposed to content-invariant information such as position in sequence.

日本語訳:
これは、相対情報が、系列内の位置のような内容非依存の情報ではなく、内容にもとづいて計算されるためである。

解説:
要点:
内容依存の相対情報は、位置だけの相対情報より計算が重い。

論文全体での役割:
なぜ計算量が増えるのかという本質を補足する文。

具体例・直感:
単に「何番目か」を見るより、「どの音とどの音の関係か」を毎回考えるほうが複雑。

^sec04-generalizing-relative-attention-to-capture-relational-information-07

#### 第8文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-08

> It was sufficient to add the extra timing signals to the first layer, perhaps because it is closest to the raw input content.

日本語訳:
追加のタイミング信号は第1層に入れるだけで十分だった。おそらく、生の入力内容に最も近い層だからである。

解説:
要点:
追加タイミング情報は全層に入れなくても、第1層だけで効果があった。

論文全体での役割:
実装上の簡略化と経験的知見を述べる文。

具体例・直感:
リズムの手掛かりは入力直後に与えれば、その後の層まで伝わるという見方。

^sec04-generalizing-relative-attention-to-capture-relational-information-08

#### 第9文
sentence_id: sec04-generalizing-relative-attention-to-capture-relational-information-09

> Here, the relative logits are computed from three terms, Srel = Skew(QEr) + Q(Rt +Rp) in contrast with other layers that only have one term, Skew(QEr).

日本語訳:
ここでは、相対ロジットは3つの項から計算され、S_rel = Skew(QE^r) + Q(R^t + R^p) となる。これに対し、他の層では Skew(QE^r) という1項しか持たない。

解説:
要点:
この層では通常の相対位置に加えて、時間差と音高差の項も注意スコアへ入れる。

論文全体での役割:
拡張した相対注意の数式を具体的に示す文。

具体例・直感:
注意スコアに「順番」「時間差」「音程差」の3種類の手掛かりを混ぜる。

^sec04-generalizing-relative-attention-to-capture-relational-information-09

### Piano-E-Competition

#### 第1文
sentence_id: sec04-piano-e-competition-01

> We use the first 6 years of of Piano-e-Competition because these years have corresponding MIDI data released 5, resulting in about 1100 pieces, split 80/10/10.

日本語訳:
Piano-e-Competition の最初の6年分を用いる。これらの年には対応する MIDI データが公開されているためであり、合計で約1100曲となり、80/10/10 に分割した。

解説:
要点:
使用データの範囲、件数、学習・検証・テスト分割を示している。

論文全体での役割:
Experiments節で、Piano-e-Competition データセットの基本設定を説明する文。

具体例・直感:
入手可能な演奏データだけを集めて、標準的に訓練・検証・評価へ分けた。

^sec04-piano-e-competition-01

#### 第2文
sentence_id: sec04-piano-e-competition-02

> Each piece is MIDI data capturing a classical piano performance with expressive dynamics and timing, encoded with the MIDI-like representation 3J.S.

日本語訳:
各曲は、表情豊かな強弱とタイミングを含むクラシックピアノ演奏を捉えた MIDI データであり、MIDI 風の表現で符号化されている。

解説:
要点:
データは演奏表現つきのピアノ MIDI で、イベント列として扱われる。

論文全体での役割:
データの中身と表現形式を説明する文。

具体例・直感:
楽譜の音符だけでなく、強く弾く・少し溜めるといった演奏のニュアンスも入っている。

^sec04-piano-e-competition-02

#### 第3文
sentence_id: sec04-piano-e-competition-03

> Bach chorales dataset: https://github.com/czhuang/JSB-Chorales-dataset 4Some earlier papers report frame-wise losses to compare to models such as RNN-RBM which model “chords”.

日本語訳:
J.S. Bach コラールデータセット: https://github.com/czhuang/JSB-Chorales-dataset。なお、過去の一部研究は、"chords" をモデル化する RNN-RBM などと比較するために、フレーム単位の損失を報告している。

解説:
要点:
関連データセットの出典と、先行研究で使われる frame-wise 評価を補足している。

論文全体での役割:
脚注的に、比較対象と評価指標の背景を補う文。

具体例・直感:
モデルによっては1音ずつではなく、その時刻の和音全体で性能を見る。

^sec04-piano-e-competition-03

#### 第4文
sentence_id: sec04-piano-e-competition-04

> Coconet can be evaluated under note-wise or frame-wise losses.

日本語訳:
Coconet は、音符単位の損失でもフレーム単位の損失でも評価できる。

解説:
要点:
Coconet は複数の粒度の評価指標で比較可能である。

論文全体での役割:
比較実験での評価方法の違いを整理する文。

具体例・直感:
1音ごとの正しさでも、時刻ごとの和音全体でも採点できるということ。

^sec04-piano-e-competition-04

#### 第5文
sentence_id: sec04-piano-e-competition-05

> 5Piano-e-Competition dataset (competition history): http://www.piano-e-competition.com/ described in Section A.2.

日本語訳:
Piano-e-Competition データセット（大会履歴）は http://www.piano-e-competition.com/ にあり、詳細は付録 A.2 で説明する。

解説:
要点:
データセットの出典と詳細参照先を示している。

論文全体での役割:
再現性のための参照情報を与える文。

具体例・直感:
読者がデータの来歴や詳細説明を後から確認できるようにしている。

^sec04-piano-e-competition-05

#### 第6文
sentence_id: sec04-piano-e-competition-06

> We trained on random crops of 2000-token sequences and employed two kinds of data augmentation: pitch transpositions uniformly sampled from{−3,−2,..., 2, 3} half-steps, and time stretches uniformly sampled from the set{0.95, 0.975, 1.0, 1.025, 1.05}.

日本語訳:
長さ2000トークンの系列をランダムに切り出して学習し、2種類のデータ拡張を用いた。すなわち、{−3, −2, ..., 2, 3} 半音から一様に選ぶ移調と、{0.95, 0.975, 1.0, 1.025, 1.05} から一様に選ぶ時間伸縮である。

解説:
要点:
ランダムクロップに加え、移調とテンポ変化でデータ拡張している。

論文全体での役割:
学習手順の詳細を具体的に述べる文。

具体例・直感:
同じ演奏を少し高くしたり少し速くしたりして、モデルの頑健性を上げる。

^sec04-piano-e-competition-06

#### 第7文
sentence_id: sec04-piano-e-competition-07

> We compare to Magenta’s PerformanceRNN (LSTM, which first used this dataset) (Oore et al., 2018) and LookBack RNN (LSTM with attention) (Waite, 2016).

日本語訳:
比較対象として、Magenta の PerformanceRNN（LSTM。このデータセットを最初に用いたモデル。Oore et al., 2018）と、LookBack RNN（注意機構付き LSTM。Waite, 2016）を用いる。

解説:
要点:
ベースラインとして2種類の LSTM 系モデルと比較する。

論文全体での役割:
実験で比較する既存手法を明示する文。

具体例・直感:
提案法が従来の代表的な系列生成モデルより強いかを確かめる。

^sec04-piano-e-competition-07

#### 第8文
sentence_id: sec04-piano-e-competition-08

> LookBack RNN uses an input representation that requires monophonic music with barlines which is information that is not present in performed polyphonic music data, hence we simply adopt their architecture.

日本語訳:
LookBack RNN は、小節線付きの単旋律音楽を前提とする入力表現を用いるが、その情報は演奏された多声音楽データには存在しない。したがって、ここではアーキテクチャだけを採用する。

解説:
要点:
LookBack RNN の元の入力表現はこのデータに合わないため、構造のみ流用する。

論文全体での役割:
ベースライン実装をどう調整したかを説明する文。

具体例・直感:
元の前提条件が違うので、入力形式はそのまま使えず、ネットワークの骨格だけ借りる。

^sec04-piano-e-competition-08

#### 第9文
sentence_id: sec04-piano-e-competition-09

> Table 3 shows that Transformer-based architectures fits this dataset better than LSTM-based models.

日本語訳:
表3は、Transformer 系アーキテクチャのほうが LSTM 系モデルよりこのデータセットに適していることを示している。

解説:
要点:
Piano-e-Competition では Transformer 系が LSTM 系より良い。

論文全体での役割:
比較実験の主要な結論を述べる文。

具体例・直感:
長い依存関係や複雑な演奏表現を、Transformer のほうが捉えやすい。

^sec04-piano-e-competition-09

#### 第10文
sentence_id: sec04-piano-e-competition-10

> Table 2: Note-wise validation NLL on J.S.Bach Chorales at 16th notes.

日本語訳:
表2：J.S. Bach コラールにおける、16分音符単位での音符単位検証 NLL。

解説:
要点:
表2がどのデータと評価設定を示すかを説明するキャプションである。

論文全体での役割:
J.S. Bach コラール実験の結果表題。

具体例・直感:
どの課題で、どの尺度の結果かを一目で分かるようにしている。

^sec04-piano-e-competition-10

#### 第11文
sentence_id: sec04-piano-e-competition-11

> Relative attention, more timing and relational information improve performance.

日本語訳:
相対注意に加えて、より多くのタイミング情報と関係情報を入れると性能が向上する。

解説:
要点:
相対注意と追加の時間・関係情報が有効だとまとめている。

論文全体での役割:
実験結果の要点を短く総括する文。

具体例・直感:
音楽では「いつ」「どれだけ離れているか」の情報を増やすほど予測しやすくなる。

^sec04-piano-e-competition-11

#### 第12文
sentence_id: sec04-piano-e-competition-12

> Model variation Validation NLL COCONET (CNN, chronological, 64L, 128 3x3f) 0.436 COCONET (CNN, orderless, 64L, 128 3x3f) ≤ 0.238 6 Transformer (TF) baseline (Vaswani et al., 2017) (5L, 256hs, 256att, 1024ff, 8h) 0.417 TF baseline + concat positional sinusoids (cps) 0.398 TF baseline + concat positional sinusoids, instrument labels (cpsi) 0.370 Relative Transformer (Shaw et al., 2018) (5L, 512hs, 512att, 512ff, 256r, 8h) 0.357 Relative Transformer + concat positional sinusoids, instrument labels (cpsi) 0.347 Relative Transformer + cpsi + relative pitch and time 0.335 Table 3: Validation NLL for Piano-e-Competition dataset, with event-based representation with lengthsL = 2048.

日本語訳:
モデル変種と検証 NLL。COCONET（CNN, chronological, 64L, 128 3x3f）は 0.436、COCONET（CNN, orderless, 64L, 128 3x3f）は ≤ 0.238、Transformer（TF）baseline（Vaswani et al., 2017）（5L, 256hs, 256att, 1024ff, 8h）は 0.417、TF baseline + concat positional sinusoids (cps) は 0.398、TF baseline + concat positional sinusoids, instrument labels (cpsi) は 0.370、Relative Transformer（Shaw et al., 2018）（5L, 512hs, 512att, 512ff, 256r, 8h）は 0.357、Relative Transformer + cpsi は 0.347、Relative Transformer + cpsi + relative pitch and time は 0.335。表3：イベントベース表現で長さ L = 2048 とした Piano-e-Competition データセットの検証 NLL。

解説:
要点:
各モデルの検証 NLL を並べ、Transformer 系、とくに相対 pitch/time を加えた変種で性能が段階的に改善することを数量的に示している。

論文全体での役割:
Piano-e-Competition 実験の定量結果を提示する表の本文・キャプション。

具体例・直感:
設計要素を1つずつ足すたびに NLL が下がり、追加した関係情報が効いていることが見える。

^sec04-piano-e-competition-12

#### 第13文
sentence_id: sec04-piano-e-competition-13

> Transformer with relative attention (with our efficient formulation) achieves state-of-the-art performance.

日本語訳:
相対アテンションを備えたTransformer（我々の効率的な定式化を用いたもの）は、最先端の性能を達成した。

解説:
要点:
提案した相対アテンション付きTransformerが最高性能を示した。

論文全体での役割:
実験結果の結論を端的に述べる文。

具体例・直感:
音の絶対位置ではなく相対的な距離を扱えるため、音楽の反復や構造を捉えやすい。

^sec04-piano-e-competition-13

#### 第14文
sentence_id: sec04-piano-e-competition-14

> Model variation Validation NLL PERFORMANCE RNN (LSTM) (3L, 1024hs) 1.969 LSTM with attention (3L, 1024hs, 1024att) 1.959 Transformer (TF) baseline (6L, 256hs, 512att, 2048fs, 1024r, 8h) 1.861 TF with local attention (Liu et al., 2018) (8L, 1024fs, 512bs) 1.863 TF with relative global attention (our efficient formulation) (6L, 2048fs, 1024r) 1.835 TF with relative local attention (ours) (6L, 1024fs, 2048r, 512bs) 1.840 We implemented our attention mechanisms in the Tensor2Tensor framework (Vaswani et al., 2018), and used the default hyperparameters for training, with 0.1 learning rate, 0.1 dropout, and early stopping.

日本語訳:
モデル変種と検証NLLは次の通りである。RNN（LSTM）(3L, 1024hs) は 1.969、アテンション付きLSTM (3L, 1024hs, 1024att) は 1.959、Transformer（TF）ベースライン (6L, 256hs, 512att, 2048fs, 1024r, 8h) は 1.861、局所アテンション付きTF（Liu et al., 2018）(8L, 1024fs, 512bs) は 1.863、相対グローバルアテンション付きTF（我々の効率的定式化）(6L, 2048fs, 1024r) は 1.835、相対局所アテンション付きTF（我々の手法）(6L, 1024fs, 2048r, 512bs) は 1.840 であった。我々はこれらのアテンション機構をTensor2Tensorフレームワーク（Vaswani et al., 2018）で実装し、学習率 0.1、ドロップアウト 0.1、早期終了というデフォルトのハイパーパラメータで学習した。

解説:
要点:
表の数値で相対アテンション付きTransformerが最良であることと、実装・学習設定を示している。

論文全体での役割:
定量比較の根拠と再現に必要な設定の提示。

具体例・直感:
NLLは低いほど良いので、1.835 が最良だと一目で分かる。

^sec04-piano-e-competition-14

#### 第15文
sentence_id: sec04-piano-e-competition-15

> We compare four architectures, varying on two axes: global versus local, and regular versus relative attention.

日本語訳:
我々は4種類のアーキテクチャを比較した。違いは、グローバルかローカルか、通常アテンションか相対アテンションか、という2つの軸にある。

解説:
要点:
比較は「global/local」と「regular/relative」の2軸で整理されている。

論文全体での役割:
実験設計の比較軸を明示する文。

具体例・直感:
2×2の条件比較にすると、どの要因が効いたか切り分けやすい。

^sec04-piano-e-competition-15

#### 第16文
sentence_id: sec04-piano-e-competition-16

> We found that reducing the query and key hidden size (att) to half the hidden size (hs) works well and use this relationship for all of the models, while tuning on number of layers (L) and filter size (fs).

日本語訳:
query と key の隠れ次元（att）を隠れ次元（hs）の半分にすると良好に機能することが分かったので、この関係をすべてのモデルで用い、層数（L）とフィルタサイズ（fs）を調整した。

解説:
要点:
att=hs/2 を共通設定にし、主に L と fs を調整した。

論文全体での役割:
ハイパーパラメータ探索方針の説明。

具体例・直感:
探索する変数を絞ることで、公平で現実的な比較になる。

^sec04-piano-e-competition-16

#### 第17文
sentence_id: sec04-piano-e-competition-17

> We use block size (bs) 512 for local attention.

日本語訳:
局所アテンションではブロックサイズ（bs）を 512 とした。

解説:
要点:
local attention の窓幅を 512 に固定した。

論文全体での役割:
局所アテンション設定の具体値を示す文。

具体例・直感:
一度に見られる範囲を 512 トークンに制限している。

^sec04-piano-e-competition-17

#### 第18文
sentence_id: sec04-piano-e-competition-18

> We set the maximum relative distance to consider to half the training sequence length for relative global attention, and to the full memory length (which is two blocks) for relative local attention.

日本語訳:
相対グローバルアテンションでは考慮する最大相対距離を学習系列長の半分に設定し、相対局所アテンションでは最大相対距離をメモリ長全体（2ブロック分）に設定した。

解説:
要点:
相対距離の上限を global と local で異なる基準に設定した。

論文全体での役割:
相対位置情報の有効範囲を定義する文。

具体例・直感:
どこまで遠い過去との距離を区別するかを決めている。

^sec04-piano-e-competition-18

#### 第19文
sentence_id: sec04-piano-e-competition-19

> Table 3 show that relative attention (global or local) outperforms regular self-attention (global or local).

日本語訳:
表3は、相対アテンション（グローバルでもローカルでも）が、通常の自己アテンション（グローバルでもローカルでも）を上回ることを示している。

解説:
要点:
改善の主因は local/global の違いより relative の導入にある。

論文全体での役割:
表3の主要な読み取りを明示する文。

具体例・直感:
見る範囲よりも、位置関係の表し方を変える方が効いた。

^sec04-piano-e-competition-19

#### 第20文
sentence_id: sec04-piano-e-competition-20

> All else being equal, local and global attention perform similarly.

日本語訳:
他の条件が同じであれば、局所アテンションとグローバルアテンションの性能は同程度である。

解説:
要点:
local と global の差は大きくない。

論文全体での役割:
比較結果の補足解釈。

具体例・直感:
全部を一度に見るか分割して見るかだけでは、性能差は決まりにくい。

^sec04-piano-e-competition-20

#### 第21文
sentence_id: sec04-piano-e-competition-21

> Each though local attention does not see all the history at once, it can build up a larger receptive field across layers.

日本語訳:
局所アテンションは一度に履歴全体を見るわけではないが、層をまたぐことでより大きな受容野を築ける。

解説:
要点:
local attention でも深い層を通じて広い文脈を扱える。

論文全体での役割:
20文の理由づけ。

具体例・直感:
各層で近くを見た情報が、次の層でさらに遠くへ伝わっていく。

^sec04-piano-e-competition-21

#### 第22文
sentence_id: sec04-piano-e-competition-22

> This can be an advantage in the future for training on much longer sequences, as local attention requires much less memory.

日本語訳:
局所アテンションは必要なメモリがはるかに少ないため、将来もっと長い系列で学習する際には、これが利点になりうる。

解説:
要点:
長系列では local attention の計算資源上の利点が大きい。

論文全体での役割:
手法の将来的なスケーラビリティを述べる文。

具体例・直感:
長い系列を全部一度に見るのは重いが、近所だけ見るなら伸ばしやすい。

^sec04-piano-e-competition-22

#### 第23文
sentence_id: sec04-piano-e-competition-23

> 6COCONET is an instance of OrderlessNADE, an ensemble over orderings.

日本語訳:
COCONET は OrderlessNADE の一例であり、順序づけのアンサンブルになっている。

解説:
要点:
比較対象の COCONET は順序を固定しない生成モデルである。

論文全体での役割:
後続の評価方法の前提となるベースライン説明。

具体例・直感:
左から右へ1通りで生成するのでなく、複数の順序を平均する発想である。

^sec04-piano-e-competition-23

#### 第24文
sentence_id: sec04-piano-e-competition-24

> The chronological loss evaluates the model as autoregressive, from left to right.

日本語訳:
chronological loss は、モデルを左から右への自己回帰モデルとして評価する。

解説:
要点:
まず標準的な自己回帰の見方で損失を測る。

論文全体での役割:
COCONET の評価指標を定義する文。

具体例・直感:
次の音を順に当てる、通常の言語モデルに近い採点法である。

^sec04-piano-e-competition-24

#### 第25文
sentence_id: sec04-piano-e-competition-25

> We can also evaluate the model as a mixture, by averaging its losses over multiple random orderings.

日本語訳:
さらに、複数のランダムな順序づけにわたって損失を平均することで、混合モデルとして評価することもできる。

解説:
要点:
順序の不確実性を平均した別の評価法も使える。

論文全体での役割:
24文とは別の評価方法を導入する文。

具体例・直感:
1つの生成順序だけでなく、いろいろな順序で点数を付けて平均する。

^sec04-piano-e-competition-25

#### 第26文
sentence_id: sec04-piano-e-competition-26

> This is a lower bound on log-likelihood.

日本語訳:
これは対数尤度の下界である。

解説:
要点:
25文の評価値は真の log-likelihood を下から近似する。

論文全体での役割:
評価量の理論的意味づけ。

具体例・直感:
本当の値そのものではないが、安全側の見積もりになっている。

^sec04-piano-e-competition-26

#### 第27文
sentence_id: sec04-piano-e-competition-27

> It is intractable to sample from exactly but can be approximated through Gibbs sampling.

日本語訳:
この分布から厳密にサンプリングすることは計算量的に困難だが、Gibbs サンプリングによって近似できる。

解説:
要点:
厳密生成は難しいが、近似生成は可能である。

論文全体での役割:
理論上の分布を実際のサンプル生成へつなぐ補足。

具体例・直感:
一度に正確に引くのは無理でも、少しずつ更新して近いサンプルは作れる。

^sec04-piano-e-competition-27

#### 第28文
sentence_id: sec04-piano-e-competition-28

> Figure 4: Comparing how models continue a prime (top left).

日本語訳:
図4: 与えられた冒頭フレーズ（左上）に対して、モデルがどのように続きを生成するかを比較する。

解説:
要点:
図4は、同じ入力からの継続生成を比較している。

論文全体での役割:
図の内容を説明するキャプション。

具体例・直感:
全モデルに同じ書き出しを与えて、続き方の違いを見る図である。

^sec04-piano-e-competition-28

#### 第29文
sentence_id: sec04-piano-e-competition-29

> Repeated motives and structure are seen in samples from Transformer with relative attention (top row), but less so from baseline Transformer (middle row) and PerformanceRNN (LSTM) (bottom row).

日本語訳:
相対アテンション付き Transformer のサンプル（上段）には反復するモティーフや構造が見られるが、ベースライン Transformer（中段）や PerformanceRNN（LSTM）（下段）ではその傾向が弱い。

解説:
要点:
相対アテンションは、よりまとまりのある音楽構造を生成している。

論文全体での役割:
定性的比較の主要観察。

具体例・直感:
同じ形が少し変わって再登場するので、曲としてのまとまりが出る。

^sec04-piano-e-competition-29

### Qualitative Priming Experiments

#### 第1文
sentence_id: sec04-qualitative-priming-experiments-01

> When primed with an initial motif (Chopin’s Étude Op.

日本語訳:
初期モティーフとしてショパンの練習曲 Op. 10, No. 5 を与えて条件付けすると、

解説:
要点:
定性評価では既存曲のモティーフを種として用いる。

論文全体での役割:
定性実験の入力条件を導入する文。

具体例・直感:
最初の短いフレーズだけを与えて、その先を各モデルに作らせる設定である。

^sec04-qualitative-priming-experiments-01

#### 第2文
sentence_id: sec04-qualitative-priming-experiments-02

> 10, No. 5) shown in the top left corner of Figure 4, we see the models perform qualitatively differently.

日本語訳:
図4左上に示したそのモティーフに対して、モデルは質的に異なる振る舞いを示すことが分かる。

解説:
要点:
差は数値だけでなく、生成の質にも現れる。

論文全体での役割:
定性比較へ読者を導く観察文。

具体例・直感:
同じ出だしでも、自然に展開するモデルと単調になりやすいモデルがある。

^sec04-qualitative-priming-experiments-02

#### 第3文
sentence_id: sec04-qualitative-priming-experiments-03

> Transformer with relative attention elaborates the motif and creates phrases with clear contour which are repeated and varied.

日本語訳:
相対アテンション付き Transformer は、そのモティーフを発展させ、明確な輪郭をもつフレーズを作り、それらを反復しつつ変奏する。

解説:
要点:
relative Transformer はモティーフ展開と反復変奏がうまい。

論文全体での役割:
定性実験で提案法の強みを具体化する文。

具体例・直感:
短い種から、似ているが少しずつ違うフレーズを連ねて曲らしくしている。

^sec04-qualitative-priming-experiments-03

#### 第4文
sentence_id: sec04-qualitative-priming-experiments-04

> Baseline Transformer uses the motif in a more uniform fashion, while LSTM uses the motif initially but soon drifts off to other material.

日本語訳:
ベースラインTransformerはモチーフをより均一に用いる一方、LSTMは最初こそそのモチーフを使うものの、すぐに別の素材へ逸れていく。

解説:
要点:
モチーフ保持の一貫性ではベースラインTransformerがLSTMより高い。

論文全体での役割:
定性的比較として、各モデルの続き生成の違いを示す。

具体例・直感:
同じフレーズの種を与えても、LSTMは途中で別の話題に移りやすい。

^sec04-qualitative-priming-experiments-04

#### 第5文
sentence_id: sec04-qualitative-priming-experiments-05

> Note that the generated samples are twice as long as the training sequences.

日本語訳:
生成サンプルの長さは、学習系列の2倍であることに注意されたい。

解説:
要点:
評価は学習時より長い系列で行い、長さ方向の一般化を見ている。

論文全体での役割:
次の結果を読むための前提条件を補足する。

具体例・直感:
練習では8小節まで見て、本番では16小節続けさせるような設定。

^sec04-qualitative-priming-experiments-05

#### 第6文
sentence_id: sec04-qualitative-priming-experiments-06

> Relative attention was able to generalize to lengths longer than trained but baseline Transformer deteriorates beyond its training length.

日本語訳:
相対注意は学習時より長い長さにも一般化できたが、ベースラインTransformerは学習時の長さを超えると性能が悪化する。

解説:
要点:
相対注意は長い系列への外挿に強い。

論文全体での役割:
提案手法の主要な利点を示す定性的結論。

具体例・直感:
相対位置を見るので、系列が長くなっても『どれだけ前か』を扱いやすい。

^sec04-qualitative-priming-experiments-06

#### 第7文
sentence_id: sec04-qualitative-priming-experiments-07

> See Appendix C for visualizations of how the our Relative Transformer attends to past motifs.

日本語訳:
我々のRelative Transformerが過去のモチーフにどのように注意を向けているかの可視化は、付録Cを参照されたい。

解説:
要点:
過去モチーフを参照している証拠を補足資料で示す。

論文全体での役割:
本文の主張を支える補足資料への案内。

具体例・直感:
注意マップを見ると、似たフレーズが現れた過去位置に視線が戻る様子が分かる。

^sec04-qualitative-priming-experiments-07

### Harmonization : Conditioning On Melody

#### 第1文
sentence_id: sec04-harmonization-conditioning-on-melody-01

> To explore the sequence-to-sequence setup of Transformers, we experimented with a conditioned generation task where the encoder takes in a given melody and the decoder has to realize the entire performance, i.e. melody plus accompani- ment.

日本語訳:
Transformerの系列対系列設定を検討するために、エンコーダが与えられたメロディを受け取り、デコーダが演奏全体、すなわちメロディと伴奏の両方を生成する条件付き生成課題を実験した。

解説:
要点:
メロディ条件付きのseq2seq生成課題を設定した。

論文全体での役割:
ハーモナイゼーション実験の課題設定を導入する。

具体例・直感:
主旋律だけ渡して、伴奏込みの演奏全体を完成させる課題。

^sec04-harmonization-conditioning-on-melody-01

#### 第2文
sentence_id: sec04-harmonization-conditioning-on-melody-02

> The melody is encoded as a sequence of tokens as in Waite (2016), quantized to a 100ms grid, while the decoder uses the performance encoding described in Section 3.1 (and further illustrated in A.2).

日本語訳:
メロディはWaite（2016）と同様に100msグリッドへ量子化したトークン列として符号化し、一方デコーダは3.1節で述べた演奏エンコーディング（A.2でもさらに図示）を用いる。

解説:
要点:
入力メロディと出力演奏で別の表現を使う。

論文全体での役割:
条件付き生成実験のデータ表現を具体化する。

具体例・直感:
入力側は粗い時間刻みの旋律列、出力側は演奏イベント列という役割分担。

^sec04-harmonization-conditioning-on-melody-02

#### 第3文
sentence_id: sec04-harmonization-conditioning-on-melody-03

> We use relative attention on the de- coder side and show in Table 4 it also improves performance.

日本語訳:
デコーダ側で相対注意を用い、表4に示すように、これによって性能も向上することを示す。

解説:
要点:
条件付き生成でも相対注意が有効である。

論文全体での役割:
提案法の効果が別設定でも再現されることを述べる。

具体例・直感:
自由生成だけでなく、メロディに合わせて伴奏を付ける課題でも効く。

^sec04-harmonization-conditioning-on-melody-03

#### 第4文
sentence_id: sec04-harmonization-conditioning-on-melody-04

> Table 4: Validation conditional NLL given groundtruth melody from Piano-e-Competition.

日本語訳:
表4: Piano-e-Competitionにおいて、正解メロディを与えたときの検証条件付きNLL。

解説:
要点:
表4の評価条件と指標を示している。

論文全体での役割:
表題として結果の読み方を定義する。

具体例・直感:
NLLは低いほど、正解演奏に高い確率を与えられている。

^sec04-harmonization-conditioning-on-melody-04

#### 第5文
sentence_id: sec04-harmonization-conditioning-on-melody-05

> Model variation NLL Baseline Transformer 2.066 Relative Transformer (ours) 1.786

日本語訳:
モデル別のNLLは、Baseline Transformerが2.066、Relative Transformer（提案法）が1.786である。

解説:
要点:
提案法の方がNLLが低く、性能が良い。

論文全体での役割:
ハーモナイゼーション実験の定量結果を要約する。

具体例・直感:
同じ正解演奏に対して、提案法の方がよりもっともらしい確率を置けている。

^sec04-harmonization-conditioning-on-melody-05

### Human Evaluations

#### 第1文
sentence_id: sec04-human-evaluations-01

> To compare the perceived sample quality of models trained on the Piano-e-Competition dataset, and their ability to generate a continuation for a priming sequence, we carried out a listening test study comparing the baseline Transformer, our Transformer with relative-attention, PerformanceRNN (LSTM), and the validation set.

日本語訳:
Piano-e-Competitionデータセットで学習したモデルの知覚上のサンプル品質と、プライミング系列に対する続きを生成する能力を比較するために、ベースラインTransformer、相対注意付きの我々のTransformer、PerformanceRNN（LSTM）、および検証セットを比較するリスニングテストを実施した。

解説:
要点:
人手評価で複数モデルと実データを比較した。

論文全体での役割:
人手評価実験の目的と比較対象を示す導入。

具体例・直感:
自動指標だけでなく、人が聴いてどちらが音楽的かを判断する。

^sec04-human-evaluations-01

#### 第2文
sentence_id: sec04-human-evaluations-02

> Participants were presented with two musical excerpts (from two different models that were given the same priming sequence) and asked to rate which one is more musical on a Likert scale.

日本語訳:
参加者には、同じプライミング系列を与えられた二つの異なるモデルからの音楽抜粋が提示され、どちらがより音楽的かをリッカート尺度で評価するよう求めた。

解説:
要点:
評価は同一条件下の2択比較で行った。

論文全体での役割:
人手評価の具体的手順を説明する。

具体例・直感:
同じ出だしから続けた二つの演奏を聴き比べて、どちらが自然かを点数化する。

^sec04-human-evaluations-02

#### 第3文
sentence_id: sec04-human-evaluations-03

> For each model, we generated 10 samples each with a different prime, and compared them to three other models, resulting in 60 pairwise comparisons.

日本語訳:
各モデルについて、異なるプライムを用いて10個のサンプルを生成し、それらを他の3モデルと比較した結果、60個のペア比較となった。

解説:
要点:
比較数の設計を示している。

論文全体での役割:
評価データ量の内訳を説明する。

具体例・直感:
1モデルあたり10例を3相手と比べるので、比較ペア数が積み上がる。

^sec04-human-evaluations-03

#### 第4文
sentence_id: sec04-human-evaluations-04

> Each pair was rated by 3 different participants, yielding a total of 180 comparisons.

日本語訳:
各ペアは3人の異なる参加者によって評価され、合計180件の比較となった。

解説:
要点:
各比較を複数人で評価して信頼性を高めた。

論文全体での役割:
人手評価の規模を補足する。

具体例・直感:
1人の主観で決めず、3票でならしている。

^sec04-human-evaluations-04

#### 第5文
sentence_id: sec04-human-evaluations-05

> Figure 5 shows the number of comparisons in which an excerpt from each model was selected as more musical.

日本語訳:
図5は、各モデルの抜粋がより音楽的だと選ばれた比較の数を示している。

解説:
要点:
図5はモデルごとの勝ち数を可視化している。

論文全体での役割:
主要な人手評価結果を図で参照させる文。

具体例・直感:
対戦表で何勝したかを見るイメージ。

^sec04-human-evaluations-05

#### 第6文
sentence_id: sec04-human-evaluations-06

> The improvement in sample quality from using relative attention over the baseline Transformer model was statistically significant (see Appendix B for the analysis), both in aggregate and between the pair.

日本語訳:
相対注意を用いることで、ベースラインTransformerモデルに比べてサンプル品質が向上したことは、集計全体でもそのペア間比較でも統計的に有意であった（解析は付録B参照）。

解説:
要点:
相対注意による改善は人手評価でも有意だった。

論文全体での役割:
提案手法の優位性を人手評価で裏づける中核結果。

具体例・直感:
たまたま良かったのではなく、聴感上の差として安定して現れた。

^sec04-human-evaluations-06

#### 第7文
sentence_id: sec04-human-evaluations-07

> Even though in aggregate LSTMs performed better in the study than the Transformer, despite having higher perplexity, but when compared against each other head to head, the results were not statistically significant (see Table 5 in Appendix B).

日本語訳:
LSTMはパープレキシティが高かったにもかかわらず、全体集計ではTransformerより良い成績を示したが、両者を直接一対一で比較した場合、その結果は統計的に有意ではなかった（付録Bの表5参照）。

解説:
要点:
自動指標と人手評価は一致せず、LSTM優勢も確証まではない。

論文全体での役割:
評価解釈の複雑さと限界を示す。

具体例・直感:
数値では不利でも人には好まれる場合があるが、差が小さく断定はできない。

^sec04-human-evaluations-07

#### 第8文
sentence_id: sec04-human-evaluations-08

> (Ours) Figure 5: Number of wins for each model.

日本語訳:
（提案法）図5: 各モデルの勝利数。

解説:
要点:
図5が勝利数をまとめた図であることを示す。

論文全体での役割:
図題。

具体例・直感:
勝利数が多いほど、人手評価で好まれた回数が多い。

^sec04-human-evaluations-08

#### 第9文
sentence_id: sec04-human-evaluations-09

> Error bars show standard deviations of mean.

日本語訳:
エラーバーは平均の標準偏差を示す。

解説:
要点:
図中のばらつきの意味を説明している。

論文全体での役割:
図の注記。

具体例・直感:
棒の高さだけでなく、結果のぶれ具合も見せている。

^sec04-human-evaluations-09

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
